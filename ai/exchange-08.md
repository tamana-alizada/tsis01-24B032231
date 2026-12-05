---
id: 8
date: 2026-12-05
tool: Claude (claude.ai, agent with file, shell and browser tools)
model: Claude Opus 5.5
stage: review
---
## Prompt summary

Agentic review: I gave Claude the whole repository (zip with git history, `docs/`, `ai/`, `src/`) and both assignment PDFs (task description and submission guide), and asked it to review everything against the requirements, change only what needs changing, add what is missing, and tell me what to upload. Before starting, Claude asked me four questions: my group (Thu, 14 - 17), my URLs (not given yet), what had really happened so far (no checkpoints, no other tester, no upload yet) and whether to commit (I chose to commit myself).

## Exact prompt

@"Lesson_14_-_Software_Engineering_-_TSIS_01.pdf" @"TSIS_01_Submission_Guide_1.pdf" @"tsis01-24B032231_2.zip" these two pdf files - one gives the instruction for uploading and submission that how should be the files and all, and the other one says what tasks do I need to do for this tsis. I also shared the zip file that I have been worknig on it. you should see and review all the files according to what I am asked according to these two pdfs. and if there is any thing needs to be changed in my files only change those, if I haven't cover all the requirements you can add that as well. give me the final zip and tell me what should I upload and everything you need to tell me.

## Complete response

I've reviewed every file against both PDFs, fixed the website, filled in the missing documents, and built the three submission files. Everything is in **tsis01-24B032231-final.zip**.

Your T1–T3 docs, diagrams and initial prompt were already good. Most of the gaps were in the website markers and in the T4–T8 docs.

**Website fixes (`src/`)**
- **Critical:** I added the grader's required `data-testid="lang-kk"`, `"lang-ru"`, `"lang-en"` and `data-testid="menu"` markers. The static version I made earlier had lost them.
- I replaced the favicon, which was Lovable's logo, with an original "ta." icon.
- I added a skip link, visible keyboard focus, and the public SweetSaver repository link that AC-05 asks for.
- I moved all the text into `assets/translations.js`, so content is separate from code, as your component diagram shows.
- I fixed a bug where clicking Contact highlighted Future plans.
- I added security headers, plus an HTTPS redirect that stays switched off until your SSL works.

**Testing:** a script I wrote ran 24 browser tests on the final site, covering every AC. All 24 pass. The first run had 2 failures: one was the Contact bug, the other a mistake in my test. Both are recorded honestly. The results, screenshots and the script are in `docs/`.

**Documents:** I wrote or filled in README, AGENTS, LICENSES, submission.json, `tests.csv`, and docs 04–08. I completed the empty sections of AI exchanges 01–06 using your notes and the Lovable commit log. I added exchange 07 (the InfinityFree conversion) and this review as exchange 08, with 12 review decisions in `05_ai_review.md`. I also built `01_Report.pdf`, `03_AI_Evidence.pdf` and `05_presentation.pptx`.

I did not invent anything that hasn't happened. Manual testing, the deployment, the checkpoints and the URLs are left as clearly marked blanks.

**Still for you to do, in this order (deadline 6 Dec, 23:59):**
1. **Deploy.** Upload everything *inside* `src/` to `htdocs` on InfinityFree, including the hidden `.htaccess`, and activate free SSL. The steps are in `docs/06_deployment.md`.
2. **Fill in the website URL** in `submission.json`, `README.md`, `submission/04_Demo.txt` and `docs/06_deployment.md`. Add your Lovable project link to `submission.json`, `README.md` and `submission/02_Source.txt`.
3. **Check the live site** on your computer and phone, and add those tests as T-25 onwards in `tests.csv`.
4. **Have one other person test it** and fill in the table in `docs/04_testing.md`. This is required.
5. **Checkpoints:** no teacher checkpoints have been held yet. Ask your teacher and record only what really happens in `docs/08_checkpoints.md`.
6. **Exchange 03 is missing Lovable's reply.** Copy it from the Lovable chat into `ai/exchange-03.md`.
7. **Read all the KK and RU text yourself.** Also check the review decisions in `05_ai_review.md` and the reflection, and finish the two ✎ sentences. Keep the reflection within 600 words.
8. `02_Source.txt` links your Lovable repo `tamana-portfolio`. It didn't open for me, so it may be private. Make it public or delete that line.
9. **After steps 2–7, regenerate both PDFs**, because they must match the markdown. Send me the updated repo and I'll rebuild them and the deck.
10. **Commit in several steps, then tag and push.** The commands are below. Put the full SHA from `git rev-parse v1.0` in the form.

**What goes where:**
- **InfinityFree `htdocs`:** the contents of `src/` only.
- **GitHub `tsis01-24B032231` (public):** the whole folder from the zip, which already includes its `.git` history.
- **MS Form:** your ID, name, group `Thu, 14 - 17`, the HTTPS URL, the repo URL, the 40-character SHA, and `Lovable`. No test login is needed.

```sh
cd tsis01-24B032231
git add src && git commit -m "feat: static InfinityFree release with test markers, skip link, repo link"
git add docs/tests.csv docs/04_testing.md docs/evidence && git commit -m "test: automated browser checks and traceability"
git add ai docs/05_ai_review.md && git commit -m "docs: AI exchanges 01-08 and agentic review"
git add . && git commit -m "docs: README, AGENTS, licenses, deployment, reflection, submission files"
# after deploying and filling in URLs, tests, checkpoints:
git add . && git commit -m "docs: launch evidence and final submission files"
git tag v1.0 && git push origin main && git push origin v1.0
git rev-parse v1.0
```

Two more things. Your personal Gmail address is visible as the author of your commits in the public history, so consider using GitHub's "noreply" email for new commits. Also, the reflection and the review decisions are written from your project record, so make sure they sound like you, because you may be asked to explain them.

## Output used

- Website fixes in `src/`: test markers, original favicon, skip link and focus outline, SweetSaver repository link, `translations.js` split, end-of-page highlight fix, `.htaccess` headers (R-05 to R-12 in `docs/05_ai_review.md`).
- Automated test script and results (`docs/evidence/automated-checks.py`, `docs/tests.csv`, screenshots).
- Filled documents: README, AGENTS, LICENSES, submission.json, docs 04–08, exchanges 01–07, submission files.

## Problems found

- The agent's first fix for the Contact highlight did not work when re-tested; it was corrected (R-10).
- The agent's first test run contained a test mistake (case-sensitive "JAVA" check), which it found and fixed (D-02).
- The agent wrote the reflection and the review decisions as drafts from my records; I must check they are accurate and in my own words.
- Items it could not do for me (honestly left blank): deployment, URL, manual test with another person, teacher checkpoints, Lovable's missing reply in exchange 03.

## Changes made

All accepted and corrected suggestions R-05 to R-10 are in the release; R-11 and R-12 were rejected with reasons. Documentation completed as listed in "Output used".

## Verification sources

- 24/24 automated browser tests PASS on the final release (`docs/tests.csv`, `docs/evidence/automated-checks-results.json`, screenshots `docs/evidence/t*.png`).
- Secret and private-data scan of all files and git history (`docs/04_testing.md`).
- Public SweetSaver repository checked to be public before linking.
- InfinityFree forum guidance for the HTTPS redirect conditions (`.htaccess`).
- My own review of each decision in `docs/05_ai_review.md` (to complete before submitting).
