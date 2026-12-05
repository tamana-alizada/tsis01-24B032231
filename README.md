# TSIS #01 personal website

## Student

- **Name:** Tamana Alizada
- **Student ID:** 24B032231
- **Group:** Thu, 14 - 17
- **Course:** Software Engineering, KBTU — Teacher-Supervised Individual Study #01 (vibe-coded personal website)

## Links

- **Public website (HTTPS):** *https://tamana-alizada.site.je/ `docs/06_deployment.md`)*
- **Repository:** https://github.com/tamana-alizada/tsis01-24B032231
- **Vibe-coding platform:** Lovable — project link: https://__________ *(fill in)*
- **Release tag:** `v1.0`

## Scope

A single-page, responsive personal portfolio that presents:

- an introduction (name, major, short summary) with a professional portrait;
- education (KBTU, Computer Systems and Software, Mohammad Asif Mayel High School);
- completed and current subjects (titles only — no grades);
- interests, volunteering and the KBTU SDG Hackathon 2026 team third place;
- two projects (SweetSaver with its public repository, and a University Management System without a link because its repository is private);
- future plans, professional contact links (LinkedIn, GitHub) and a privacy statement.

The site is available in **Kazakh, Russian and English** (required) and **Persian/Dari** (extra, right-to-left). It has a light/dark theme and a mobile menu. There is no login, database, form or tracking. Out of scope: accounts, visitor data collection, payments and anything listed in `docs/01_requirements.md` §4.

## How to run

The website is plain static HTML, CSS and JavaScript — no build step and no packages.

Run it locally from the repository root:

```sh
python3 -m http.server 8090 --directory src
```

Then open http://localhost:8090/. (Opening `src/index.html` directly also works.)

Re-run the automated browser checks (needs Python with Playwright and a Chrome/Chromium browser):

```sh
python3 -m http.server 8091 --directory src &
python3 docs/evidence/automated-checks.py docs/evidence
```

Deploy: upload everything **inside** `src/` (including the hidden `.htaccess`) to the `htdocs` folder of the InfinityFree subdomain. Step-by-step instructions are in `docs/06_deployment.md`.

## Repository map

```
README.md            this file
AGENTS.md            instructions for AI coding agents (scope, commands, conventions, acceptance criteria)
LICENSES.md          source, owner and license of every reused photo, font, icon and component
submission.json      submission metadata
src/                 website files exactly as uploaded to htdocs
  index.html         page shell + English content prerendered (works without JavaScript)
  assets/translations.js   all text in en / kk / ru / fa (content)
  assets/app.js      renders the page from translations, language/theme/menu behaviour
  assets/styles.css  layout, themes, responsive rules
  assets/profile-photo.jpg  portrait supplied by the student
  fonts/             self-hosted DM Sans and IBM Plex Mono + licences
  favicon.ico, robots.txt, .htaccess
docs/                T1–T8 documentation, requirements.csv, tests.csv
  diagrams/          PlantUML and Mermaid sources (+ PNG renders)
  evidence/          initial prompt, first usable output, test screenshots, automated check script
ai/                  exchange-01.md … exchange-08.md (AI prompts and complete responses)
submission/          01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx
```

## How the code was produced

The first versions were generated in **Lovable** as a React/TanStack Start app (see `ai/exchange-01.md` to `exchange-06.md`). InfinityFree only serves static files, so the final release in `src/` is a plain HTML/CSS/JavaScript version of the same page, converted with Claude (`ai/exchange-07.md`) and reviewed against the requirements (`ai/exchange-08.md`, `docs/05_ai_review.md`).

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
