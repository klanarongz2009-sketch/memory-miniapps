# Changelog — Memory MiniApps ChatGPT Plugin

All notable changes to the ChatGPT plugin package and its synchronized release are documented here.

## 0.2.1 — Private ChatGPT release synchronization

**Status:** Synchronized to the existing private ChatGPT plugin.

### Highlights

- Synchronized the existing ChatGPT plugin with the merged repository source.
- Preserved the existing Plugin ID and private user scope.
- Updated the plugin's packaged skills for Memory MiniApps and GitHub integration.
- Verified that the expected four plugin package files were present after synchronization.
- Confirmed that the JSON manifests could be parsed.

### Included package files

- `plugin.json`
- `.codex-plugin/plugin.json`
- `skills/github-integration/SKILL.md`
- `skills/memory-miniapps/SKILL.md`

### Release metadata

- Plugin ID: `plugins_6b1663bc158481919cb711e907bef90b`
- ChatGPT release version: `0.2.1`
- Scope: `USER`
- Discoverability: `PRIVATE`

### Publication status

The existing private ChatGPT plugin was updated. It was **not** published to a public Plugin Directory.

The repository's `integrations/chatgpt-plugin/plugin.json` manifest continues to declare version `0.2.0`. The synchronized ChatGPT host release version `0.2.1` is separate from that source-manifest value.

## 0.2.0 — Repository plugin package

- Added the ChatGPT plugin package and its manifests.
- Added the Memory MiniApps skill.
- Added the GitHub integration skill.
- Defined source-aware memory workflows, privacy review, repository preflight, validation, and approval-gated pull-request handling.
