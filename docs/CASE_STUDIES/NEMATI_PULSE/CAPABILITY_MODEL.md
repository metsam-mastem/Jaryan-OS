# Capability Scale & Skill Maturity Model

## Capability levels

| Level | Name | Entry evidence | Permitted claim |
|---|---|---|---|
| L0 | Unknown | No reliable evidence | Capability unknown |
| L1 | Described | Domain knowledge/source register exists | Method is documented |
| L2 | Simulated | Local route/skill prototype works | Scenario can be simulated |
| L3 | Business-evidenced | Equipment, people, materials and process are verified | Business has documented capability |
| L4 | Qualified | Repeatable trials meet defined acceptance criteria | Capability is qualified for a bounded scope |
| L5 | Operationally available | Current capacity, schedule and inputs are verified | A specific job can be accepted |

PULSE v0.1 reaches L1/L2 for the documented methods and route simulator. It does not assert L3–L5 for Nematisport.

## Skill maturity

| Stage | Required evidence |
|---|---|
| S0 Draft | Purpose and trigger defined |
| S1 Specified | Inputs, outputs, stop conditions and prohibited assumptions defined |
| S2 Tested | Unit/acceptance tests executed |
| S3 Reviewed | Domain expert reviewed procedure and references |
| S4 Approved | Named owner approved bounded use |
| S5 Operational | Monitoring, change control, versioning and incident feedback active |

Current PULSE skill contracts are S1 (specified); test automation covers only the route-engine code, not expert validation of each operational skill.

## Skill-to-territory map

| Skill | Product | Material | Prepress | Decoration | Manufacturing | Quality | Delivery |
|---|---:|---:|---:|---:|---:|---:|---:|
| SK-MFG-001 Brief normalization | ● | ○ | ○ | ○ | ○ | ○ | ○ |
| SK-MFG-002 Tech pack | ● | ● | ○ | ○ | ● | ○ | ○ |
| SK-MFG-003 Material review | ○ | ● | ○ | ● | ○ | ● | ○ |
| SK-MFG-004 Method selection | ○ | ● | ● | ● | ○ | ● | ○ |
| SK-MFG-005 Prepress QA | ○ | ○ | ● | ● | ○ | ○ | ○ |
| SK-MFG-006 Route planning | ● | ● | ● | ● | ● | ● | ● |
| SK-MFG-007 Quality gates | ● | ● | ○ | ● | ● | ● | ● |
| SK-MFG-008 NCR triage | ○ | ○ | ○ | ○ | ● | ● | ○ |
| SK-MFG-009 Evidence audit | ● | ● | ● | ● | ● | ● | ● |
| SK-MFG-010 Delivery reconcile | ○ | ○ | ○ | ○ | ○ | ● | ● |

● primary · ○ supporting
