# Change-request planning: 0.7.3-draft

## Scope and provenance

Predecessor: `Koevine/skills` main commit `0482c7b94c1c63652146394174131f5ca5c20f46`, tree `499167a553db44d3b3f4f370197592948a2a1288`, version `0.7.2-draft`. The exact local predecessor remains untouched. No AGENTS.md was present in the supplied package/workspace tree.

The user reported an **older** Claude run that skipped planning and explicitly has **not tested 0.7.2-draft**. This revision clarifies the newly requested change-request policy; it does not assert that the latest predecessor failed a retest.

Only router/planner instructions and the planning contract change within skills. Changes require planning for development changes, bounded reconciliation inside the identified under-development version, stable identity/history, exact original source plus change binding, narrow handling of conflicting scope or ambiguous version, updated acceptance/dependencies/regression gates, and honest certification rollback. No automatic SRS rewrite, new delivery version, development skill, hooks or runtime enforcement is introduced. Default artifact location stays `docs/koevine/` with explicit destinations preserved.

The plan schema and validator remain byte-identical. Their v1 input digest is global: changed source/plan input invalidates all current certifications, including unchanged historical work. The guidance distinguishes current certification state from historical delivery completion, preserves original evidence/attempts/revisions, and uses blocked states where required by existing validation. It does not fabricate re-execution, relabel old evidence, or grant permission to execute. Tracked revisions validate without `--planning`; new unexecuted plans retain planning-mode validation.

## Checks actually run

- Predecessor package integrity: PASS.
- Successor package integrity and exact reversible recovery to predecessor bytes: PASS. Previous workflow-gate, pre-rename and canonical integrity records are unchanged.
- Five skill frontmatter checks using skill-creator quick_validate.py: PASS.
- Original example through the unchanged planning validator with exact source hash: PASS.
- Eleven isolated negative integrity checks: PASS. Mutations of each revised skill file, protected schema/validator, discovery/presentation entrypoints, historical integrity records and an unexpected successor-record path were rejected. The canonical-record mutation targeted a protected companion hash; historic allowed planner deltas remain intentionally allowed by the older checker. Integrity records are review trust data, not an adversarial security boundary.
- Isolated cloud Codex local install/update/inventory/uninstall lifecycle: PASS. No AI prompt or model session was executed by this check; this does not establish host compliance.
- Independent frozen-instruction review: PASS within the instruction/schema compatibility boundary. Eight independent drift mutations were rejected; six synthetic state probes confirmed rejection of stale input certifications, planning-mode validation of tracking, historical-attempt checks reset to planned, and later-version progress while prerequisite certification is blocked.
- Fresh existing-plan change consumer and independent artifact review: PASS for one bounded synthetic fixture. The consumer captured instruction/schema/validator hashes before execution. Fourteen input files were archived byte-exact; all eight historical evidence objects and original failed/recheck attempts, timestamps, execution revision, identity and existing IDs were retained. The identified V2 received the change, with no V3 or duplicate completed tasks; historical V1 completion remains in the original plan snapshot while current certification is blocked.
- Bounded source/scope review: PASS for specified photo placement, Georgia/Arial typography, exact ivory/cocoa/muted-rose color roles, local-calendar today/future date behavior and retained contact-preview scope. Missing photo bytes, real application/runner, execution authorization and renewal of certifications remain blockers. No actual assets or app behavior were inspected or tested.
- Dependency/gate review: PASS for a proposed intermediate date check before contact-preview work and the retained integrated date acceptance at its final gate, plus surface-specific prior-version content/responsive regression. No unavoidable prerequisite cycle was found in this fixture.
- Portable artifact validation: PASS after relocating the full output bundle into a clean temporary directory. Exact combined source input, source hash, locators and bundled schema/validator were checked. The revised plan input digest is `c8b83031e890674fb31c030644c5af8433ab6599bcf6d0f1bee1e493d634487e`. All current certifications are blocked under the changed global digest; no old evidence was rebound and no fresh execution was fabricated.
- Actual Claude 0.7.3 interactive execution: NOT RUN. Private Git authentication, remote lifecycle, macOS and Windows: NOT RUN.

Raw local check reports are retained outside the package. No publication or global installation was performed.

## Reproduce structural checks

```sh
PYTHONDONTWRITEBYTECODE=1 python3 tests/check_package.py
python3 skills/plan/scripts/validate_plan.py skills/plan/assets/example.plan.json --planning --srs skills/plan/assets/example.srs.md
PYTHONDONTWRITEBYTECODE=1 python3 tests/smoke_codex.py --report /tmp/koevine-change-request-codex.json
```

The fresh consumer pass is a planning-artifact test with explicitly fictional execution history, not a Claude host retest, application test or proof of universal model compliance. Instruction-level contracts do not guarantee every host model obeys them. Keep structural and bounded behavioral checks distinct from application readiness and historical completion.
