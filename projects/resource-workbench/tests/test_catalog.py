import csv
import tempfile
import unittest
from pathlib import Path

from jaryan_resource_workbench.catalog import export_catalog
from jaryan_resource_workbench.vault import ContentVault, VaultError


class CatalogExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "source"
        self.source.mkdir()
        (self.source / "empty.bin").write_bytes(b"")
        (self.source / "data.bin").write_bytes(b"catalog-data" * 10000)
        self.vault = ContentVault(self.root / "vault")
        self.root_id = self.vault.pack(self.source)["root_id"]

    def tearDown(self):
        self.temp.cleanup()

    def test_exports_file_and_chunk_catalog(self):
        destination = self.root / "catalog.csv"
        result = export_catalog(self.vault, self.root_id, destination)
        self.assertEqual(result["status"], "EXPORTED")
        with destination.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertTrue(any(row["file_path"] == "empty.bin" for row in rows))
        self.assertTrue(any(row["chunk_sha256"] for row in rows))

    def test_refuses_to_overwrite_catalog(self):
        destination = self.root / "existing.csv"
        destination.write_text("preserve", encoding="utf-8")
        with self.assertRaises(VaultError):
            export_catalog(self.vault, self.root_id, destination)
        self.assertEqual(destination.read_text(encoding="utf-8"), "preserve")


if __name__ == "__main__":
    unittest.main()
