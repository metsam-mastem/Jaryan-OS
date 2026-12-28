import json
import tempfile
import unittest
from pathlib import Path

from tools.validate_jaryan_architecture import validate_repository


class JaryanArchitectureValidationTests(unittest.TestCase):
    def make_fixture(self, root: Path) -> None:
        for directory in ("registry", "maps", "schemas", "docs", "docs/REPOSITORY_ARCHITECTURE", "projects"):
            (root / directory).mkdir(parents=True, exist_ok=True)
        (root / "projects" / "sample").mkdir()
        topology = "areas:\n" + "".join(
            f'  - {{path: "{name}/", layer: "test", owner: "fixture", responsibility: "fixture", canonical: true}}\n'
            for name in ("docs", "maps", "projects", "registry", "schemas")
        )
        (root / "docs/REPOSITORY_ARCHITECTURE/repository-topology.yml").write_text(topology, encoding="utf-8")
        for schema in (
            "schemas/jaryan-module.schema.json",
            "schemas/jaryan-system-graph.schema.json",
            "schemas/jaryan-product-registry.schema.json",
            "schemas/jaryan-module-registry.schema.json",
            "schemas/jaryan-artifact-types.schema.json",
            "schemas/jaryan-release-profiles.schema.json",
            "schemas/jaryan-branch-inventory.schema.json",
            "schemas/jaryan-branch-graph.schema.json",
            "schemas/jaryan-artifact-manifest.schema.json",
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
            "docs/REPOSITORY_ARCHITECTURE/branch-inventory-current-2026-12-28.json": {
                "pagination": {"observed_branch_count": 2},
                "summary": {
                    "observed_branch_count": 2, "branch_count": 1,
                    "unique_head_commit_count": 1, "protected_branch_count": 0,
                    "open_pull_request_count": 0, "exact_duplicate_head_groups": 0
                },
                "branches": [{
                    "name": "sample/sample-branch", "namespace": "sample", "head_sha": "a" * 40,
                    "protected": False, "pr_associations": [], "association_scope": "test"
                }],
                "prefix_counts": {"sample": 1}, "duplicate_heads": [],
                "excluded_branch": {"name": "snapshot-branch", "reason": "test"},
                "open_prs": []
            },
            "docs/REPOSITORY_ARCHITECTURE/branch-topology-current-2026-12-28.json": {
                "summary": {
                    "observed_branch_count": 2, "branch_count": 1,
                    "unique_head_commit_count": 1, "protected_branch_count": 0,
                    "open_pull_request_count": 0, "exact_duplicate_head_groups": 0
                },
                "nodes": [
                    {"id": "branch:sample/sample-branch", "type": "branch", "label": "sample/sample-branch"},
                    {"id": "ns:sample", "type": "namespace", "label": "sample"},
                    {"id": "branch:snapshot-branch", "type": "snapshot_generator_branch", "label": "snapshot-branch"}
                ],
                "edges": [{"source": "branch:sample/sample-branch", "target": "ns:sample", "relation": "classified_by_namespace"}]
            },
        }
        for relative, value in docs.items():
            (root / relative).write_text(json.dumps(value), encoding="utf-8")

    def test_accepts_consistent_registries_and_graph(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.make_fixture(root)
            self.assertEqual(validate_repository(root), [])



    def test_detects_unmapped_root_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.make_fixture(root)
            (root / "unmapped").mkdir()\n            (root / "unmapped.txt").write_text("unmapped", encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("unmapped root paths" in error for error in errors))

    def test_detects_inventory_count_and_graph_edge_drift(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.make_fixture(root)
            inventory_path = root / "docs/REPOSITORY_ARCHITECTURE/branch-inventory-current-2026-12-28.json"
            inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
            inventory["summary"]["protected_branch_count"] = 1
            inventory_path.write_text(json.dumps(inventory), encoding="utf-8")
            graph_path = root / "docs/REPOSITORY_ARCHITECTURE/branch-topology-current-2026-12-28.json"
            graph = json.loads(graph_path.read_text(encoding="utf-8"))
            graph["edges"] = []
            graph_path.write_text(json.dumps(graph), encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("protected_branch_count" in error for error in errors))
            self.assertTrue(any("branch-to-namespace edges" in error for error in errors))

    def test_detects_missing_snapshot_branch_node(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.make_fixture(root)
            graph_path = root / "docs/REPOSITORY_ARCHITECTURE/branch-topology-current-2026-12-28.json"
            graph = json.loads(graph_path.read_text(encoding="utf-8"))
            graph["nodes"] = [node for node in graph["nodes"] if node["type"] != "snapshot_generator_branch"]
            graph_path.write_text(json.dumps(graph), encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("snapshot generator branch node is missing" in error for error in errors))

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
