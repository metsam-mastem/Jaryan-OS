# SK-MFG-006 — Production Route Planning

**Purpose:** convert an approved product/work-order specification into a revisioned operation sequence with explicit inputs, outputs and gates.

**Trigger:** product revision, BOM, material lot, artwork revision and method selection are approved for planning.

**Inputs:** work-order lines/quantities; product/tech-pack revision; BOM/material lots; approved artwork/decoration recipe; sample approval; verified work-center capability register; quality plan and delivery requirements.

**Procedure**
1. Validate approved/current revisions.
2. Decompose work into line items and size/color batches.
3. Generate operations in dependency order.
4. Define preconditions, inputs, outputs, evidence and quality gates per operation.
5. Assign a work center only when capability and availability are verified.
6. Identify critical path, hold points and rework loops.
7. Issue a revisioned traveler and change-impact links.
8. Keep simulated/planned state distinct from actual execution.

**Outputs:** route revision, traveler, resource requirements, hold points, evidence checklist and risks.

**Stop:** missing tech pack/BOM/lot/artwork approval; unqualified equipment; failed sample; missing acceptance criteria.

**Prohibited:** invented cycle times, staffing, machine capacity or due dates; skipped gates; completion without timestamped evidence and authorized actor.

**Verification:** ordered operations trace to approved inputs, have objective outputs and preserve route revision.
