import hashlib
import os
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from jaryan_resource_workbench.vault import ContentVault, VaultError, compress_chunk, iter_chunks


class ContentVaultTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "source"
        self.source.mkdir()
        self.vault = ContentVault(self.root / "vault")

    def tearDown(self):
        self.temp.cleanup()

    def test_round_trip_binary_and_empty_files(self):
        (self.source / "empty.bin").write_bytes(b"")
        (self.source / "binary.dat").write_bytes(bytes(range(256)) * 6000)
        (self.source / "nested").mkdir()
        (self.source / "nested" / "text.txt").write_text("JARYAN resource vault\n" * 10000, encoding="utf-8")
        packed = self.vault.pack(self.source)
        verified = self.vault.verify(packed["root_id"])
        restored = self.root / "restored"
        result = self.vault.restore(packed["root_id"], restored)
        self.assertEqual(verified["status"], "VERIFIED")
        self.assertEqual(result["status"], "RESTORED")
        for original in self.source.rglob("*"):
            if original.is_file():
                relative = original.relative_to(self.source)
                self.assertEqual(original.read_bytes(), (restored / relative).read_bytes())

    def test_identical_directories_have_identical_root_id(self):
        first = self.vault.pack(self.source)
        second = self.vault.pack(self.source)
        self.assertEqual(first["root_id"], second["root_id"])
        self.assertEqual(second["chunks_added"], 0)

    def test_duplicate_content_is_stored_once(self):
        payload = b"repeatable-source-content" * 30000
        (self.source / "a.bin").write_bytes(payload)
        (self.source / "b.bin").write_bytes(payload)
        result = self.vault.pack(self.source)
        self.assertGreater(result["chunks_reused"], 0)
        self.assertEqual(self.vault.stats()["object_count"], 1)

    def test_corrupted_object_fails_verification(self):
        (self.source / "payload.bin").write_bytes(b"integrity" * 50000)
        result = self.vault.pack(self.source)
        manifest = self.vault._load_manifest(result["root_id"])
        digest = manifest["entries"][0]["chunks"][0]["sha256"]
        path = self.vault._object_path(digest)
        path.write_bytes(b"corrupt")
        with self.assertRaises(VaultError):
            self.vault.verify(result["root_id"])

    def test_symlinked_vault_object_directory_rejected(self):
        payload = b"vault-object-path-safety" * 20000
        digest = hashlib.sha256(payload).hexdigest()
        prefix = self.vault.objects / digest[:2]
        outside = self.root / "outside"
        outside.mkdir()
        prefix.parent.mkdir(parents=True, exist_ok=True)
        try:
            prefix.symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("directory symlinks are unavailable on this platform")
        with self.assertRaises(VaultError):
            self.vault._put_chunk(payload, "fast")

    def test_unsafe_manifest_path_rejected(self):
        with self.assertRaises(VaultError):
            self.vault._safe_relative_path("../../escape.txt")
        with self.assertRaises(VaultError):
            self.vault._safe_relative_path("C:/escape.txt")

    def test_symlink_input_rejected(self):
        target = self.root / "outside.txt"
        target.write_text("outside", encoding="utf-8")
        link = self.source / "link.txt"
        try:
            link.symlink_to(target)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks are unavailable on this platform")
        with self.assertRaises(VaultError):
            self.vault.pack(self.source)

    def test_compression_never_expands_stored_payload(self):
        raw = os.urandom(256 * 1024)
        codec, packed = compress_chunk(raw, "maximum")
        if codec != "raw":
            self.assertLess(len(packed), len(raw))
        else:
            self.assertEqual(packed, raw)

    def test_chunker_reconstructs_exact_input(self):
        data = (b"source-tree-leaf-" * 100000) + os.urandom(300000)
        file_path = self.source / "chunk-input.bin"
        file_path.write_bytes(data)
        chunks = list(iter_chunks(file_path))
        self.assertEqual(b"".join(chunks), data)
        self.assertTrue(all(0 < len(chunk) <= 4 * 1024 * 1024 for chunk in chunks))
        self.assertEqual(hashlib.sha256(b"".join(chunks)).hexdigest(), hashlib.sha256(data).hexdigest())


    def test_source_mutation_during_pack_is_rejected(self):
        payload = b"A" * (2 * 1024 * 1024)
        source_file = self.source / "changing.bin"
        source_file.write_bytes(payload)
        real_iter_chunks = iter_chunks
        changed = False

        def mutating_chunks(path):
            nonlocal changed
            for chunk in real_iter_chunks(path):
                yield chunk
                if not changed:
                    changed = True
                    source_file.write_bytes(b"B" * len(payload))

        with patch("jaryan_resource_workbench.vault.iter_chunks", side_effect=mutating_chunks):
            with self.assertRaises(VaultError):
                self.vault.pack(self.source)


    def test_symlinked_manifest_directory_rejected_during_pack(self):
        outside = self.root / "outside-manifests"
        outside.mkdir()
        self.vault.root.mkdir(parents=True, exist_ok=True)
        try:
            self.vault.manifests.symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("directory symlinks are unavailable on this platform")
        (self.source / "payload.txt").write_text("manifest path safety", encoding="utf-8")
        with self.assertRaises(VaultError):
            self.vault.pack(self.source)


if __name__ == "__main__":
    unittest.main()
