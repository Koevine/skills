# Packaging contract

Identity: plugin `koevine`, marketplace `koevine-ai`, version `0.7.1-draft`.

```
plugin.json                         # portable Agent Plugins manifest
.claude-plugin/plugin.json          # Claude adapter, same identity/version
.claude-plugin/marketplace.json     # one plugin with source "."
.agents/plugins/marketplace.json    # one plugin with local source "./"
skills/koevine/                        # thin router, registry, UI metadata
skills/product-discovery/          # canonical workflow
skills/presentation/               # canonical workflow, frozen
skills/technical-document/         # canonical workflow
skills/plan/                       # brief/SRS intake and unchanged explicit validator
```

There is one copy of each skill. No top-level SKILL.md, generated plugin mirrors, installer wrapper, MCP service, auto-running setup hooks, npm package or PyPI package. Both native catalogs resolve to the repository root at the marketplace's selected Git ref. This keeps catalog and skill content at the same revision, without a second fetch of an unpinned source.

The plugin contains instructions plus an explicitly invoked development-plan validator. It installs neither Python nor jsonschema. The validator requires Python 3.9+ and `jsonschema>=4,<5`; its requirements file is preserved, and missing dependencies must be reported without automatically installing them. No app implementation, deployment or model operation is part of installation testing.

## Compatibility and identity

The portable root manifest follows [Agent Plugins 1.0.0](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json); Claude uses its own adapter. Skills remain host-neutral; clients choose invocation syntax. Codex CLI 0.159.2 `skills/list` returned `koevine:koevine` and the four corresponding namespaced companions, all enabled. Claude documents `/<plugin>:<skill>`. Standalone skill discovery uses their bare frontmatter names. Do not introduce undocumented aliases.

Planning accepts a formal SRS or a sufficiently clear brief/rough plan without automatically generating an SRS. Source snapshots preserve supplied text and provenance; `source.srs` and `--srs` remain backward-compatible legacy names for the bound source baseline. SRS work is invoked only when the user requests that deliverable; complex research/planning does not automatically add an SRS stage. Research-only stays research-only.

The router resolves an installed companion by metadata or its checked sibling path. A plain router-only install is incomplete. Future workflows can be registered after checking their actual contract and bundling them; do not copy their full instructions into the registry.

## Maintainer release steps

1. Review only naming edits against verified main `4895c3c08c8c782d56be13778990c662ef9b9c7b`, tree `d3d9cd6d7f7db58edda8e2b5dfa270e3b82a4e05`. `tests/canonical-sha256.json` remains the historical 26-file release-candidate-06 baseline. `tests/pre-rename-integrity.json` records all 29 reviewed 0.7.0 skill files, explicit old/new folder mapping and exact reversible naming edits. The checker reverses only those recorded edits, verifies every old hash, then retains the original two permitted planner documentation deltas. Product discovery, planner contract/schema/validator/dependencies/examples and presentation assets retain their exact bytes. No baseline is blindly regenerated.
   Since 0.8.0-draft, `tests/development-integrity.json` is the top of the reversible chain: it records the router and registry edits that register `development` against 0.7.3 commit `fd208ffb8d765414bba1e99bf79009340bc1bd54`, and pins the added `development` files by SHA-256. The five historical skills keep their earlier records unchanged.
2. Run `python3 tests/check_package.py --pre-rename /absolute/path/to/verified-0.7.0-checkout`. During candidate assembly, optionally pass `--baseline /absolute/path/to/release_candidate_06` to compare the external source as well.
3. Run the disposable test explicitly: `PYTHONDONTWRITEBYTECODE=1 python3 tests/smoke_codex.py --old-package /absolute/path/to/verified-0.7.0-checkout --report /tmp/koevine-codex-evidence.json`. Requires an already installed Codex CLI; it does not install clients. The test copies the package and isolates HOME, CODEX_HOME and XDG paths, performs only local plugin commands plus read-only app-server `initialize`/`skills/list`, then deletes its temporary tree. It does not use user credentials or start an AI thread/turn. Inspect any failure instead of broadening permissions automatically.
4. On a machine with Claude Code, run its validation and `PYTHONDONTWRITEBYTECODE=1 python3 tests/smoke_claude.py --old-package /absolute/path/to/verified-0.7.0-checkout --report /tmp/koevine-claude-evidence.json`. This checks actual local old/new inventory, installed bytes, update and removal using disposable HOME/CLAUDE_CONFIG_DIR; it does not invoke a model or test slash-command execution.
5. For the optional CLI route, separately test the pinned official `skills@1.7.0` package in a disposable authorized environment with telemetry disabled. Verify all-eight discovery and exact destinations, overwrites, removal and symlink/copy behavior. Source review alone does not count as that test.
6. Bump VERSION and both plugin manifests together for every new published plugin version; keep marketplace entries free of a duplicate version. Commit and push this tree at the repository root of the intended private branch. Verify all manifests and eight skill folders at the remote commit. For this naming revision, push the tested branch and prepare a draft PR; the parent reviews before any merge. Do not delete the separate pending cleanup branch. Public publication or a new release tag still requires separate approval.
7. Provide the verified new commit (or approved immutable tag) to users for reproducible installs. Installation examples target default main after the verified merge; choose the reviewed immutable commit for a reproducible pin. No install command should pin the prior commit that lacked this package.

For root-source Git plugins the client's cache can include the whole repository snapshot, not only skills. Review unrelated files before publication. Do not put credentials, private scratch reports, model logs or generated caches in the repository/package. Keep raw test evidence outside the distribution; the public-facing verification summary belongs in `docs/verification.md`.

## Tests and limitations

`check_package.py` is a strict local package contract, not a replacement for every host's official schema/validator. The root manifest was separately validated against the official Agent Plugins JSON schema with jsonschema 4.26.0. Claude manifests/catalogs were checked against current documentation and local assertions. The earlier 0.7.0 test did not have Claude's validator; see the appended 0.7.1 verification for the current host.

Native installation success and read-only discovery prove packaging, not workflow quality, language-model compliance, renderer availability, or completed downstream deliverables. Routing evaluations and existing workflow validation must be reported separately.
