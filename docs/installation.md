# Installation and lifecycle

## What the bundle accepts

Use Koevine for a single requested deliverable or a combined workflow. Development planning can start directly from an SRS, a sufficiently clear project brief or a rough plan; it preserves supplied content in an exact-byte source snapshot when necessary. A formal SRS is optional. SRS work uses technical-document only when an SRS/specification deliverable is requested; complexity alone does not add one. Research-only requests stay research-only. Installation does not authorize application implementation or execution.

## Access, scope and reproducibility

All examples are POSIX-shell commands for a user-operated terminal. Git credentials must already work for the private repository. Use an existing SSH key/agent or HTTPS credential helper; never embed tokens in command lines, manifests or URLs. Do not bypass host-key or browser security warnings. No new credential setup is performed by this package.

The short commands use the repository default branch, `main`, after the reviewed distribution is merged. They become usable only after the maintainer verifies that merge and its five skills/catalogs on the remote; the old main is not this release. The naming revision awaits review; do not assume default main contains the renamed skills until its merge is verified. For reproducible rollouts, use the verified merged release commit SHA (or an immutable release tag containing all five skills and both catalogs). An old SHA is not a valid pin for new files. Native catalogs resolve their root source within the selected marketplace checkout, avoiding a second independent fetch of default main.

For this 0.7.1-draft revision, isolated local CLI lifecycle tests passed on macOS with Codex 0.153.4 and Claude Code 2.1.270. Codex read-only app-server discovery and Claude parsed component inventory verified the renamed skills. Interactive picker/prompt invocation, model workflow execution, private client Git transport and remote marketplace upgrades remain untested. Codex 0.159.2 results in [the exact matrix](verification.md) belong to the historical 0.7.0-draft revision.

## Codex plugin

```sh
# Inspect installed state.
codex plugin marketplace list --json
codex plugin list --marketplace koevine-ai --json

# Refresh this Git marketplace, then install its current plugin version.
codex plugin marketplace upgrade koevine-ai
codex plugin add koevine@koevine-ai

# Uninstall the plugin; optionally unregister its catalog.
codex plugin remove koevine@koevine-ai
codex plugin marketplace remove koevine-ai
```

Restart the session to refresh loaded skills. `marketplace upgrade` refreshes Git snapshots, not arbitrary local directories. It was not end-to-end verified against this private repository. Check the installed version after upgrades; maintainers must bump the plugin version for each release. For a local checkout, update that checkout deliberately, then re-add the plugin; do not run `marketplace upgrade` on a local source.

To switch marketplace branch/ref, first inspect the existing registration, remove the plugin/catalog, and register the chosen ref explicitly before reinstallation. Do not silently replace an existing `koevine-ai` registration pointing to an unrelated catalog. For immutable Git pinning, Codex supports `--ref <verified-packaging-sha>`; its private remote path is documentation/help verified, not exercised here.

## Claude plugin

```sh
claude plugin list
claude plugin marketplace list
claude plugin marketplace update koevine-ai
claude plugin update koevine@koevine-ai --scope user
claude plugin uninstall koevine@koevine-ai --scope user
claude plugin marketplace remove koevine-ai
```

Run only the operation you intend. Project/local scopes must be managed with their matching scope rather than uninstalling a different user-scoped copy. Native plugin management controls the bundle as a unit; plain-skill `skillOverrides` do not manage its individual plugin skills. Leave automatic catalog updates off for a controlled release rollout. Branch/tag selection uses `#ref`; an immutable tag is preferable for a documented Claude release pin. Fresh sessions load updates. The 0.7.1-draft local Claude CLI lifecycle was tested in a disposable configuration; interactive slash invocation and private remote transport remain untested.

## Plain-skills lifecycle

```sh
DISABLE_TELEMETRY=1 npx skills@1.7.0 list -g -a codex -a claude-code

# Remove the complete global plain-skill bundle, when intentionally switching routes.
DISABLE_TELEMETRY=1 npx skills@1.7.0 remove koevine product-discovery presentation technical-document plan -g -a codex -a claude-code
```

For project removal, run in that project and omit `-g`. You may name only a specific skill if that is the intended removal. Ensure names belong to this installation and back up edits before removal; do not remove unrelated skills that happen to have the same name.

For controlled upgrades, repeat the explicit all-five `add` command from the README with the new verified branch/tag/SHA and the same agent list after checking collisions. `owner/repo#ref` selects a Git revision; `owner/repo@name` selects a skill, not a version. `DISABLE_TELEMETRY=1` disables this CLI's telemetry and audit requests, avoiding sending private catalog identifiers to that endpoint. It does not prevent the required npm registry and Git requests.

The upstream `update <skill> -g` command exists, but can replace local edits and does not preserve the explicit two-agent selection in its internal re-add. Prefer explicit re-add for a controlled rollout. A recorded immutable SHA will not advance to a newer release. There is no documented read-only `check` command in this pinned CLI version.

## SSH and local-checkout alternatives

If shorthand authentication fails, first verify the user's existing authenticated Git access outside the installer. Explicit SSH avoids protocol guessing:

```sh
codex plugin marketplace add git@github.com:Koevine/skills.git
claude plugin marketplace add git@github.com:Koevine/skills.git
DISABLE_TELEMETRY=1 npx skills@1.7.0 add git@github.com:Koevine/skills.git -g -a codex -a claude-code --skill koevine product-discovery presentation technical-document plan
```

For a known checkout containing these root manifests, use its absolute directory as the native marketplace source, followed by the same plugin install command. Inspect its current revision first. Claude local marketplaces may load in place; keep that directory available. Do not register a raw `marketplace.json` HTTP URL: root-relative sources need the whole checkout.

## Sources

- [OpenAI plugin packaging and root-relative catalog sources](https://developers.openai.com/plugins/build/plugins)
- [Claude installation](https://code.claude.com/docs/en/plugins/install)
- [Claude marketplace refs, private access and version updates](https://code.claude.com/docs/en/plugins/host-marketplace)
- [Vercel Labs skills CLI](https://github.com/vercel-labs/skills/tree/v1.7.0)
- [CLI authentication/ref implementation](https://github.com/vercel-labs/skills/blob/v1.7.0/src/git.ts)
- [CLI collision behavior](https://github.com/vercel-labs/skills/blob/v1.7.0/src/installer.ts)
- [CLI telemetry controls](https://github.com/vercel-labs/skills/blob/v1.7.0/src/telemetry.ts)

## Naming migration (0.7.1-draft)

| Previous skill | Current skill | Native Claude command |
| --- | --- | --- |
| technical-srs | technical-document | `/koevine:technical-document` |
| development-planning | plan | `/koevine:plan` |
| idea-presentation | presentation | `/koevine:presentation` |
| product-discovery | product-discovery | `/koevine:product-discovery` |
| koevine | koevine | `/koevine:koevine` |

This changes naming only. Technical Document retains its existing SRS workflow. The planner schema ID `urn:development-planning:plan:1.0.0`, `schema_version`, `source.srs`, `--srs`, validator semantics and plan/example data remain unchanged; existing plans need no schema migration. There are no old-name skill copies or aliases.

For native installs, retain plugin `koevine@koevine-ai` and marketplace `koevine-ai`, refresh the reviewed Git ref and update the version using the client commands above. Start a fresh session and verify exactly five renamed plugin skills. Codex names are `$koevine:plan`, `$koevine:presentation`, `$koevine:technical-document`, `$koevine:product-discovery` and `$koevine:koevine`. Claude bare `/plan` is a built-in command; use `/koevine:plan`. CLI inventory validation is not proof of interactive prompt invocation.

For plain installs, first record each installed skill's source/revision and inspect both old-name destinations and new-name destinations for each selected client and scope. The generic names `plan` and `presentation` can collide with unrelated skills. Back up local edits outside every discovery directory. Move/remove only old-name folders or links proven to belong to this repository, using the prior installer and matching scope when appropriate; never remove another owner's `plan`, `presentation` or `technical-document`. If a new-name destination belongs to another skill, stop that migration and choose the namespaced native plugin instead after preserving the old install. Install the reviewed renamed package only into inspected fresh destinations. Reopen the client, verify the names and absence of stale Koevine old names, and keep backups for rollback. Do not install both routes simultaneously.

On rollback, uninstall the new native plugin before restoring the previous reviewed version, or move only this repository's renamed plain copies outside discovery and restore its recorded old folders. Keep unrelated skills intact. Test results are local CLI lifecycle evidence; private remote upgrades and the maintained npx route have not been exercised in this revision.
