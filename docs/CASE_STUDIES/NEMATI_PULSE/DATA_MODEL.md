# Data Model & Contracts

## Graph
`CustomerBrief → WorkOrder → WorkOrderLine → ProductRevision/BOM/MaterialLot + ArtworkRevision + DecorationRecipe → RouteRevision → Operation[] → QualityInspection[] → NCR/Disposition → DeliveryManifest`.

## WorkOrder
`id`, `record_type`, `status`, `customer_reference`, `product_family`, `quantity`, `size_curve`, `product_revision_id`, `artwork_revision_id`, `material_lot_ids[]`, `decoration_recipe_id`, `route_revision_id`, `created_at`, `created_by`.

## Operation
`id`, `sequence`, `operation_code`, `work_instruction_ref`, `inputs[]`, `outputs[]`, `preconditions[]`, `quality_gate_ids[]`, `status`, `actual_start`, `actual_finish`, `operator_id`, `evidence_ids[]`, `deviation_ids[]`.

## QualityInspection
`id`, `requirement_ref`, `method_ref`, `sampling_plan_ref`, `sample_identity`, `equipment_id`, `calibration_ref`, `result`, `unit`, `acceptance_limit_ref`, `evidence_uri`, `inspector_id`, `timestamp`, `disposition`.

## State model
`DRAFT → TECH_REVIEW → MATERIAL_REVIEW → SAMPLE_APPROVAL → RELEASED_TO_PLAN → IN_PRODUCTION → FINAL_QA → READY_TO_PACK → DELIVERED`. Hold branches: `ON_HOLD`, `NCR_OPEN`, `REWORK_REQUIRED`, `REJECTED`, `CANCELLED`. No state transition may skip required approval/evidence. Demo remains SIMULATED.

## Governance
Synthetic records carry `record_type=SYNTHETIC_SIMULATION`. No credentials or real customer PII in fixtures. Supplier/price/stock/machine data require provenance, owner and effective date. Revisioned artifacts retain stable ID, revision, author, timestamp and supersession link. Measurements require units and method references.
