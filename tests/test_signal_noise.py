import unittest

from tools.creative.signal_noise import render_frame


class SignalNoiseFrameTests(unittest.TestCase):
    def test_ppm_header_and_payload_size(self):
        width, height = 32, 18
        frame = render_frame(width, height, 0, 2)
        header = f"P6\n{width} {height}\n255\n".encode("ascii")
        self.assertTrue(frame.startswith(header))
        self.assertEqual(len(frame) - len(header), width * height * 3)

    def test_frame_generation_is_deterministic(self):
        first = render_frame(32, 18, 3, 10)
        second = render_frame(32, 18, 3, 10)
        self.assertEqual(first, second)

    def test_time_changes_signal_position(self):
        first = render_frame(64, 36, 0, 10)
        last = render_frame(64, 36, 9, 10)
        self.assertNotEqual(first, last)


if __name__ == "__main__":
    unittest.main()
