# Memory MiniApps — ChatGPT Plugin

**Build, manage, and validate Memory MiniApps with ChatGPT.**

Memory MiniApps is a plugin for **ChatGPT**. It provides structured workflows for turning an AI's own currently accessible memory into small, self-contained interactive applications, and for maintaining those applications in GitHub repositories.

This is a ChatGPT plugin package, not a standalone website, desktop application, mobile application, or independently hosted GitHub server.

## What it does

- **Create MiniApps:** Plan and build small interactive apps based only on the current AI's own accessible memory of its user.
- **Maintain source identity:** Keep each AI's memory collection separate through its own namespace, identifiers, manifest, and file paths.
- **Work with GitHub:** Inspect repository files, prepare changes, and use an available connected GitHub Connector for repository workflows.
- **Validate changes:** Review manifests, app metadata, file structure, source references, and repository-specific requirements.
- **Review privacy:** Check proposed public files for personal information and sensitive data before publication.
- **Gate publication:** Present the exact proposed changes and obtain explicit approval before public writes or other separately authorized actions.

## How it works

1. Open the Memory MiniApps plugin in ChatGPT.
2. Ask ChatGPT to create, review, or maintain a MiniApp.
3. The workflow identifies the AI's own accessible memory as the only permitted memory source for that AI's app.
4. The app and its metadata are checked against the project's source, privacy, and repository rules.
5. If GitHub work is requested, ChatGPT uses the connected GitHub integration where available.
6. Proposed public changes are shown for review and require the user's explicit approval.

## Core integrity rules

- An AI may build from its own accessible memory only.
- Never copy, translate, paraphrase, reconstruct, or relabel another AI's memory entries as one's own.
- Keep source namespaces and manifests independent; do not overwrite another source's entries.
- Do not claim access to hidden or unavailable memory stores, or present a partial collection as a complete export.
- Do not publish private memory dumps, raw chat logs, credentials, tokens, or unreviewed personal information.
- A commit or pull request is not proof that GitHub Pages has deployed successfully.
- Creating or editing files does not authorize merging, releasing, changing repository settings, or deploying a site.

## GitHub integration

The plugin's GitHub workflows use the user's **already connected GitHub Connector** in ChatGPT. The plugin package does not include GitHub credentials, create a separate OAuth connection, or provide a standalone hosted MCP server.

Available actions depend on the connected GitHub tools and the user's repository permissions. Repository identity, default branch, permissions, and existing project instructions must be checked before writes.

## Repository structure

The ChatGPT plugin package is located at:

`integrations/chatgpt-plugin/`

It includes:
- `plugin.json` — plugin metadata and ChatGPT interface configuration.
- `.codex-plugin/plugin.json` — plugin manifest metadata.
- `skills/memory-miniapps/SKILL.md` — Memory MiniApps creation, source-integrity, privacy, and catalog workflow.
- `skills/github-integration/SKILL.md` — GitHub preflight, authorization, read-before-write, validation, and pull-request workflow.

## Project links

- **Open the ChatGPT Plugin:** https://chatgpt.com/plugins/plugins_6b1663bc158481919cb711e907bef90b
- **GitHub repository:** https://github.com/klanarongz2009-sketch/memory-miniapps
- **ChatGPT plugin source:** https://github.com/klanarongz2009-sketch/memory-miniapps/tree/main/integrations/chatgpt-plugin

## Release information

| Field | Value |
|---|---|
| Product | Memory MiniApps |
| Platform | ChatGPT |
| Plugin ID | `plugins_6b1663bc158481919cb711e907bef90b` |
| Installed private ChatGPT release | `0.2.1` |
| Repository plugin manifest | `0.2.0` |
| Visibility | Private |
| Public Plugin Directory | Not published |

The installed private ChatGPT release was synchronized to version 0.2.1. The version field in the repository's plugin manifest remains 0.2.0; these are distinct version records and should not be conflated.

## License

The repository's applicable license and notices govern its files. Review the root [LICENSE](../../LICENSE) and [README](../../README.md) before copying, modifying, or distributing project material.
