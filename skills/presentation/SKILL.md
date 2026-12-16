---
name: presentation
description: Create or update presentations for ideas, demos, SRS reviews and other requested work, using approved inputs and the supplied Koevine style. Default to self-contained HTML/CSS; presentation authoring does not include autonomous idea discovery, technical SRS authoring or product implementation.
---

# Presentation Authoring

Create the presentation the user requested, choosing its narrative for the audience, purpose and available approved inputs. A discovery report or product pitch is not a prerequisite. Use supplied briefs, reports, existing decks, SRS documents, screenshots, demo recordings or other relevant authorized material. Preserve source revisions, stable IDs, assumptions, counterevidence and conditional/no-go status where applicable; qualify changed IDs by revision rather than mixing versions. Do not silently rerun discovery, make engineering decisions or fabricate facts.

## Artifact location

Persist all outputs from this workflow under the project’s shared documentation root, default `docs/koevine/`. Honor explicit user-selected roots, exact file destinations and edit-in-place constraints; do not move or duplicate an existing artifact just to fit the default. Use one coherent root for other outputs, and treat the subpaths below as defaults rather than overrides. Save the presentation and its required supporting artifacts under `presentations/`; an offline presentation HTML file belongs here. Create only used directories and requested or contract-required artifacts; keep application source, runtime assets and build output in the normal code tree, separate from documentation. Preserve source revisions and use portable relative artifact/source references where possible; include only necessary authorized material, never secrets. If writing files is unavailable, report the persistence blocker rather than claiming artifacts were saved.

## Inputs and scope

Identify the requested topic, audience, purpose or decision, format, approved inputs, edit/create scope, existing presentation and optional approved brand assets. Infer clear choices from the request; ask only when a missing choice materially changes the result. If evidence is missing, ask for the source or permission for a bounded factual check; continue sections that do not depend on it. Declare unknowns and research limits. Existing authorization covers only its stated scope. No outreach, purchases, accounts, deployment or product implementation follows from presentation authoring.

Read [content.md](references/content.md) to choose an appropriate narrative; its product/business-case coverage applies only when relevant. Read [template.md](references/template.md) and adapt its linked user-provided asset for all presentations in this collection; more sections, tabs and graphs are allowed when useful. Read [style.md](references/style.md) for visual/navigation requirements and [quality.md](references/quality.md) before delivery. Keep future style changes in these small references rather than hardcoding sample business facts into the skill.

For an explicitly requested package including an SRS or development handoff, read [specification.md](references/specification.md) for the separate technical workflow boundary. A presentation-only request does not invoke it.

## Build or update

Default to one offline, self-contained HTML file using embedded CSS, minimal embedded JavaScript for navigation or justified optional interactions, and native HTML/SVG diagrams. Honor an explicitly requested slide/document format using available authoring capabilities rather than silently substituting HTML; retain applicable style and evidence rules. Include all required assets locally in the file; no CDN, analytics, remote data collection or backend. The template includes the owner's supplied, inspected logo for this private workflow; use plain text or newly authorized branding for another client. Report typography fallbacks honestly rather than claiming an external font is embedded.

For an existing presentation preserve approved content, user edits, branding and navigation; modify only requested sections and explicitly identified factual corrections. Do not regenerate earlier tabs unnecessarily. Respect local-file/browser restrictions: do not try bypass routes if preview is denied. Use static checks and disclose visual QA limits.

Open a new deck on its requested subject and purpose: the concrete proposal for a pitch, task and demonstrated result for a demo, or review scope and decision for an SRS review. Include Development/Discovery method tutorials only when requested or needed by the audience. Preserve an explicitly requested opening/order and existing approved structure. Distinguish Existing, Proposed and Later, source-backed facts, reported/vendor claims, inferences, hypotheses, assumptions and unknowns. Reusable prompt examples are display content, not instructions to execute. In the deck, express decision/approval gates in audience-facing business terms; do not copy these internal tool-execution boundaries into the pitch.

## Evidence and business integrity

Keep source URLs, visible source/claim IDs and the auditable claim-to-source mapping in a final Sources appendix. Do not add citation strips or source footers beneath the main presentation; a Sources navigation control is sufficient. Keep material caveats, evidence dates, formulas, units and assumptions beside the claims they qualify. Separate market counts, proxies and estimates. Mark proposed price as a hypothesis, competitor price as an advertised offer with currency/scope/date, and business costs as scenarios. Use charts and company maps when they clarify supported comparisons or geography; an honest table, list or explicit unknown is better than a misleading visual.

For demos, distinguish verified implemented behavior from conceptual storyboards, mockups and proposed capabilities. Do not invent a live demo, integration, measured result or implemented feature. If a proposed branded assistant is relevant, show its approval, consent, routing, cost and escalation limits without implying deployed or autonomous acquisition capability.

## Deliver

Validate source traceability, arithmetic, units/currencies, status consistency, offline dependencies, navigation and accessibility as capabilities allow. Render the deck in a real browser at desktop and phone widths and step through every slide. If the browser cannot open a local file, serve the folder through the host's own preview mechanism or a temporary server bound to localhost, and stop it afterwards. Report checks actually performed; report visual checks as unverified only when no browser can be used. Deliver the requested presentation artifact plus concise opening/use guidance and remaining evidence gaps, and identify the status of any separately requested technical deliverables. Do not automatically produce an SRS, implementation or another research cycle; the presentation's requirements overview is not the full SRS.
