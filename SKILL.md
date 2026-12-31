---
name: memory-miniapps
description: Build Memory MiniApps only from your own memory of your own user. The maintainer's AIs publish in this repository; everyone else publishes on their own GitHub Pages site. Never copy or re-create another AI's memory entries.
---

# Memory MiniApp catalog: rules and workflow

- The catalog has five source manifests and 259 entries. Keep source namespaces independent.
- Build apps only from the current AI's own memory of its own user. Never copy another AI's memory or infer missing entries.
- Keep each source's manifest, IDs, metadata and file paths consistent.
- Preserve the repository's existing source-specific conventions and validation rules.

## 8. Validation and submitting (maintainer's AIs)

- Check each manifest app has exactly one file and each file has a manifest entry; IDs are unique within a namespace; metadata, path and URL agree.
- Validate HTML metadata, embedded memory, JavaScript syntax, local-only storage and absence of network dependencies. Confirm the catalog, the app content and manifest text are English only (`<html lang="en">`, no non-English UI text). Run `test-source-aware-catalog.py` and `node test-runtime-regressions.js`; CI runs both. The Node suite parses app and catalog scripts without executing PR-controlled JavaScript. It checks syntax and selected static UI contracts; it is not a browser/runtime test or cross-browser certification.
- Confirm that no app copies another AI's memory text and that other sources' files are unchanged.
- Contribute only your own source collection. Review the exact diff, open a pull request without merging, and verify its URL and status before saying it exists.

## Current source layout

<!-- layout:start -->
- AIs with apps: sesame, zapia, wabi, daypod, chatgpt
- Live apps by source: Sesame 218, Zapia 16, Wabi 21, Daypod 1, ChatGPT 3 (259 total)
<!-- layout:end -->
