import json
import tempfile
import unittest
from pathlib import Path

from tools.validate_project_continuity import (
    CONTRACTS,
    load_json,
    validate_repository,
    validate_state_semantics,
)


ROOT = Path(__file__).resolve().parents[1]


class ProjectContinuityEngineTests(unittest.TestCase):
    def test_repository_examples_validate(self):
        self.assertEqual(validate_repository(ROOT), [])

    def test_completed_task_requires_evidence(self):
        state = load_json(ROOT, CONTRACTS["state"][1])
        state["tasks"][0]["status"] = "COMPLETED"
        state["tasks"][0]["evidence_refs"] = []
        self.assertTrue(any("completed task requires evidence_refs" in item
                            for item in validate_state_semantics(state)))

    def test_unknown_task_dependency_is_rejected(self):
        state = load_json(ROOT, CONTRACTS["state"][1])
        state["tasks"][0]["depends_on"] = ["TASK-DOES-NOT-EXIST"]
        self.assertTrue(any("unknown dependencies" in item
                            for item in validate_state_semantics(state)))

    def test_duplicate_task_ids_are_rejected(self):
        state = load_json(ROOT, CONTRACTS["state"][1])
        state["tasks"].append(dict(state["tasks"][0]))
        self.assertTrue(any("duplicate task_id" in item
                            for item in validate_state_semantics(state)))

    def test_unknown_evidence_reference_is_rejected(self):
        state = load_json(ROOT, CONTRACTS["state"][1])
        state["tasks"][0]["evidence_refs"] = ["MISSING-EVIDENCE"]
        self.assertTrue(any("unknown evidence refs" in item
                            for item in validate_state_semantics(state)))

    def test_checkpoint_revision_must_match_state_revision(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for _, (schema_path, instance_path) in CONTRACTS.items():
                for relative in (schema_path, instance_path):
                    target = root / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text((ROOT / relative).read_text(encoding="utf-8"), encoding="utf-8")
            checkpoint_path = root / CONTRACTS["checkpoint"][1]
            checkpoint = json.loads(checkpoint_path.read_text(encoding="utf-8"))
            checkpoint["repository_revision"] = "0" * 40
            checkpoint_path.write_text(json.dumps(checkpoint), encoding="utf-8")
            self.assertTrue(any("checkpoint.repository_revision" in item
                                for item in validate_repository(root)))

    def test_checkpoint_digest_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for _, (schema_path, instance_path) in CONTRACTS.items():
                for relative in (schema_path, instance_path):
                    target = root / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text((ROOT / relative).read_text(encoding="utf-8"), encoding="utf-8")
            checkpoint_path = root / CONTRACTS["checkpoint"][1]
            checkpoint = json.loads(checkpoint_path.read_text(encoding="utf-8"))
            checkpoint["state_sha256"] = "0" * 64
            checkpoint_path.write_text(json.dumps(checkpoint), encoding="utf-8")
            self.assertTrue(any("state_sha256" in item for item in validate_repository(root)))

    def test_authorization_reference_must_resolve_to_record(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for _, (schema_path, instance_path) in CONTRACTS.items():
                for relative in (schema_path, instance_path):
                    target = root / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text((ROOT / relative).read_text(encoding="utf-8"), encoding="utf-8")
            state_path = root / CONTRACTS["state"][1]
            state = json.loads(state_path.read_text(encoding="utf-8"))
            state["authorization_ref"] = "missing/authorization.json"
            state_path.write_text(json.dumps(state), encoding="utf-8")
            self.assertTrue(any("authorization_ref" in item for item in validate_repository(root)))

    def test_pass_evidence_requires_commit_and_uri(self):
        from jsonschema import Draft202012Validator, FormatChecker
        state = load_json(ROOT, CONTRACTS["state"][1])
        state["evidence"][0]["status"] = "PASS"
        schema = load_json(ROOT, CONTRACTS["state"][0])
        errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(state))
        self.assertTrue(any("commit_sha" in error.message for error in errors))


if __name__ == "__main__":
    unittest.main()
