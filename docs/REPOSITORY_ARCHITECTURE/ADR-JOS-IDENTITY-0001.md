# ADR-JOS-IDENTITY-0001 — Repository and Product Identity Reconciliation

- Status: PROPOSED — owner decision required
- Date: 2026-12-28
- Scope: GitHub repository slug, product name, platform name and internal knowledge-engine identity

## Context

The public GitHub repository slug is metsam-mastem/Jaryan-OS. The default-branch README identifies the product as EKTA (Engineering Knowledge & Techniques Atlas), and the accepted consolidation ADR names metsam-mastem/EKTA as its canonical target. Existing branches and project packages also use Jaryan and EKTA names.

These identifiers currently refer to overlapping but not formally reconciled scopes. A repository slug is not, by itself, a product identity or proof of operating-system implementation.

## Options

1. Jaryan OS is the integrated platform/product; EKTA is its canonical engineering knowledge subsystem.
2. Jaryan OS is a runtime/distribution layer built on the EKTA knowledge and engineering platform.
3. Jaryan-OS is only the repository slug; EKTA remains the sole product identity.
4. A different owner-defined relationship.

## Decision criteria

- Preserve existing product commitments, repository history and public URLs.
- Avoid breaking canonical IDs, package names, schemas, API routes and documentation links.
- Distinguish product, platform, runtime, repository and subsystem naming.
- Ensure release/version and licensing boundaries remain unambiguous.
- Define migration and compatibility aliases before changing names.

## Interim rule

Until an owner decision is recorded, retain the current repository slug, EKTA product identity in existing canonical documents, and Jaryan identifiers in their existing subsystem scope. New architecture documents may use Jaryan-OS as the repository label but must not silently rename EKTA or claim a completed OS kernel/runtime.

## Consequences

No repository rename, root README rewrite, package rename, canonical ID migration or release rename is performed by this ADR proposal. After a decision, create a versioned crosswalk and migration plan before any identity change.
