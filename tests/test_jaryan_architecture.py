import json
import tempfile
import unittest
from pathlib import Path

from tools.validate_jaryan_architecture import validate_repository


class JaryanArchitectureValidationTests(unittest.TestCase):
    def make_fixture(self, root: Path) -> None:
        for directory in ("registry", "maps", "schemas", "docs", "projects"):
            (root / directory).mkdir(parents=True, exist_ok=True)
        (root / "projects" / "sample").mkdir()
        for schema in (
            "schemas/jaryan-module.schema.json",
            "schemas/jaryan-system-graph.schema.json",
            "schemas/jaryan-product-registry.schema.json",
            "schemas/jaryan-module-registry.schema.json",
            "schemas/jaryan-artifact-types.schema.json",
            "schemas/jaryan-release-profiles.schema.json",
        ):
            (root / schema).write_text(json.dumps({"type": "object"}), encoding="utf-8")
        module = {
            "module_id": "JRY-MOD-000001", "slug": "sample-module",
            "name": "Sample Module", "version": "0.1.0", "status": "DOCUMENTED",
            "canonical_paths": ["projects/sample"], "dependencies": [],
        }
        docs = {
            "registry/jaryan-modules.json": {"modules": [module]},
            "registry/jaryan-products.json": {"products": [{
                "product_id": "JRY-PRD-0001", "canonical_path": "projects/sample"
            }]},
            "registry/jaryan-artifact-types.json": {"artifact_types": [{
                "artifact_type_id": "SAMPLE-ART", "family": "sample", "description": "Sample artifact", "formats": ["json"]
            }]},
            "registry/jaryan-release-profiles.json": {"release_profiles": [{
                "profile_id": "sample.release", "targets": ["local"], "layers": ["runtime"], "required": ["digest"]
            }]},
            "maps/jaryan-system-graph.json": {
                "nodes": [{"id": "JRY-MOD-000001"}], "edges": []
            },
        }
        for relative, value in docs.items():
            (root / relative).write_text(json.dumps(value), encoding="utf-8")

    def test_accepts_consistent_registries_and_graph(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.make_fixture(root)
            self.assertEqual(validate_repository(root), [])

    def test_detects_unknown_dependency_and_missing_graph_node(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.make_fixture(root)
            path = root / "registry/jaryan-modules.json"
            doc = json.loads(path.read_text(encoding="utf-8"))
            doc["modules"][0]["dependencies"] = ["missing-module"]
            path.write_text(json.dumps(doc), encoding="utf-8")
            graph_path = root / "maps/jaryan-system-graph.json"
            graph = json.loads(graph_path.read_text(encoding="utf-8"))
            graph["nodes"] = []
            graph_path.write_text(json.dumps(graph), encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("unknown dependency" in error for error in errors))
            self.assertTrue(any("module node missing" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
