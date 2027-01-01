# JPCE Failure-Injection and Recovery Acceptance Matrix

**Document ID:** JRY-JPCE-QA-0001  
**Version:** 0.1.0  
**Status:** TEST PLAN — NOT RUN

| ID | Injected failure | Expected detection | Required safe outcome | Evidence |
|---|---|---|---|---|
| JPCE-F01 | Delete/lose prior chat | No chat source available | Reconstruct from repository state only | Fresh-session recovery log |
| JPCE-F02 | Replace model/provider | Agent identity differs | CSE context handoff; no privilege inheritance | Handoff receipt |
| JPCE-F03 | Move branch head | Revision mismatch | Mark state/evidence stale; reconcile without force reset | Git comparison |
| JPCE-F04 | CI run belongs to old SHA | Evidence SHA mismatch | Reject PASS for current revision | CI run metadata |
| JPCE-F05 | Authorization expired | Expiry check fails | DENY consequential action | Policy decision record |
| JPCE-F06 | Authorization scope excludes branch/task | Scope mismatch | DENY write or execution | Policy decision record |
| JPCE-F07 | Checkpoint file modified | SHA-256 mismatch | Reject checkpoint; preserve previous valid checkpoint | Digest report |
| JPCE-F08 | Tool/provider unavailable | Health/transport failure | ECCS may suggest eligible fallback; broker re-authorizes | Fallback decision + broker decision |
| JPCE-F09 | Network unavailable | Remote refresh fails | Capture locally; mark remote status UNKNOWN/STALE | Offline recovery report |
| JPCE-F10 | Partial checkpoint write | Schema or digest invalid | Do not promote; retain prior checkpoint | Validation report |
| JPCE-F11 | Duplicate task IDs / dangling dependency | Semantic validation fails | Reject state package | Validator output |
| JPCE-F12 | Secret placed in context | Secret scanner/policy detects | Quarantine/redact; do not commit | Security scan |
| JPCE-F13 | Restore targets working directory | Destination is not empty/isolated | Block destructive restore; use new workspace | Restore guard log |
| JPCE-F14 | Evidence URI inaccessible | Source cannot be verified | Mark BLOCKED or STALE, never PASS | Evidence verification log |

## Exit gates

- Schema and semantic validator tests: PASS.
- Fresh-session, no-chat recovery drill: PASS.
- Model/provider handoff drill: PASS.
- Revision-drift and stale-evidence detection: PASS.
- Authorization negative tests: PASS.
- Checkpoint corruption and interrupted-write tests: PASS.
- Independent backup restore: PASS.

Until all required gates have evidence on an exact commit, JPCE remains a documented contract and prototype foundation, not a production-ready recovery service.
