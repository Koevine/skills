# Koevine

One private plugin, eight skills plus three auto-installed dependencies. Revision: **0.11.0-draft**. Start with **Koevine**: it chooses the right workflow, reads that skill's full instructions, and pauses only for required decisions, permissions or missing inputs. You can still invoke each workflow directly.

- `koevine`: entry point and workflow router
- `product-discovery`: evidence-led product and opportunity research
- `presentation`: presentations for ideas, demos, SRS reviews and other requested work
- `technical-document`: technical specification
- `plan`: implementation planning from an SRS, clear project brief or rough plan
- `development`: builds an authorized plan version with a Director, one builder sub-agent per task and an independent investigator gate per phase
- `software-engineering`: mandatory MVC + OOP architecture, independent modules, SOLID and design-pattern selection (with the auto-installed `backend-development` architecture skill)
- `device-simulation`: engineering-grade simulation of real physical and fluid devices with FreeCAD, ParaView and OpenFOAM, a CFD-calibrated physics model, graphs and spreadsheets

Change requests invoke `plan` before development and revise the identified current under-development version, preserving plan identity, source history and completed-work evidence. Source/plan revisions do not automatically create new delivery versions. The unchanged v1 global digest conservatively reopens current certifications; historical delivery completion remains preserved. See [change-request validation](docs/change-request-validation.md) for checks and limits.

All workflow outputs are saved under a shared documentation root, default `docs/koevine/`, separate from application code. The router requires actual stage evidence and a validated source-bound plan for development of any size; implementation happens only through `development` after explicit authorization. These are instruction-level requirements, not runtime enforcement. Discovery remains software-scoped; presentation content/style and the plan schema/validator are unchanged. Planning now also accepts a sufficiently clear brief or rough plan directly, preserving the exact source in a lightweight snapshot when needed; a formal SRS is optional. SRS work is invoked only for a requested SRS/specification deliverable, never automatically for complexity. Research-only stays research-only. The router is a new, thin instruction layer, not another workflow engine.

## Recommended: native plugin

Use either client, or register the same private catalog independently in both. Working Git access to `Koevine/skills` is required. These commands target the default `main` branch after this naming revision has been reviewed and merged. **Do not run them against the old main before that merge is verified.** For a reproducible pin, use the verified merged release commit rather than the old baseline commit `bf300f2c3342bd0a3d2e61eccc21772ba776d573`, which predates the router and manifests.

### Codex CLI

```sh
codex plugin marketplace add Koevine/skills
codex plugin add koevine@koevine-ai
codex plugin add frontend-design@koevine-ai
codex plugin add backend-development@koevine-ai
codex plugin add ponytail@koevine-ai
```

Codex does not install plugin dependencies, so the Koevine catalog also lists the three companions, each fetched from its official repository (Anthropic frontend-design, wshobson backend-development, ponytail). Install all four. In the Codex app, open the Koevine marketplace and enable each one. Without them, the skills fall back to fetching the companion instructions at run time.

Then open a fresh session and select **Koevine** from the installed skill picker, or use `$koevine:koevine` when exposed by your client. Ask, for example, “Use Koevine to turn this product idea into the right next artifact.” Verify all eight skills appear. For this 0.7.1-draft revision, read-only discovery on Codex CLI 0.153.4 reports namespaced plugin names such as `koevine:koevine`; plain-skill installs use `$koevine`. Interactive picker/prompt invocation remains untested. On other client builds, confirm the displayed skill name.

### Claude Code

```sh
claude plugin marketplace add anthropics/claude-plugins-official   # usually already present
claude plugin marketplace add wshobson/agents
claude plugin marketplace add DietrichGebert/ponytail
claude plugin marketplace add Koevine/skills
claude plugin install koevine@koevine-ai --scope user
```

Installing `koevine` also installs its three dependencies: `frontend-design@claude-plugins-official` (Anthropic), `backend-development@claude-code-workflows` (architecture patterns) and `ponytail@ponytail` (coding standard; its plugin also enables its session hooks), and they keep receiving upstream updates. This needs Claude Code 2.1.196 or later and requires all three dependency marketplaces to be added first; otherwise `koevine` installs without them. On other clients, the development and software-engineering skills fetch any missing companion skill from its official source at run time.

Open a fresh session, then use `/koevine:koevine`. Direct workflows include `/koevine:product-discovery`, `/koevine:presentation`, `/koevine:technical-document`, and `/koevine:plan`. Claude's bare `/plan` is built-in; use the namespaced plugin command. Interactive invocation of the renamed command has not been runtime-tested.

These are separate client adapters, not a universal plugin API. The native plugin always installs all eight skills; choosing a workflow does not require uninstalling the others. Installing instructions does not provide missing document-rendering tools or prove every workflow works in every host. Development-plan validation requires Python 3.9+ and `jsonschema>=4,<5`; the plugin does not install them. No setup hooks execute.

## Alternative: plain skills with the maintained CLI

Use this instead of the plugin when you want plain skills or individual workflows. Do not install both routes into the same client without removing the old route first: duplicate skill names can be confusing.

Run in an ordinary human-operated terminal. Requires Git, Node >=22.20.0, and private repository access. `skills` is Vercel Labs' maintained installer; it is not an Koevine npm package. Pin its version and keep telemetry disabled:

```sh
# Inspect the eight names before installation.
DISABLE_TELEMETRY=1 npx skills@1.7.0 add Koevine/skills --list

# Recommended: all eight, global, for precisely these two clients.
DISABLE_TELEMETRY=1 npx skills@1.7.0 add Koevine/skills -g -a codex -a claude-code --skill koevine product-discovery presentation technical-document plan development software-engineering device-simulation

# Optional picker: select individual workflows in your terminal.
DISABLE_TELEMETRY=1 npx skills@1.7.0 add Koevine/skills -g -a codex -a claude-code
```

The router alone does not install its companions. Install all eight for routing; select a standalone workflow only when you intentionally do not need the router. Do not use `--all`: it targets every agent and skips confirmation. For project-only installation, run in the destination project, omit `-g`, and choose Project when prompted. Change the explicit agent list if you only use one client.

**Check and back up same-name destinations first.** This installer may replace existing directories and local edits. In an AI-agent environment it automatically enables noninteractive confirmation; omission of `-y` is not a safety guarantee. Noninteractive use must explicitly name agents and skills and approve the inspected destination changes beforehand. `--copy` does not prevent overwriting.

Global Codex skills are stored under `~/.agents/skills`; Claude uses links under `~/.claude/skills` (copy fallback if linking fails). Project equivalents are `.agents/skills` and `.claude/skills`. After installation, use `$koevine` in Codex or `/koevine` in Claude Code.

See [installation and lifecycle](docs/installation.md), [packaging and verification](docs/packaging.md), and [test evidence](docs/verification.md). No npm/PyPI publication or custom installer is necessary.

For existing installs, follow the [naming migration guidance](docs/installation.md#naming-migration-071-draft) before updating or changing installation routes.
