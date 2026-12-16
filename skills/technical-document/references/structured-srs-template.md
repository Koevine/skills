# Structured SRS template

Use this template for a new SRS or an explicitly requested restructuring. It is a readable Markdown contract with predictable fields and a machine-extractable index, not a claim that Markdown alone is an executable or formally verified specification. Honor a supplied required format while retaining this logical structure. A short rationale may use prose; do not add a prose retelling of the records.

## Authoring rules

- Copy the skeleton below and populate it with the system's actual facts, researched proposals and uncertainties. Repeat records as needed. Replace template prompts; do not deliver empty scaffolding. Keep every major section, using `not_applicable: <specific reason>` where justified. Keep fields within applicable records; use a linked open question for unknowns rather than silently omitting a necessary contract.
- Preserve supplied requirement and test IDs, including unfamiliar prefixes. New IDs must be stable and unique within the document; the illustrative prefixes below are defaults, not a renumbering instruction. Use an ID-only heading for a predictable anchor, with the human-readable name in `title`. Never recycle a retired ID. For a material split, record the old-to-new mapping and update references.
- Put one externally verifiable obligation in each requirement's `statement`. Identify the responsible system/component and condition, then the required behavior. Use SHALL consistently for a required obligation; its `status` still determines whether it is approved, proposed or blocked. Express recommendations in decision records instead of weakening a requirement with ambiguous “should.” Split independently testable obligations; do not mistake every field or implementation step for a separate requirement.
- Keep context separate from obligation: `basis` links evidence, an approved constraint or an explicit assumption; `contracts` links authoritative data, access, interface or transition definitions; `checks` links concrete verification records. Requirements specify observable outcomes and necessary constraints. Design records explain the proposed mechanism. Do not turn an unapproved design preference into a mandatory requirement.
- Define each rule once. Shared schemas, permission rules and transitions belong in canonical contract records; journeys, diagrams and checks reference their IDs. Every normative contract rule must trace to an indexed requirement and a check. An acceptance scenario supplies concrete setup and observations; it must not introduce an untracked obligation or copy the requirement as its entire test.
- The embedded YAML index is navigation derived from the final records, not a second behavioral source. List all requirement kinds, preserve their exact IDs/statuses, resolve every `locator` and `checks` reference, and reconcile it after edits. `document_id` identifies the continuing document; `version` identifies this revision. Quote string versions. Do not embed a self-referential file hash: a later consumer computes SHA-256 from the exact supplied SRS bytes. No separate index file is required.
- Use bullets for field values and small tables for comparable records or transitions. Use readable diagrams with stable component names and associated IDs. For an existing or sufficiently specified HTTP API, link its actual versioned OpenAPI/schema contract; otherwise label the proposed schema. Do not fabricate provider endpoints or force API code generation to complete an SRS.
- Tailor depth to consequence. Do not add tenancy, accounts, distributed processing, AI evaluation or elaborate operations to a system that does not need them. When applicable, keep the authority, lifecycle and asynchronous semantics from `srs-contract.md` explicit instead of hiding them in a catch-all “secure/reliable” statement.

## Copyable skeleton

The sample IDs below show record shape only. Replace or repeat them; all placeholders must resolve to content, an explicit question ID, or a justified not-applicable entry.

````markdown
# <System name> software requirements specification

## 1 Document control and requirement index

```yaml
srs_index:
  schema_version: 1
  document_id: "<stable document identifier>"
  version: "<revision>"
  status: "<draft | conditional | approved | no_go>"
  requirements:
    - id: "FR-001"
      kind: "functional"
      status: "<proposed | approved | blocked | retired>"
      locator: "#fr-001"
      checks: ["AT-001"]
    - id: "NFR-001"
      kind: "nonfunctional"
      status: "<proposed | approved | blocked | retired>"
      locator: "#nfr-001"
      checks: ["AT-002"]
```

- date: <ISO date>
- audience: <who must review or use this SRS>
- decision_authority: <known owner, or unassigned with Q-ID>
- source_revisions: <input artifact IDs, versions and accessible locations>
- changes: <revision, changed IDs, reason, approval evidence or proposed status>
- permitted_next_action: <actual authorized scope; specification is not build authorization>

## 2 Scope evidence and terminology

- purpose: <problem and intended outcome>
- users_and_beneficiaries: <actors, buyers and beneficiaries as relevant>
- in_scope: <release boundary and supported operating modes>
- out_of_scope: <explicit exclusions and deferred capabilities>
- constraints: <constraint ID, value, source, hard constraint or preference>
- success_measures: <product outcome, measure/denominator/window, basis, target status>
- upstream_gates: <conditional or no-go decisions that remain in force>
- terminology: <only terms needed for consistent interpretation>

| Evidence ID | Claim or problem | Classification | Source and revision or access date | Limit or caveat |
|---|---|---|---|---|
| E-001 | <one claim> | <documented/reported/inferred/unknown> | <specific location> | <what it does not establish> |

| Assumption ID | Assumption | Basis | Affected IDs | Validation or decision needed |
|---|---|---|---|---|
| A-001 | <unconfirmed premise> | <source/inference> | <IDs> | <Q-ID or SPIKE-ID> |

## 3 Actors access and authority

| Actor or role | Resource boundary | Allowed actions | Denied actions | Requirement IDs |
|---|---|---|---|---|
| <role> | <ownership or tenancy boundary> | <specific actions> | <specific actions> | <IDs> |

### AUTH-001
- title: <access and authority contract>
- requirements: <indexed requirement IDs that require this contract>
- identity_model: <approved/proposed authentication, session or anonymous possession model>
- initial_authority: <who can establish privileged ownership; evidence and trusted verifier>
- authorization: <actor, resource, action, policy and enforcement boundaries>
- lifecycle: <invitation/creation, login, expiry, recovery, logout, transfer, revocation>
- effective_change: <authoritative change point and propagation at affected enforcement boundaries>
- missing_confirmation: <safe state when change propagation is delayed, lost or uncertain>
- checks: <positive, unauthorized, cross-boundary and lifecycle AT-IDs>

## 4 Journeys and functional requirements

### FLOW-001
- title: <user outcome and operating mode>
- actor: <actor ID>
- valid_start: <available inputs and initial state, including a cold start>
- steps: <ordered requirement/contract IDs from input through intended result>
- exceptions: <material branch, requirement IDs and recovery or terminal outcome>
- outcome: <observable end state; do not treat an intermediate acknowledgment as completion>

### FR-001
- title: <one behavior>
- status: <proposed | approved | blocked | retired>
- release_and_priority: <release; required/optional/deferred, with basis>
- basis: <problem/evidence/constraint/assumption IDs and concise rationale>
- actor: <actor or calling system>
- trigger: <event or condition>
- preconditions: <state and authority required before this action>
- inputs: <data/validation contract IDs or concise typed values>
- statement: <When/while/if condition, the responsible system SHALL perform one observable behavior>
- result: <output or authoritative state transition; link its canonical definition>
- contracts: <AUTH/DATA/INT/STATE IDs; explicit exception/recovery requirement links>
- checks: <AT-IDs>
- open_issues: <Q/RISK/SPIKE IDs, or none>

## 5 Data interfaces and state contracts

### DATA-001
- title: <entity or dataset>
- requirements: <indexed requirement IDs>
- identity_and_relationships: <stable keys, ownership and relations>
- fields: <name, type, required/optional, validation, provenance and sensitivity>
- creation_preconditions: <minimum facts available when declaring or creating it>
- activation_preconditions: <additional evidence needed before use, by operating mode>
- integrity: <invariants and concurrency/version constraints>
- lifecycle: <storage/transfer, consent/rights, retention, deletion/export, backup/restore>
- schema: <inline compact schema or exact versioned contract reference; mark proposals>
- checks: <AT-IDs>

### INT-001
- title: <interface or event boundary>
- requirements: <indexed requirement IDs>
- parties_and_direction: <caller/producer, receiver/consumer and trust boundary>
- contract_status_and_source: <verified documented contract or proposal; version/source>
- access: <eligible account/access, authentication, authorization and verification>
- request_or_event: <typed fields/schema, validation, operation/event ID and intended version>
- acknowledgment: <what receipt or command acceptance proves and does not prove>
- completion_evidence: <authoritative result, operation/version correlation and safe success exposure>
- consistency: <ordering/deduplication/state/effect rules across concurrency, crash and replay>
- failure_recovery: <error outputs, timeout, bounded retry, cancellation and degraded behavior>
- limits_and_dependencies: <quotas, sizes, availability prerequisites and unresolved gates>
- checks: <contract/negative/recovery AT-IDs>

### STATE-001
- title: <entity or operation lifecycle>
- requirements: <indexed requirement IDs>
- authority: <source of truth, version and point at which state changes become effective>

| From | Trigger and guard | Authority or evidence | To | Observable effect | Requirement and check IDs |
|---|---|---|---|---|---|
| <state> | <event and preconditions> | <actor/evidence> | <state> | <effect> | <IDs> |

- forbidden_transitions: <invalid transition and required rejection/no-effect rule>
- interruption_and_replay: <before-start cancellation, partial completion, restart and duplicate handling as applicable>
- terminal_states: <outcomes and whether/how another operation may start>

## 6 Architecture and technical decisions

- recommendation: <provisional/approved approach and concise reason>
- stack: <component, role, version/status, source and linked decision ID>

### ADR-001
- title: <consequential technical choice>
- status: <proposed | approved | superseded>
- problem_and_constraints: <evidence/requirement IDs>
- alternatives: <credible approaches compared using the same scenario; experience/quality, feasibility, security, operations, time and lifecycle cost>
- recommendation_and_reason: <choice and decisive evidence>
- strongest_objection: <main drawback and why acceptable or still unresolved>
- consequences: <tradeoffs, dependencies, reversibility and cost assumptions>
- confidence_and_unknowns: <documented capability versus untested product inference>
- validation_and_authority: <SPIKE/Q IDs; actual approval evidence or required decision>
- revisit_trigger: <evidence or change that would reopen this choice>

### Diagrams
- system_context: <portable source diagram showing actors, system/external boundaries and trust boundaries>
- components_and_data_flow: <source diagram with deployment boundaries and labeled data>
- critical_sequence: <source diagram covering success and material failure/recovery, linked to INT/STATE/FR IDs>
- data_or_state_view: <source diagram where it clarifies behavior; use canonical DATA/STATE IDs>
- rendering_check: <rendered and inspected, source-only, or failed with reason; never an invented check>

## 7 Nonfunctional requirements and operations

### NFR-001
- title: <one quality or operational obligation>
- status: <proposed | approved | blocked | retired>
- release_and_priority: <release and priority>
- basis: <evidenced harm, approved need, justified security/reliability constraint or design hypothesis>
- statement: <responsible system SHALL meet a measurable property under stated conditions>
- metric_and_threshold: <unit, target, tolerance and whether approved/provisional; or Q-ID>
- measurement_conditions: <workload, devices, cohorts, percentile/window/denominator as relevant>
- verification: <test, inspection, analysis or demonstration; method and AT-IDs>
- open_issues: <Q/RISK/SPIKE IDs or none>

- coverage: <NFR-IDs or justified not-applicable entries for performance, capacity, availability/recovery, security/privacy, accessibility, compatibility, observability, maintainability and support; AI evaluation when applicable>
- operations: <requirement/contract IDs for environments, configuration/secrets, deployment/migration, rollout/rollback, monitoring, incident/support ownership and provider failure; do not bury new obligations here>
- threat_and_abuse_cases: <case, affected requirement, mitigation, verification and residual risk>
- cost_model: <currency/date, fixed/variable drivers, workload, assumptions and sensitivity or explicit unknowns>

## 8 Acceptance and traceability

### AT-001
- title: <specific scenario>
- requirements: <requirement IDs this check verifies>
- kind: <happy_path | negative | permission | boundary | recovery | contract | quality>
- method: <test | inspection | analysis | demonstration>
- given: <specific setup, data, initial state and authority>
- when: <one action or controlled event sequence>
- then: <observable output/state/effect with concrete pass/fail threshold>
- observation_point: <where and how evidence is inspected, including final effect where material>
- result: <not_run | passed | failed | blocked>
- result_evidence: <actual run evidence or reason not run; planned checks are not results>

<Repeat check records, including AT-002 referenced in the index.>

| Evidence or assumption | Requirement | Decision or contract | Check |
|---|---|---|---|
| <IDs> | <ID> | <IDs> | <AT-IDs> |

- consistency_checks: <index references resolve; coverage has no orphaned obligations; normal cold-start paths are valid; diagrams/contracts/checks use the same authority and transition rules>
- checks_actually_performed: <document checks, source checks, renders and any authorized test evidence>
- checks_not_performed: <remaining plans and limitations>

## 9 Risks decisions and readiness

### Q-001
- question: <specific unresolved decision or contradiction>
- owner: <known authority or unassigned>
- affected_ids: <requirements/contracts/decisions>
- researched_options_and_recommendation: <options, consequences, recommendation and evidence>
- resolution_evidence: <answer, approval or measurement needed>
- gate: <implementation | release | neither, with reason>

### RISK-001
- risk: <failure and user/system consequence>
- likelihood_and_impact: <reasoned assessment; label uncertainty>
- affected_ids: <IDs>
- mitigation_and_owner: <specific mitigation, known owner or unassigned>
- evidence_or_gate: <Q/SPIKE/check IDs and release implication>

### SPIKE-001
- hypothesis: <uncertainty this planned experiment resolves>
- inputs_and_comparator: <authorized/synthetic representative inputs and alternative>
- metric_and_conditions: <rubric, target/denominator, workload/device and negative cases>
- failure_threshold: <what invalidates the proposed approach>
- bound_and_owner: <effort/cost limit, approval status and owner>
- decision_after_result: <how outcome changes the recommendation or gate>
- execution_status: <planned/not authorized or actual authorized result evidence>

- readiness: <ready for stated next step | conditional | blocked | no_go>
- approved_facts_and_constraints: <IDs and approval evidence>
- provisional_choices: <ADR/NFR IDs>
- user_decisions_needed: <Q-IDs>
- feasibility_checks_needed: <SPIKE-IDs>
- safe_next_action: <bounded next action consistent with authority and remaining gates>
````

## Delivery check

1. All applicable coverage in `srs-contract.md` is represented; not-applicable choices are justified.
2. The index identifies this exact document revision, every entry resolves, and statuses/check references match the canonical records. Existing IDs were retained or explicitly mapped.
3. Each obligation is atomic, sourced or explicitly assumed, and paired with observable verification. Targets have a basis; no approval, API, threshold or result was invented to fill a field.
4. Authority establishment, cold-start/activation differences, final-effect evidence and crash/replay behavior remain explicit wherever relevant. Synchronous or local systems have not acquired unnecessary distributed machinery.
5. There is one authoritative specification. Repetition is limited to derived indexes, ID links and concrete test observations; no parallel prose specification or unsolicited handoff was produced.
