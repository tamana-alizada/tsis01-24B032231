# AI workflow and agentic review

## AI tools used

| Exchange | Date | Tool | Model | Stage |
| --- | --- | --- | --- | --- |
| 01 | 2026-12-05 | Lovable | not shown by Lovable | planning (first generation) |
| 02 | 2026-12-05 | Lovable | not shown | implementation (translations, RTL) |
| 03 | 2026-12-05 | Lovable | not shown | debugging (localized name) |
| 04 | 2026-12-05 | Lovable | not shown | testing (technical quality review) |
| 05 | 2026-12-05 | Lovable | not shown | refactoring (clean-up of the review findings) |
| 06 | 2026-12-05 | Lovable | not shown | implementation (portable assets, static packaging) |
| 07 | 2026-12-05 | Claude (claude.ai) | Claude Opus 5.5 | implementation (static version for InfinityFree) |
| 08 | 2026-12-05 | Claude (claude.ai) | Claude Opus 5.5 | review (agentic review against the TSIS requirements) |

## Context given to the agent

I did not rely on short, vague prompts. Each request gave the agent context:

- **Requirements:** functional and non-functional requirements and constraints from `docs/01_requirements.md` were written into the initial prompt (`docs/evidence/initial-prompt.md`): sections, `data-section` / `data-testid` markers, 375 px rule, privacy rules, "do not invent facts".
- **Approved content:** exact names, school, subjects, project contributions and links (from `docs/02_content_privacy.md`).
- **Design:** single page, two-column hero, colours, circular portrait (from `docs/03_design.md`).
- **Constraints:** no backend, no paid services, InfinityFree static hosting, keep the design unchanged, "do not claim tests you did not run".
- **Files:** for the agentic review (exchange 08) the agent was given the whole repository zip (`README`, `AGENTS.md`, `docs/`, `ai/`, `src/`, git history) plus both assignment PDFs (task description and submission guide).

## Review findings

Two agentic reviews were done: the Lovable technical quality review (exchange 04, applied in exchange 05) and the Claude review of the repository against the TSIS requirements, security, accessibility and maintainability (exchange 08). I checked each finding myself against the code, the tests and the screenshots before accepting it.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Remove unused packages (Radix UI, chart, form libraries) and the unused UI component files and hook left over from the starter template | accepted | They were never imported; removing them reduces dependencies (NFR-06, NFR-07) and attack surface. | Lovable repo `tamana-portfolio` commit 140dacb; `ai/exchange-05.md` |
| R-02 | Move the university abbreviation into the translation dictionaries (KBTU / КБТУ) | accepted | Kazakh and Russian pages showed a Latin "KBTU" next to Cyrillic text; consistent terminology is required by T5. | commit 140dacb; `src/assets/translations.js` (`universityAbbreviation`); T-07, T-08 |
| R-03 | Make Intro the active menu link at the top of the page on tall screens | accepted | Education was highlighted at scroll position 0, which is confusing (NFR-02). | commit 140dacb; T-13 |
| R-04 | "Remove 38 unused production dependencies" | corrected | The agent's count was wrong: on re-checking every import it found 25 unused Radix packages (not 26) + 12 utilities = **37**. Only the 37 really unused packages were removed; `@radix-ui/react-slot` was kept because `button.tsx` uses it. | `ai/exchange-04.md` vs `ai/exchange-05.md`; commit 140dacb |
| R-05 | Add the required `data-testid="lang-kk"`, `"lang-ru"`, `"lang-en"` and `data-testid="menu"` markers, which the static version had lost | accepted | Required by the submission guide's automated checks; without them the grader's script cannot find the controls. | `src/assets/app.js`, `src/index.html`; T-24 |
| R-06 | Replace the favicon: it is the Lovable logo from the template | accepted | A third-party brand mark that I have no licence for; replaced with an original "ta." icon. | `src/favicon.ico`; `LICENSES.md` |
| R-07 | Add a "skip to main content" link and a visible keyboard focus outline | accepted | Promised in `docs/03_design.md` §9 and needed for NFR-03. | `src/assets/styles.css`, `src/assets/app.js`; T-15 |
| R-08 | Show the public SweetSaver repository link on the project card | accepted | AC-05 requires approved public links; the URL was approved in T2 and checked to be a public repository. The private University Management System repository stays unlinked. | `src/assets/app.js`, `translations.js`; T-05 |
| R-09 | Move all text out of `app.js` into a separate `translations.js` | accepted | Keeps content separate from presentation (T4) and matches the component diagram. | `src/assets/translations.js`; `docs/diagrams/component-diagram.puml` |
| R-10 | Fix the active link at the end of the page: "pick the lowest section inside the detector's band" | corrected | The suggested fix did not work when re-tested: at the end of the page Contact never enters the band. Corrected to use the sections' real positions on screen at the end of the page. | `src/assets/app.js` `updateActive()`; T-13 FAIL → PASS; `docs/04_testing.md` D-01 |
| R-11 | Bundle a Persian web font (for example Vazirmatn), because DM Sans has no Persian letters | rejected | Persian is an optional extra language; the system fallback font rendered the Persian text correctly in the screenshots; a new font adds ~100 KB+ and another licence for little benefit. Recorded as a known limitation instead. | `docs/evidence/t11-lang-fa-rtl.png`; `submission.json` known_limitations |
| R-12 | Turn on a forced HTTPS redirect in `.htaccess` immediately | rejected (for now) | If the redirect is active before InfinityFree's free SSL certificate is issued, the site stops loading. The rule (using the `X-Forwarded-Proto` / `HTTPS` / `CF-Visitor` conditions from InfinityFree's own guidance) is included but commented out; it is switched on after SSL is confirmed. | `src/.htaccess`; `docs/06_deployment.md` step 6 |

**Summary:** 8 accepted (R-01–R-03, R-05–R-09), 2 corrected (R-04, R-10), 2 rejected (R-11, R-12).

> Before submitting I must re-read each row and confirm I agree with the decision; if I decide differently, I change the row and the code to match.
