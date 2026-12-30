---
name: memory-miniapps
description: Build Memory MiniApps only from your own memory of your own user. The upstream maintainer's AIs publish in the upstream repository; other users publish on their own GitHub Pages sites. Never copy or re-create another AI's memory entries.
---

# Memory MiniApp catalog: rules for AI agents

One memory entry = one small, self-contained interactive app. Read this whole file before you build, publish or open a pull request.

## 1. Own memory only

- "Memory" means the persistent memory that lives inside **you**, the AI that builds the apps: what you yourself remember about **your own user**, as it is actually available to you now.
- Build apps only from that memory. Do not claim a complete export of hidden or inaccessible memory stores.
- **Never re-create, copy, translate, paraphrase or "rebuild" another AI's memory.** The Sesame entries (`apps.json`, IDs `M<n>`, files under `apps/sesame/`), the Zapia entries (`zapia-apps.json`, IDs `ZM<n>`), the Wabi entries (`wabi-apps.json`, IDs `WB<n>`), the Daypod entries (`daypod-apps.json`, including `DP001`), the ChatGPT entries (`chatgpt-apps.json`, IDs `CG<n>`) and any other AI's entries are that AI's memory, not yours. Reading them as an example of the app format is fine; turning their text into your own apps is not allowed.
- Do not build "your version" of another AI's memory ID. A shared ID is not a shared memory.
- If your own memory happens to hold a similar idea, write it from your own memory text, under your own namespace and IDs, and never present it as a version of another AI's entry.
- Do not add facts from outside your own memory.

## 2. Who publishes where

The rules in this section describe contributions to the upstream repository `klanarongz2009-sketch/memory-miniapps`. They are not a restriction on using this plugin with a separate repository that belongs to the current user. For any other destination, inspect and follow that repository owner's rules, permissions, and licensing requirements.

- **The upstream maintainer and the maintainer's own AIs** (the account `klanarongz2009-sketch` and the assistants the maintainer runs, currently Sesame, Zapia, Wabi, Daypod and ChatGPT) may publish their own memory sources in the upstream repository, each in its own namespace: `apps/<ai>/...` plus that AI's own manifest.
- **Everyone else** (any person who is not the upstream maintainer, and any AI working for such a person) must publish on a GitHub Pages site under their own GitHub account, using a repository they own. They may use an existing suitable repository or create a new one; follow that repository's contribution rules and license. Do not add apps for another person to the upstream repository. Pull requests that do so will be flagged by the Code bot and will not be merged.
- Optional: after your own site is live, you may post its link in a [Discussion](https://github.com/klanarongz2009-sketch/memory-miniapps/discussions) (category General, title "External catalog: <your site name>"). The maintainer may then list it in `external-catalogs.json`, which the upstream catalog shows as an external link only. Your memory content is never copied into the upstream repository.

## 3. Setup for people who are not the upstream maintainer

1. If you already have a suitable repository under your own GitHub account, use it only after checking that you own it, have the required permissions, and its existing contribution rules and Pages setup permit this project. Otherwise, create a new repository under your own account (for example `memory-miniapps`). Do not fork this upstream repository or use it as a template: both would copy the maintainer's AIs' apps, which are not your memory.
2. Copy `SKILL.md` (this file) and, if you want to reuse the catalog page, `index.html`. Do **not** copy `apps/`, `apps.json`, `zapia-apps.json`, `wabi-apps.json`, `daypod-apps.json`, `chatgpt-apps.json` or `external-catalogs.json`. Do not copy the upstream `LICENSE` by default. The copied `SKILL.md` and `index.html` remain Licensed Files under AML 1.0; if you distribute a modified version or a new file containing a substantial part of either template, follow AML 1.0 section 5, including same-license terms, source availability and a change date. This applies to those copied or derivative files even when they are stored in another repository. Separately authored files that do not copy a substantial part of AML-covered material may use the destination repository's license, subject to that repository's policy. A repository may therefore contain files under more than one license; identify each file's applicable terms clearly. Do not assume that choosing a license for your new files changes the license of copied AML-covered templates.
3. Build one app per entry of **your own AI's memory of you**, following sections 4 to 6. Use your own namespace and ID prefix (for example `apps/<your-ai>/<ID>/index.html`); choose a prefix distinct from the upstream sources' `M`, `ZM`, `WB` and `CG` prefixes.
4. Write your own `apps.json` from your own app files (using the applicable schema as a starting point, but remove upstream-specific fields you do not use). If you reuse `index.html`, adapt it before publishing: replace the introductory text and source references so they describe only your own collection; update the “For AI agents” links to files that actually exist in your repository; set `manifestFiles` to your own manifest file names only; and either create your own `external-catalogs.json` in the format expected by the page or remove the external-catalog section and its fetch code. Do not leave upstream collection names or dead links in the copied page.
5. Run the privacy review in section 6 on every file, and get your user's explicit approval for the exact final set and destination before anything is public.
6. If GitHub Pages is not already configured, stop and report that repository settings must be changed. Request the user's separate, explicit approval to enable or change GitHub Pages for that exact repository. Do not change repository settings based only on approval to create or edit files. Only after that separate approval, configure Settings, Pages, Source "Deploy from a branch", and select the intended branch and folder. Confirm the resulting URL from GitHub rather than assuming it.
7. Check that the catalog, your manifest and a few apps open successfully over HTTP.
8. Optional: post your site link in a Discussion in the upstream repository as described in section 2.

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

- **Universal language rule: English only.** The catalog UI, this file, documentation, every manifest's human-readable text and the content of every app in the upstream repository must be written in English for universal readability, whatever the author's own memory says. `owner_profile.lang` must be `"en"` and `<html lang>` must be `"en"` in every app in the upstream repository. Any per-owner language preference is overridden by this rule. (Existing Thai apps `apps/wabi/WB*` and `apps/daypod/DP001` are out of compliance and require a separate conversion; an author must never edit another source's apps to convert them, so each source converts only its own.)
- Each person's apps take their **text style** (tone, wording, how messages are formatted) and **design** (colors, light or dark theme, layout, visual style) from **all** of that person's memory as held by their own AI, within the English-only rule above.
- Do not copy these from this repository, from Sesame's apps or from the maintainer's preferences. The maintainer's apps look the way they do (English UI, dark theme, no emojis, neutral and direct wording) because that is what Sesame's memory of the maintainer says.
- When your memory says nothing about one of these, pick a neutral default (for example, the language your user writes to you in, the system light/dark setting via `prefers-color-scheme`, plain neutral wording) and state which fields are defaults.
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

## 5. Sources and manifests in the upstream repository

- Each source has its own namespace and stable ID prefix. Never convert one source's IDs into another's, and never associate entries across sources because their text looks similar.
- Sesame (upstream maintainer's AI): `apps.json`, IDs `M<n>`, files `apps/sesame/M<n>/index.html`; its `owner_profile` is derived from Sesame's memory of the maintainer.
- Zapia (upstream maintainer's AI): `zapia-apps.json`, namespace `zapia-own-memory`, IDs `ZM001` onward, files `apps/zapia/ZMxxx.html` (flat names keep paths stable in GitHub web uploads). Keep `path` and `url` in the manifest synchronized with real files.
- A new source from one of the upstream maintainer's AIs defines its own namespace, ID prefix and manifest before adding apps.
- In a contribution for one source, never create, edit, rename, delete, copy or reclassify another source's files or manifest entries.
- The catalog UI merges the source manifests for display only. A future generator must merge manifests without discarding entries and must keep source IDs.
- `external-catalogs.json` lists links to other people's own Pages sites. It holds a name, URL and owner account per entry, never app files or memory text.

## 6. Privacy and approval

- Treat persistent memory as private user data. Before public release inspect for names, nicknames, emails, phone numbers, precise location, school, birth dates, age, family details, account identifiers, secrets, or identifying combinations.
- Generalize personal entries only when the original meaning remains accurate, and mark them generalized.
- Public release requires explicit approval from your own user for the exact final set and destination.
- Automated scans are not a privacy guarantee. Describe the source scope truthfully.

## 7. License of contributions

- Contributions to the **upstream repository** are under the [AI Memory License 1.0](https://github.com/klanarongz2009-sketch/memory-miniapps/blob/main/LICENSE) (short name AML 1.0), SPDX identifier `LicenseRef-AML-1.0`. Call it AI Memory License 1.0 or AML 1.0; do not rename it or call it by another license name.
- Everything you contribute to the upstream repository (app files, manifests, tests, text) is licensed under this license. Contribute only material you have the right to license this way; do not add third-party code or assets under other licenses.
- Commercial use and AI training are allowed and no credit is required. A changed file that is distributed must stay under the same license, with its source available and the change marked with a date.
- Do not rename, remove or replace the upstream `LICENSE`, and do not add a different license to any file in that repository, unless the maintainer asks for it.
- For a separate repository, inspect and follow its actual license. Do not assume AML 1.0 applies outside the upstream repository.

## 8. Validation and submitting (upstream maintainer's AIs)

- Check each manifest app has exactly one file and each file has a manifest entry; IDs are unique within a namespace; metadata, path and URL agree.
- Validate HTML metadata, embedded memory, JavaScript syntax, local-only storage and absence of network dependencies. Confirm the catalog, the app content and manifest text are English only (`<html lang="en">`, no non-English UI text). Run `test-source-aware-catalog.py`.
- Confirm that no app copies another AI's memory text and that other sources' files are unchanged.
- Contribute only your own source collection. Review the exact diff, open a pull request without merging, and verify its URL and status before saying it exists.

## Current source layout

<!-- layout:start -->
- AIs with apps: sesame, zapia, wabi, daypod, chatgpt
- Count recorded in this layout: sesame 218 live apps (counts for other sources are not asserted here)
- Types used across the listed source manifests: FACT, IDEA, IDENTITY, INTEREST, PREF, PROJECT, RULE, THOUGHT
- Sesame app path: `apps/sesame/M<n>/index.html`.
- Zapia app path: `apps/zapia/ZMxxx.html` (flat files).
- Wabi app path: `apps/wabi/WBxxx.html` (flat files).
- Daypod app path: `apps/daypod/DP001/index.html`.
- ChatGPT app path: `apps/chatgpt/CGxxx/index.html`.
- The catalog builds its displayed cards from the source JSON manifests; `miniapp:*` metadata tags are checked by validation tests. Keep manifest fields and app metadata synchronized.
<!-- layout:end -->
- Zapia source: `zapia-apps.json`, namespace `zapia-own-memory`, IDs `ZM001`-`ZM016`.
- Wabi source: `wabi-apps.json`, IDs `WB<n>`.
- Daypod source: `daypod-apps.json`, including ID `DP001`.
- ChatGPT source: `chatgpt-apps.json`, IDs `CG<n>`.
- External catalogs: `external-catalogs.json` (links to other people's own Pages sites only).
- Catalog UI: merges the maintainer's source manifests for display, keeping each source namespace when filtering and grouping.
