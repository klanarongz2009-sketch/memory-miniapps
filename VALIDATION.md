# Validation status

This document records the validation coverage verified on 2026-12-07.

## Current source inventory

The five source manifests currently describe 258 live apps:

| Source | Manifest | Live apps | ID range | App path pattern |
|---|---|---:|---|---|
| Sesame | `apps.json` | 218 | `M1`–`M218` | `apps/sesame/M<n>/index.html` |
| Zapia | `zapia-apps.json` | 16 | `ZM001`–`ZM016` | `apps/zapia/ZMxxx.html` |
| Wabi | `wabi-apps.json` | 20 | `WB001`–`WB020` | `apps/wabi/WBxxx.html` |
| Daypod | `daypod-apps.json` | 1 | `DP001` | `apps/daypod/DP001/index.html` |
| ChatGPT | `chatgpt-apps.json` | 3 | `CG001`–`CG003` | `apps/chatgpt/CGxxx/index.html` |

The union of declared app types includes `IDENTITY`, in addition to `FACT`, `IDEA`, `INTEREST`, `PREF`, `PROJECT`, `RULE` and `THOUGHT`.

## CI currently enforced

The active GitHub Actions workflow is `.github/workflows/source-aware-catalog-tests.yml`. It runs:

```sh
python test-source-aware-catalog.py
```

The workflow has read-only repository permissions and runs for pull requests targeting `main` and pushes to `main`.

## JavaScript runtime regression test: not yet a CI gate

`test-runtime-regressions.js` exists, but source inspection shows that its fixtures and coverage have not caught up with the current catalog:

- It exercises 16 Zapia apps but only 12 Wabi apps.
- It does not exercise the current Daypod or ChatGPT app files.
- Its catalog fixtures cover only `apps.json`, `zapia-apps.json` and `wabi-apps.json`, while `index.html` now loads five manifests.
- Some Wabi assertions still expect Thai-language status strings, while the current Wabi app files inspected in this review use English status strings.

For these reasons, this PR does **not** add the JavaScript test to CI. Enabling a stale or partial regression suite as a required gate could produce misleading coverage or failures unrelated to the intended change.

Before wiring it into CI, update the test to cover all 20 Wabi apps, all 3 ChatGPT apps, Daypod DP001, and all five catalog manifests; align expected UI strings with current app files; then run it successfully on the current `main` snapshot and in a pull-request workflow.

## Scope and limitations

This document records repository source and workflow inspection. It does not claim browser-level testing, live HTTP verification of every Pages route, a tagged GitHub Release, or publication to the ChatGPT Plugin Directory.
