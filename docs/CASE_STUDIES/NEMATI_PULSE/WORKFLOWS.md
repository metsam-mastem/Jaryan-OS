# Operational Workflows

## WF-01 Intake → controlled work order
Trigger: approved brief. Inputs: product, quantity, size curve, artwork, due-date request, customization. Steps: normalize → assign ID → check required fields → record unknowns → freeze revision. Output: draft order + missing-field report. Stop: unclear product/quantity, absent artwork rights or ambiguous customization. Approval: commercial/technical owner.

## WF-02 Product engineering → tech pack
Define product code, fit, size chart/tolerances, construction, seams, trims, care/labels, BOM and critical-to-quality features. Output: revisioned tech pack, BOM, pattern/marker reference and approved sample. Stop when fit, size, material or construction assumptions remain unresolved.

## WF-03 Material qualification
Verify composition/construction/finish and supplier lot; inspect sample; test critical properties and print compatibility; record result and approved-use scope. Stop on unknown composition, missing traceability, incompatibility or failed critical test. Sample approval does not approve every supplier lot.

## WF-04 Artwork and prepress
Verify rights; validate file type/scale/resolution/vector paths; check separations, bleed, repeat, mirror and placement; generate proof; approve revision. Stop for unlicensed artwork, missing linked assets, wrong scale or unapproved proof.

## WF-05 Decoration selection
Filter incompatible methods; compare detail/color, run size, hand feel, stretch, durability and setup; run representative swatch; record equipment/material recipe references; approve sample. Stop if no validated material/method pair or qualified equipment. Engine recommends; qualified human approves.

## WF-06 Production routing
Validate approved revisions; decompose line items and size/color batches; order operations; define inputs/outputs/evidence/gates; assign work center only from verified capability register; issue traveler; capture actual execution and deviations. Stop for missing tech pack/BOM/lot/artwork/sample, unqualified equipment or failed gate. v0.1 simulates only.

## WF-07 Quality and NCR
Incoming → first article → in-process → final inspection. Record objective evidence; classify defect; contain; disposition as accept/rework/repair/authorized concession/reject. Stop if criteria, method, sampling or evidence is missing.

## WF-08 Pack and deliver
Reconcile quantities/sizes; inspect labels; pack; identify cartons; create manifest; record handover. Stop for unreleased goods, quantity mismatch or missing destination requirements.

## WF-09 Change and rework control
Changes to product, material lot, artwork, recipe or quantity require impact review, WIP containment, reapproval and revision traceability. Never silently replace a released revision.
