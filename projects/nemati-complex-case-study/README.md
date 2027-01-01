# Nemati Complex — Repository Case Study

**Project ID:** JOS-CASE-NEMATI-001  
**Version:** 0.1.0  
**Status:** RESEARCHED — initial repository audit recorded; full code audit NOT RUN  
**Source repository:** [metsam-mastem/Nematisport-](https://github.com/metsam-mastem/Nematisport-)  
**Canonical destination:** JARYAN OS / `projects/nemati-complex-case-study/`  
**Review snapshot:** 2027-01-02 (refreshed after PR #170 merge)  
**Source baseline:** `main@e9536ac79b0d5b5973fdaf38fbd7c5a2800901a0` (latest inspected main commit; refresh before implementation)

## 1. Purpose

This project records Nemati Complex / Nematisport as an applied engineering case study. It captures repository structure, product boundaries, technical debt, PR dependencies, verification evidence, reusable engineering patterns and a staged acceleration plan.

Nematisport remains the source project and is not being moved into JARYAN. New audit artifacts, reusable methods, taxonomies and case-study outputs belong here in JARYAN OS.

## 2. Case-study boundary

- Treat Nematisport as a case study and test environment, not as the canonical JARYAN product.
- Preserve the source repository and its active PRs.
- Do not merge, close, rebase, rewrite or deploy source-repository work as part of this case-study package.
- Distinguish source-repository evidence from conclusions and recommendations.
- Do not copy external source code without exact license, security and compatibility review.
- Do not treat successful CI as production readiness.

## 3. Product identity and scope

Nematisport is a Persian-first bilingual commerce and operations platform for sportswear, combat-sports apparel, custom production and commercial printing.

Its intended operating chain is:

`Customer brief → enquiry → quotation → customer decision → order → materials/inventory → garment or print production → QC → fulfilment`

Existing application foundations include a Next.js 15 / React 19 / TypeScript web application, Persian RTL and English LTR experiences, customer and admin surfaces, source-backed catalogue, purchase-request intake, identity and authorization, AI receptionist, SQLite persistence, PostgreSQL runtime/schema work, backup tooling and containerized deployment assets.

These are repository-level findings, not proof that every flow is complete or production-qualified.

## 4. Document map

- [Current status](STATUS.md)
- [Repository and architecture audit](REPOSITORY_AUDIT.md)
- [Focused code-path audit](CODE_PATH_AUDIT.md)
- [Pull-request dependency and collision matrix](PR_DEPENDENCY_MATRIX.md)
- [Fast-track execution roadmap](EXECUTION_ROADMAP.md)

## 5. Status vocabulary

Use the JARYAN evidence states accurately:
- **PASS:** exact evidence has been inspected and satisfies the stated criterion.
- **RESEARCHED:** source material or implementation has been inspected, but acceptance is not established.
- **IMPLEMENTED:** code or documentation exists; this does not imply validation.
- **NOT RUN:** the required check has not been executed or its result is unavailable.
- **BLOCKED:** a known dependency or unmet condition prevents acceptance.

## 6. Next controlled action

Complete file-level review of the highest-risk shared PR paths, then refresh this case study against the latest Nematisport `main` and PR heads. Any future source-repository code change must be a separate, explicitly scoped task and PR.
