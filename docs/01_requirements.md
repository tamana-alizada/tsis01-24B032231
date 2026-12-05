# T1 — Requirements Baseline and Agile Plan

## 1. Project overview

**Project name:** Personal Portfolio Website  
**Project type:** Responsive, multilingual personal website  
**Primary audience:** Internship recruiters and potential employers  
**Secondary audience:** Software engineering lecturers, fellow students, developers and potential collaborators.

### Project purpose
Develop and publish an original personal portfolio website that presents the student's education, selected learning, technical projects, skills, achievements, extracurricular activities, interests and future study or career plans. The website will provide a clear way to contact the student through approved professional contact channels.

The interface will use a distinctive hybrid visual identity: light sections for readable informational content and dark sections for selected high-impact areas such as the hero or project highlights. The design will remain consistent and usable across desktop and mobile devices.

## 2. Target users and user goals

| User group | Main goals |
|---|---|
| Internship recruiters and potential employers (primary) | Quickly understand the student's background, technical skills, projects and suitability for an internship; find professional contact links. |
| Software engineering lecturers | Review the student's academic development, project work and professional presentation. |
| Fellow students and developers | Explore projects, technologies and learning interests. |
| Potential collaborators | Understand areas of interest and find an appropriate professional contact method. |

## 3. User goals

1. Understand who the student is and what they are studying.
2. Review education and selected completed subjects or learning evidence.
3. Inspect project descriptions, technologies used and safe public project links.
4. Read about achievements, interests and extracurricular activities.
5. Understand future academic and career interests.
6. switch between Kazakh, Russian and English without losing the current page or section.
7. Use the website comfortably on desktop and mobile.
8. Find a privacy-conscious professional contact method.

## 4. Project scope

### In scope
- A public personal portfolio website.
- Required content sections: introduction, education, subjects/learning portfolio, activities, projects, plans, contact and privacy.
- Complete essential content and interface in Kazakh (kk), Russian (ru) and English (en).
- Language controls available from every main page; the selected language must be reflected in the document language.
- Responsive layouts for desktop and mobile, including a 375px-wide viewport.
- Accessible semantic structure, keyboard-operable controls, meaningful page titles and image alternative text.
- Hybrid light-and-dark visual design with a user-accessible dark/light theme toggle.
- Privacy-conscious content and professional contact links.
- Source code and project documentation in the required public GitHub repository.
- Deployment to an InfinityFree free subdomain using HTTPS.
- Testing, evidence collection and release documentation.

### Out of scope
- User accounts, authentication and private user dashboards.
- Collection or storage of visitor personal data.
- A database or server-side user profile system.
- E-commerce, payments, comments, messaging or a content-management system.
- Publishing private documents, grades, home address, personal phone number or private photographs.
- Paid hosting, paid domain registration or paid vibe-coding subscriptions.
- Claims about skills, achievements, experience or qualifications that cannot be verified.

## 5. Constraints and assumptions

### Constraints
- The website must support Kazakh, Russian and English.
- It must work on desktop and mobile devices.
- It must be hosted on InfinityFree using a free subdomain and HTTPS.
- The repository and required filenames must follow the course submission guide exactly.
- The repository is public; secrets and private information must never be committed.
- The work must be original and individually understood by the student.
- The website must use semantic HTML, maintainable CSS and suitable JavaScript or PHP.
- The project must preserve the exact initial AI prompt and first usable output.
- Only free tiers/tokens may be used for the vibe-coding platform.

### Assumptions to verify
- The student will provide and approve the factual biography, school history, project details and professional links before publication.
- Translations will be reviewed by the student; automated translation alone will not be treated as final verification.
- No authentication is needed because the site is a public portfolio.
- The chosen hosting plan supports the final static website files and HTTPS.

## 6. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The website shall provide a home/introduction section that identifies the student and summarizes their academic and professional interests. | High |
| FR-02 | The website shall present education information, including KBTU, the student's major and Mohammad Asif Mayel High School, using only student-approved facts. | High |
| FR-03 | The website shall present completed subjects or a selected learning portfolio with accurate descriptions. | High |
| FR-04 | The website shall present hobbies, achievements and extracurricular activities that the student approves for public display. | Medium |
| FR-05 | The website shall present selected projects with descriptions, technologies used and links only where safe to publish. | High |
| FR-06 | The website shall present future study and career plans using student-approved information. | Medium |
| FR-07 | Visitors shall be able to switch between Kazakh, Russian and English from every main page, and essential content and interface text shall update to the selected language. | High |
| FR-08 | The website shall provide professional contact links and a short privacy statement without exposing unnecessary personal information. | High |
| FR-09 | The website shall provide consistent navigation between all main content sections. | High |
| FR-10 | The website shall provide a working dark/light theme toggle that allows visitors to switch the visual theme. | Medium |

## 7. Non-functional requirements

| ID | Quality attribute | Requirement |
|---|---|---|
| NFR-01 | Responsiveness | At a 375px viewport and common desktop widths, content shall fit the screen without horizontal page scrolling; navigation and content shall remain usable. |
| NFR-02 | Usability | Main sections, language controls and contact links shall be easy to find and use; navigation labels shall be consistent in all supported languages. |
| NFR-03 | Accessibility | The site shall use semantic landmarks and headings, keyboard-operable controls, visible focus indicators, sufficient text contrast and meaningful alternative text for informative images. |
| NFR-04 | Privacy | The public site and repository shall not expose home address, personal phone number, grades, private documents, private photographs, passwords, tokens or other unnecessary personal data. |
| NFR-05 | Security | The deployed site shall use HTTPS; no secrets shall be committed; external links and any input mechanisms shall be reviewed for safe behavior. No authentication will be implemented unless a justified need and threat model are documented. |
| NFR-06 | Performance | Pages shall avoid unnecessary dependencies and oversized assets; images shall be appropriately sized and the site shall remain responsive on typical mobile connections. |
| NFR-07 | Maintainability | Content, styles and behavior shall be organized clearly; repeated interface elements and translations shall use a consistent structure; repository instructions shall document conventions and commands. |
| NFR-08 | Compatibility | The site shall be checked in at least two modern browsers and on desktop and mobile-sized viewports. |
| NFR-09 | Reliability | Essential navigation, language switching and assets shall work on the deployed HTTPS website; unavailable external destinations shall not prevent core site use. |
| NFR-10 | Internationalization | Text shall use UTF-8; Kazakh and Cyrillic characters shall render correctly; the document language shall update to kk, ru or en when the visitor switches language. |

## 8. User stories and acceptance criteria

The detailed user stories and Given/When/Then acceptance criteria are recorded in `requirements.csv` using stable IDs. Each user story is linked to a functional or non-functional requirement through the `parent` column.

## 9. Prioritized Agile backlog and iterations

The work is divided into two planned iterations. Priorities are High, Medium and Low.

### Iteration 1 — Baseline and approved design
1. Confirm public content, target users, scope, constraints and exclusions.
2. Define functional and non-functional requirements.
3. Create user stories and acceptance criteria.
4. Prepare the multilingual content inventory and privacy classification.
5. Create sitemap, desktop/mobile wireframes and UML diagrams.
6. Decide architecture, navigation and language-switching approach.
7. Obtain/record the first requirements and design supervision feedback.

**Iteration 1 exit criteria:** Requirements are baselined; content intended for publication is approved; design artifacts and architecture are documented; risks and open questions are recorded.

### Iteration 2 — Build, verify and release
1. Generate the first usable version with a vibe-coding assistant and preserve the exact prompt/output.
2. Implement all required content sections and responsive layouts.
3. Implement Kazakh, Russian and English language switching.
4. Review accessibility, privacy, security and maintainability.
5. Execute automated and manual tests; record defects and fixes.
6. Conduct AI-assisted code review and verify its suggestions.
7. Deploy to InfinityFree over HTTPS and test the hosted release.
8. Prepare launch evidence, reflection and submission artifacts.

**Iteration 2 exit criteria:** The deployed site meets the agreed acceptance criteria; test results and evidence are recorded; known limitations are documented; release information is reproducible.

## 10. Risks and mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Incorrect or exaggerated personal information | Medium | High | Use only facts confirmed by the student; review all public text before release. |
| Incomplete or misleading translations | Medium | High | Review every essential page and interface string in all three languages. |
| Personal information accidentally exposed | Medium | High | Use a publication checklist; exclude private identifiers and inspect repository history for secrets. |
| Mobile layout defects | Medium | High | Test at 375px and common desktop sizes; correct overflow and navigation issues. |
| Broken links or missing assets after deployment | Medium | Medium | Test the public HTTPS release and every essential link/asset after upload. |
| AI-generated code contains defects or unnecessary dependencies | Medium | High | Inspect generated code, run tests, perform code review and verify suggestions manually. |
| Hosting limitations affect deployment | Medium | Medium | Keep the implementation compatible with static hosting where practical; document limitations and test HTTPS. |
| Time pressure causes missing evidence or submission files | High | High | Maintain a checklist, commit regularly and reserve time for final verification. |

## 11. Exclusions and release decision

The project will not implement authentication, visitor accounts or private content areas unless the scope is formally revised and a security threat model is documented. A public portfolio does not require these features.

A release is ready only when the essential sections, three languages, responsive behavior, accessibility basics, privacy controls, required repository files, tests and HTTPS deployment have been checked. Failed or unexecuted tests must be reported honestly rather than marked as passed.

## 12. Change and checkpoint log

This baseline is the initial proposed requirements set. Changes must be recorded with the date, reason, affected requirement IDs and evidence. Teacher supervision checkpoints must be recorded only after they actually occur.

### Iteration log

| Iteration | Dates | Outcome | Evidence |
| --- | --- | --- | --- |
| 1 — Baseline and design | completed 2026-12-05 (commits) | Requirements (FR-01–FR-10, NFR-01–NFR-10, US-01–US-11, AC-01–AC-11), content/privacy baseline (T2 v0.1–0.7) and design with UML/sitemap/wireframes completed. | Commits `c79a72d`, `5707c1e`, `cb35dc9`, `59143b2`, `158cca7` |
| 2 — Build, verify, release | from 2026-12-05 | Prototype generated in Lovable (AI exchanges 01–06), converted to static files (07), reviewed (08); 24/24 automated checks PASS locally; requirements unchanged. **Still open:** manual test with another person, upload to InfinityFree and deployed-site checks, teacher checkpoints. | `docs/04_testing.md`, `docs/05_ai_review.md`, `docs/06_deployment.md` |

Changes after teacher checkpoints: none recorded yet — no checkpoint had been held as of 2026-12-05 (`docs/08_checkpoints.md`).
