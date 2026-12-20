# AGENTS.md

Canonical instructions for AI agents and humans working in this repo. This file
is the **single source of truth**; tool-specific configs must reference it, not
duplicate it. **It is public — never put secrets, private URLs, tokens, or
credentials here.**

## Project

RouteFoundry — a supply-chain ontology command center (FastAPI + PostgreSQL +
React), built step-by-step from a staged master plan. **One plan step per
branch/PR.** Read `README.md` for the pitch; do not restate it here.

## Toolchain

- Python **3.12+**, managed with [uv](https://docs.astral.sh/uv/). The backend
  project lives in `backend/` (`pyproject.toml` + frozen `uv.lock`).
- Node 22 / npm for the frontend (lands in a later step).
- `pre-commit` for local hooks (secret scanning + hygiene).

First-time setup:

```bash
uv tool install pre-commit   # or: pip install pre-commit
pre-commit install           # wire the git hooks
cd backend && uv sync --frozen
```

## Commands (run from `backend/` unless noted)

| Task                       | Command                          |
| -------------------------- | -------------------------------- |
| Install deps (frozen)      | `uv sync --frozen`               |
| Lint                       | `uv run ruff check .`            |
| Auto-fix lint              | `uv run ruff check . --fix`      |
| Format (write)             | `uv run ruff format .`           |
| Format (verify)            | `uv run ruff format --check .`   |
| Type-check (strict)        | `uv run mypy .`                  |
| Unit + integration tests   | `uv run pytest`                  |
| Dependency audit           | `uv run pip-audit`               |
| Secret scan (all files)    | `pre-commit run --all-files`     |
| Add a dependency           | `uv add <pkg>` (verify first*)   |

\* Before `uv add`: confirm the package exists on PyPI, has a legitimate
maintainer history, and is licensed compatibly with MIT.

A change is **not ready** until all of `ruff check`, `ruff format --check`,
`mypy`, `pytest`, `pip-audit`, and the secret scan pass cleanly.

## Architecture & boundaries

- `backend/app/` is organized by domain — `core`, `ontology`, `simulation`,
  `actions`, `workers` (see the master plan). Keep dependencies
  one-directional; e.g. `simulation` must not import from `actions`.
- `infra/schema.sql` will be the single source of truth for DDL. **No Alembic**;
  schema changes go in that file and are applied via `make migrate` (Step 1).
- `backend/uv.lock` is **frozen**: regenerate only via `uv add` / `uv remove` /
  `uv lock`. Never hand-edit it.
- Generated/vendored — never hand-edit: `.venv/`, `__pycache__/`,
  `node_modules/`, `dist/`, `build/`, `.ruff_cache/`, `.mypy_cache/`.
- Non-obvious invariants (DB `CHECK`s + simulator): `used_units` can never
  exceed `capacity_units`; SLA math uses exact integer arithmetic (no float
  `ceil`); the audit log is append-only and hash-chained.

## Hard prohibitions

- **Don't** commit `.env`, tokens, keys, local absolute paths, or agent/MCP
  configs (`.mcp.json`, `.claude/settings.local.json`). **Instead** use
  `.env.example` placeholders. **Because** this is a public repo.
- **Don't** silence checks to go green — no `# type: ignore`, `# noqa`,
  `ruff: ignore`, `@ts-ignore`, `eslint-disable`, or skipped/xfail tests without
  written justification in the PR. **Instead** fix the root cause.
- **Don't** weaken or delete a test to make CI pass. **Instead** fix the code or
  the test's real bug, and say so.
- **Don't** swallow exceptions (bare `except:` / `except Exception: pass`).
  **Instead** handle or re-raise with context.
- **Don't** add a dependency without verifying registry existence, maintainer
  legitimacy, and MIT-compatible licensing.
- **Don't** hand-edit frozen/generated files (see above).
- **Don't** introduce paid/LLM rerouting decisions or Mapbox keys (out of scope
  per the plan).

## Git & PR rules

- Never commit to `main`. Branch per task: `chore/…`, `feat/…`, `fix/…`,
  `sec/…`.
- Atomic **Conventional Commits** (`feat:`, `fix:`, `chore:`, `ci:`, `docs:`,
  `sec:`); one coherent change per commit.
- Inspect with `git status` / `git diff` before staging; never blind `git add -A`
  when scratch files may exist.
- Never `--no-verify`, never force-push, never amend/rebase pushed shared
  commits, never commit prompt scratchpads or machine-local paths.
- Open a PR per step and fill `.github/PULL_REQUEST_TEMPLATE.md` completely.

## Definition of Done

A PR is done only when:

1. `uv sync --frozen` succeeds.
2. `uv run ruff check .` and `uv run ruff format --check .` pass.
3. `uv run mypy .` passes (strict).
4. `uv run pytest` passes.
5. `uv run pip-audit` passes, or findings are justified in the PR.
6. Secret scan is clean; no secrets/ignored files staged.
7. Lockfiles are committed and updated if dependencies changed.
8. All CI checks are green and the PR-template checklist is complete.

Report the **actual observed output** of these commands — never self-certify.