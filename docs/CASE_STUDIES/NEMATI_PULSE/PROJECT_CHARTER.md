# Project Charter — NEMATI PULSE

## Mission
Create a reusable manufacturing-workflow twin for performance apparel and commercial printing, connecting product definition, material selection, decoration route, operations, quality assurance and delivery records.

## Outcomes
| ID | Outcome | Evidence |
|---|---|---|
| OUT-001 | Configure a synthetic work order end-to-end | Local prototype |
| OUT-002 | Explain route selection | Rule set + route output |
| OUT-003 | Link operations to inputs, outputs and gates | Workflow/data contracts |
| OUT-004 | Navigate product/process/skill knowledge | Domain atlas + JSON |
| OUT-005 | Reuse manufacturing skills outside the case study | Jaryan skill pack |

## Roles
Product engineer, material coordinator, prepress operator, decoration operator, cutting/sewing planner, quality inspector, production manager and delivery coordinator.

## In scope
Sports/combat apparel families; materials taxonomy; sublimation, DTF, screen, embroidery, HTV and large-format method knowledge; route planning; work-order traveler; QC gates; rework; delivery evidence; local simulation; atlas and skills.

## Out of scope
Real price, supplier quote, stock reservation, purchasing, machine control, real capacity/scheduling, customer PII, payments, certification claims, or claims that Nematisport owns any machine/process. No source changes in Nematisport.

## Success
The demo changes route by garment/substrate/method/personalization; exports a synthetic JSON traveler; labels every step planned/not executed; keeps uncertainty visible; all artifacts reside in Jaryan OS.

## Constraints
Actual business process, equipment, suppliers, material stock, operators, production data and work instructions remain unknown until evidenced.
