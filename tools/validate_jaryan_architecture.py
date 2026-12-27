#!/usr/bin/env python3
"""Validate JARYAN's machine-readable architecture registries and graph."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
MODULES = "registry/jaryan-modules.json"
PRODUCTS = "registry/jaryan-products.json"
ARTIFACTS = "registry/jaryan-artifact-types.json"
RELEASES = "registry/jaryan-release-profiles.json"
GRAPH = "maps/jaryan-system-graph.json"
SCHEMAS = (
    "schemas/jaryan-module.schema.json",
    "schemas/jaryan-system-graph.schema.json",
    "schemas/jaryan-product-registry.schema.json",
    "schemas/jaryan-module-registry.schema.json",
    "schemas/jaryan-artifact-types.schema.json",
    "schemas/jaryan-release-profiles.schema.json",
)
MODULE_ID = re.compile(r"^JRY-MOD-[0-9]{6}$")
PRODUCT_ID = re.compile(r"^JRY-PRD-[0-9]{4}$")


def load_json(root: Path, relative: str, errors: list[str]) -> Any:
    path = root / relative
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"{relative}: file not found")
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{relative}: cannot parse JSON: {exc}")
    return None


def unique_values(records: list[dict[str, Any]], key: str, label: str,
                  errors: list[str]) -> set[str]:
    values = [record.get(key) for record in records]
    valid = [value for value in values if isinstance(value, str) and value]
    if len(valid) != len(set(valid)):
        errors.append(f"{label}: duplicate {key}")
    if len(valid) != len(values):
        errors.append(f"{label}: missing or invalid {key}")
    return set(valid)


def validate_repository(root: Path = ROOT) -> list[str]:
    errors: list[str] = []

    for relative in SCHEMAS:
        load_json(root, relative, errors)

    modules_doc = load_json(root, MODULES, errors)
    products_doc = load_json(root, PRODUCTS, errors)
    artifacts_doc = load_json(root, ARTIFACTS, errors)
    releases_doc = load_json(root, RELEASES, errors)
    graph_doc = load_json(root, GRAPH, errors)

    modules = modules_doc.get("modules", []) if isinstance(modules_doc, dict) else []
    products = products_doc.get("products", []) if isinstance(products_doc, dict) else []
    artifact_types = artifacts_doc.get("artifact_types", []) if isinstance(artifacts_doc, dict) else []
    release_profiles = releases_doc.get("release_profiles", []) if isinstance(releases_doc, dict) else []

    if not isinstance(modules, list):
        errors.append(f"{MODULES}: modules must be an array")
        modules = []
    if not isinstance(products, list):
        errors.append(f"{PRODUCTS}: products must be an array")
        products = []
    if not isinstance(artifact_types, list):
        errors.append(f"{ARTIFACTS}: artifact_types must be an array")
        artifact_types = []
    if not isinstance(release_profiles, list):
        errors.append(f"{RELEASES}: release_profiles must be an array")
        release_profiles = []

    module_ids = unique_values(modules, "module_id", MODULES, errors)
    module_slugs = unique_values(modules, "slug", MODULES, errors)
    unique_values(products, "product_id", PRODUCTS, errors)
    unique_values(artifact_types, "artifact_type_id", ARTIFACTS, errors)
    unique_values(release_profiles, "profile_id", RELEASES, errors)
    if not modules:
        errors.append(f"{MODULES}: registry must contain at least one module")
    if not products:
        errors.append(f"{PRODUCTS}: registry must contain at least one product")
    for artifact in artifact_types:
        if not artifact.get("family") or not artifact.get("formats"):
            errors.append(f"{ARTIFACTS}: incomplete artifact type {artifact.get(chr(97)+chr(114)+chr(116)+chr(105)+chr(102)+chr(97)+chr(99)+chr(116)+chr(95)+chr(116)+chr(121)+chr(112)+chr(101)+chr(95)+chr(105)+chr(100), \"<unknown>\")}")
    for profile in release_profiles:
        if not profile.get("targets") or not profile.get("layers") or not profile.get("required"):
            errors.append(f"{RELEASES}: incomplete release profile {profile.get(chr(112)+chr(114)+chr(111)+chr(102)+chr(105)+chr(108)+chr(101)+chr(95)+chr(105)+chr(100), \"<unknown>\")}")

    for module in modules:
        module_id = module.get("module_id", "<unknown>")
        if not MODULE_ID.fullmatch(str(module_id)):
            errors.append(f"{MODULES}: invalid module_id {module_id}")
        if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", str(module.get("version", ""))):
            errors.append(f"{MODULES}: {module_id} has invalid semantic version")
        if module.get("status") not in {
            "PROPOSED", "DOCUMENTED", "IMPLEMENTED", "TESTED",
            "VALIDATED", "RELEASED", "BLOCKED", "DEPRECATED",
        }:
            errors.append(f"{MODULES}: {module_id} has invalid lifecycle status")
        for dependency in module.get("dependencies", []):
            if dependency not in module_slugs:
                errors.append(f"{MODULES}: {module_id} references unknown dependency {dependency}")
        for canonical_path in module.get("canonical_paths", []):
            if not (root / canonical_path).exists():
                errors.append(f"{MODULES}: {module_id} path does not exist: {canonical_path}")

    for product in products:
        product_id = product.get("product_id", "<unknown>")
        if not PRODUCT_ID.fullmatch(str(product_id)):
            errors.append(f"{PRODUCTS}: invalid product_id {product_id}")
        canonical_path = product.get("canonical_path")
        if canonical_path and not (root / canonical_path).exists():
            errors.append(f"{PRODUCTS}: {product_id} path does not exist: {canonical_path}")

    if isinstance(graph_doc, dict):
        nodes = graph_doc.get("nodes", [])
        edges = graph_doc.get("edges", [])
        if not isinstance(nodes, list) or not isinstance(edges, list):
            errors.append(f"{GRAPH}: nodes and edges must be arrays")
        else:
            node_ids = unique_values(nodes, "id", GRAPH + " nodes", errors)
            for module_id in module_ids:
                if module_id not in node_ids:
                    errors.append(f"{GRAPH}: module node missing: {module_id}")
            for edge in edges:
                if edge.get("source") not in node_ids:
                    errors.append(f"{GRAPH}: unresolved edge source {edge.get('source')}")
                if edge.get("target") not in node_ids:
                    errors.append(f"{GRAPH}: unresolved edge target {edge.get('target')}")
                if not edge.get("predicate"):
                    errors.append(f"{GRAPH}: edge without predicate")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    errors = validate_repository(args.root)
    if errors:
        print("JARYAN_ARCHITECTURE_VALIDATION=FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("JARYAN_ARCHITECTURE_VALIDATION=PASS")
    print("Modules, products, artifact types, release profiles, schemas and graph references are structurally consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
