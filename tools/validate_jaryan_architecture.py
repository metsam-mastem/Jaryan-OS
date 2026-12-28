#!/usr/bin/env python3
"""Validate JARYAN registries, architecture graphs and Git branch snapshot."""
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
BRANCH_INVENTORY = "docs/REPOSITORY_ARCHITECTURE/branch-inventory-current-2026-12-28.json"
BRANCH_GRAPH = "docs/REPOSITORY_ARCHITECTURE/branch-topology-current-2026-12-28.json"
ROOT_TOPOLOGY = "docs/REPOSITORY_ARCHITECTURE/repository-topology.yml"
SCHEMAS = (
    "schemas/jaryan-module.schema.json",
    "schemas/jaryan-system-graph.schema.json",
    "schemas/jaryan-product-registry.schema.json",
    "schemas/jaryan-module-registry.schema.json",
    "schemas/jaryan-artifact-types.schema.json",
    "schemas/jaryan-release-profiles.schema.json",
    "schemas/jaryan-branch-inventory.schema.json",
    "schemas/jaryan-branch-graph.schema.json",
    "schemas/jaryan-artifact-manifest.schema.json",
)
MODULE_ID = re.compile(r"^JRY-MOD-[0-9]{6}$")
PRODUCT_ID = re.compile(r"^JRY-PRD-[0-9]{4}$")


def load_json(root: Path, relative: str, errors: list[str]) -> Any:
    try:
        return json.loads((root / relative).read_text(encoding="utf-8"))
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


def validate_branch_snapshot(inventory: Any, graph: Any,
                             root: Path, errors: list[str]) -> None:
    if not isinstance(inventory, dict):
        errors.append(f"{BRANCH_INVENTORY}: root must be an object")
        return
    branches = inventory.get("branches", [])
    open_prs = inventory.get("open_prs", [])
    summary = inventory.get("summary", {})
    excluded = inventory.get("excluded_branch", {})
    if not isinstance(branches, list) or not isinstance(open_prs, list):
        errors.append(f"{BRANCH_INVENTORY}: branches and open_prs must be arrays")
        return

    names = unique_values(branches, "name", BRANCH_INVENTORY, errors)
    head_shas = {item.get("head_sha") for item in branches}
    if len(branches) != summary.get("branch_count"):
        errors.append(f"{BRANCH_INVENTORY}: branch_count does not match rows")
    if len(head_shas) != summary.get("unique_head_commit_count"):
        errors.append(f"{BRANCH_INVENTORY}: unique_head_commit_count does not match rows")
    if len(open_prs) != summary.get("open_pull_request_count"):
        errors.append(f"{BRANCH_INVENTORY}: open_pull_request_count does not match open_prs")
    if summary.get("observed_branch_count") != inventory.get("pagination", {}).get("observed_branch_count"):
        errors.append(f"{BRANCH_INVENTORY}: observed_branch_count does not match pagination")
    if summary.get("branch_count") != len(branches):
        errors.append(f"{BRANCH_INVENTORY}: branch_count is inconsistent")
    if summary.get("protected_branch_count") != sum(bool(item.get("protected")) for item in branches):
        errors.append(f"{BRANCH_INVENTORY}: protected_branch_count does not match branch rows")
    if summary.get("exact_duplicate_head_groups") != len(inventory.get("duplicate_heads", [])):
        errors.append(f"{BRANCH_INVENTORY}: exact_duplicate_head_groups does not match duplicate_heads")
    excluded_name = excluded.get("name")
    if not excluded_name or excluded_name in names:
        errors.append(f"{BRANCH_INVENTORY}: excluded snapshot branch missing or included in rows")

    calculated_prefixes: dict[str, int] = {}
    head_groups: dict[str, list[str]] = {}
    for item in branches:
        name = item.get("name", "")
        namespace = item.get("namespace", "")
        expected_namespace = name.split("/", 1)[0] if "/" in name else "(root)"
        if namespace != expected_namespace:
            errors.append(f"{BRANCH_INVENTORY}: incorrect namespace for {name}")
        if not re.fullmatch(r"[0-9a-f]{40}", str(item.get("head_sha", ""))):
            errors.append(f"{BRANCH_INVENTORY}: invalid commit SHA for {name}")
        if not isinstance(item.get("protected"), bool):
            errors.append(f"{BRANCH_INVENTORY}: protected must be boolean for {name}")
        calculated_prefixes[namespace] = calculated_prefixes.get(namespace, 0) + 1
        head_groups.setdefault(item.get("head_sha", ""), []).append(name)
    if calculated_prefixes != inventory.get("prefix_counts", {}):
        errors.append(f"{BRANCH_INVENTORY}: prefix_counts do not match branch rows")
    calculated_duplicates = sorted(
        (tuple(sorted(names)) for names in head_groups.values() if len(names) > 1)
    )
    recorded_duplicates = sorted(
        tuple(sorted(item.get("branches", [])))
        for item in inventory.get("duplicate_heads", [])
    )
    if calculated_duplicates != recorded_duplicates:
        errors.append(f"{BRANCH_INVENTORY}: duplicate_heads do not match branch rows")

    if not isinstance(graph, dict):
        errors.append(f"{BRANCH_GRAPH}: root must be an object")
        return
    nodes = graph.get("nodes", [])
    edges = graph.get("edges", [])
    if not isinstance(nodes, list) or not isinstance(edges, list):
        errors.append(f"{BRANCH_GRAPH}: nodes and edges must be arrays")
        return
    node_ids = unique_values(nodes, "id", BRANCH_GRAPH + " nodes", errors)
    expected_branch_nodes = {f"branch:{name}" for name in names}
    actual_branch_nodes = {
        node.get("id") for node in nodes if node.get("type") == "branch"
    }
    if expected_branch_nodes != actual_branch_nodes:
        errors.append(f"{BRANCH_GRAPH}: branch nodes do not match inventory")
    if f"branch:{excluded_name}" not in node_ids:
        errors.append(f"{BRANCH_GRAPH}: snapshot generator branch node is missing")
    expected_pr_nodes = {f"pr:{item.get('number')}" for item in open_prs}
    actual_pr_nodes = {
        node.get("id") for node in nodes if node.get("type") == "pull_request"
    }
    if expected_pr_nodes != actual_pr_nodes:
        errors.append(f"{BRANCH_GRAPH}: pull request nodes do not match inventory")
    expected_namespace_nodes = {f"ns:{name}" for name in calculated_prefixes}
    actual_namespace_nodes = {
        node.get("id") for node in nodes if node.get("type") == "namespace"
    }
    if expected_namespace_nodes != actual_namespace_nodes:
        errors.append(f"{BRANCH_GRAPH}: namespace nodes do not match inventory")
    expected_branch_edges = {
        (f"branch:{item.get('name')}", f"ns:{item.get('namespace')}", "classified_by_namespace")
        for item in branches
    }
    actual_branch_edges = {
        (edge.get("source"), edge.get("target"), edge.get("relation"))
        for edge in edges if edge.get("relation") == "classified_by_namespace"
    }
    if expected_branch_edges != actual_branch_edges:
        errors.append(f"{BRANCH_GRAPH}: branch-to-namespace edges do not match inventory")
    expected_pr_edges = {
        (f"branch:{item.get('head')}", f"pr:{item.get('number')}", "tracked_by_open_pull_request")
        for item in open_prs
    }
    actual_pr_edges = {
        (edge.get("source"), edge.get("target"), edge.get("relation"))
        for edge in edges if edge.get("relation") == "tracked_by_open_pull_request"
    }
    if expected_pr_edges != actual_pr_edges:
        errors.append(f"{BRANCH_GRAPH}: branch-to-PR edges do not match inventory")
    for edge in edges:
        if edge.get("source") not in node_ids:
            errors.append(f"{BRANCH_GRAPH}: unresolved edge source {edge.get('source')}")
        if edge.get("target") not in node_ids:
            errors.append(f"{BRANCH_GRAPH}: unresolved edge target {edge.get('target')}")
    if graph.get("summary") != summary:
        errors.append(f"{BRANCH_GRAPH}: summary does not match branch inventory")



def validate_root_topology(root: Path, errors: list[str]) -> None:
    topology_path = root / ROOT_TOPOLOGY
    try:
        topology_text = topology_path.read_text(encoding="utf-8")
    except OSError as exc:
        errors.append(f"{ROOT_TOPOLOGY}: cannot read topology: {exc}")
        return
    declared = re.findall(r'^\s*-\s*\{path:\s*"([^"]+)"', topology_text, re.MULTILINE)
    if len(declared) != len(set(declared)):
        errors.append(f"{ROOT_TOPOLOGY}: duplicate root path declarations")
    declared_paths = set(declared)
    actual_paths = {
        f"{item.name}/" if item.is_dir() else item.name
        for item in root.iterdir() if item.name != ".git"
    }
    missing = sorted(actual_paths - declared_paths)
    stale = sorted(declared_paths - actual_paths)
    if missing:
        errors.append(f"{ROOT_TOPOLOGY}: unmapped root directories: {', '.join(missing)}")
    if stale:
        errors.append(f"{ROOT_TOPOLOGY}: declared root directories not present: {', '.join(stale)}")


def validate_repository(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    validate_root_topology(root, errors)
    for relative in SCHEMAS:
        load_json(root, relative, errors)

    modules_doc = load_json(root, MODULES, errors)
    products_doc = load_json(root, PRODUCTS, errors)
    artifacts_doc = load_json(root, ARTIFACTS, errors)
    releases_doc = load_json(root, RELEASES, errors)
    graph_doc = load_json(root, GRAPH, errors)
    branch_inventory = load_json(root, BRANCH_INVENTORY, errors)
    branch_graph = load_json(root, BRANCH_GRAPH, errors)

    modules = modules_doc.get("modules", []) if isinstance(modules_doc, dict) else []
    products = products_doc.get("products", []) if isinstance(products_doc, dict) else []
    artifact_types = artifacts_doc.get("artifact_types", []) if isinstance(artifacts_doc, dict) else []
    release_profiles = releases_doc.get("release_profiles", []) if isinstance(releases_doc, dict) else []

    for label, records, key in (
        (MODULES, modules, "module_id"), (MODULES, modules, "slug"),
        (PRODUCTS, products, "product_id"),
        (ARTIFACTS, artifact_types, "artifact_type_id"),
        (RELEASES, release_profiles, "profile_id"),
    ):
        if not isinstance(records, list):
            errors.append(f"{label}: records must be an array")
        else:
            unique_values(records, key, label, errors)

    if not modules:
        errors.append(f"{MODULES}: registry must contain at least one module")
    if not products:
        errors.append(f"{PRODUCTS}: registry must contain at least one product")

    module_ids = {item.get("module_id") for item in modules}
    module_slugs = {item.get("slug") for item in modules}
    for artifact in artifact_types:
        artifact_id = artifact.get("artifact_type_id", "<unknown>")
        if not artifact.get("family") or not artifact.get("formats"):
            errors.append(f"{ARTIFACTS}: incomplete artifact type {artifact_id}")
    for profile in release_profiles:
        profile_id = profile.get("profile_id", "<unknown>")
        if not profile.get("targets") or not profile.get("layers") or not profile.get("required"):
            errors.append(f"{RELEASES}: incomplete release profile {profile_id}")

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

    validate_branch_snapshot(branch_inventory, branch_graph, root, errors)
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
    print("Module, product, artifact, release and Git branch registries and graphs are consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
