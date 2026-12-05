# Agent instructions

Instructions for any AI coding assistant working in this repository. Read `docs/01_requirements.md`, `docs/requirements.csv` and `docs/03_design.md` before changing code.

## Scope

- One-page personal portfolio for Tamana Alizada (KBTU, Computer Systems and Software), hosted as static files on InfinityFree over HTTPS.
- Sections (in this order, each marked with `data-section`): `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`.
- Languages: `en`, `kk`, `ru` (required) and `fa` (Persian/Dari, optional extra, right-to-left).
- Do **not** add: login, database, server code, contact forms, analytics, tracking, third-party embeds or CDN resources.
- Do **not** invent facts. Only content already in `src/assets/translations.js` or approved in `docs/02_content_privacy.md` may be published. Never add a phone number, email, home address, student ID, grades, GPA, documents or the private University Management System repository link.

## Commands

```sh
# run locally
python3 -m http.server 8090 --directory src        # open http://localhost:8090/

# automated browser checks (24 tests; writes screenshots + results)
python3 -m http.server 8091 --directory src &
python3 docs/evidence/automated-checks.py docs/evidence

# quick syntax check
node --check src/assets/app.js && node --check src/assets/translations.js
```

There is no build step and no package manager. Deployment = upload the contents of `src/` to InfinityFree `htdocs/`.

## Conventions

- **Content is separate from code.** All visible text, accessibility labels and page metadata live in `src/assets/translations.js` (`TRANSLATIONS.en/kk/ru/fa`). Every language must have exactly the same keys. Add a key to all four languages at once.
- `src/assets/app.js` contains `renderPage()` (builds markup from one dictionary, escaping all text with `esc()`) and the behaviour (language, theme, menu, active-section highlight). Keep it dependency-free ES5-style JavaScript.
- `src/index.html` holds the same markup prerendered in English so the page works without JavaScript. If you change the markup in `renderPage()`, update the prerendered body too.
- Styles: `src/assets/styles.css`, CSS custom properties for both themes (`:root` and `.dark`). Use logical properties (`margin-inline-start`, `inset-inline-start`) so right-to-left Persian keeps working.
- Required test markers — never rename or remove: `data-testid="lang-kk"`, `"lang-ru"`, `"lang-en"` (also `"lang-fa"`), `data-testid="menu"` on the mobile menu button, and the eight `data-section` values.
- Switching language must set `<html lang>` to exactly `kk`, `ru` or `en` (`fa-AF` + `dir="rtl"` for Persian).
- `localStorage` may only store `tamana-language` and `tamana-theme`. Wrap every access in `try/catch`.
- All links and assets must be relative or `https://`. External links use `target="_blank" rel="noopener noreferrer"`.
- Every reused asset (photo, font, icon, code) must be recorded in `LICENSES.md`.
- Files are UTF-8 (no BOM). Commit messages: `type: short description` (e.g. `fix: highlight Contact at page end`).

## Acceptance criteria

A change is done only when:

1. All acceptance criteria AC-01 … AC-11 in `docs/requirements.csv` still hold.
2. `docs/evidence/automated-checks.py` reports 24/24 PASS (record results in `docs/tests.csv`).
3. At 375 px width there is no horizontal scrolling in any language, with the menu open or closed.
4. Every image has meaningful `alt` text; there is one `h1`; controls are keyboard-operable with visible focus.
5. No console errors, no failed requests, no `http://` assets.
6. No secrets or private data in any file or commit.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
