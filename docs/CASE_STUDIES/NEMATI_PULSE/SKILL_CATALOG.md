# Skill Catalog

| ID | Skill | Trigger | Output |
|---|---|---|---|
| SK-MFG-001 | Product brief normalization | New brief | Structured brief + missing fields |
| SK-MFG-002 | Tech-pack builder | Product specification | Revisioned tech pack |
| SK-MFG-003 | Material compatibility review | Candidate material | Compatibility matrix + evidence |
| SK-MFG-004 | Print method selector | Artwork + substrate | Candidate methods + test plan |
| SK-MFG-005 | Prepress QA | Artwork release | Preflight report |
| SK-MFG-006 | Production route planner | Approved work order | Route + traveler |
| SK-MFG-007 | Textile quality gate planner | Product/route | Inspection and test plan |
| SK-MFG-008 | Nonconformance triage | Failed inspection | NCR + disposition proposal |
| SK-MFG-009 | Production evidence auditor | Work-order records | Traceability gap report |
| SK-MFG-010 | Pack-and-delivery reconciler | Released goods | Manifest + reconciliation |

## Skill lifecycle
`DRAFT → REVIEWED → TESTED → APPROVED → VERSIONED → MONITORED → RETIRED`

Every skill must define purpose, trigger, required inputs, prohibited assumptions, procedure, outputs, stop conditions, escalation, verification rubric, references, version and change log. Runtime integration is not implemented merely by writing these contracts.

## Invocation policy
Never invent machine capability, process settings, supplier, price or capacity. Human approval is mandatory for recipe release, material substitution, concessions and final shipment release.
