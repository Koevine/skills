---
name: technical-document
description: Research technical approaches and frameworks, compare architecture options, and create or revise a structured, evidence-linked software requirements specification (SRS). Add a development handoff only when requested. Use for engineering specification and technical decisions, not commercial discovery, presentation-only work, or implementation.
---

# Technical Document

Turn researched product intent, user problems and weaknesses into a technically grounded specification. Own engineering feasibility, architecture and requirements; do not silently redo commercial discovery, produce a pitch, or implement the product. Recommend a justified provisional stack after comparing relevant approaches, rather than asking the user to pick unfamiliar technologies or locking in the first familiar framework.

## Artifact location

Persist all outputs from this workflow under the project’s shared documentation root, default `docs/koevine/`. Honor explicit user-selected roots, exact file destinations and edit-in-place constraints; do not move or duplicate an existing artifact just to fit the default. Use one coherent root for other outputs, and treat the subpaths below as defaults rather than overrides. Save the requested specification/review and any explicitly requested handoff under `technical/`. Create only used directories and requested or contract-required artifacts; keep application source, runtime assets and build output in the normal code tree, separate from documentation. Preserve source revisions and use portable relative artifact/source references where possible; include only necessary authorized material, never secrets. If writing files is unavailable, report the persistence blocker rather than claiming artifacts were saved.

## Establish the evidence and decision boundary

Read supplied discovery reports, problem/workflow evidence, existing specifications, relevant repository documentation and user decisions before asking questions. Identify artifact revisions and preserve stable claim, problem, requirement and assumption IDs; qualify references by revision when IDs have changed. Accept equivalent raw evidence: neither product-discovery nor presentation is required to be installed. Missing discovery is a gap to label, not permission to invent demand or rerun a market study.

Summarize outcome, users/buyers, known weaknesses, ordinary/exception journeys, release boundary, exclusions and constraints. Distinguish user-approved requirements from proposals, evidence, assumptions and unresolved decisions. Preserve conditional/no-go status. If inputs conflict, expose the conflict instead of silently treating the newest technical suggestion as an approved change in product scope.

Infer reversible technical details from evidence and label them. Research answerable technical questions before asking the user. Ask a small batch of consequential questions with researched options, recommendation, user impact and the specific decision needed: for example acceptable experience, privacy/rights, business commitments, launch scope or mandatory budget/deadline. Do not ask questions already answered in inputs. Continue independent sections; leave dependent decisions provisional or blocked. Silence is not approval.

## Research and choose

Read [technical-research.md](references/technical-research.md) before feasibility research and architecture selection. Proactively inspect current original documentation for decisive capabilities, framework fit, integration limits and deployment constraints. Compare approaches at the product-experience level before comparing implementations within the selected approach. Cost is visible alongside experience, quality, feasibility, maintainability and operational fit; it is not the default primary objective or automatic veto. Respect explicit hard constraints and approved technology choices, while disclosing conflicts and requesting approval for material changes.

Documentation proves documented capability, not this product's achieved quality or performance. Label vendor claims and untested inferences. Specify bounded validation spikes when evidence cannot resolve feasibility; do not claim to have run them or implement them without authorization. If research is unavailable, deliver a conditional specification with dated knowledge, missing checks and explicit blockers rather than a falsely verified stack.

## Specify in a consistent structure

Read [srs-contract.md](references/srs-contract.md) for coverage and [structured-srs-template.md](references/structured-srs-template.md) for the reusable output template when drafting or substantially restructuring the SRS. Use its ordered sections, atomic ID-based requirements, explicit fields, diagrams and observable checks. Prefer concise bullets and compact records over paragraph-heavy sections. State each rule once in its canonical requirement or contract; other sections link to its ID rather than paraphrasing it. Preserve existing IDs, approved content and requested document formats when revising; a narrow amendment does not justify reformatting the entire document.

Produce one authoritative SRS with an embedded requirement index, document identity/version/status and explicit acceptance references. Structured Markdown is the default portable source; if another format is requested, retain the same record structure and include the index in that document. Do not create competing narrative and structured specifications, mandatory companion index files, or a separate handoff from an SRS request alone. A feature list, discovery report or presentation overview is not a full SRS. Completeness means applicable areas are addressed and gaps are actionable; it does not promise approved architecture or implementation readiness.

Only when the user explicitly requests a development handoff or copyable builder prompt, read [development-handoff.md](references/development-handoff.md) and produce that additional artifact. The word “package” alone does not request it. Deliver the requested files with a concise recommendation, consequential open decisions and checks actually performed. Respect review-only, advice-only and narrow amendment scope; preserve unrelated approved sections and trace revisions.

Research/specification authorization does not authorize accounts, purchases, uploading user data to providers, deployment, implementation or executing the development prompt. Use available document/diagram tooling appropriate to the requested format; no specific browser, plugin, worker harness, private template or sibling skill is required.
