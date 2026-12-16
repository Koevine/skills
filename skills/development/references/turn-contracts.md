# Turn contracts

These are the exact shapes the Director writes and reads. Paths are relative to `docs/koevine/development/`. IDs come from `plan.json`. A turn ID is `<role>-<plan-id>-<seq>`, for example `builder-T-AUTH-3`.

## Every turn

Every prompt states this rule at both its top and its bottom: *Write your answer only to `turns/<turn-id>.result.<ext>`, then reply exactly `done <turn-id>`.* The reason is that answers given in chat get wrapped, truncated or scrolled away, and that breaks structured output.

During the turn the agent keeps `turns/<turn-id>.progress.json` updated:

```json
{"steps": [{"title": "Read auth module", "status": "done"}, {"title": "Add login route", "status": "current"}], "now": "running login tests"}
```

The progress file only reports progress. It is never the answer, and it never contains a percentage or an ETA.

Default budgets:

| Turn | Budget |
| --- | --- |
| Builder | about 60 tool calls or 60 minutes |
| Investigator | about 25 tool calls or 40 minutes |

A turn that goes past its budget, or ends without a result file, gets one reminder and is then failed.

## Builder assignment — `turns/<turn-id>.assignment.md`

```
Task <task-id>: <title>          Phase <phase-id> · Version <version-id> · Attempt <n> · Model tier <strongest|balanced|fast> (<reason>)
Checkout: <path> on branch <branch>   (rework: WIP is <here | on branch X>; continue it, do not restart)
Goal: <task scope + outputs>
Owned paths (write only here; read anywhere): <list>
Success criteria: <task.success_criteria verbatim>
Checks you must pass: <check id — procedure — command — expected_result>
Contracts: produces <…> / consumes <…> (contract tests are binding; never edit them to pass)
Accepted amendments touching your paths: <items>
Previous findings (rework only): <failed checks + evidence>
Context: <repo map / run+test commands location>
Rules: no git commands; no writes outside owned paths; scratch only in the system temp dir;
       bounded output and processes; do not invent acceptance criteria; coding standard: <…>
Standards: software-engineering (MVC + OOP, independent modules, patterns where needed) and ponytail for all code.
       For any screen, also follow frontend-design and design.md (visual direction, shell, navigation, tokens, icons,
       feedback, states). Minimal code never means minimal UX or a skipped layer.
Timestamps: from the system clock at the moment of the event, never estimated.
```

## Builder result — `turns/<turn-id>.result.json`

```json
{
  "turn_id": "builder-T-AUTH-3",
  "task_id": "T-AUTH",
  "outcome": "COMPLETE | BLOCKED | FAILED",
  "summary": "one paragraph",
  "changed_paths": ["src/auth/login.ts", "tests/auth/login.test.ts"],
  "checks": [{"check_id": "AT-LOGIN", "command": "…", "exit_code": 0, "output_tail": "…"}],
  "blockers": ["concrete missing input or failing check, if any"],
  "recommendations": []
}
```

The meaning of `outcome`:

| Outcome | Meaning |
| --- | --- |
| `COMPLETE` | Every listed artifact exists and is non-empty, and the checks passed. |
| `BLOCKED` | Names the concrete missing input or the failing check. Later gates still to come is not a blocker. |
| `FAILED` | The work could not be done. |

A result without exactly one valid outcome is rejected, and the task is re-dispatched.

## Director failure decision (Director's own record, `turns/<turn-id>.decision.json`)

```json
{"task_id": "T-AUTH", "decision": "retry | rework | defer | halt",
 "instructions": "fix only …", "owned_paths": ["…complete write set incl. output dirs…"],
 "blocked_on": null, "reason": "…"}
```

## Acceptance packet — `gates/<gate-id>/packet.json`

```json
{
  "gate_id": "G-AUTH", "phase_id": "P-AUTH", "gate_commit": "<sha>", "input_digest": "<digest>",
  "objective": "<phase scope>",
  "checks": [{"check_id": "AT-LOGIN", "kind": "browser", "procedure": "…", "command": null,
              "expected_result": "…", "from_phase": "P-AUTH"}],
  "task_criteria": [{"task_id": "T-AUTH", "success_criteria": ["…"], "owned_paths": ["…"]}],
  "standing_regression": [{"check_id": "AT-SIGNUP", "from_phase": "P-SIGNUP", "rationale": "shared session code"}],
  "accepted_amendments": [{"id": "AM-2", "summary": "…", "supersedes": "…"}],
  "preflight": [{"check_id": "AT-LOGIN-UNIT", "exit_code": 0, "output_tail": "…"}],
  "unavailable": []
}
```

The packet is the only binding scope. Prose, task descriptions and earlier reports cannot add requirements. If anything is listed in `unavailable`, the Investigator must fail it closed.

## Investigator verdict — `gates/<gate-id>/verdict.json`

```json
{
  "gate_id": "G-AUTH", "gate_commit": "<sha>", "verdict": "PASS | FAIL",
  "checks": [{"check_id": "AT-LOGIN", "status": "passed | failed | blocked",
              "evidence": ["gates/G-AUTH/evidence/login-desktop.png"], "observed_at": "<ISO-8601>",
              "summary": "what was done and seen"}],
  "findings": [{"check_id": "AT-LOGIN", "task_id": "T-AUTH", "severity": "blocker",
                "what": "…", "repro": "…"}],
  "rework_task_ids": ["T-AUTH"],
  "observations": [{"category": "bug | ux | design | accessibility | security | performance | error", "rule": "the software-engineering, frontend-design or UX-checklist rule it breaks, if any",
                    "severity": "high | medium | low", "where": "route, screen or file",
                    "what": "…", "repro": "…", "evidence": ["gates/G-AUTH/evidence/…"]}]
}
```

Rules for the verdict:

- It is a PASS only if every packet check is `passed`.
- `observations` come from the hidden-issue sweep. They never change the verdict unless they are also a failing finding under the FAIL rules.
- Anything else, or a missing or junk file, is a FAIL.
- Evidence files must exist under `gates/<gate-id>/evidence/`.
- Evidence must be produced in the disposable copy, never the live workspace.

When the Director records the verdict, each check result becomes one plan `attempts` entry. Its evidence record carries:

- `check_id`
- `subject_revision` = `gate_commit`
- the current `input_digest`
- `producer` = the Investigator turn ID
- `observed_at`
- `artifact` = the evidence path
- `summary`
- `result`

## Version conformance — `releases/<version-id>/conformance.md`

```
Version <id> · release candidate <sha> · source <document id/version, sha256> · investigator <turn-id>

| Source req | Source acceptance | Plan check(s) | Evidence | Result |
| FR-003 | AT-007 | AT-007, AT-LOGIN | gates/V1-ACCEPT/evidence/… | passed |
| NFR-002 | AT-012 | — | — | unproven |
Journeys exercised end to end: <list with evidence>
Unproven or failed: <list, each blocks sign-off>
```

## Backlog — `backlog.md`

One entry per distinct issue. The Director deduplicates them, and new sightings are appended to the existing entry.

```
### OBS-<n> · <category> · <severity> · <status: open | planned <version> | fixed <version> | wontfix (reason)>
Where: … · First seen: <gate-id> · Evidence: … 
What / repro: …
```

## Journal — `journal.md`

Append-only. One entry per decision, newest last:

```
## <ISO-8601> · <version>/<phase> · <kind: dispatch | integrate | failure | gate | amend | approval | pause | resume | release>
<what was decided and why, in 1–3 lines; turn IDs and commit SHAs>
Next: <the next concrete step>
```

## Release notes — `releases/<version-id>/release-notes.md`

```
# <version-id> — <title> · tag v<n> · <date>
## What changed            (commits, areas, files from git)
## Acceptance              (N of N checks proven, each with its evidence locator; unproven named)
## Conformance summary     (from conformance.md)
## Reworks and gate findings
## Changes since the previous release   (amendments, quick changes)
## Known issues            (open backlog entries)
```

## Amendment record — `amendments.json`

```json
[{"id": "AM-2", "kind": "quick_change | acceptance_correction", "version_id": "V1",
  "request": "…", "summary": "…", "files": ["…"], "commit": "<sha>",
  "before": "…", "after": "…", "reason": "…", "approved_by": "<user | plan change ref>"}]
```

## Retrospective — `releases/<version-id>/retrospective.json`

```json
{"lessons": [{"what_blocked": "…", "what_fixed_it": "…", "rule": "generic, project-agnostic rule",
              "applies_to": ["stack or situation tags"], "proposed_for_reuse": true}]}
```

Lessons proposed for reuse wait for human approval before anything adopts them.
