from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
_CATALOG_PATH = _REPOSITORY_ROOT / "registry" / "jaryan-outcomes.json"


def list_outcomes() -> list[dict[str, Any]]:
    """Return the canonical user-facing outcome catalog.

    The registry is repository-owned. The Workstation package currently runs
    from a source checkout/editable install; wheel packaging is a separate gate.
    """
    payload = json.loads(_CATALOG_PATH.read_text(encoding="utf-8"))
    outcomes = payload.get("outcomes")
    if not isinstance(outcomes, list):
        raise RuntimeError("Outcome catalog must contain an outcomes array.")
    return outcomes


def find_outcome(outcome_id: str) -> dict[str, Any] | None:
    for outcome in list_outcomes():
        if outcome.get("id") == outcome_id:
            return outcome
    return None
