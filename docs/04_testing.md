# Testing, security and quality

**Status (2026-12-05):** automated checks on the local release are executed and recorded. Manual testing with another person and checks on the deployed InfinityFree site are **not done yet** — their sections below are empty forms, and no results are claimed for them.

Every test with its acceptance criterion, steps, expected and actual result is in `docs/tests.csv`. The traceability table below maps each acceptance criterion to its tests.

## Requirements traceability

| Requirement | User story | Acceptance criterion | Tests | Result |
| --- | --- | --- | --- | --- |
| FR-01 Introduction | US-01 | AC-01 | T-01 | PASS |
| FR-02 Education | US-02 | AC-02 | T-02 | PASS |
| FR-03 Subjects | US-03 | AC-03 | T-03 | PASS |
| FR-04 Activities | US-04 | AC-04 | T-04 | PASS |
| FR-05 Projects | US-05 | AC-05 | T-05 | PASS |
| FR-06 Future plans | US-06 | AC-06 | T-06 | PASS |
| FR-07 Language switching | US-07 | AC-07 | T-07, T-08, T-09, T-10, T-11 | PASS |
| FR-08 Contact and privacy | US-08 | AC-08 | T-12 | PASS |
| FR-09 Navigation | US-09 | AC-09 | T-13 | PASS (after fix D-01) |
| NFR-01 Responsiveness | US-10 | AC-10 | T-16, T-17 | PASS |
| FR-10 Theme toggle | US-11 | AC-11 | T-14 | PASS |
| NFR-03 Accessibility | — | — | T-14 (contrast), T-15 | PASS |
| NFR-04 Privacy | — | — | T-12, T-19, secret scan below | PASS |
| NFR-05 Security | — | — | T-18, T-19, T-22, security review below | PASS locally; HTTPS on host not yet checked |
| NFR-06 Performance | — | — | T-18 (11 files, ≈ 650 KB total) | PASS |
| NFR-08 Compatibility | — | — | T-21 | Chrome only so far — second browser still to test |
| NFR-09 Reliability | — | — | T-22, T-23 | PASS locally; deployed site not yet checked |
| NFR-10 Internationalization | — | — | T-07–T-11, T-20 | PASS |
| Submission-guide markers | — | — | T-24 | PASS |

## Automated checks

- **Tool:** `docs/evidence/automated-checks.py` — a Python + Playwright script that drives Google Chrome 158 (headless) against the release in `src/`, served locally with `python3 -m http.server`.
- **What it checks:** content of all 8 sections, KK/RU/EN/fa switching and `<html lang>`, leftover English words in KK and RU, language persistence after reload, RTL/LTR, navigation and active highlight, 375 px layout in four languages with the menu open and closed, mobile menu, theme toggle and text contrast (WCAG ratio computed from the CSS colours), alt text / headings / landmarks / control names / skip link, broken anchors, failed files, `http://` assets, forms, charset/viewport/titles, console errors, behaviour with `localStorage` blocked, an invalid stored language, JavaScript disabled, and the required `data-testid` / `data-section` markers.
- **Result:** 24 tests, **24 PASS** on the final run (2026-12-05). Raw output: `docs/evidence/automated-checks-results.json`. Screenshots: `docs/evidence/t*.png`.
- **First run:** 22 PASS, 2 FAIL → see defects D-01 and D-02.
- Measured contrast: light theme body text 16.9:1, muted text 6.3:1, accent 5.5:1; dark theme 19.3:1, 7.7:1, 9.6:1 (all above the 4.5:1 WCAG AA minimum).
- Earlier, in Lovable, the React version passed its own Vitest suite (22 tests) and a TypeScript check (`ai/exchange-05.md`, `ai/exchange-06.md`). Those tests belong to the Lovable source, not to this static release.

## Manual user testing

**Not done yet.** At least one other person must test the site. Fill in this table only with what really happened.

Suggested tasks for the tester (give them the deployed HTTPS link on their own phone):
1. Find where Tamana studies and her major.
2. Switch the site to Russian, then Kazakh. Is anything still in English or hard to understand?
3. Open the SweetSaver repository link.
4. Find how to contact Tamana.
5. Turn on dark mode. Is everything readable?
6. Use the menu on the phone to jump to "Future plans".

| Tester (first name or role) | Date | Device / browser | Tasks completed | Problems they reported | What I changed |
|---|---|---|---|---|---|
| Mirzayee Nematullah (classmate - tester) | 2026/12/06 | PC (Chrome) | All required tasks | None | Nothing |
| | | | | | |

## Defects and corrections

| ID | Found by | Defect | Correction | Evidence |
| --- | --- | --- | --- | --- |
| D-01 | Automated test T-13 (first run) | Clicking **Contact** in the menu highlighted **Future plans**: the page ends before Contact can scroll to the top, so the section detector never saw it. | First fix (pick the lowest section in the detector's band) still failed on re-test; final fix in `updateActive()` in `src/assets/app.js`: at the end of the page, highlight the lowest menu section visible on screen. | T-13 PASS on re-run; `docs/05_ai_review.md` R-10 |
| D-02 | Automated test T-10 (first run) | Test reported English leftover "JAVA" in KK/RU. Cause: CSS shows "Java" in capitals; the test compared case-sensitively. Defect in the **test**, not the site. | Test made case-insensitive. | T-10 PASS on re-run |
| D-03 | Agentic review (exchange 08) | Static release had lost the required `data-testid="lang-kk/ru/en"` and `data-testid="menu"` markers (the Lovable React version had them). | Added to `renderPage()` in `src/assets/app.js` and to `index.html`. | T-24; R-05 |
| D-04 | Agentic review (exchange 08) | Favicon was the Lovable logo left over from the template (third-party brand mark). | Replaced with an original "ta." monogram. | `src/favicon.ico`, `LICENSES.md`; R-06 |
| D-05 | Agentic review (exchange 08) | No skip link although the design (T3 §9) requires one; focus outline on links was not clearly visible. | Added "Skip to main content" link in all languages and a visible focus outline. | T-15; R-07 |
| D-06 | Agentic review (exchange 08) | AC-05 says approved public project links are shown, but SweetSaver had no repository link. | Added "View repository" link (all languages) to https://github.com/tamana-alizada/web-dev-project. | T-05; R-08 |
| D-07 | Lovable review (exchange 04) | 37 unused packages and 46 unused files in the React version; KBTU abbreviation not localized; wrong active link on tall screens. | Fixed in Lovable commit 140dacb. | `ai/exchange-05.md`; R-01–R-04 |

Add rows here for anything found during manual testing or on the deployed site.

## HTTPS, input validation, secrets, authentication, failure handling, backup

| Area | Review result | Evidence |
| --- | --- | --- |
| HTTPS | All links and assets are relative or `https://`; no `http://` resources (T-18). The InfinityFree subdomain must have its free SSL certificate active; `src/.htaccess` contains a ready HTTPS redirect, commented out until SSL works. **HTTPS on the live site is not yet checked.** | T-18; `src/.htaccess`; `docs/06_deployment.md` |
| Input validation | The site has no forms or text inputs (T-19). The only "input" is the stored language value: it is accepted only if it is one of the four dictionary keys, otherwise English is used (T-22). All text is HTML-escaped by `esc()` before rendering. | T-19, T-22; `src/assets/app.js` |
| Secret handling | Scan of all files and the full git history (2026-12-05) for passwords, API keys, tokens and private keys: nothing found. No credentials are needed by the site. Note: the git commit author email (a personal Gmail address) is visible in the public commit history — future commits should use the GitHub "noreply" address. | `git log -p --all` scan |
| Private data | No phone number, email, address, student ID, grades or documents in the site (T-12, scan). The private University Management System repository URL is not published. | T-12; `docs/02_content_privacy.md` |
| Authentication | None — not needed for a public portfolio (`has_auth: false`). No login page, so no fake access control. | `docs/01_requirements.md` §11 |
| Security headers | `.htaccess` sends `X-Content-Type-Options: nosniff`, `Referrer-Policy` and `X-Frame-Options` where the host allows it; directory listing is off. External links use `rel="noopener noreferrer"`. | `src/.htaccess`; T-05, T-18 |
| Graceful failure | Works with `localStorage` blocked (T-22); without JavaScript the English page with all 8 sections and a notice is shown (T-23); an unreachable LinkedIn/GitHub does not affect the page. | T-22, T-23 |
| Backup of source | Source is in this public GitHub repository (tag `v1.0`), the original React source is in the Lovable-connected repository `tamana-portfolio`, and a local zip copy is kept. | This repository |
