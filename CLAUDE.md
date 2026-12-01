# Claude Code Instructions

## Project Purpose

This is a tiny FastAPI service that adds two numbers. It is built as an end-to-end test of the Grok Bot to Claude Code workflow.

## Stack

- Python 3.12
- FastAPI
- Uvicorn
- pytest

**Not in scope:** database, authentication, Docker, deployment.

## Project Layout

```
app/main.py          # FastAPI application
tests/               # pytest test suite
requirements.txt     # Python dependencies
README.md            # Usage and development instructions
```

## Working Rules

1. Work from the open GitHub issues in order.
2. Create one branch and one pull request per issue, named `issue-<n>-<short-slug>` (e.g., `issue-1-project-skeleton`).
3. Reference the issue in the PR description.
4. Keep PRs small and focused.
5. Run `pytest` before opening a PR.
6. Never merge your own PRs.
7. Never deploy.
8. When something is ambiguous, ask in the PR description instead of guessing.

## Definition of Done (per issue)

- All tests pass (`pytest` exits cleanly).
- README updated if behaviour changed.
