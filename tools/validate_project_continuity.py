#!/usr/bin/env python3
"""Validate JPCE state, checkpoint and authorization examples."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = {
    "state": ("schemas/jaryan-project-continuity-state.schema.json", "examples/project-continuity/state.valid.json"),
    "checkpoint": ("schemas/jaryan-project-continuity-checkpoint.schema.json", "examples/project-continuity/checkpoint.valid.json"),
    "authorization": ("schemas/jaryan-project-continuity-authorization.schema.json", "examples/project-continuity/authorization.valid.json"),
}


def load_json(root: Path, relative: str) -> Any:
    return json.loads((root / relative).read_text(encoding="utf-8"))


def validate_state_semantics(state: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    tasks = state.get("tasks", [])
    task_ids = [task.get("task_id") for task in tasks]
    if len(task_ids) != len(set(task_ids)):
        errors.append("state.tasks contains duplicate task_id values")
    known_tasks = set(task_ids)
    evidence_ids = [item.get("evidence_id") for item in state.get("evidence", [])]
    if len(evidence_ids) != len(set(evidence_ids)):
        errors.append("state.evidence contains duplicate evidence_id values")
    known_evidence = set(evidence_ids)
    for task in tasks:
        unknown_dependencies = set(task.get("depends_on", [])) - known_tasks
        if unknown_dependencies:
            errors.append(f"{task.get('task_id')}: unknown dependencies {sorted(unknown_dependencies)}")
        unknown_evidence = set(task.get("evidence_refs", [])) - known_evidence
        if unknown_evidence:
            errors.append(f"{task.get('task_id')}: unknown evidence refs {sorted(unknown_evidence)}")
        if task.get("status") == "COMPLETED" and not task.get("evidence_refs"):
            errors.append(f"{task.get('task_id')}: completed task requires evidence_refs")
    return errors


def validate_repository(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    instances: dict[str, Any] = {}
    for name, (schema_path, instance_path) in CONTRACTS.items():
        try:
            schema = load_json(root, schema_path)
            instance = load_json(root, instance_path)
            Draft202012Validator.check_schema(schema)
            validator = Draft202012Validator(schema, format_checker=FormatChecker())
            for error in validator.iter_errors(instance):
                location = ".".join(str(part) for part in error.absolute_path) or "$"
                errors.append(f"{name}.{location}: {error.message}")
            instances[name] = instance
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            errors.append(f"{name}: unable to load or validate contract: {exc}")
    if "state" in instances:
        errors.extend(validate_state_semantics(instances["state"]))
    if "checkpoint" in instances and "state" in instances:
        checkpoint = instances["checkpoint"]
        state = instances["state"]
        if checkpoint.get("project_id") != state.get("project_id"):
            errors.append("checkpoint.project_id does not match state.project_id")
        if checkpoint.get("repository_revision") != state.get("repository", {}).get("revision"):
            errors.append("checkpoint.repository_revision does not match state.repository.revision")
        state_ref = checkpoint.get("state_ref", "")
        if state_ref != CONTRACTS["state"][1]:
            errors.append("checkpoint.state_ref does not reference the canonical example state")
        state_path = (root / state_ref).resolve()
        if not state_path.is_relative_to(root.resolve()):
            errors.append("checkpoint.state_ref resolves outside the repository root")
        elif state_path.is_file():
            actual_digest = hashlib.sha256(state_path.read_bytes()).hexdigest()
            if actual_digest != checkpoint.get("state_sha256"):
                errors.append("checkpoint.state_sha256 does not match the referenced state bytes")
        else:
            errors.append("checkpoint.state_ref target does not exist")
    if "authorization" in instances and "state" in instances:
        authorization = instances["authorization"]
        if authorization.get("project_id") != instances["state"].get("project_id"):
            errors.append("authorization.project_id does not match state.project_id")
        if instances["state"].get("authorization_ref") != CONTRACTS["authorization"][1]:
            errors.append("state.authorization_ref does not reference the canonical authorization record")
    return errors


def main() -> int:
    errors = validate_repository()
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS: JPCE schemas, examples, digests and cross-record invariants validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
