# SRS contract

Use [structured-srs-template.md](structured-srs-template.md) for the output shape and this contract for substantive coverage. Express the applicable areas below as concise fielded records, bullets, matrices and diagrams, not as a second narrative specification. Mark an area not applicable with a reason; do not omit it silently. Requirements, design recommendations and business validation have different evidence standards.

## Document control and product boundary

Identify SRS version/date/status, source artifact revisions, intended audience, requested scope, owner/decision authority and change log for revisions. State purpose, overview, problem-to-outcome mapping, success measures, users/buyer/beneficiaries, assumptions, constraints, release scope and non-goals. Preserve upstream conditional/no-go decisions. Identify which claims are source-backed, reported, inferred, proposed or unknown.

## Users, roles and authentication

Define actors, role/permission matrix, tenancy/ownership boundaries and sensitive operations. Specify account creation or invitation, login, identity provider/session model, recovery, logout/revocation, lifecycle and administrative access as applicable. Distinguish authentication from authorization and enforce permissions at trusted boundaries. Name the approved or provisional identity mechanism, resource/action permission checks, and the authority/evidence needed to establish the first privileged role, transfer it, or recover access; authentication alone does not establish that authority. Define session lifetime/expiry, revocation propagation and reauthentication, including when a recovery or privilege change becomes effective at every affected enforcement boundary and safe behavior if confirmation is delayed or lost. For anonymous sessions, define possession/access/deletion controls and cross-session isolation. Cover unauthorized access, cross-tenant access and privilege changes with observable negative tests. If the product needs no accounts, say why and specify the actual access/control model rather than adding unnecessary authentication.

## Functional requirements and journeys

Trace each stable requirement ID to a problem/evidence item or clearly labeled design assumption. Define actor, trigger, preconditions, inputs/validation, expected behavior, outputs/state changes, authorization, priority/release and testable acceptance criteria. Cover normal journeys plus errors, retries/idempotency, timeouts, cancellation, partial completion, abuse, rejection, human review/escalation and recovery where relevant. Walk a normal journey in each declared operating mode from valid cold-start inputs to its intended outcome. Define state transitions, terminal outcomes and business rules rather than leaving them hidden in implementation prose; cover cancellation before work starts when applicable. Separate must-have behavior from optional/future capabilities.

## Data and interfaces

Keep creation/declaration preconditions distinct from readiness/activation preconditions, and require mode-specific fields only where that mode can supply them without inventing provenance. Describe entities, identifiers, relationships, ownership and lifecycle; validation and integrity rules; sensitive fields; provenance/consent/rights; storage and transfer boundaries; retention/deletion/export; backups and restoration. Specify logical schemas and contracts at the fidelity needed to build, without inventing a provider's API. Include integration direction, authentication/authorization, eligible access, request/response or event contracts, webhook verification, limits/quotas, retries, outage/degraded modes and dependencies. Across asynchronous boundaries, distinguish receipt or command acceptance from the authoritative state change and the user-visible result. Define the evidence that correlates a result to the intended operation/version, when it is safe to expose success, and behavior while that evidence is missing. Specify how event identity/order, state changes and dependent effects remain consistent under concurrency, crash and replay, using atomicity or an explicit recoverable equivalent rather than an unsupported exactly-once claim. Label undocumented contracts as proposed and unresolved rights as gates.

## Architecture and diagrams

Include linked decision records and a justified provisional stack covering application clients, services, data stores, execution/queue/model pipeline and hosting as relevant. Avoid boilerplate technologies with no role in the system. Provide readable source diagrams plus rendered diagrams when tooling permits:
- System context: users, system boundary, external systems and trust boundaries
- Components/data flow and deployment boundaries
- Critical journey sequence, including at least its material failure/recovery path
- Data relationships or state transitions when they carry important behavior

Keep names, arrows and data labels consistent with requirements and interfaces. Diagrams must reveal decisions and risk boundaries, not decorate the document. Use a portable format supported by the destination; report rendering checks honestly. A proposed diagram is not evidence that infrastructure exists.

## Nonfunctional requirements and operations

Specify measurable targets and verification methods, or explicit target-to-decide entries with owners/evidence needed. For each consequential target identify its basis: evidenced user harm, approved business need, justified security/reliability requirement or provisional design hypothesis. Explain why it is proportionate and operationally supportable; do not treat arbitrary defaults as mandatory comparator failures. Define workload and percentile/window where material. Address performance/latency, throughput, availability/recovery, scalability, security/privacy, accessibility, compatibility, observability/auditability, maintainability and support. For AI/ML include evaluation dimensions, representative cohorts/input coverage, failure handling, nondeterminism and human review where appropriate. Avoid claims of guaranteed accuracy, security or regulatory compliance.

Cover environments, configuration/secrets boundaries, deployment/release and migration, rollout/rollback, monitoring/alerting, incident/support ownership and external service failure. Specify relevant threat/abuse cases and mitigations without claiming a completed security audit. Costs remain explicit assumptions or constraints; do not silently reduce product quality to meet an invented budget.

## Verification, risk and readiness

Provide acceptance tests with requirement IDs, setup/data, action, expected observable result and pass/fail criteria. Include negative, permission, boundary, recovery and integration-contract cases in proportion to risk; test consequential gaps between an intermediate acknowledgment and its final effect. Reconcile requirement records, diagrams, interfaces and tests against the same authoritative state-transition rules, including forbidden transitions, rather than allowing conflicting definitions of success. Trace: problem/evidence → requirement → design/decision → test. Separate product success measures from software acceptance tests and unexecuted validation plans from actual results.

List risks with likelihood/impact rationale, mitigation, owner, evidence/decision needed and release gate. Include unresolved questions and contradictions; state which block implementation, release, or neither. A complete document may remain conditional. End with readiness: approved facts/constraints, provisional technical choices, required user decisions, required feasibility checks and safe next action. Do not invent approval, customer evidence, tests run, or feasibility results to make the document appear complete.
