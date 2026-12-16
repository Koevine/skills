# 0.8.0/0.8.1-draft validation

## Run

- `python3 tests/check_package.py` → PASS (6 skills, 5 registry targets, 2 router/registry files reversed to exact 0.7.3 bytes, 2 added skill files pinned, all historical records unchanged).
- 0.8.1: `check_package.py` → PASS, with 3 reversed files (router, registry, plan) and 2 pinned development files.
- Tamper checks: appending a byte to `development/SKILL.md`, `koevine/SKILL.md` or `plan/SKILL.md` makes the checker fail; 0.8.1 also confirmed this for `turn-contracts.md` and `plan-contract.md`.

## Not run

- `tests/smoke_codex.py` and `tests/smoke_claude.py` (count literals updated to six; host install/inventory not re-run for this revision).
- No end-to-end execution of `development` against a real project. Its structure mirrors the Koevine platform's build workflow (Director, per-task builders, per-phase investigator gate, sign-off), but model compliance with these instructions is untested.

## Known limit

The plan schema's single global `execution_revision` means every phase gate must re-attest all earlier completed tasks and checks at the gate commit. The skill does this as standing regression; a per-phase revision would need a schema change and was deliberately not made.
