# Factory Data Contracts

## BOM line
| Field | Type | Rule |
|---|---|---|
| material_id | string | Stable material identity; source required in operational use |
| unit | string | Explicit unit (m, kg, pcs, etc.) |
| per_unit | number | Positive usage per finished unit |
| allowance_pct | number | Optional explicit planning allowance, 0–100 |

The calculator returns net, allowance and gross theoretical requirements. It does not infer inventory, purchase pack size or supplier minimums.

## Operation
| Field | Type | Rule |
|---|---|---|
| id | string | Unique within the plan |
| capability | string | Required capability label |
| depends_on | string[] | Must reference existing operation IDs |

## Work center evidence
| Field | Type | Rule |
|---|---|---|
| id | string | Stable work-center identity |
| capabilities | string[] | Declared capability labels |
| capability_state | enum | Only VERIFIED passes evidence gate |
| capability_evidence | string | Evidence reference required |
| availability_state | enum | Only AVAILABLE_CONFIRMED counts as available |

## Snapshot provenance
Every real-world record must add source, owner, effective date, revision, evidence reference and review status. Demo fixtures remain synthetic. Never populate a real capability register from assumptions or public marketing claims alone.
