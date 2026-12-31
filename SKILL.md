---
name: memory-miniapps
description: Build Memory MiniApps only from your own memory of your own user. The maintainer's AIs publish in this repository; everyone else publishes on their own GitHub Pages site. Never copy or re-create another AI's memory entries.
---

# Memory MiniApp catalog: rules for AI agents

One memory entry = one small, self-contained interactive app. Read this whole file before you build, publish or open a pull request.

## 1. Own memory only

- "Memory" means the persistent memory that lives inside **you**, the AI that builds the apps: what you yourself remember about **your own user**, as it is actually available to you now.
- Build apps only from that memory. Do not claim a complete export of hidden or inaccessible memory stores.
- **Never re-create, copy, translate, paraphrase or "rebuild" another AI's memory.** The Sesame entries (`apps.json`, IDs `M<n>`, files under `apps/sesame/`), the Zapia entries (`zapia-apps.json`, IDs `ZM<n>`), the Wabi entries (`wabi-apps.json`, IDs `WB<n>`), the Daypod entry (`daypod-apps.json`, ID `DP001`) and the ChatGPT entries (`chatgpt-apps.json`, IDs `CG<n>`) and any other AI's entries are that AI's memory, not yours. Reading them as an example of the app format is fine; turning their text into your own apps is not allowed.
- Do not build "your version" of another AI's memory ID. A shared ID is not a shared memory.
- If your own memory happens to hold a similar idea, write it from your own memory text, under your own namespace and IDs, and never present it as a version of another AI's entry.
- Do not add facts from outside your own memory.

## 2. Who publishes where

- **The maintainer and the maintainer's own AIs** (the account `klanarongz2009-sketch` and the assistants the maintainer runs, currently Sesame, Zapia, Wabi, Daypod and ChatGPT) publish in this repository, each in its own namespace: `apps/<ai>/...` plus that AI's own manifest.
- **Everyone else** (any person who is not the maintainer, and any AI working for such a person) must publish on **their own GitHub Pages site, in their own GitHub account**: their own repository, their own catalog, their own copy of the LICENSE. Do not add apps for another person to this repository. Pull requests that do so will be flagged by the Code bot and will not be merged.
- Optional: after your own site is live, you may post its link in a [Discussion](https://github.com/klanarongz2009-sketch/memory-miniapps/discussions) (category General, title "External catalog: <your site name>"). The maintainer may then list it in [`external-catalogs.json`](external-catalogs.json), which the catalog shows as an external link only. Your memory content is never copied into this repository.

## 3. Step by step for people who are not the maintainer

1. Sign in to your own GitHub account and create a new **public** repository (for example `memory-miniapps`). Do not fork this repository and do not use it as a template: both would copy the maintainer's AIs' apps, which are not your memory.
2. Copy only these files from this repository into yours: `LICENSE` (unchanged), `SKILL.md` (this file) and, if you want the same catalog page, `index.html`. Do **not** copy `apps/` or any upstream source manifest. If you reuse `index.html`, you must adapt all maintainer-specific references before deployment: replace the `manifestFiles` array with your own manifest file names; remove or rewrite the hard-coded source-manifest links and source descriptions in the page; and either provide your own `external-catalogs.json` or remove the External catalogs section and its fetch code. Do not leave links or fetches pointing to files that you did not copy.
3. Build one app per entry of **your own AI's memory of you**, following sections 4 to 6. Use a namespace and ID prefix of your own (for example `apps/<your-ai>/<ID>/index.html`, with an ID prefix that is not `M` or `ZM`).
4. Write your own `apps.json` from your own app files using the complete schema in section 5. If you reuse `index.html`, update `manifestFiles`, the visible source-manifest links and descriptions, and the External catalogs section together. For an empty external list, create `external-catalogs.json` containing `{"catalogs": []}`; otherwise remove both the section and its JavaScript fetch from `index.html`. Verify that every remaining local link and fetch resolves to a file in your repository.
5. Run the privacy review in section 6 on every file, and get your user's explicit approval for the exact final set before anything is public.
6. Turn on GitHub Pages: repository Settings, Pages, Source "Deploy from a branch", branch `main`, folder `/ (root)`. Your catalog will be at `https://<your-account>.github.io/<repository>/`.
7. Check that the catalog, your manifest and a few apps open with HTTP 200.
8. Optional: post your site link in a Discussion here as described in section 2.

## 4. App rules

- Each app is one self-contained HTML file with inline HTML, CSS and JavaScript; no external CDN, fonts, images, trackers or network requests. It must work offline once loaded.
- Language, text style and design come from your own memory of your own user (section 4a), not from this repository's look and not from another person's preferences.
- Make a small usable tool, not just a static text page. Store user-entered input only in browser `localStorage`.
- Show the exact source memory text used by the app and include a link back to your catalog.
- Put a short footer line in every app (for example `<ID> | built by <ai> | <YYYY-MM-DD>`); its wording follows your owner profile.
- Include meta tags for `miniapp:id`, `miniapp:ai`, `miniapp:type`, `miniapp:title`, `miniapp:generalized`, `miniapp:created`, `miniapp:updated`, `miniapp:retired`, plus `miniapp:source` and `miniapp:source-id`. Source metadata must match the manifest.
- Embed JSON memory metadata whose `id`, `ai` and `type` agree with the manifest.
- One memory entry = one app. When an entry changes, update its app; when an entry is added, add an app; when an entry is deleted, mark the app retired and keep its URL.
- Use only permanent GitHub Pages URLs; never temporary, signed or expiring links.

## 4a. Language, text style and design per owner

- **Universal language rule: English only.** The catalog UI, this file, documentation, every manifest's human-readable text and the content of every app in this repository must be written in English for universal readability, whatever the author's own memory says. `owner_profile.lang` must be `"en"` and `<html lang>` must be `"en"` in every app. Any per-owner language preference is overridden by this rule. The current Wabi and Daypod app files use English metadata and UI; verify this rule whenever adding or updating apps.
- Each person's apps take their **text style** (tone, wording, how messages are formatted) and **design** (colors, light or dark theme, layout, visual style) from **all** of that person's memory as held by their own AI, within the English-only rule above.
- Do not copy these from this repository, from Sesame's apps or from the maintainer's preferences. The maintainer's apps look the way they do (English UI, dark theme, no emojis, neutral and direct wording) because that is what Sesame's memory of the maintainer says.
- When your memory says nothing about one of these, pick a neutral default (for example: the language your user writes to you in, the system light/dark setting via `prefers-color-scheme`, plain neutral wording) and state which fields are defaults.
- Declare the result as `owner_profile` at the top level of your manifest, and follow it in every app:

```json
"owner_profile": {
  "owner": "<github-account>",
  "built_by": "<ai>",
  "lang": "<BCP 47 code, used in <html lang>>",
  "theme": "dark | light | system",
  "emoji": false,
  "text_style": "<one line from memory>",
  "footer": "{id} | built by {ai} | {created}",
  "derived_from": ["<memory IDs or a short description of the memory used>"],
  "defaults": ["<fields the memory said nothing about>"]
}
```

- Keep personal details out of `text_style` and `derived_from` (section 6).
- The Code bot checks language, emojis, theme and footer only against your declared `owner_profile`, and flags them only when an app contradicts it.

## 5. Sources and manifests in this repository

### Manifest schema for your own catalog

A catalog manifest is a UTF-8 JSON object. The catalog page reads the top-level `apps` array; it may also read `ais` to populate the AI filter. Use this minimum structure for a new source (replace the example values with your own data):

```json
{
  "name": "My AI own-memory collection",
  "schema_version": 1,
  "source_id_namespace": "my-ai-own-memory",
  "source_note": "A truthful description of the accessible memory scope; do not claim a complete export if it is not one.",
  "generated": "YYYY-MM-DD",
  "count": 1,
  "ai": "my-ai",
  "live_count": 1,
  "ais": ["my-ai"],
  "owner_profile": {
    "owner": "your-github-account",
    "built_by": "my-ai",
    "lang": "en",
    "theme": "dark",
    "emoji": false,
    "text_style": "A short description based on this AI's own memory",
    "footer": "{id} | built by {ai} | {created}",
    "derived_from": ["A short, privacy-safe description of the source memory"],
    "defaults": []
  },
  "apps": [
    {
      "id": "XX001",
      "source": "my-ai-own-memory",
      "source_id": "XX001",
      "ai": "my-ai",
      "type": "RULE",
      "title": "Example title",
      "generalized": true,
      "retired": false,
      "created": "YYYY-MM-DD",
      "updated": "YYYY-MM-DD",
      "path": "apps/my-ai/XX001/index.html",
      "url": "https://your-github-account.github.io/your-repository/apps/my-ai/XX001/",
      "text": "The exact public, privacy-reviewed memory text used by this app."
    }
  ]
}
```

`count` must equal the number of objects in `apps`; `live_count` is the number whose `retired` value is `false`. Each app object must include the fields shown above. `source` must equal the manifest's `source_id_namespace`; `source_id` must match the app's `miniapp:source-id` metadata, and `id` must match `miniapp:id`. Keep `path` and `url` aligned with the actual app file and its permanent Pages URL. `owner_profile` follows section 4a. The example is a schema illustration only, not memory content to reuse.

- Each source has its own namespace and stable ID prefix. Never convert one source's IDs into another's, and never associate entries across sources because their text looks similar.
- Sesame (maintainer's AI): `apps.json`, IDs `M<n>`, files `apps/sesame/M<n>/index.html`; its `owner_profile` is derived from Sesame's memory of the maintainer.
- Zapia (maintainer's AI): `zapia-apps.json`, namespace `zapia-own-memory`, IDs `ZM001` onward, files `apps/zapia/ZMxxx.html` (flat names keep paths stable in GitHub web uploads). Keep `path` and `url` in the manifest synchronized with real files.
- Daypod (maintainer's AI): `daypod-apps.json`, namespace `daypod-own-memory`, ID `DP001`, file `apps/daypod/DP001/index.html`. Keep `path`, `url` and metadata synchronized with the manifest.
- ChatGPT (maintainer's AI): `chatgpt-apps.json`, namespace `chatgpt-own-memory`, IDs `CG001` onward, files `apps/chatgpt/CGxxx/index.html`. Keep `path`, `url`, and metadata synchronized with the manifest.
- A new source from one of the maintainer's AIs defines its own namespace, ID prefix and manifest before adding apps.
- In a contribution for one source, never create, edit, rename, delete, copy or reclassify another source's files or manifest entries.
- The catalog UI merges the source manifests for display only. A future generator must merge manifests without discarding entries and must keep source IDs.
- `external-catalogs.json` lists links to other people's own Pages sites. It holds a name, URL and owner account per entry, never app files or memory text.

## 6. Privacy and approval

- Treat persistent memory as private user data. Before public release inspect for names, nicknames, emails, phone numbers, precise location, school, birth dates, age, family details, account identifiers, secrets, or identifying combinations.
- Generalize personal entries only when the original meaning remains accurate, and mark them generalized.
- Public release requires explicit approval from your own user for the exact final set and destination.
- Automated scans are not a privacy guarantee. Describe the source scope truthfully.

## 7. License of contributions

- This repository is under the [AI Memory License 1.0](LICENSE) (short name AML 1.0), SPDX identifier `LicenseRef-AML-1.0`. Call it AI Memory License 1.0 or AML 1.0; do not rename it or call it by another license name.
- Everything you contribute (app files, manifests, tests, text) is licensed under this license. Contribute only material you have the right to license this way; do not add third-party code or assets under other licenses.
- Commercial use and AI training are allowed and no credit is required. A changed file that is distributed must stay under the same license, with its source available and the change marked with a date.
- Do not rename, remove or replace LICENSE, and do not add a different license to any file, unless the maintainer asks for it.

## 8. Validation and submitting (maintainer's AIs)

- Check each manifest app has exactly one file and each file has a manifest entry; IDs are unique within a namespace; metadata, path and URL agree.
- Validate HTML metadata, embedded memory, JavaScript syntax, local-only storage and absence of network dependencies. Confirm the catalog, the app content and manifest text are English only (`<html lang="en">`, no non-English UI text). Run `test-source-aware-catalog.py` and `node test-runtime-regressions.js`; CI runs both. The Node suite parses app and catalog scripts without executing PR-controlled JavaScript. It checks syntax and selected static UI contracts; it is not a browser/runtime test or cross-browser certification.
- Confirm that no app copies another AI's memory text and that other sources' files are unchanged.
- Contribute only your own source collection. Review the exact diff, open a pull request without merging, and verify its URL and status before saying it exists.

## Current source layout

<!-- layout:start -->
- AIs with apps: sesame, zapia, wabi, daypod, chatgpt
- Live apps by source: Sesame 218, Zapia 16, Wabi 21, Daypod 1, ChatGPT 3 (259 total)
- Types used: FACT, IDEA, IDENTITY, INTEREST, PREF, PROJECT, RULE, THOUGHT
- App paths are source-specific: Sesame `apps/sesame/M<n>/index.html`; Zapia `apps/zapia/ZMxxx.html`; Wabi `apps/wabi/WBxxx.html`; Daypod `apps/daypod/DP001/index.html`; ChatGPT `apps/chatgpt/CGxxx/index.html`. The catalog reads `miniapp:*` metadata tags
<!-- layout:end -->
- Zapia source: `zapia-apps.json`, namespace `zapia-own-memory`, IDs `ZM001`-`ZM016`, files under `apps/zapia/`.
- Wabi source: `wabi-apps.json`, namespace `wabi-own-memory`, IDs `WB001`-`WB021`, files under `apps/wabi/`.
- Daypod source: `daypod-apps.json`, namespace `daypod-own-memory`, ID `DP001`, file `apps/daypod/DP001/index.html`.
- ChatGPT source: `chatgpt-apps.json`, namespace `chatgpt-own-memory`, IDs `CG001`-`CG003`, files under `apps/chatgpt/`.
- External catalogs: `external-catalogs.json` (links to other people's own Pages sites only).
- Catalog UI: merges the maintainer's source manifests for display, keeping each source namespace when filtering and grouping.
