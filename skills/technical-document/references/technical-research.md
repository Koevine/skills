# Technical research and decisions

## Research from the required experience

Translate each difficult product outcome into capability questions, input/output contracts and failure conditions. Investigate known weaknesses in the proposed solution, not only positive evidence. Separate the following when relevant:
- Required user experience and business outcome; which observable quality matters and to whom
- Available input assets/data, provenance, rights and required preprocessing
- Candidate technical pipelines, dependency prerequisites and achievable outputs
- Documented limits versus workload/device-specific results still requiring measurement

Verify the complete proposed chain from source inputs through preprocessing/assets/models, runtime, target devices and delivered experience. One plausible component does not establish end-to-end feasibility.

Do not equate similar labels with equivalent solutions. Check whether the available inputs contain enough information for each required transformation, and make missing data, preprocessing and intermediate artifacts explicit. Verify that adjacent stages have compatible contracts and that the complete pipeline can operate within the target runtime, platform and interaction constraints. A successful isolated output does not establish continuity, consistency or responsiveness across an ongoing interaction. Define output validity against the actual user outcome: a convincing demonstration or plausible result is not evidence of correctness, accuracy or fitness for the intended use.

## Original-source check

Use primary documentation, official repositories/release notes, API contracts and original research for decisive technical claims. Search can discover options; verify material claims at their original source. Record source URL, title, access date, relevant version/status, exact supported claim and caveat. Distinguish documented availability, preview/experimental status, account eligibility and actual authorized access. An official feature description is not a benchmark or guarantee.

For each plausible finalist check only the material aspects: supported inputs/outputs; SDK/runtime/platform versions; compatibility; API/extension points; authentication and permissions; data handling/residency; quotas and failure semantics; deployment; licensing; maintenance; pricing drivers; observability; and migration/exit constraints. When a documented optional runtime or integration materially changes constraint fit, compare that path explicitly; do not extrapolate default-mode limits to it or its capabilities to other modes. Avoid exhaustive catalog research unrelated to the decision. Record contradictory sources, failed access and uncertain applicability. Do not invent SDK functions, framework capabilities, integration availability or measured results.

Do not choose a framework merely because it is familiar, appeared in a prior conversation, or has an attractive demo. Resolve ambiguous acronyms/project names before comparisons. Compare actual workflow fit, not brand popularity. A later-discovered alternative may replace a provisional preference when evidence supports it; record what changed and why. Respect an explicit user-mandated stack unless they approve changing it.

## Alternatives and architecture decision record

Compare credible materially different options, including use of an existing service, extension/integration, owned components and phased approaches when appropriate. Depth should match consequence; do not manufacture several nominal alternatives to reach a quota. Use shared representative scenarios and show:
- Product coverage, user experience and quality ceilings
- Technical feasibility, uncertainties and prototype evidence needed
- Security/privacy/rights, accessibility and integration fit
- Complexity, team fit, operational burden, reliability and maintainability
- Time to value, reversibility/vendor lock-in and total lifecycle cost

Show hard constraints separately from preferences. Make priorities and tradeoffs explicit; avoid arbitrary weighted scores presented as objective proof. A lower-price option that misses the core experience is not automatically preferable. Best fit does not mean the most complex or expensive option; prefer the simplest approach that credibly delivers the required experience and constraints. Missing an exact budget does not prevent a provisional technical comparison: expose cost sensitivity and ask only when a consequential commitment depends on it. Conversely, a richer experience is not automatically worth violating an approved constraint. For modeled costs state currency/date, volume, workload, unit drivers, fixed/variable costs, support/operations, assumptions and sensitivity; label unknowns and avoid false precision.

Write concise decision records: decision ID; problem and linked evidence; considered alternatives; chosen provisional recommendation; reasons and strongest objection; consequences; confidence; unresolved user-owned decision; validation gate; and revisit trigger. Distinguish approved constraints from the assistant's technical recommendation. Show component boundaries, data movement, deployment and external dependencies at the level supported by evidence.

## Feasibility gates

When documentation is insufficient, define the smallest discriminating spike: hypothesis, representative authorized/synthetic inputs, comparator, target metric and denominator, workload/device conditions, quality rubric, failure threshold, bounded effort/cost, owner and decision after the result. Include negative and edge cases. Targets are proposed until justified or approved; report them as such. Do not write “verified feasible” because a sample exists. Unknowns that could invalidate the core outcome remain implementation gates; unrelated requirements can still be specified.
