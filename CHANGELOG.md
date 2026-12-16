# Changelog

## 0.11.0-draft — new skill: device-simulation

Cause: a CFD workflow project produced a proven, generic workflow for simulating real physical devices with free tools. It is now part of the plugin.

- `device-simulation` simulates real physical and fluid devices (pipes, nozzles, valves, pumps, tanks, mixers, fasteners, frames). It checks and installs the tools, then uses:
  - FreeCAD for the real 3D product from standard parts, with Spec properties on every part, a clash check, BOM, drawings and a design review;
  - OpenFOAM 13 in a Multipass Ubuntu VM for CFD;
  - a stdlib Python physics model calibrated against the CFD, with honest prediction tests;
  - ParaView for a live simulator with sliders, draggable controls, charts and tables, and a CFD viewer.
- The router sends requests to simulate, design or size a physical or fluid device, build a 3D CAD model from real parts, run or visualise CFD, use FreeCAD, ParaView or OpenFOAM, or test "what if" operating variables to `device-simulation`. It is registered in the skill registry and needs no `plan` or `development`.
- The skill's files are pinned by SHA-256 in the package check.

## 0.10.21-draft — the shared image tag covers everything the image contains

Cause: the 0.10.19 rule tagged the shared app image by a hash of only the lockfile, Dockerfile and base image. In the HDD build the image bakes in the compiled app, so code changes kept the same tag and tests would have run stale code. The Director caught it in review.

- The tag hashes everything the image contains: the whole build context when the code is baked in, or only the lockfile, Dockerfile and base image when the image holds dependencies and the code is mounted at run time.
- A previous tag is deleted only when no container still uses it.

## 0.10.20-draft — reuse images already on the machine

Cause: an agent pulled `postgres:16-alpine` although `postgres:16` was already on the machine. Each extra variant costs disk and download time.

- Before choosing a base or service image, the infrastructure task lists the local images and uses a suitable one that is already present, with its exact name and tag. It pulls a new image only when none fits the stack's version or feature needs, and records why in the journal. Every task and copy uses the same image names.

## 0.10.19-draft — one reusable image; clean up stacks, images and temp files

Cause: the HDD and world-weather builds left about 49 per-copy images (1.7–4 GB each) and over 50 GB of build cache. The Mac's disk filled to 3 GB free. Every Builder and Investigator copy built its own image, and nothing removed them.

- One app image per project, built once and tagged with a hash of the lockfile, Dockerfile and base image. Every Builder and Investigator stack reuses it. A new tag is built only when the hash changes, and the previous tag is deleted.
- After every task integration and gate, each finished stack is brought down with its containers, volumes and locally built images, and its worktree, copy and temporary files are deleted.
- At each release, the version's test images and stacks are removed, keeping the shared image and the live stack, and this project's dangling images and old build cache are pruned.
- Only resources with this project's name prefix are ever removed. Other projects and the user's live data are never touched.

## 0.10.18-draft — browser testing only at the end of each version; faster checks

Cause: the HDD build took about 50 minutes per task. Every Builder ran browser end-to-end tests and took screenshots. The Director re-ran the full suite, and the gate ran it again in a fresh copy, with a fresh dependency install and image build each time.

- **No browser work during the build.** Builders run unit, integration and API tests only, and take no screenshots. Phase gates use a fast HTTP page smoke (no browser) and defer browser-kind checks.
- **One browser test per version, at its end,** after automated acceptance. Its medium and high findings become a fix phase, planned through the plan skill with one task per owning area. That phase is built and gated with automated tests, then gets one scoped browser re-check of the fixed journeys.
- **The Director verifies cheaply:** it reads the Builder's recorded results and re-runs only lint, type checks and unit tests. The gate runs everything once.
- **Fresh copies reuse caches:** the dependency store and container image layers, rebuilding only when the lockfile, Dockerfile or base image changed. A running database or volume is never shared.

## 0.10.17-draft — a narrower high-risk list, so features default to balanced

Cause: in the HDD build, every Builder ran on the strongest tier: T-SHELL, T-AUTH, T-RULES, and the curation screens. The high-risk list included "schema or migrations" and "persistence or possible data loss", which match almost any feature that saves data, so the balanced default never applied.

- High-risk now covers changing or migrating existing data or the shared schema foundation, and deleting or irreversibly transforming stored data. A feature that adds its own tables or fields is ordinary work.
- For every Builder sent to the strongest tier, the dispatch entry must name the exact high-risk item it touches. If none can be named, it goes to balanced.

## 0.10.16-draft — Codex can install the companion skills

Cause: in the Codex app, Koevine showed only its own seven skills. Codex does not install plugin `dependencies`, so frontend-design, the backend-development architecture skills and ponytail were missing.

- The Codex catalog (`.agents/plugins/marketplace.json`) now lists the three companions next to `koevine`. Each is sourced from its official repository at `main`, with a subdirectory path where the plugin lives inside a larger repository.
- The README's Codex install adds all four plugins. In the app, enable each one in the Koevine marketplace.
- The package check pins the companion entries to the same three plugins the Claude manifest depends on.
- Verified with Codex CLI 0.153.4 in an isolated home: all three companions install from URL sources, and their 16 skills list as `frontend-design:*`, `backend-development:*` and `ponytail:*`.

## 0.10.15-draft — "ready for SRS" signal; expectation versus evidence

Cause: in the 17-cycle HDD research test, the recommendation was settled by cycle 7, but nothing told the owner. Cycles 8–17 cost about three hours for diminishing returns. The owner had pictured a bore-tracking web and mobile app; the evidence led to a closeout service, and the report never set the two side by side.

- Continuous research says "Ready for SRS" once, when the recommendation has held for three cycles and only maintenance or real-world questions remain. It gives a short summary, then continues at a lighter pace until the user stops it.
- Every report with a stated or implied user expectation has an "Expectation versus evidence" section: where they match, where they differ and why, what would make the expectation work, and whether it is a viable alternative or a later phase.

## 0.10.14-draft — continuous research widens to an idea portfolio

Cause: in the HDD research, cycle 4's challenge concluded that "desk research should stop here" because every open question on the one concept needed interviews or paid tests. Continuous research is meant to find software ideas in a domain, and it had no rule for what to do when one idea reaches its desk limit.

- When the current concept's remaining questions all need the real world, they are listed under "Needs you" in the report, with the exact step and the evidence it would settle, and research widens to other product ideas in the same domain.
- `research/ideas.md` keeps a ranked list of distinct products, each with buyer, problem, delivery form, evidence strength, strongest objection and status. Each cycle researches the most promising open idea.
- On stop, the report recommends the best idea for the SRS and names the runners-up.

## 0.10.13-draft — each research cycle lands in the main project folder

Cause: the HDD research ran in a desktop-app worktree, so after cycle 1 the owner found no documents in the project folder. The report existed only on the worktree's branch.

- At the end of every cycle, research done in a separate worktree or branch is merged into the project's main branch: in the main checkout, as a fast-forward or normal merge, never forced. It then checks that the files appear there. If uncommitted changes in the main checkout would conflict, they are left alone and the user is told where the files are.

## 0.10.12-draft — research names target segments, example companies and channels

Cause: the HDD research sized the market (census firm counts) but never said who to sell to. The skill mentioned prospects only for presentations. The owner wants every research to show the target companies, their needs and how to reach them, in general terms, ahead of a separate client-finding skill.

- Every discovery report has a target market section with:
  - priority segments, each with an ideal-customer profile (size, work type, region, buyer and decision-maker roles, needs, budget source, buying triggers);
  - about 5–15 real, dated, source-linked example companies per segment, at company level only;
  - realistic channels, partners and the first offer that would get a meeting.
- Prospects are marked as hypotheses, not qualified buyers.

## 0.10.11-draft — feature benchmark, visible research cycles, checked fast-tier output

Cause: in the HDD research test, the competitor work listed apps but did not benchmark features or name what is missing. The owner could not see per cycle what was covered or what changed. The fast-tier app-store sweep returned off-topic entries and relative dates ("2 days ago").

- Feature benchmark: a feature-by-feature matrix of the strongest alternatives against the workflow, showing table stakes, differentiators, white space and poorly served features. It benchmarks price, platforms, offline support, integrations, setup, ratings and update frequency, turns gaps into candidate features, and goes into the report.
- Continuous research shows progress: `research/coverage.md` (topic, depth, sources, last cycle, open questions), a "What's new" summary at the top of the report, and a commit plus a `research-r<n>` tag every cycle.
- The lead checks fast-tier results before use: off-topic entries are dropped, and dates are absolute, with the date checked.

## 0.10.10-draft — research always opens with a question round

Cause: in the HDD research test, discovery asked nothing. The prompt said "keep researching until I tell you to stop", so it skipped the run-mode question, and it adopted its own assumptions (such as US first) instead of asking. Development always asks before it starts; research should too.

- Discovery always opens with one round of questions before any research, using the harness's question tool if it has one. The round asks up to three material questions (such as geography, target customer, focus areas), offering the reversible assumptions as suggested answers. It always asks the run mode (keep going until told to stop, or one complete pass), even when the request hints at the answer. The answers are recorded in the research log.

## 0.10.9-draft — research runs as a parallel team with model tiers

Cause: discovery allowed parallel routes only reluctantly and chose no models, so one agent worked through every aspect of a broad topic in sequence. The owner wants research to work like development: several agents on different aspects, each on a model suited to its work.

- When the harness can spawn sub-agents, the lead splits the research into independent aspects and gives each one a read-only sub-agent running in parallel. Aspects include workflow, users, competitors (including the app stores and equipment makers' software), regulations, economics, technology and the delivery form. Each sub-agent writes `research/notes/<aspect>.md`; the lead reconciles them and writes the report, and one more independent agent challenges the recommendation. The team grows with the topic's complexity.
- Every agent gets an explicit tier from the harness's own model ranking, never a hard-coded name: strongest for the synthesis, the challenge and economics; balanced for aspect research; fast for bulk listing and price collection. Each choice is logged in `research/research-log.md`.
- In continuous research, each cycle's gap questions go to a fresh parallel team.

## 0.10.8-draft — research picks the delivery form; continuous research

Cause: before a field-industry research test, a review found two gaps. Discovery never asked whether the product should be web, mobile or both, and never inspected App Store or Google Play competitors. It also had no "keep researching until I stop you" mode: it stopped at its budget.

- Product discovery decides the delivery form from the evidence: where the work happens, field conditions, the device capabilities needed and the users of each part. It compares mobile (iOS/Android), web, installable web, desktop, integration and combinations, and names the recommended mix and what would change it.
- Competition includes App Store and Google Play apps and software bundled with the users' equipment, recorded as dated public evidence.
- Continuous research: the user is asked once at the start. A yes keeps one living report with dated revisions and `research/research-log.md`, picks each cycle's questions from the gaps, periodically challenges its own conclusions, and stops only on the user's word, a spent budget or a boundary. On stop it delivers the consolidated report; the SRS follows only on request.

## 0.10.7-draft — leaner model tiers, uninterrupted continuous mode, clean workspace

Cause: in the Market War test, 48 of 57 sub-agents (84%) ran on the strongest tier, because every rework went there and ordinary tasks were routed up. After the user interjected a side request, continuous mode went idle and asked whether to resume. Builder screenshots (42 files, 3.9 MB) collected in the test tree, and 27 merged task branches were kept until the user asked for a cleanup.

- Builders default to the balanced tier unless the task is on the high-risk list. A rework moves up one tier, and the second rework goes to the strongest. If most Builders in a version ran on the strongest tier, the retrospective justifies each one or the routing is corrected.
- Continuous mode: after an interjected user request, it returns to the cycle without asking. It pauses only when the user says stop or pause.
- Builder screenshots are saved under `turns/<task-id>/`, never in the source or test tree. Each release deletes its merged `task/*` branches (the tag keeps their history) and checks that no screenshots, probes or scratch files are left in the code tree.

## 0.10.6-draft — Codex metadata for every skill

- Codex and other `.agents` hosts: every skill now ships `agents/openai.yaml` UI metadata. Before this, only `koevine` and `technical-document` had it, and the router's description predated development. Verified with Codex CLI 0.153.4 in an isolated home: all seven skills install and list with display names.
- Version bumped so Claude Code and Codex fetch the update. Both hosts cache plugins by version.

## 0.10.5-draft — one stable live port

Cause: in the Market War test only temporary Builder and Investigator stacks ever ran, each on its own port, so the app the user saw changed port every version.

- The run contract chooses one user-facing live port the first time the app runs (the default, or the first free port above it), records it in `run.md` and reuses it for every version.
- After each release the live instance restarts on that port, replacing the previous version.
- Test stacks never take the live port. The live port changes only if it becomes unavailable, and the user is told.

## 0.10.4-draft — continuous mode: perfect and deepen, propose direction changes

Owner decision: merge 0.10.2 and 0.10.3. The 0.10.2 sources produced valuable ideas nobody had asked for (a live trade feed, headquarters, naval units, more markets), and 0.10.3 kept the focus on perfecting the given task.

- The roadmap uses every source: defects, UX, visual quality, technology and integration quality, untapped capability of services already in use, genre and comparable products, and goals.
- **Build freely** whatever improves or deepens the requested product, including extra capability of services already in use and genre features that fit its purpose.
- **Propose, don't build** direction changes: new external services or providers, accounts, anything paid or needing credentials, unrelated product areas, and conflicts with the user's constraints.
- The 0.10.3 stop rule is kept: stop only when the task is as good as it can reasonably be.

## 0.10.3-draft — continuous mode perfects the task instead of widening it

Owner direction: continuous improvement means working on the given task until it is as good as it can be. It looks at the system and finds better technology, better integration, a better UI and a better user experience. It must not pull in new data sources or scope the user did not ask for.

- The roadmap sources are now:
  - defects;
  - the first-time and returning user experience;
  - visual and interaction quality against the best products of the kind and `frontend-design`;
  - technology and integration quality;
  - unbuilt source goals and standing user goals.
- The 0.10.2 "unused data/platform capability" and "genre features" sources are removed. New data sources, APIs, integrations, accounts and major new feature areas are listed as "Proposals for the user" instead of being built.
- Stop rule: stop when the task is as good as it can reasonably be. A low-severity backlog alone is still not a stop reason.

## 0.10.2-draft — continuous mode builds a roadmap instead of stopping

Cause: in the Market War test, continuous mode stopped after V4. Its backlog held only low-severity items and it wanted to re-confirm relayed scope, although the user had asked for the UI to get better with every revision. It listed ideas instead of building them and missed obvious gaps: data the API already offered (more symbols and timeframes) and genre staples.

- Each cycle writes a ranked `roadmap.md` from five sources:
  - defects;
  - unused capability of the data or platform already in use;
  - genre and comparable-product research;
  - a whole-product review;
  - unbuilt source goals and standing user goals.

  It ships the top items rather than suggesting them.
- "Nothing worthwhile left" no longer applies when the user set a standing improvement goal; a low-severity backlog is not a stop reason.
- Already-accepted scope (including relayed requests) is not re-confirmed; its source is reported in the release notes.

## 0.10.1-draft — ponytail as a dependency

- The vendored `ponytail` copy is removed. `ponytail@ponytail` (DietrichGebert/ponytail, MIT) is now the third plugin dependency, added to the cross-marketplace allowlist, so it installs and updates from upstream. Its plugin also brings its own session hooks.
- Other harnesses fetch its `SKILL.md` from the official repository, as with the other companions.

## 0.10.0-draft — external design and architecture dependencies, automated gates, containers, mandatory MVC + OOP

Cause: owner review after the software-house test. The in-house design skill was not good enough; the browser investigation was the slowest step; development should use containers when available; code must follow MVC with OOP and proper design patterns.

**Dependencies**
- `product-design` is removed. Visual design now comes from Anthropic's `frontend-design`, and architecture patterns from `backend-development` (wshobson/agents, MIT). Both are declared as plugin `dependencies`, with the cross-marketplace allowlist, and install and update automatically on Claude Code. Other harnesses fetch the latest `SKILL.md` from those official sources at run time, and only from there.

**New skill**
- `software-engineering` (original): mandatory MVC + OOP on backend and frontend, with the frontend mapping (views = components, models = state/domain/API clients, controllers = hooks/handlers). It also covers independent feature modules with public entry points and a shared core, the deletion test, a SOLID checklist, a "problem → pattern → not when" table and a review rubric.

**`development`**
- Phase gates and version acceptance are automated only: unit, integration, API tests with response checks, automated UI smoke, the architecture review, and any test kind the user asked for (stress, load, performance).
- One final human-like browser user test runs after all authorized versions (and at the end of each continuous cycle), then findings → backlog → polish round → scoped re-check.
- Containerized development when Docker or Podman works: compose stacks, unique project names and ports, and teardown. Native development is the fallback.
- The foundations step builds the MVC layout and shared core, and `design.md` with a `frontend-design` visual direction.

**`plan`**
- Checks are planned for every user-requested test kind, with thresholds.
- The browser user test belongs to the last version's checks.

## 0.9.7-draft — fast phase gates, human user test at release

Cause: human-like browser investigation at every phase gate was the slowest step.

- **Phase gates are automated.** They run unit, integration, API, permission and hostile-input checks, plus an automated UI smoke for changed pages (renders for each role, with no server or console errors) and a review of the screenshots Builders attached. Browser-kind checks are verified at that level.
- **Version acceptance is the human user test:** a real-browser, click-only walk of every journey as every role at phone and desktop width, the product-design review and the hidden-issue sweep. Its polish round and scoped re-checks fix what it finds. This re-attests the browser checks.
- Screen-task Builders attach phone and desktop screenshots of the screens they changed.

## 0.9.6-draft — distinctive visual direction; V1 audit fixes

Cause: the software-house V1 was usable but visually generic: a system font, a default blue on grey, and identical white cards. The V1 audit also found recurring edge-case bugs and auth gaps.

**`product-design`**
- New visual-direction step in the design brief, vendoring Anthropic's frontend-design skill unchanged (Apache-2.0, pinned commit, license kept) as `references/visual-direction.md`. It asks for a two-pass design plan grounded in the product's subject: palette, deliberate typefaces, layout, principles and one memorable element. The plan is reviewed against known AI-default looks before tokens are set.
- The design review reports a templated, default-looking interface as a medium finding.

**`development`**
- Hostile-input sweep at every gate: impossible dates, huge, negative and non-numeric numbers, wildcards, long text, markup, malformed cookies and URLs.
- Auth checklist for high-risk account tasks: no default credentials outside an explicit demo mode, sign-in throttling, session revocation on password or role change, a slow salted hash.
- The run contract listens on localhost by default.
- `in_progress` only when all dependencies are completed, which fixes the validator conflict.
- `plan.json` is staged by name only after a passing validator run.
- A mid-project visual change becomes a shell restyle task at the start of the next version via a change request.

## 0.9.5-draft — scoped re-checks after fixes

- After a polish round or rework, the investigation continues from the previous verdict instead of restarting:
  - only the fixed findings and the surface the fix diff touches are re-walked in the browser, with before/after screenshots;
  - untouched checks are carried forward by re-running their automated commands at the new commit and citing the diff;
  - the check widens to every dependent journey only when shared code changed.
- Version acceptance explicitly gets the same polish round and scoped re-check as phase gates.

## 0.9.4-draft — automatic model classification

- The Director classifies the harness's assignable models into strongest, balanced and fast tiers automatically, at the start of development and of every version. The evidence is the harness's descriptions, capability, cost or speed labels, version and release order, and which model the harness presents as most capable. New models are therefore used without editing the skill.
- An available model is never left unused because its rank is uncertain: it is placed by the best evidence, and the newest model of the most capable line is preferred for the strongest tier.

## 0.9.3-draft — model tiers are provider-neutral

- `development` no longer names any vendor's models. The skills run under Claude Code, Codex, Grok and Gemini harnesses, so the Director discovers the models its harness can assign. It ranks them into the strongest, balanced and fast tiers, records the mapping in the journal, and maps a missing tier to the nearest available model.

## 0.9.2-draft — explicit model tiers per agent

Cause: the software-house test ran every agent on the strongest model, because "other tasks may use a lighter setting" was optional and agents inherited the lead's model.

- `development` now requires an explicit tier for every agent:
  - **strongest**: the Director, Investigators, high-risk tasks, reworks and retried tasks;
  - **balanced**: ordinary feature Builders;
  - **fast**: docs, seed data, config, mechanical edits.
- Each choice and its reason are journaled, and a failed lower-tier attempt escalates to the strongest tier.
- The assignment header carries the tier.

## 0.9.1-draft — human-like browser testing with a fix round; more parallel planning

Cause: the software-house test showed several gaps.
- Gates filed real UX and design defects to the backlog without fixing them.
- One investigator used scripted clicks.
- The plan split independent modules into separate phases, which serialized them.
- Parallel builders solved the same concern differently (search escaping).
- Builder recommendations and journal integration entries were repeatedly skipped.

Changes:
- `development` gate design review: test as a human would. That means real clicks, taps and typing, realistic data, every role, phone and desktop, and a first-time user's eye. Scripted input is disclosed. Before/after screenshots are saved.
- New gate **polish round**: medium- and high-severity design, UX, accessibility and bug observations get one fix rework and a browser re-check before the verdict is recorded. Low ones go to the backlog.
- The shell/contract task provides shared helpers for cross-cutting concerns, and Builders reuse them.
- An explicit integration bookkeeping step: recommendations go to the backlog, a journal entry is written, and the task stays in progress.
- `plan`: tasks that depend only on the same producers share a phase so they can run in parallel. No phases added merely to order independent work.

## 0.9.0-draft — product design and coding standard as development dependencies; audit fixes

Cause: the first end-to-end test produced a working app with a poor user experience. Navigation had dead ends, there were no icons, a free-text quantity field, CSV handled as a nav item, a bare 404 page and paste-only import. Because no skill taught UX, the "minimal code" stack rules were applied to the interface.

**New skills**
- `product-design`: a design brief (`design.md`: users, information architecture and navigation model, tokens, icon set, components) and build rules for navigation, feedback and toasts, empty, error and not-found states, input types, upload versus paste, actions versus navigation, visual quality, microcopy and accessibility. It ends with a click-only design-review procedure and severities. It vendors unchanged MIT sources with their licenses and pinned commits: the Vercel Labs Web Interface Guidelines, and the UI UX Pro Max quick reference and pro rules.
- `ponytail`: vendored unchanged from ponytail 4.10.0 (MIT, Dietrich Gebert) as the coding standard.

**`development` changes**
- `plan`, `ponytail` and `product-design` are required dependencies. Minimal code never means minimal UX.
- A design foundation step: the first UI task owns the shell (navigation, tokens, feedback, not-found and error pages).
- Design review at every gate and at version acceptance. Journeys are walked by clicking only. An unreachable screen or dead end in a main journey is a FAIL.

**Audit fixes in `development`**
- Tasks are marked completed only after the verdict, since the validator refuses earlier completion.
- Timestamps come from the system clock and are never estimated.
- The plan is never committed while its validator fails, and evidence times are never re-stamped.
- Shared registration points are made conflict-free so tasks can run in parallel, and the reason is journaled whenever eligible tasks are serialized.
- Builder recommendations go to the backlog.
- Screenshots are saved as image files when the browser tool can.
- Tasks are set to `in_progress` on dispatch.
- Sign-off is blocked by an open high-severity observation unless the human accepts it.

**Registry and integrity**
- The registry lists 7 capabilities; development depends on `plan`, `ponytail` and `product-design`.
- The integrity record pins all 12 added files.

**Companion fixes (each edit recorded reversibly in `tests/development-integrity.json`)**
- `presentation`: render the deck in a real browser at desktop and phone widths. When local files are blocked, serve the folder through the host's preview mechanism or a localhost-only temporary server. Visuals are "unverified" only when no browser exists at all.
- `product-discovery` `handoff.md`: keep all nine appendices as separately headed sections in order, even when short. Detail may live in linked supporting files.

## 0.8.2-draft — development: opt-in continuous mode

- Before building, `development` asks once whether to keep improving the product after each release without per-version approval. The answer is recorded in the journal and the authorization scope.
- Continuous mode (§7) runs a cycle per version:
  - automatic sign-off under the same refusals as human sign-off;
  - next scope chosen from evidence (backlog ranked bugs → security → accessibility → UX, Builder recommendations, a whole-product browser review, unbuilt source goals);
  - every decision recorded in the journal;
  - each version planned through the plan skill as a change request.
- Continuous mode stops when the user says stop, when a given budget is spent, when nothing worthwhile is left, after two failed acceptances in a row, or when a step needs authority the skill never has (push, deploy, spend, accounts, credentials, contacting people, deleting data, overriding no-go/conditional findings).

## 0.8.1-draft — development: run contract, risk routing, journal, observations, version conformance

- `development` gains:
  - a required run contract (one start command on `PORT`; gates start the app only through it);
  - one explicit high-risk list that routes tasks, reworks, the Director and the Investigator to the strongest model and highest effort;
  - an append-only Director `journal.md` for resuming;
  - a time-boxed hidden-issue sweep at every gate, with non-blocking `observations` kept in `backlog.md`;
  - a whole-version acceptance run against every source acceptance test, producing `conformance.md`, which blocks sign-off while anything is unproven;
  - release notes with fixed sections (acceptance proven, conformance, known issues);
  - backlog items entering the next version only through a plan change request that the human picks.
- `plan` adds one guidance sentence: map every in-scope source acceptance test to a plan check, list them in the version's `check_ids`, and map each declared nonfunctional coverage area to a check or a reason. The schema and validator are unchanged.
- Integrity: `tests/development-integrity.json` now also reverses the plan edit and pins the updated `development` files.

## 0.8.0-draft — development skill

- Add `development`: a Director executes one authorized version of the validated `plan.json`, dispatching one builder sub-agent per task in isolated checkouts with owned paths, integrating each task as its own commit, and closing every phase through an independent investigator that verifies a persisted acceptance packet (including browser/end-to-end checks) in a disposable copy and returns a binding PASS/FAIL. Versions end at human sign-off with a tag, release notes, a state document and a retrospective. Turn, packet, verdict and amendment formats live in `development/references/turn-contracts.md`.
- Register it in the router and registry; replace the "no development skill" stop rule with plan-first then `development`. Planning-first, change-request reconciliation and the plan schema/validator are unchanged.
- Add `tests/development-integrity.json` as the new top of the reversible integrity chain and pin the added skill files. Product discovery, technical document, presentation and plan bytes are unchanged.
- No hooks, runtime enforcement, schema change or executable orchestration added; the skill is instruction-level. See [validation](docs/development-validation.md).

## 0.7.3-draft — change-request planning

- Route every development change through planning and integrate bounded changes into the identified active delivery version; preserve authoritative plan identity, stable IDs, original sources and history.
- Separate source/plan revisions from delivery versions, resolve ambiguous targets/conflicting scope, and reopen stale certifications without relabeling evidence or erasing historical completion.
- Clarify execution-tracking validation for revisions. Schema, validator and historical integrity records remain unchanged; successor checks recover exact 0.7.2 baseline bytes.
- No development skill, hooks or runtime enforcement added. See [validation and limitations](docs/change-request-validation.md).

## 0.7.2-draft — workflow evidence and persistent artifacts

- Require actual producer completion and a source-bound validated plan before downstream implementation, including small projects. Clarify unsupported commercial-discovery and missing-development boundaries; generic coding tools cannot substitute for a development skill.
- Save all skill outputs under a shared documentation root (default `docs/koevine/`), with application code separate. Preserve independently usable skills, portable bindings and optional SRS scope.
- Preserve historical source hashes and verify the five scoped entrypoint revisions through reversible normalization. No plan schema, validator, discovery reference or presentation content/style changes.
- Instruction-level gates do not guarantee model compliance. See [the revision validation record](docs/workflow-gate-validation.md) for checks actually run and outstanding host/runtime testing.


## 0.7.1-draft — 2026-10-02: command-name simplification

Cause: the user requested shorter workflow names and explicitly authorized this revision before the bakery demo finishes.

- Rename technical-srs → technical-document, development-planning → plan, idea-presentation → presentation. Keep product-discovery and koevine, plugin/marketplace identities and all workflow behavior.
- Coordinate directory/frontmatter names, Technical Document UI metadata, router registry, package version and current commands. Remove the optional technical bare-command default prompt and the now-false presentation historical-name compatibility sentence.
- Preserve the old 26-file baseline; add exact pre-rename hashes and reversible path/name mapping. Preserve planner schema URN and all code/schema/example/asset bytes.
- Document safe native/plain migration, generic-name collisions and Claude `/koevine:plan` versus built-in `/plan`. No compatibility copies, new development skill, presentation refinement or global install.
- Retest static integrity and isolated Codex/Claude old-to-new local install/inventory/update/removal. No model invocation, private Git transport, remote upgrade or npx runtime claim. Draft PR awaits parent review; no merge or branch cleanup.

## 0.7.0-draft — 2026-10-02

- Add Koevine as an intent/input router and extensible four-capability registry. It selects only requested deliverables; combined requests use relevant stages without imposing a full pipeline.
- Make formal SRS optional for planning: bind exact SRS, project brief, requirements or rough-plan input; preserve proposed versus user-supplied details and completion-evidence integrity.
- Keep specification generation explicit-request-only. Development must invoke planning first, including suitable existing-plan review/reuse; no development skill is fabricated in this bundle.
- Package one private skills-only plugin for Codex and Claude Code, with native root catalogs and optional maintained npx route. Keep all five canonical skill directories, no copied mirrors or setup hooks.
- Add reproducible isolated package/install/discovery/lifecycle tests and practical install/update/removal documentation. No public npm/PyPI publication or global user installation.
- Preserve research, presentation and technical-SRS files; presentation refinement remains frozen. User separately authorized this reviewed branch merge to main and branch cleanup.

## 0.6.0-draft — 2026-10-02

- Add a narrow manual semantic-prerequisite audit after an offline CLI plan exposed three cycles hidden in task/decision/gate prose despite a valid explicit dependency DAG.
- Distinguish preliminary probe permissions from final evidence-based choices, exploratory prototypes from selected production implementation, and readiness preparation from its own gate certification.
- Schema, validator and other skills remain unchanged. Source-specific SRS corrections do not automatically become generic skill revisions.
- Record motivating artifact corrections and a separate fresh atlas-planning evaluation with honest scope limits.

## 0.5.0-draft — 2026-10-02

- Refine planning guidance after a real generated plan duplicated substantial SRS text and assigned early gates acceptance checks needing later implementation.
- Require concise source-bound summaries with actionable task criteria, portable exact-revision source routes, feasible intermediate checks retaining full later acceptance, and change-specific regression selection.
- Leave schema, validator and other three skill folders unchanged. Presentation remains frozen.
- Record corrected output review and fresh forward-test results separately; no application test execution or readiness is inferred.

## 0.4.0-draft — 2026-10-02

- Respond to paragraph-heavy SRS output feedback with a researched structured template, stable IDs, explicit fields and embedded navigation index. Keep separate development handoff request-only.
- Add independent development-planning skill: source-bound plan.json, versions/phases/tasks, success criteria/checks, dependency and investigation gates, inert validator and portable JSON Schema.
- Correct three execution-tracking defects found by adversarial output tests: stale pass overriding later failure, paused regression recovery rejected, and earlier version release checks bypassed. Preserve evidence history and record independent retests.
- Add bounded official billing/help/full-pricing navigation reminder after a repeat research output missed a relevant pricing route; retain legitimate UNKNOWN and channel distinctions.
- Broaden idea-presentation to other requested presentation subjects and freeze further presentation refinement per user instruction. Preserve assets and name.
- Record output-derived causes, scoped changes and retest limits in REVISION_NOTES.md. No application implementation/test execution, deployment, personal installation, merge or release tag is implied.

## 0.3.0-draft — 2026-10-02

- Add independently usable technical-srs for current primary-source technical research, architecture trade-offs, complete conditional specifications and separate development handoffs; record bounded offline and unrelated transfer passes separately from independently reviewed/corrected live and dispatch outputs.
- Clarify product-first discovery reports, explicit conditional concepts and honest competition/economics decisions.
- Make presentation method tutorials audience/request-dependent, preserve narrow edit scope and consolidate final Sources without citation strips or visible source IDs elsewhere; retain material caveats beside claims.
- Align starter geometry and template guidance with content-driven height and fitting-content centering; preserve supplied branding, embedded fonts and OFL notice. Visual/runtime checks remain unverified.
- Strengthen generic asynchronous completion, trusted authority, transaction/replay and state-transition requirements in technical-srs03, while leaving undocumented provider capabilities and implementation tests gated.
- Document three independent invocation/install options and record bounded targeted tests separately from corrected-output closure and outstanding provider, visual and host-install checks.
- Draft checkpoint only: the version label does not imply a merge, release tag or personal installation. Repository publication is identified by its Git commit.

## 0.2.0-draft — 2026-10-02

- Add problem dossiers before feature planning and fairly assess configuration, integration, extensions and new products.
- Tighten material-lead reconciliation, consistent buyer surplus/gates, bounded access, cadence-based validation and portable revision-qualified evidence.
- Add the supplied generic Koevine presentation template with offline Play fonts/OFL notice, accessible navigation rules and maintained template guidance.
- Record independent research challenge, correction/closure and four synthetic baseline cases. External-source review led to no copied rules or scoring formulas.
- Keep generated research/client presentations and test scripts outside the independently installable folders. Runtime/visual presentation QA remains unverified.

## 0.1.0-draft — 2026-10-02

- Separate evidence-led product discovery from report-driven idea presentation.
- Preserve complete-workflow research, independent challenge, economics and rights gates, conditional/no-go outcomes and source provenance.
- Add self-contained references for independently installable skills.
- Document private collection distribution and safe manual installation/update.
- Make installation fail closed on invalid commit, failed clone/checkout, SHA mismatch or existing destination; record bounded independent synthetic review.
- Initial draft: no published release, remote repository or selected license implied.
