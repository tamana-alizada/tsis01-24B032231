# T2 — Content, Privacy and Ethics

**Project:** Personal Portfolio Website  
**Repository:** `tsis01-24B032231`  
**Status:** T2 baseline prepared; content implemented in the release (`src/assets/translations.js`, en/kk/ru/fa). The asset table (Section 3) was updated on 2026-12-05 to match the actual release. The student's own read-through of the Kazakh and Russian text is the last open item (Section 8).

## 1. Content purpose and editorial rules

The website is a public personal portfolio for internship recruiters and potential employers. Secondary audiences are lecturers, fellow students/developers and potential collaborators.

Content must be:
- truthful, current and approved by the student;
- concise, professional and relevant to education, skills, projects and career interests;
- consistent in Kazakh (`kk`), Russian (`ru`) and English (`en`);
- free of private identifiers and unsupported claims.

English may be used as the initial drafting language. Kazakh and Russian versions must be reviewed by the student before release. Automated translation can assist drafting but is not final verification.

## 2. Content inventory

The following inventory defines the content to be prepared for each language. It does not claim that translations have already been completed. Each item must be translated and reviewed before the corresponding section is considered complete. Confirmed facts are recorded as approved topics; final wording remains subject to student review.

| Content ID | Website section | English content / intended information | Kazakh (`kk`) | Russian (`ru`) | Source / owner | Publication status |
|---|---|---|---|---|---|---|
| CI-01 | Introduction | Short professional introduction; Computer Systems and Software student; interests in software, web, mobile development and AI. | Translate and student-review CI-01. | Translate and student-review CI-01. | Student-provided facts; wording authored for this portfolio. | Approved topic; final wording pending |
| CI-02 | Education | Kazakh-British Technical University (KBTU), major: Computer Systems and Software. | Translate institution/major labels; preserve official institution name. | Translate institution/major labels; preserve official institution name. | Student-provided education information. | Approved for publication |
| CI-03 | Education | Previous high school: Mohammad Asif Mayel High School. | Translate surrounding labels; preserve official school name. | Translate surrounding labels; preserve official school name. | Student-provided school name. | Approved for publication |
| CI-04 | Subjects / learning | Selected completed subjects: Programming Principles I and II; Object-Oriented Programming and Design; Algorithms and Data Structures; Databases; Web Development; Machine Learning; Operating Systems and System Programming; Discrete Structures. Current subjects: Software Engineering; Mobile Application Development with Flutter 1; Computer Architecture. | Translate each approved subject/description. | Translate each approved subject/description. | Student-provided academic transcript dated 05.12.2026; selected course titles only, with no grades, GPA, student ID or transcript image published. | Course selection approved by the student; current courses clearly separated from completed courses; translations and final presentation pending |
| CI-05 | Activities | Interests: programming and coding, technology, and language learning. Participated in KBTU SDG Hackathon 2026 and also volunteered by welcoming and guiding participants (November 2026). | Translate the approved interests and volunteering description; student-review wording. | Translate the approved interests and volunteering description; student-review wording. | Student-confirmed interests and event involvement. | Facts confirmed; final wording and translations require review |
| CI-06 | Achievements | KBTU SDG Hackathon 2026 — third place as a team (November 2026). Present as a team achievement, not an individual award. | Translate achievement; preserve official event name and team context. | Translate achievement; preserve official event name and team context. | Student-confirmed team result. | Approved by the student; supporting event evidence should be retained if available |
| CI-07 | Projects | SweetSaver — public repository: https://github.com/tamana-alizada/web-dev-project. The student contributed across frontend, backend, database and API integration in a collaborative workflow, with particular responsibility for the first screen after login, the user profile screen and the shopping cart screen. Verify exact implementation details against the public repository before publication. University Management System — private repository; no public source link will be displayed. The submitted ZIP contains a Java console application with role-specific university user types, course/enrollment/marks/transcript models, news/messages/complaints/requests, researcher profiles/papers/projects, and file-based persistence. Describe only these verified high-level capabilities; do not expose the private repository URL or demo credentials. | Translate verified project descriptions and technology explanations. | Translate verified project descriptions and technology explanations. | Student-selected projects; project files/repositories are the evidence source for implementation details. | SweetSaver public repository URL supplied; student contribution confirmed as cross-stack team work, especially post-login first screen, profile and cart. University Management System ZIP reviewed; private repository URL must remain unpublished, and demo credentials/sample identities must not be exposed. |
| CI-08 | Future plans | Approved future study and career interests, expressed as goals rather than guaranteed outcomes. | Translate approved plan statements. | Translate approved plan statements. | Student-provided plans. | Pending final wording |
| CI-09 | Contact | LinkedIn: https://www.linkedin.com/in/tamana-alizada/ ; GitHub: https://github.com/tamana-alizada/ . | Translate labels and contact instructions. | Translate labels and contact instructions. | URLs supplied and approved by the student. | Professional links approved; no email address supplied |
| CI-10 | Privacy | Short statement explaining that only selected professional information is published and that private details are excluded. | Translate and student-review privacy statement. | Translate and student-review privacy statement. | Original project policy based on the student's publication choices. | Draft; review before release |
| CI-11 | Navigation / interface | Navigation labels, language controls, theme control, buttons, link labels and accessibility text. | Implemented in `translations.js` (kk). | Implemented in `translations.js` (ru). | Original interface copy written for this project. | Implemented; student read-through pending |
| CI-12 | Metadata | Page title, description and document language metadata. | Implemented; `lang="kk"` set when active (test T-07). | Implemented; `lang="ru"` set when active (test T-08). | Original metadata based on approved portfolio content. | Implemented and tested; student read-through pending |

### Selected coursework for the portfolio

The student reviewed the academic transcript dated 05.12.2026 and approved this focused selection. Publish course titles only; do not publish the transcript, grades, GPA, student ID or numeric scores.

**Completed coursework**
- Programming Principles I
- Programming Principles II
- Object-Oriented Programming and Design
- Algorithms and Data Structures
- Databases
- Web Development
- Machine Learning
- Operating Systems and System Programming
- Discrete Structures

**Currently studying (Fall 2026–2027)**
- Software Engineering
- Mobile Application Development with Flutter 1
- Computer Architecture

Do not describe the current courses as completed. The remaining current courses from the transcript are not necessary for the selected portfolio coursework section.

## 3. Asset inventory, ownership and licensing

The baseline (v0.1–0.7) approved no third-party assets. The release uses the assets below; every one is recorded in `LICENSES.md`. No certificates, logos or other people's images are used.

| Asset ID | Asset / intended use | Source and owner | License / permission | Decision |
|---|---|---|---|---|
| AS-01 | Student portrait (`src/assets/profile-photo.jpg`), hero section | Supplied by the student; owner Tamana Alizada. | Student's own photograph, published with her permission. | Used. Face not edited; circular crop; alt text in every language. |
| AS-02 | KBTU logo | No official logo file selected. | Must verify official source and permitted use before inclusion. | Prefer institution name as text; do not copy an unverified logo. |
| AS-03 | High-school logo | No logo file selected. | Must verify source and permission before inclusion. | Omit unless verified and approved. |
| AS-04 | Project screenshots | Must come from the student's own project work and be checked for private data, credentials and third-party content. | Student-created screenshots; third-party elements within screenshots must be separately assessed. | Use only after inspection and approval. |
| AS-05 | Icons (arrows, menu, theme, GitHub, LinkedIn, project symbols) | Lucide icon set (https://lucide.dev), owner Lucide Contributors. | ISC License; notice kept in `src/assets/app.js`. | Used; recorded in `LICENSES.md`. |
| AS-06 | Fonts DM Sans and IBM Plex Mono, self-hosted in `src/fonts/` | Google Fonts; owners The DM Sans Project Authors and IBM Corp. | SIL Open Font License 1.1 (licence files included). | Used; recorded in `LICENSES.md`. |
| AS-09 | Favicon `src/favicon.ico` | Original "ta." monogram made for this project (replaced the Lovable logo from the starter template). | Student's own; DM Sans under OFL. | Used. |
| AS-07 | Backgrounds / illustrations | Prefer original CSS backgrounds and shapes. | Original project code. | Allowed; record any external source if later introduced. |
| AS-08 | External links / embedded media | Only student-approved professional profiles and project destinations. | Destination terms and ownership must be respected. | Add only after URL and content review. |

### Asset control rule

For every new photograph, icon, certificate, logo, font, screenshot, illustration, video or other external item:
1. Record the asset name and where it appears.
2. Record the original source URL or creator.
3. Identify the owner.
4. Record the exact license or permission basis.
5. Check whether attribution is required.
6. Confirm that the asset contains no private information or unapproved third-party content.
7. Add the record to `LICENSES.md` before release.

Do not assume that an image found through a search engine is free to reuse.

## 4. Personal information classification

| Information | Classification | Publication decision | Reason / control |
|---|---|---|---|
| KBTU education | Public | Include | Student explicitly approved publication. |
| Major: Computer Systems and Software | Public | Include | Relevant academic information approved for portfolio use. |
| Mohammad Asif Mayel High School | Public | Include | Student explicitly supplied the name for the portfolio. |
| SweetSaver and University Management System descriptions | Public, with private repository kept private | Include after factual and security review | Student approved both projects. SweetSaver contribution: login landing screen, profile and cart, plus cross-stack team work. University Management System source ZIP reviewed; inspect any screenshots/sample data before publication. |
| Technical skills | Public | Include only skills the student can explain and substantiate | Avoid inflated proficiency claims. |
| KBTU SDG Hackathon 2026 team achievement | Public | Include | Student confirmed third place as a team in November 2026; describe explicitly as a team result. |
| Interests and KBTU SDG Hackathon 2026 participation/volunteering | Public | Include | Student confirmed interests, event title, November 2026 date, team participation and volunteer duty (welcoming and guiding participants). |
| Future study/career goals | Public if approved | Include as aspirations | Do not present plans as guaranteed outcomes. |
| LinkedIn and GitHub profile links | Public | Include | Student supplied and approved both URLs; review profile content for public suitability before launch. |
| Professional email/contact channel | Public only if explicitly approved | Pending | Use a dedicated/professional channel if supplied; do not invent an address. |
| Personal phone number | Private / omitted | Do not publish | Unnecessary personal identifier. |
| Home address or live location | Private / omitted | Do not publish | Safety and privacy risk. |
| Student ID, passport or account identifiers | Private / omitted | Do not publish | Identity and account security risk. |
| Grades, transcripts and academic documents | Private / omitted | Do not publish | Explicitly excluded by assignment guidance. Only selected course titles may be shown; do not publish grades, GPA, student ID or the transcript itself. |
| Passwords, API keys, access tokens and hosting credentials | Secret / omitted | Never publish or commit | Could enable account or service compromise. |
| Private photographs or photographs of other people | Private unless explicit permission | Omit by default | Obtain permission before publishing another person's image. |
| Private project data, test accounts or real user data | Private / omitted | Do not publish | Avoid exposing personal or operational data. |

## 5. Privacy and ethical risk assessment

| Risk | Potential impact | Mitigation / review action |
|---|---|---|
| Oversharing personal information | Unwanted contact, identity exposure or personal safety risks. | Apply the classification table; exclude phone, home address, IDs, grades and private documents; review every page before release. |
| Copyright or unauthorized asset use | Takedown requests, legal risk and loss of academic credit. | Use original assets or assets with verified licenses; maintain `LICENSES.md`; obtain permission where required. |
| False or exaggerated claims | Misleads recruiters and damages credibility. | Verify project roles, technologies, achievements and skill descriptions against evidence; describe learning level honestly. |
| Bias or fabricated details in AI-generated text | Inaccurate, stereotyped or misleading biography and translations. | Treat AI text as a draft; check every personal claim; have the student review all three language versions. |
| Account security and accidental secret exposure | Unauthorized access to GitHub, hosting or external accounts. | Never commit credentials; inspect files and commit history; use HTTPS; keep authentication out of scope unless justified by a threat model. |
| Publishing another person's image or information without consent | Privacy violation and reputational harm. | Do not publish other people's identifiable information or photographs without permission. |
| Translation errors | Misrepresentation or confusing user experience. | Review Kazakh and Russian translations, terminology, page metadata and Unicode rendering before release. |
| Unsafe project screenshots or links | Exposure of credentials, private data or vulnerable services. | Inspect screenshots and repositories; remove secrets and private data; link only to safe public resources. |

## 6. Contact method and privacy statement

### Contact method

The student approved these professional profile links for publication: LinkedIn (https://www.linkedin.com/in/tamana-alizada/) and GitHub (https://github.com/tamana-alizada/). No email address has been supplied; do not invent one. Do not display a personal phone number or home address.

### Draft privacy statement

"This website presents selected academic, project and professional information for portfolio purposes. It does not intentionally publish private identifiers, home address, personal phone number, grades, private documents or account credentials. External links lead to services governed by their own privacy policies."

The final statement must accurately reflect the website's actual behavior. If analytics, embedded services, forms or cookies are later added, update the statement to describe them.

## 7. Publication review checklist

Before any public release, verify:

- [ ] Every biography, education, project, skill and achievement claim is accurate and approved; describe the hackathon third-place result as a team achievement.
- [ ] The high-school name is spelled correctly.
- [ ] Each of the three language versions has complete essential content and has been reviewed.
- [ ] No home address, personal phone number, student ID, grades, private documents or secrets appear.
- [ ] Every photograph, icon, logo, font, screenshot and external asset has a recorded source, owner and license/permission in `LICENSES.md`.
- [ ] Project screenshots and links do not expose credentials, private data or third-party content without permission.
- [ ] LinkedIn and GitHub links are checked and appropriate for public use; no unsupplied email address is invented.
- [ ] The privacy statement matches the actual site functionality.
- [ ] Another person's identifiable information or photograph is not published without permission.

## 8. Remaining review items

1. Review the public SweetSaver repository (https://github.com/tamana-alizada/web-dev-project) to verify technologies and features; the student confirmed responsibility for the post-login first screen, profile and cart, and participation across frontend, backend, database and API integration. For the private University Management System, the student supplied a ZIP export; review screenshots and sample data for credentials or personal data before publication, and do not publish its private repository URL.
2. Review any project screenshots for credentials, private data and third-party content before publication.
3. Kazakh and Russian translations are implemented for all essential content (tests T-07, T-08, T-10). **Student read-through still to do:** read every section in KK and RU on the live site and correct anything unnatural or misleading.
4. Confirm the final future-plans wording and privacy statement against the implemented website behavior.
5. Check the LinkedIn and GitHub profiles are suitable for public portfolio linking. No email address has been supplied, so none should be displayed unless the student later approves one.

The following facts have been confirmed by the student and should no longer be treated as pending: previous school, KBTU major, selected coursework, selected projects, professional profile URLs, official hackathon title/date, volunteer duty and the team's third-place result.

## 9. Change log

| Version | Status | Change |
|---|---|---|
| 0.1 | Draft | Initial content inventory, privacy classification, asset controls and ethical risk assessment prepared for T2. |
| 0.2 | Draft update | Added student-confirmed interests: programming/coding, technology, language learning and volunteering. |
| 0.3 | Draft update | Recorded participation and volunteering at the November 2026 KBTU SDG Hackathon; volunteer duty: welcoming and guiding participants. |
| 0.4 | Draft update | Confirmed the official event title, two selected projects, professional LinkedIn/GitHub links, previous school and KBTU major. |
| 0.5 | Draft update | Added selected completed technical subjects and separated current Fall 2026–2027 subjects; excluded transcript grades, GPA, student ID and document image from portfolio content. |
| 0.6 | Draft update | Added the student-confirmed third-place team achievement at KBTU SDG Hackathon 2026 and corrected previously stale pending-confirmation notes. |
| 0.7 | Draft update | Recorded the student's specific SweetSaver screens and cross-stack team contribution; added verified high-level features from the private University Management System ZIP; removed obsolete generic project descriptions. |
| 0.8 | Release update (2026-12-05) | Asset inventory updated to the actual release: portrait, Lucide icons, self-hosted fonts and an original favicon replacing the Lovable logo; SweetSaver public repository link added to the site; CI-11 and CI-12 implemented. |

