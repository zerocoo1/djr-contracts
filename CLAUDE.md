# djr-contracts

Shared API contract for DevJobRadar: Pydantic models and OpenAPI schema, published as a versioned Python package.

Part of DevJobRadar. Product plan, decisions and glossary live in
[`djr-platform`](https://github.com/zerocoo1/djr-platform). This repo is public.

## Start of every session
1. Read `docs/plan/PLAN.md` ("Where we stopped") and the newest file in `docs/handoffs/`.
2. Say where we stopped and what's next before changing code.

## Commands
- Install: `uv sync --all-extras`
- Test: `uv run pytest`
- Lint: `uv run ruff check .`

## Rules
- Python 3.12, uv, Pydantic v2, ruff, pytest.
- Data shapes shared between services come from `djr-contracts`; never redefine them locally.
- The model extracts facts with quotes; explicit rules (not the model) decide eligibility.
- Missing information stays `unknown`; never guess salary, country eligibility or contract type.
- No personal data (CV, real profile, contacts) in public repos. It lives in `djr-eval-private`.
- New behaviour starts with a failing test (`/mattpocock-skills:tdd`).
- Check library APIs with context7 before using them.
- One branch per step (`feat/…`, `fix/…`, `chore/…`); never commit to `main` directly.
- At the end of a session: update "Where we stopped" in PLAN.md and write a handoff.
