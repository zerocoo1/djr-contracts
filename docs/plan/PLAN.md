# Plan: djr-contracts

## Where we stopped
- **Date:** 2026-12-02
- **Branch:** `main`
- **Last done:** `JobExtraction` contract merged (#1) and tagged `v0.2.0`. Repo made public so service CI can install it.
- **Next step:** Models for step 3 (DeveloperProfile, MatchReport) when djr-api rules start.
- **Open questions:** none
- **Latest handoff:** `djr-platform/docs/handoffs/2026-12-02-step2-merged.md`

## Goal
Shared API contract for DevJobRadar: Pydantic models and OpenAPI schema, published as a versioned Python package.

## Steps
- [x] `JobExtraction`: facts with quotes, unknowns explicit (v0.2.0)
- [ ] Define remaining models: DeveloperProfile, JobPosting, PostingSnapshot, MatchReport
- [ ] Export JSON Schema / OpenAPI components
- [x] Publish by git tag; other repos install from GitHub (`tag = "v0.2.0"`)

## Done
- [x] Repo scaffold, 2026-12-01
- [x] `JobExtraction` contract, v0.2.0, 2026-12-02

## Decisions
- Product-level ADRs: `djr-platform/docs/adr/`
- 2026-12-02: repo is public; releases are git tags `vX.Y.Z`, and services pin a tag, not a branch.
