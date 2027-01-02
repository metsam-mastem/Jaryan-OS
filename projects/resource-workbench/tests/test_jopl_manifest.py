import unittest

from jaryan_resource_workbench.jopl_manifest import (
    ManifestError, canonical_manifest_bytes, manifest_id, validate_manifest,
)


class JoplManifestTests(unittest.TestCase):
    def setUp(self):
        self.manifest = {
            "format": "jopl-manifest",
            "version": 1,
            "content_root_id": "a" * 64,
            "volume_id": "b" * 32,
            "packet_count": 2,
            "shards": [
                {"shard_index": 1, "packet_sha256": "d" * 64, "payload_length": 11, "is_repair": False},
                {"shard_index": 0, "packet_sha256": "c" * 64, "payload_length": 7, "is_repair": False},
            ],
            "fec": {"algorithm": "none", "data_shards": 2, "repair_shards": 0},\n            "total_payload_bytes": 18,
        }

    def test_canonical_manifest_is_order_independent(self):
        reversed_manifest = dict(self.manifest)
        reversed_manifest["shards"] = list(reversed(self.manifest["shards"]))
        self.assertEqual(canonical_manifest_bytes(self.manifest), canonical_manifest_bytes(reversed_manifest))
        self.assertEqual(manifest_id(self.manifest), manifest_id(reversed_manifest))

    def test_manifest_reports_total_payload_bytes(self):
        self.assertEqual(validate_manifest(self.manifest)["total_payload_bytes"], 18)

    def test_rejects_duplicate_shard_indexes(self):
        broken = dict(self.manifest)
        broken["shards"] = self.manifest["shards"] + [dict(self.manifest["shards"][0])]
        broken["packet_count"] = 3
        with self.assertRaises(ManifestError):
            validate_manifest(broken)

    def test_rejects_implicit_fec_claim(self):
        broken = dict(self.manifest)
        broken["fec"] = {"algorithm": "reed-solomon", "data_shards": 2, "repair_shards": 1}
        with self.assertRaises(ManifestError):
            validate_manifest(broken)

    def test_rejects_incorrect_total_payload_length(self):\n        broken = dict(self.manifest, total_payload_bytes=999)\n        with self.assertRaises(ManifestError):\n            validate_manifest(broken)\n\n    def test_rejects_unknown_top_level_fields(self):
        broken = dict(self.manifest, untrusted_locator="https://invalid.example")
        with self.assertRaises(ManifestError):
            validate_manifest(broken)


if __name__ == "__main__":
    unittest.main()
