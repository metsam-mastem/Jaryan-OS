#!/usr/bin/env python3
"""Dependency-free procedural PPM frame generator; FFmpeg is optional for MP4 encoding."""
from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
from pathlib import Path


def clamp(value: float) -> int:
    return max(0, min(255, int(value)))


def render_frame(width: int, height: int, frame: int, total: int) -> bytes:
    phase = frame / max(1, total - 1)
    pulse = 0.5 + 0.5 * math.sin(phase * math.tau * 2.0)
    cx = int(width * (0.18 + 0.64 * phase))
    cy = int(height * (0.43 + 0.07 * math.sin(phase * math.tau)))
    radius = max(4, int(min(width, height) * (0.035 + 0.012 * pulse)))
    horizon = int(height * 0.72)
    pixels = bytearray(width * height * 3)

    for y in range(height):
        t = y / max(1, height - 1)
        # Deep indigo-to-amber atmospheric gradient.
        sky = (int(12 + 30 * t), int(18 + 24 * t), int(42 + 8 * t))
        for x in range(width):
            idx = (y * width + x) * 3
            r, g, b = sky
            # Distant signal glow.
            dx, dy = x - cx, y - cy
            d2 = dx * dx + dy * dy
            glow = max(0.0, 1.0 - math.sqrt(d2) / (radius * 5.5))
            r += int(12 * glow)
            g += int((90 + 45 * pulse) * glow)
            b += int(120 * glow)
            # Layered distant skyline.
            if y > horizon - int(10 * math.sin(x * 0.035) ** 2):
                r, g, b = 8, 13, 25
            # Foreground silhouette ridge.
            ridge = int(height * (0.83 + 0.025 * math.sin(x * 0.025) + 0.015 * math.sin(x * 0.061)))
            if y > ridge:
                r, g, b = 5, 8, 16
            # Sparse signal windows.
            if y > horizon and y < ridge and (x // 13) % 7 == 2 and (y // 9) % 3 == 1:
                r, g, b = 25, 115, 145
            pixels[idx] = clamp(r)
            pixels[idx + 1] = clamp(g)
            pixels[idx + 2] = clamp(b)

    # Crisp luminous core and concentric ring, drawn after the background.
    for y in range(max(0, cy - radius * 3), min(height, cy + radius * 3 + 1)):
        for x in range(max(0, cx - radius * 3), min(width, cx + radius * 3 + 1)):
            dx, dy = x - cx, y - cy
            dist = math.sqrt(dx * dx + dy * dy)
            idx = (y * width + x) * 3
            if abs(dist - radius * 2.1) < max(1.0, radius * 0.12):
                pixels[idx:idx + 3] = bytes((70, 220, 245))
            elif dist < radius:
                pixels[idx:idx + 3] = bytes((220, 250, 255))

    return f"P6\n{width} {height}\n255\n".encode("ascii") + pixels


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a small abstract signal-film frame sequence.")
    parser.add_argument("--out", default="build/signal-noise")
    parser.add_argument("--width", type=int, default=640)
    parser.add_argument("--height", type=int, default=360)
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--seconds", type=float, default=8.0)
    parser.add_argument("--encode", action="store_true", help="Encode MP4 with an already installed FFmpeg.")
    args = parser.parse_args()

    if min(args.width, args.height, args.fps) <= 0 or args.seconds <= 0:
        parser.error("width, height, fps and seconds must be positive")
    total = max(1, round(args.fps * args.seconds))
    out = Path(args.out).resolve()
    frames_dir = out / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    for frame in range(total):
        target = frames_dir / f"frame_{frame:06d}.ppm"
        target.write_bytes(render_frame(args.width, args.height, frame, total))

    manifest = {
        "title": "SIGNAL / NOISE",
        "generator": "signal_noise.py",
        "generator_version": "0.1.0",
        "width": args.width,
        "height": args.height,
        "fps": args.fps,
        "frames": total,
        "duration_seconds": total / args.fps,
        "format": "PPM P6",
        "render_mode": "deterministic_procedural",
        "audio": "none",
    }
    (out / "render_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    if args.encode:
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            raise SystemExit("FFmpeg not found. Frames and manifest were preserved; install FFmpeg separately to encode.")
        mp4 = out / "signal-noise.mp4"
        command = [
            ffmpeg, "-y", "-framerate", str(args.fps),
            "-i", str(frames_dir / "frame_%06d.ppm"),
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", str(mp4),
        ]
        subprocess.run(command, check=True)
        print(f"Encoded: {mp4}")

    print(f"Generated {total} frames in {frames_dir}")
    print(f"Manifest: {out / 'render_manifest.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
