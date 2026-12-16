# Development handoff and review

Read this reference and produce a separate copyable prompt/plain-text file only when the user explicitly requests a development handoff or builder prompt. An SRS request, including “SRS package,” does not itself request this artifact. It must work without this conversation or an installed sibling skill. Include:
- Product/system summary, users, outcome and release boundary
- Exact SRS/source versions and accessible artifact locations; if future access is uncertain, list the files the user must supply
- Repository/environment only when supplied, relevant existing conventions, and stack status (approved versus provisional)
- Functional and nonfunctional requirement IDs, critical journeys, data/integration boundaries and implementation constraints
- Architecture decisions and rationale, unresolved feasibility checks and consequential user decisions
- Acceptance tests, expected deliverables, verification/reporting requirements and definition of done
- The actual permitted next action and stopping gates

Do not reduce the handoff to “build the above,” omit blockers, embed credentials, or assume private integration access. Keep the SRS as the authoritative detailed contract; include enough summary to orient the builder without copying the entire document. Explicitly instruct the future builder to pause on contradictions and resolve blocking decisions rather than silently invent requirements.

When a handoff is requested without build authorization, make it planning-only: inspect inputs, resolve gates and propose the implementation plan before seeking execution authorization. If the user has independently authorized a build, carry that bounded scope accurately without treating this prompt as broader permission. Never execute the generated prompt as part of specification authoring. The SRS already contains its own requirement index and checks; do not duplicate its complete records or create another authoritative requirements source.

Before delivery check:
1. The product, SRS, diagrams and prompt agree on actors, outcome, release, IDs, permissions, data and dependencies.
2. Every material requirement has evidence or a labeled assumption and observable acceptance coverage; open decisions have an owner/evidence route and affected requirements.
3. Decisive technology claims link to current original sources and separate documented capability from inference/test results.
4. Alternatives and tradeoffs support the recommendation; cost has not silently become the overriding goal and no mandatory user constraint has been ignored.
5. Normal and material exception paths, authentication/authorization and operational recovery are actually specified.
6. Conditional/no-go status, unverified targets and implementation gates survive into the copyable handoff.

Report validation actually performed, remaining gaps and recommended next decision. For a supplied presentation, check consistency if requested/available, but do not author or rewrite it automatically. product-discovery can supply upstream evidence and presentation can explain the proposal when available; neither is a runtime dependency.
