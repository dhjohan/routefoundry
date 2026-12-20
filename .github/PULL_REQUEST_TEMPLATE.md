<!--
Complete every section. PRs that do not meet the Definition of Done will be
sent back for changes. Full rules live in AGENTS.md — read it first.
-->

## Summary

<!-- What changes and why. Reference the plan step and/or issue. -->

## Change Type

- [ ] `feat` — new feature
- [ ] `fix` — bug fix
- [ ] `chore` / `ci` / `docs` / `sec` — non-functional

## Definition of Done

- [ ] Branch is cut from `main` and named `chore/…`, `feat/…`, `fix/…`, or `sec/…`.
- [ ] Commits are atomic and follow Conventional Commits.
- [ ] `uv run ruff check .` passes (run from `backend/`).
- [ ] `uv run ruff format --check .` passes (run from `backend/`).
- [ ] `uv run mypy .` passes — strict (run from `backend/`).
- [ ] `uv run pytest` passes (run from `backend/`).
- [ ] `uv run pip-audit` passes, or any finding is justified in writing.
- [ ] No secrets, tokens, `.env`, local absolute paths, or agent/MCP configs committed.
- [ ] Lockfiles (`backend/uv.lock`, `package-lock.json`) committed; updated if deps changed.
- [ ] New dependencies verified on the official registry, maintainer-legitimate,
      and licensed compatibly with MIT.
- [ ] All CI checks green (lint + format + typecheck + test + audit + secret scan).

## Security & Supply Chain

- [ ] No `--no-verify`, no force-push, no amend/rebase of pushed shared commits.
- [ ] Any permission/CI change reviewed for least privilege.
- [ ] Actions remain pinned to full commit SHAs (no mutable tags).
- [ ] No `pull_request_target` with untrusted checkout.

## Screenshots / Demo (UI changes only)

<!-- N/A for non-UI changes. -->