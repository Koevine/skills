---
name: development
description: Execute an approved, validated plan.json version by version — a lead Director dispatches one builder sub-agent per task in isolated worktrees, integrates each task as its own commit, and closes every phase through an independent investigator that verifies a persisted acceptance packet with automated tests in a fresh copy and returns a binding PASS/FAIL plus non-blocking observations; before sign-off it checks the whole version against every source acceptance test in a conformance report, runs one browser test at the version's end whose fixes are planned as a fix phase, then releases with a tag, release notes and a retrospective. If the user opts in before building, it keeps improving the product version after version without per-version approval. Use only after planning, with explicit authorization to build; it does not write requirements, create the plan, or deploy.
---

# Development

Turn the authoritative `plan.json` into working, independently verified software, one version at a time, without letting any agent mark its own work as done. Three roles do the work. One lead session holds the **Director** role. **Builders** are fresh sub-agents, one per task. The **Investigator** is a fresh sub-agent per phase gate, never a Builder and never the Director's own context. The harness supplies the sub-agents (its delegation tool, separate sessions or separate CLI processes). This skill prescribes structure, not a provider, model, framework or tool.

Read [the turn contracts](references/turn-contracts.md) before dispatching anything. This skill has these required dependencies:

- **`plan`**: its `plan-contract.md` and schema govern `plan.json`.
- **`software-engineering`**: the **mandatory** architecture. That means MVC with OOP on backend and frontend, independent feature modules, SOLID, and patterns where the problem calls for them. Its companion is the `architecture-patterns` skill of the `backend-development` plugin.
- **`ponytail`** (Dietrich Gebert, MIT): the coding standard inside that architecture. Do the simplest thing within the required layers, never by skipping them.
- **`frontend-design`** (Anthropic): the visual-design standard for every screen.

On Claude Code, the Koevine plugin installs the external ones automatically: `frontend-design@claude-plugins-official`, `backend-development@claude-code-workflows` and `ponytail@ponytail`. On other harnesses, fetch any missing one from its official source as `software-engineering` §5 describes.

Read all of their `SKILL.md` files yourself before planning dispatch, and name them in every relevant assignment. Minimal code never means minimal UX or a skipped architecture layer.

## Preconditions

- **Validated plan.** A saved `plan.json` exists that the plan skill's validator accepts against its bound source, with no open decision blocking the version you are about to build. If there is no plan, or the request is a change that the plan does not yet contain, stop and run the plan skill first. That includes fixes, quick edits and new features: the plan contract requires planning before any change is developed.
- **Explicit authorization.** The user has explicitly authorized development for a named version. Record that go-ahead as `execution.authorization: granted` with an `authorization_reference` on the tasks it covers. This edits the input digest, so do it before any evidence exists. Authorization to build never covers pushing, deploying, publishing, touching production data or merging to the trunk. Each of those needs its own request.
- **Continuous-improvement choice.** Before building starts, ask the user once, in the same question as the authorization: *after this version is released, keep improving the product on your own (fix bugs, apply recommendations, add worthwhile features, choosing the approach yourself) without asking for approval each version, or stop after this version?* Record the answer in `journal.md` and in the `authorization_reference` scope. **Yes** enables continuous mode (§7). **No**, or no answer, means finish after this version.
- **Git repository.** A git repository is available, on a clean tree. If it isn't, ask before initializing one or stashing anything.
- **Python validator.** The plan validator's dependencies are present. Never auto-install them; report validation as blocked instead.

## Artifact location

Persist all outputs from this workflow under the project’s shared documentation root, default `docs/koevine/`. Honor explicit user-selected roots, exact file destinations and edit-in-place constraints; do not move or duplicate an existing artifact just to fit the default. Use one coherent root for other outputs, and treat the subpaths below as defaults rather than overrides. Under `development/`, keep:

- `journal.md`, the Director's append-only decision log;
- `run.md`, the run contract (unless the repository's agent instruction file holds it);
- `backlog.md` for non-blocking observations;
- `turns/` for assignments, progress and result files;
- `gates/<gate-id>/` for the acceptance packet, verdict and evidence;
- `amendments.json`;
- `releases/<version-id>/` for the conformance report, release notes, the state document and the retrospective.

The authoritative plan stays where it is. Create only used directories and requested or contract-required artifacts; keep application source, runtime assets and build output in the normal code tree, separate from documentation. Agents put scratch files only in the system temp directory, never in the workspace. Never write secrets. If writing files is unavailable, report the persistence blocker rather than claiming artifacts were saved.

## Roles and authority

- **Director.**
  - Is the only writer of `plan.json` and the only role that runs git.
  - Plans dispatch, builds assignments, integrates results, assembles acceptance packets, records evidence, decides what happens after a FAIL, and runs the release.
  - Appends every decision to `journal.md` as it happens: dispatch, failure decisions, gate actions, amendments, approvals, pauses. Each entry ends with the next step. The journal plus `plan.json`, the turn files and the git state are enough for a fresh session to resume. Turn memory is never the record.
  - Never edits application code during a build, with one exception: an authorized quick change (below).
  - Never certifies a gate itself.
- **Builder.**
  - Works one task in its own checkout and writes only under the task's owned paths.
  - Answers only through its result file.
  - Never commits, merges, rebases, resets, tags, pushes or switches branches.
  - Never edits `plan.json`, never loosens or renames a contract test or validation check, and never invents extra acceptance criteria. Recommendations go in the report. The Director copies each one into `backlog.md` as an observation, or into a later assignment when it is in that task's scope.
- **Investigator.**
  - Verifies one phase in a fresh, disposable copy at the gate commit.
  - Treats Builder output as untrusted and changes no code.
  - Returns a verdict that is binding on the Director. Only Builders change code in response.

Every timestamp any role writes (journal entries, evidence `observed_at`, verdicts, backlog sightings) is read from the system clock at the moment of the event (`date -u +%Y-%m-%dT%H:%M:%SZ`). Never estimate or round a time. Validator chronology depends on it.

No agent ever delegates to another agent; the Director dispatches every turn and reads every answer. Every turn has an ID. Its only output is the result file named after it, followed by a one-line `done <turn-id>` reply. If the result file is missing, send one reminder; after that, record the turn as failed rather than trusting free text.

## 1. Start the version

1. **Pick the eligible version.** It is the first version that is not completed; every earlier version must be completed, with its release checks satisfied. Never reopen a completed version.
2. **Set up branches.** Follow the repository's existing branch convention. Without one, use these defaults:
   - the trunk (`main`) is never touched by agents;
   - an integration branch `staging` holds every integrated commit;
   - a version branch `version-<n>` is cut from `staging` for the version's work.

   Create branches only where they are missing.
3. **Enter tracking mode.** Switch the plan to `mode: execution_tracking`. Set `execution_revision` to the observed commit SHA you are starting from, then validate without `--planning`.
4. **Fix the run contract.** If the product runs as a service or app, it needs exactly one declared start command, recorded in the repository's agent instruction file or in `run.md`. The command must meet four conditions:
   - it prepares what it needs (install, build, development-only config) idempotently;
   - it listens on the port given in the `PORT` environment variable;
   - by default it listens on localhost only, and is exposed to the network only when the user asks for it;
   - it never deletes data or calls production services.

   Until the command exists, the first task that creates the runnable app owns it. Builders keep it working, and every gate starts the app only through it. Never guess a start command from a README.

   **One stable live port.** The first time the app runs, choose the user-facing port once:
   - use the project's default if it is free, otherwise the first free port above it;
   - record it in `run.md` as the live port;
   - reuse it for every later version.

   After each release, restart the user's live instance on that same port, replacing the previous version (in containers, as one stable compose project such as `<project>-live`), and give the user that one URL. Builder and Investigator stacks always use other ports and never take the live port. Change the live port only if it has become unavailable, and then tell the user.
5. **Choose containerized or native development.** Check for a working container runtime (`docker info`, then `podman info`).

   **With one, develop in containers:**
   - The first infrastructure task writes a Dockerfile/Containerfile and a compose file for the app and every service it needs (database, cache, queue).
   - **Reuse images already on the machine.** Before choosing a base or service image, list the local images (`docker images` or `podman images`). If a suitable one is already present, such as a `postgres` image of an acceptable major version or a `node` base image, use that exact name and tag instead of pulling a variant (for example `postgres:16-alpine` when `postgres:16` is already there). Pull a new image only when no local image fits the stack's version or feature requirements, and record that reason in the journal. Every task and copy uses the same image names, so nothing is pulled twice.
   - The run contract becomes the compose command, for example `docker compose up` or `podman compose up`.
   - Tests and gates run inside the containers.
   - Each Builder worktree and each Investigator copy uses its own compose project name and free host ports, so parallel stacks never collide.
   - **One reusable image, not one per copy.** Build the app image once under a stable project name, tagged with a hash of everything the image contains (for example `<project>-app:<hash>`). If the image bakes in the application code, hash the whole build context; if it holds only dependencies, with the code mounted at run time, hash the lockfile, Dockerfile and base image. A tag that leaves out baked-in code would let tests run stale code. Every Builder and Investigator stack reuses that image instead of building its own. Build a new tag only when the hash changes, and then delete the previous tag unless a container still uses it.
   - **Clean up after every task integration and every gate.** Bring each finished stack down with its containers, volumes and locally built images (`docker compose -p <name> down -v --rmi local`, or the Podman equivalent). Then delete its worktree or copy, and the temporary files, logs and downloads it left outside the evidence folders.
   - **At each release,** remove every test image and stack of the version, keeping only the current shared image and the live stack. Prune dangling images and this project's build cache older than a day.
   - Only ever remove resources this project created, identified by its project-name prefix. Never prune, stop or delete other projects' images, containers or volumes, or the user's live data.

   **Without one, develop natively.**

   Record the choice and the runtime version in the journal.
6. **Lay the foundations.** The shell or contract task builds:
   - **Architecture (from `software-engineering`):** the MVC + OOP folder layout, one module per feature with a public entry point, and a shared core (validation, errors, money and date formatting, the HTTP/API client, the permission guard, the UI kit) that depends on no feature. Record the layout and module-boundary rule in `run.md`.
   - **Design, for any product with screens.** Write `design.md`:
     - the visual direction, following `frontend-design`;
     - users and context;
     - the screens and one navigation model, with places separate from actions;
     - the tokens, icon set and component inventory.

     The shell owns the layout, persistent navigation, a feedback (toast) region, and designed not-found and error pages. A minimal-code stack choice does not lower this bar. If third-party requests are forbidden, vendor fonts, icons and assets locally.
7. **Load context into every assignment:**
   - a short repo map and the verified run/test commands. Keep them in the project's standing agent instruction files if the repo has them; do not create a second copy.
   - accepted amendments;
   - `software-engineering` and the coding standard below with `ponytail`;
   - for any task that touches a screen: `design.md` and `frontend-design`.

## 2. Plan dispatch for the eligible phase

Work only on the earliest phase whose predecessors have passed gates. Do not start any later phase while an earlier gate is not passed.

**Owned paths.** Give each task a set of owned paths: the files and folders it may write, including its own tests and any output folder its validation writes. Take them from the task's `execution.repository_paths` when the plan already lists observed paths. Otherwise derive them by inspection and record them in the assignment, not in `plan.json`. Owned paths must be disjoint, including ancestor/descendant overlap, for any two tasks that may run at the same time.

**Waves.**
- Derive waves from task `depends_on` and path disjointness.
- Default to at most three tasks running at once, one Builder each.
- A task starts as soon as every task it depends on has been integrated. It does not have to wait for its whole wave.

**Contract first.** When tasks share an interface (API, schema, events, role permissions), the task that owns it runs first. Its executable contract test is binding: consumers build against it in parallel and never adapt to a drifted sibling.

**Shared helpers.** The shell or contract task also provides the helpers every module needs for cross-cutting concerns: input validation, search and query escaping, money and date formatting, permission checks, and list and CSV rendering. Assignments name these helpers, and Builders reuse them rather than writing their own. Parallel Builders otherwise solve the same concern differently.

**Design changes mid-project.** If the visual direction changes after screens exist (for example, the brief had none), restyle through the shell and shared components first, as the first task of the next version via a plan change request. Feature screens inherit the new look through the tokens and helpers; do not rebuild features.

**Shared registration points.** Some files every feature must touch: a route or module list, the navigation menu, a shared README. Do not let them serialize the plan. Either the first (shell) task makes registration conflict-free, for example by discovering modules from a folder or reading the navigation from per-module entries, or the Director adds the one-line registration itself at integration. Feature tasks then own disjoint paths and can run in parallel worktrees.

**Say why.** Whenever tasks that are eligible by dependency do not run in parallel, record the reason in the journal's dispatch entry, naming the overlapping path or the limit.

**Validation.** A task's validation is its linked plan checks. They must run unattended, deterministically and serially: a bounded command, no background processes, servers and browsers start and clean up themselves, no reliance on sibling work in the same wave. A check that cannot meet this is a blocker to raise, not something to weaken.

**Repair.** If the phase cannot be dispatched safely, return to the plan skill for a change request rather than improvising scope. Examples: overlapping ownership that cannot be serialized, a gate that depends on later work, or a phase too large to verify. Signs it is too large are three or more waves and six or more tasks.

## 3. Build: one Builder per task

1. **Isolate.** A task running alone may use the version-branch checkout. Tasks running in parallel, and reworks running together, each get their own worktree, cut from the current version-branch head on a branch `task/<task-id>`. Keep worktrees outside the tracked tree, or in an ignored folder. Reuse an existing WIP branch for a rework; never start it over.
2. **Route by risk.** A task is high-risk when it touches any of these:
   - authentication or authorization;
   - credentials or secrets;
   - payments;
   - personal data;
   - changing or migrating existing data, or the shared schema foundation (not a new feature adding its own tables or fields);
   - deleting or irreversibly transforming stored data;
   - concurrency or realtime behaviour;
   - a public API;
   - deployment.

   Use this one list everywhere. A high-risk task's gate always includes its security or data-integrity checks. For authentication and account tasks, the gate also checks:
- no default or demo credentials unless the user explicitly asked for a demo mode;
- throttling or lockout on repeated failed sign-ins;
- other sessions are ended when a password or role changes;
- passwords are stored with a slow salted hash.

   **Choose a model tier for every agent explicitly.** Never rely on inheriting the lead's model. This skill names tiers, not models, because every harness and provider offers different ones.

**Classify the available models automatically**, at the start of development and again at the start of every version, so that newly released models are picked up without changing this skill.

1. List every model the harness lets you assign to sub-agents, from its own tools, settings and documentation.
2. Rank them into three tiers using the evidence the harness gives you:
   - its model descriptions and documentation;
   - any capability, cost or speed labels it shows;
   - version numbers and release order (newer and higher versions of a family outrank older ones);
   - which model the harness itself presents as most capable.

   The tiers are **strongest** (most capable reasoning and coding), **balanced** (solid quality at lower cost and latency) and **fast** (cheapest and quickest).
3. Never leave an available model unused only because its rank is uncertain. Place it by the best evidence you have, prefer the newest model of the most capable line for the strongest tier, and note the uncertainty.
4. Record the mapping and its evidence in the journal. Update it when the list changes.

If only one or two models exist, map the missing tiers to the nearest available one and say so.

   | Tier | Gets it | Reasoning effort |
   | --- | --- | --- |
   | Strongest | The Director, every Investigator, high-risk tasks (the list above), and a task's second rework | Highest |
   | Balanced | The default for every Builder that is not high-risk: screens, CRUD, lists, forms, reports, visual and UX work, and first reworks | Default |
   | Fast | Simple bounded tasks: documentation, seed or demo data, configuration, copy edits, mechanical renames | Default |

   Record each choice and its reason in the journal's dispatch entry. A task that is not on the high-risk list goes to the balanced or fast tier, even when it feels important or the strongest model is available. A feature that stores its own new records is ordinary work. For every Builder sent to the strongest tier, the dispatch entry must name the exact high-risk item it touches; if none can be named, use balanced. A rework moves up one tier; its second rework goes to the strongest. At each version close, count Builder tiers. If most Builders ran on the strongest tier, name the high-risk reason for each in the retrospective, or correct the routing next version. Where the harness offers no per-agent choice, say so in the journal.
3. **Assign.** Set the task `in_progress` in `plan.json` only if all its dependencies are already `completed` (the validator rejects it otherwise); otherwise track its live state in the journal and turn files. Write the assignment file and spawn a fresh Builder with it (see the turn contracts). The assignment contains:
   - the goal;
   - the owned paths;
   - the exact success criteria and check procedures the task satisfies;
   - contracts it produces or consumes;
   - accepted amendments touching its paths;
   - the turn budget;
   - for a rework: the previous findings and where its WIP is;
   - **no browser work during the build.** Builders run unit, integration and API tests only. They do not run browser or end-to-end tests and take no screenshots. Browser testing happens once, at the end of the version (§5, 3b).
4. **Watch progress.** Builders keep a progress file. Treat a quiet turn as quiet, not finished. If a turn exceeds its budget, or ends without a result, it gets one reminder and is then failed. When the harness's agent-slot limit is reached, defer the task, never fail it.
5. **Integrate.** When the result is `COMPLETE`:
   1. Check ownership from the diff. Any write outside the owned paths fails the task.
   2. Verify cheaply. Read the Builder's recorded check output (commands, exit codes, output tails). Re-run only the fast checks yourself: lint, type checks and unit tests. Do not repeat the integration runs. The phase gate runs everything once in a fresh copy, and a Builder whose recorded results were false fails the gate.
   3. Make one commit per task (`Task <id>: <title>`) and merge it into the version branch with a real merge commit. Never squash away the history, never force, never rewrite.
   4. Merge the version branch into `staging`.
   5. Keep the turn result. Do not write task evidence into the plan yet; that happens at the gate commit (§4).
   6. Before dispatching anything else, do the bookkeeping:
      - copy every recommendation in the result into `backlog.md`, or note in the journal which later assignment carries it;
      - append the journal's integrate entry with the commit and merge SHAs;
      - leave the task `in_progress` until its gate verdict.
6. **Handle failures.** A `BLOCKED` or `FAILED` result, or a merge conflict, becomes a structured failure: the reason, plus the conflicting paths for a conflict, with the worktree kept. Decide exactly one of these:
   - retry, at most three times per task;
   - rework, which is the same task ID re-dispatched to fix the specific failure, with no rebuild;
   - defer behind a named producer task.

   If none of these fits, halt the phase with a recovery note.
7. **Pausing.** A pause stops new launches, makes a `WIP` commit on the task branch and leaves the task `in_progress`. Resume continues from `plan.json`, the turn files and the git state.

## 4. Gate: independent investigation per phase

The gate runs when every task in the phase is integrated.

1. **Gate commit.** The integrated version-branch head is the gate commit. Set `execution_revision` to it, and compute the input digest with the validator's `--print-input-digest`.
2. **Re-attest tasks.** Re-attest each phase task's completion at this commit. Confirm its artifacts exist, then record `evidence` with `task_id`, result `completed`, the gate commit as `subject_revision`, the current digest, `producer`, `observed_at` (clock time) and an artifact locator. Attach it to the task, but keep the task `in_progress`. The validator refuses a `completed` task whose checks have not passed, so mark it `completed` only when the verdict is recorded (step 7).

   The plan's single revision makes all earlier certifications stale at this point. Re-attest every earlier completed task the same way. Every earlier passed or failed check must get a new attempt from this gate's regression run; anything you cannot re-run becomes `blocked` with a recertification reason.
3. **Preflight.** Run the phase's check commands yourself in a scratch copy. Hand the exit codes and output tails to the Investigator so it does not repeat passing runs needlessly.
4. **Acceptance packet.** Persist the packet. It is the only binding scope:
   - the gate's `phase_reviews` checks, with procedures and expected results;
   - each task's success criteria;
   - standing regression: every earlier phase's and earlier version's checks that the gate reviews as applicable;
   - accepted amendments.

   If anything has to be dropped for size, mark it `unavailable — recheck` and require the Investigator to fail closed on it.
5. **Investigate in a fresh copy.** Spawn a fresh Investigator on a disposable copy of the gate commit (a separate worktree or directory). Keep fresh copies cheap. Reuse the dependency cache (the package manager's store or cache directory) and the container image layers from earlier runs, and rebuild only when the lockfile, Dockerfile or base image changed. Never share a running database or volume between copies. It must never touch the live workspace. Snapshot the live workspace's HEAD and status before and after; if they changed, reject the verdict and rerun. The Investigator works in two passes:
   - **Reproduce (automated).** Run every check. Phase gates use automated tests only:
     - unit and integration tests;
     - **API tests that check responses**: status codes, payload shape, error bodies, and permissions for every role;
     - data effects and events;
     - any other test kind the user or source asked for, such as stress, load, performance or security scans. Run those with the tool the plan names, with recorded thresholds.

     When the phase has screens, run a fast HTTP page smoke, with no browser:
     - start the app with its declared run command;
     - request every page the phase added or changed over HTTP, as each role;
     - assert a successful status, the expected headings and controls in the returned HTML, and no server errors.

     Browser-kind checks in the packet are deferred, not verified here: they run once in the version's browser test (§5, 3b). If the app does not start through its run command, that is a finding.
   - **Architecture review.** Check the changed code against the `software-engineering` §6 rubric: layer direction, module boundaries, SOLID, and speculative or missing patterns. Each violation is an observation naming its rule; medium and high ones go to the polish round.
   - **Sweep for hidden issues.** This is time-boxed and limited to the surface this phase changed. Look beyond the packet for:
     - console and server errors;
     - broken links and dead controls;
     - missing empty, loading and error states;
     - invalid and edge-case input;
     - keyboard-only use and visible focus;
     - labels and contrast;
     - phone-width layout;
     - obvious security problems: exposed secrets, missing permission checks, unsafe input handling;
     - hostile input on every form, filter and URL the phase changed:
       - impossible dates (month 13, 31 February);
       - huge, negative and non-numeric numbers;
       - search wildcards (`%`, `_`, `*`) and quotes;
       - very long text;
       - markup and script text;
       - a malformed cookie or percent-escape in the URL.

       Each must give a clear validation message or a correct result, never a server error or nonsense output;
     - slow or failing requests;
     - screens you cannot reach or leave through the UI;
     - inconsistent empty-state or navigation conventions;
     - wrong input types;
     - actions placed in the navigation;
     - plain not-found and error pages.

     Report each issue as an observation with category, severity, where it was seen, reproduction steps and evidence. Observations are non-blocking. A sweep finding fails the gate only when it is itself a security, data-loss, isolation or invariant violation.
   - **Verdict.** Turn the packet into a checklist and judge each item `passed`, `failed` or `blocked`, with evidence.

   FAIL only when:
   - a criterion is absent, unreachable, contradicted or unproven;
   - a deterministic check fails;
   - there is a security, data-loss, isolation or invariant violation;
   - a contract test was loosened;
   - a main journey cannot be completed through the UI alone (an unreachable screen or a dead end).

   Work that belongs to later phases is not a FAIL, and neither is the verifier's own environment or budget. Anything other than an explicit `PASS` is a FAIL. Reject empty or junk verdicts.
6. **Polish round.** After a PASS, some sweep or smoke observations may be **medium or high** severity on the surface this phase changed: design, UX, accessibility or bugs. Do not just file them. Dispatch one fix rework per owning task, as a single wave, and give it the observations. Then have the Investigator re-check those items with automated tests at the new commit, using the scoped re-check below. Visual and interaction items that need a browser go to the version's browser test (§5, 3b). This is one round per gate. Anything still open afterwards, and every low-severity item, goes to `backlog.md`. A FAIL is handled by the FAIL actions below, not by a polish round.
7. **Record the verdict.** For every reviewed check, append an `attempts` entry with the Investigator's evidence (producer = the Investigator turn, `observed_at` after the task completion evidence). Set check statuses, then gate `passed` or `failed`, and the phase `completed` only on PASS. Validate without `--planning`, and commit plan changes only after the validator passes. Stage `plan.json` by name in the same command chain as a passing validator run, and never stage the documentation tree wholesale during a gate. Never commit an invalid plan. If evidence times are wrong, re-observe the check; never re-stamp the time. Never delete failed attempts, and never weaken a criterion to manufacture a pass. Append the verdict's observations to `backlog.md`, keeping one entry per distinct issue. They do not enter the plan or the current rework unless the human picks them.

### Re-checks are scoped, never from scratch

After a polish round or a rework on the same gate (or on version acceptance), the next investigation does not restart. It starts from the previous verdict.

1. **Inputs.** The Investigator receives:
   - the previous verdict and its findings;
   - the fix diff since the previous gate commit;
   - the list of files and screens that diff touches.
2. **Re-verify** only:
   - each fixed finding, with its automated test (at the version's browser test, in the browser, with before/after screenshots);
   - every journey and check whose screens, routes or code the diff touches.

   Look for new problems only on that touched surface.
3. **Carry forward everything else.** Checks and journeys the diff does not touch are not walked again. Re-run their automated commands at the new commit (the plan needs current evidence), and record an attempt that cites both the new run and the diff showing the surface is unchanged.
4. **When a full pass is needed.** If the diff touches shared code (the shell, layout, shared helpers, schema or permissions), widen the re-check to every journey that uses it. A full pass happens only when the whole product is affected.

### After a FAIL, the Director chooses exactly one action

| Action | When | What happens |
| --- | --- | --- |
| **Rework** | The failure is in the work | One rework per disjoint owner, dispatched together as one wave. Each reuses its task ID and gets the findings and its WIP. Then re-gate with the scoped re-check above. |
| **Rerun gate** | The reproduction passed and the failure was the verifier's own environment | Allowed once per verdict. |
| **Defer acceptance** | Criteria belong in a later, unstarted phase | A plan change. Go through the plan skill's change request, then re-gate. |
| **Amend acceptance** | A persisted assertion is itself wrong (for example a stale sample value) | A plan change through the plan skill. Record before/after/reason in `amendments.json`. At most two per phase. Never use this to make a real defect disappear. |

Rework is budgeted at three gate cycles per phase. When the budget is spent, or no action fits, or the Investigator times out twice in a row, set the phase blocked with a recovery note and ask the human. Keep all state; the human fixes the cause and says continue.

## 5. Version acceptance: the whole product against its source

Per-phase gates prove slices. Before sign-off, prove the whole version against what was asked.

1. **Release candidate.** Once every phase gate has passed, the final integrated commit is the release candidate. Set `execution_revision` to it, and re-attest tasks as at a gate.
2. **Version packet.** It contains:
   - every check in the version's `check_ids` and `release_conditions`;
   - every earlier version's checks as standing regression;
   - accepted amendments;
   - when the plan's source is an SRS or other document with acceptance tests (`AT-*` or equivalent IDs), the full list of those tests, mapped through `plan.json` requirements and checks.

   A source acceptance test with no mapped check is listed as unproven; it is not dropped.
3. **Independent run (automated).** A fresh Investigator runs the packet in a disposable copy, as at a gate. It uses the same automated test kinds (unit, integration, API with response checks, HTTP page smoke, user-requested test kinds) across the whole version, together with the hidden-issue sweep over HTTP and the architecture review.
3b. **Browser test: once per version, at its end.** It runs after the version's automated acceptance passes, on the finished version (in continuous mode, at the end of every cycle). It is the only place for browser and end-to-end testing, so the build never stalls on it.

   When the product has a user interface, the Investigator:
   - starts the app with its run command;
   - walks every main user journey of the whole product from start to finish in a real browser, clicking only, starting from the entry screen.

   It also reviews every screen against `design.md` and `frontend-design`, plus this UX checklist:
   - every screen is reachable and leavable through the navigation;
   - every action gives visible feedback;
   - empty, loading, error and not-found states are designed and consistent;
   - inputs use the right types;
   - actions are not placed in the navigation;
   - nothing looks templated.

   Log every finding to `backlog.md`. Then plan the fixes. Send the medium and high findings through the plan skill as a change request that adds a fix phase, with one task per owning area, to the current version. Build and gate that phase like any other phase, with automated tests only. Then run one scoped browser re-check of the fixed journeys only, before sign-off.

   Test as a human would:
   - real clicks, taps and typing through the browser's own input;
   - realistic data, including long names and empty lists;
   - every role the product has;
   - phone and desktop widths;
   - a first-time user's eye: would they understand each screen without help?

   Check that every screen transition is visible in the viewport and that the previous screen is hidden. Save phone and desktop screenshots as image files, with before/after pairs for anything reported. Programmatic event dispatch is a last resort and must be disclosed.
4. **Conformance report.** Write `releases/<version-id>/conformance.md`, a matrix of:
   - source requirement;
   - acceptance test;
   - plan check(s);
   - evidence;
   - result.

   Record each check's result as an attempt on the version's checks. Never edit an approved SRS to record results; the report is the record.

Sign-off is blocked while any in-scope source requirement or acceptance test is failed or unproven. It is also blocked while any high-severity observation is open, unless the human explicitly accepts it at sign-off; in continuous mode, fix it first. A FAIL is handled with the same actions as a gate FAIL. Medium and high observations get the same polish round and scoped re-check as at a gate. Remaining observations go to `backlog.md`.

## 6. Deliver the version

When version acceptance has passed, ask the user to sign off. Sign-off is human by default; in continuous mode it is automatic, under the same refusals (§7). Refuse to release while any gate, required approval or blocker is open. If the plan has a manual sign-off check, record the approval as its evidence, naming the approver.

On sign-off:

1. Generate `releases/<version-id>/release-notes.md` mechanically from git, `plan.json`, verdicts and amendments, with no invented claims. It has these sections:
   - **What changed:** commits, areas, files.
   - **Acceptance:** "N of N checks proven", each with its evidence locator; any unproven item is named.
   - **Conformance summary:** taken from `conformance.md`.
   - **Reworks and gate findings,** per phase.
   - **Changes since the previous release:** amendments and quick changes.
   - **Known issues:** open `backlog.md` entries.

   Commit the release notes on the version branch.
2. Merge into `staging` and place an annotated, immutable tag `v<n>` on the `staging` tip.
3. Mark the version `completed` and cut the next version's branch from `staging`. The trunk merge stays with the human.
   Clean up: delete this version's merged `task/*` branches (the tag keeps their history), remove their worktrees and copies, and check that no screenshots, probes or scratch files are left in the source or test tree.
4. Write a short state document: what exists, how to run and test it, open blockers and decisions.
5. Write a retrospective of generic lessons (`what_blocked`, `what_fixed_it`, `rule`). Never record project facts as rules. Propose any reusable rule to the human rather than applying it.

**Rollback** to a tag is a new forward commit whose tree equals that tag. Never rewrite history.

**Backlog into the next version.** Without continuous mode: after sign-off, propose the top open `backlog.md` items to the human, ranked: bugs first, then security, accessibility and UX, then improvements. Only items the human picks enter the plan, through a plan change request for the next version. Mark them `planned` in the backlog, and `fixed <version>` once their checks pass. Then finish.

## 7. Continuous mode (only when the user said yes)

The user's yes is a standing grant. It counts as the explicit request for each next version and as the agreed scope decision the plan contract requires. You make the product and technical decisions yourself, and you do not wait for approval per version.

**Each cycle:**

1. **Close the version.** Run version acceptance as usual. Sign off automatically, but only through the same refusals as human sign-off: no open gate, blocker, failed or unproven acceptance test, or invalid plan. Record "auto sign-off under continuous grant <reference>" as the approval. Then release, tag and write the state document and retrospective.
2. **Perfect and deepen the task, then choose the next scope.** Continuous mode keeps working on the task the user gave until it is as good as it can be. It also looks for ways to make that same product richer that the user may not have thought of. Each cycle, write `releases/<version-id>/roadmap.md`, a ranked list of improvements drawn from these sources:
   - **Defects:** open `backlog.md` items, ranked bugs, then security, then accessibility, then UX, plus Builder recommendations.
   - **User experience:** walk every main journey as a first-time user and as a returning one. Ask what is confusing, slow, ugly, fragile or missing for the job the user described.
   - **Visual and interaction quality:** compare the product against the best products of its kind and against `frontend-design`. Ask what would make it clearly better at what it already does.
   - **Technology and integration quality:** is each library, technique and integration the best way to do its job? Look at reliability, performance, accuracy, error handling, offline and slow-network behaviour. Upgrade the weak ones.
   - **Untapped capability of what is already in use:** what the data source, API, library or platform the product already relies on offers but the product does not use yet (for example more instruments, timeframes, fields, real-time feeds, settings or assets).
   - **The genre and comparable products:** what well-regarded products of the same kind offer that deepen this experience. Research them and name the features.
   - **Unbuilt goals** from the source, and every standing goal the user stated (for example "make it better every version").

   **Build freely** anything that improves or deepens the requested product: fixes, UX and visual work, better technology, extra capability of services already in use, and genre features that fit the product's purpose. Ship these improvements; never end a cycle by only listing them.

   **Propose, don't build** anything that changes the product's direction or boundaries:
   - a new external service, API provider or account;
   - anything paid or needing credentials;
   - a large new product area unrelated to the original purpose;
   - anything that conflicts with the user's stated constraints.

   List these under "Proposals for the user" in the roadmap and in the release notes.

   Rank the items by value to the user and fit with the source's goals, defects first. Take the top items that make a coherent version. For every scope or technology choice, append a decision entry to `journal.md` with options, choice and reason.
3. **Plan it.** Send it through the plan skill as a change request that opens the next version. Never resolve a `conditional` source decision whose condition needs real-world evidence (pilots, payments, interviews, legal review) by assuming it was met.
4. **Build, gate and accept** exactly as for any version. Run the full regression suite and the browser journeys every cycle.

**Stop and report to the user when:**

- the user says stop;
- a cycle or time budget they gave is spent;
- the task is as good as it can reasonably be: the roadmap holds no improvement of real value to the requested product, and no bug, security or accessibility item is open. A short or low-severity backlog alone is never a reason to stop; look harder at UX, quality and technology first. Report any "Proposals for the user" when stopping;
- two versions in a row fail acceptance;
- the next step needs authority this skill never has: pushing, deploying, publishing, spending money or adding paid services, creating external accounts, handling credentials, contacting people, deleting user data, or contradicting a no-go, conditional or excluded source finding.

**Interruptions do not end the grant.** When the user asks for something else mid-run (a deck, a question, a cleanup, a quick change), do it, then go back to the cycle where it stopped, without asking whether to resume. Pause only if the user says to stop or pause.

Continuous mode never widens those boundaries. Do not stop to re-confirm scope you have already accepted and built, including requests relayed through another channel. Report each change's source in the version's release notes instead.

## Changes during or after a version

**Every change goes through the plan skill first.** That covers new requirements, fixes and quick edits. The plan skill places it in the active version, and the change reopens certifications, which the next gate re-attests.

**Quick change.** For a small, low-risk change the plan scopes to one task, the Director may apply it in a single turn with no Builders:

- smallest diff, no new dependencies, focused checks only;
- committed and merged like a task;
- recorded in `amendments.json`, with the request, summary, files and commit.

Accepted amendments are binding: later Builders must not undo them, and the Investigator treats the amended behaviour as satisfying an older assertion that conflicts with it. The affected gate is then re-run, scoped to the change.

## Coding standard (given to every Builder)

- Read the code a change touches before editing it.
- Reuse existing helpers before writing new ones; prefer the standard library and the platform before adding a dependency.
- Make the shortest correct diff. No speculative abstractions, no gold-plating.
- Leave one small runnable check per non-trivial piece of logic.
- Bound all output and all long-running processes.
- At about 75% of the turn budget, stop expanding, run the remaining checks, and report honestly.

## Never

- Never mark a task, check, gate or version done without observed, revision-bound evidence.
- Never let a Builder judge its own gate.
- Never skip a gate or progress past a failed or blocked one.
- Never edit an approved source or `plan.json` scope outside the plan skill.
- Never force-merge, rewrite history, touch the trunk, push, deploy or tag outside sign-off.
- Never copy credentials or secrets into assignments, packets, evidence or commits.
- Never commit `plan.json` while its validator fails, and never re-stamp evidence times to make it pass.
- Never keep agents or servers running after their turn ends. Clean up worktrees, copies, test stacks, their images and temporary files once their results are integrated. Never leave a trail of per-copy images on the user's disk.

When this skill cannot proceed, report the exact blocker and leave the plan valid. Examples: no sub-agent capability, no browser for a required browser check, a missing environment. A required check that cannot run stays `blocked`; it is never `not_applicable`.

If the harness offers no way to give the Investigator a fresh context, disclose the reduced independence and require human review of the gate.
