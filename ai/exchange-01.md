---
id: 1
date: 2026-12-05
tool: Lovable
model: not shown by Lovable
stage: planning
---
## Prompt summary
Initial vibe-coding prompt (also saved in `docs/evidence/initial-prompt.md`). I gave Lovable my requirements, approved content, design and the required test markers, and asked for a first English single-page portfolio. Lovable first planned the work and asked me for the missing inputs (photo, subjects, future plans) before generating.

## Exact prompt
Build a professional, responsive, single-page personal portfolio website for a Computer Systems and Software student named Tamana Alizada.

PROJECT PURPOSE:
Create an original, modern developer portfolio that presents the student's education, completed coursework, projects, skills, activities, achievements, future plans and professional links.

TECHNOLOGY:
- Use semantic HTML5, CSS3 and vanilla JavaScript.
- Do not use a backend, database, authentication or paid services.
- Keep the project suitable for deployment on InfinityFree shared hosting.
- Separate content, styling and JavaScript where practical.
- Keep the code readable, maintainable and organized.

DESIGN:
- Modern, clean developer portfolio.
- Navy blue, white and subtle blue accents.
- Include a functional light/dark theme toggle.
- Use clean sans-serif typography, generous spacing and consistent cards.
- Fully responsive on desktop and mobile.
- Avoid excessive animations and unnecessary visual effects.

HOMEPAGE:
- Main heading: Tamana Alizada.
- Supporting descriptor: Computer Systems and Software.
- Short professional introduction.
- Place the supplied profile photograph beside the introduction on desktop.
- On mobile, stack the introduction and photograph vertically.
- Display the portrait in a circular frame with object-fit: cover.
- Include buttons linking to Projects and Contact.

WEBSITE SECTIONS:
1. Intro
2. Education
3. Subjects
4. Activities
5. Projects
6. Future Plans
7. Contact
8. Privacy

EDUCATION:
- Kazakh-British Technical University (KBTU).
- Major: Computer Systems and Software.
- Previous school: Mohammad Asif Mayel High School.

SUBJECTS:
Display completed coursework separately from currently studying subjects. Do not display grades or GPA.

ACTIVITIES:
Include programming, technology, language learning and volunteering as interests.
Include KBTU SDG Hackathon 2026. Explain that the student participated and volunteered, and that the team achieved third place.

PROJECTS:
Create professional project cards for:
- SweetSaver: a collaborative web development project using Angular and Django. The student's contributions included the first screen after login, profile screen and cart screen, alongside frontend, backend, database and API integration work.
- University Management System: a Java console application demonstrating object-oriented programming and university management features. Do not publish its private repository link.

CONTACT:
Include LinkedIn: https://www.linkedin.com/in/tamana-alizada/
Include GitHub: https://github.com/tamana-alizada/
Do not invent an email address or phone number.

PRIVACY:
Include a short privacy statement explaining that the website intentionally excludes private identifiers, home address, phone number, grades and private documents.

IMPORTANT IMPLEMENTATION REQUIREMENTS:
- Use data-section attributes for intro, education, subjects, activities, projects, plans, contact and privacy.
- Add language selector buttons with data-testid="lang-kk", data-testid="lang-ru" and data-testid="lang-en".
- Add data-testid="menu" to the mobile menu button if one is used.
- Include meaningful page title, UTF-8 charset and viewport metadata.
- Give every image meaningful alt text.
- Ensure no horizontal scrolling at 375px viewport width.
- Make all navigation links and theme controls functional.
- Do not fabricate content, credentials, achievements or project ownership.
- Do not add placeholder sections or fake functionality.

For this first version, create a usable English-language prototype with the structure and design above. Keep the language selector interface ready for the later Kazakh and Russian implementation.

Use the supplied profile photograph from the project assets at src/assets/profile-photo.jpg. Do not generate or alter the person's face.

Before finishing, explain the generated file structure, how to run the project locally, and any remaining implementation limitations.

## Complete response
Read the single-page project brief
I’ll build Tamana’s English portfolio with the requested sections and theme toggle; other languages will remain clearly unavailable.


Reviewed project requirements and existing controls
Could you upload Tamana’s profile photograph? The brief mentions it, but only the written brief was attached.
photo_6338877537534022951_y (1).jpg
Which subjects has Tamana completed, and which is she currently studying?
Selected completed subjects: Programming Principles I and II; Object-Oriented Programming and Design; Algorithms and Data Structures; Databases; Web Development; Machine Learning; Operating Systems and System Programming; Discrete Structures. Current subjects: Software Engineering; Mobile Application Development with Flutter 1; Computer Architecture.
What future plans would Tamana like to share on the portfolio?
Deepen my engineering skills Continue mastering backend and frontend technologies, with a focus on building reliable, well-structured applications. Gain practical experience Take part in internships and team projects where I can contribute to real products and learn from experienced engineers. Keep learning Explore new areas of computer systems and software, from cloud technologies to software architecture, and apply them in my own projects.

Used 3 tools
I’ll use only the supplied facts and leave the portrait, coursework, and plans pending your answers.



## Output used
- The first generated English portfolio (Lovable commit `e5c3d5c` "Build Tamana Alizada's English portfolio with original portrait and theme controls"; screenshot `docs/evidence/first-usable-output.png`).
- My answers to Lovable's questions became the Subjects and Future plans sections (commits `710444f`, `1a072dd`).
- Layout, colours, sections, light/dark toggle and portrait placement were kept in all later versions.

## Problems found
There was a floating label above my profile photograph
Currently, English works, but Kazakh and Russian are not fully translated.

I want four fully functional language options:
English — EN
Kazakh — KK
Russian — RU
Persian/Dari — فارسی

English, Kazakh and Russian are mandatory for my university assignment. Persian/Dari is an additional language I personally want to support.

## Changes made
1. Remove the floating label above my profile photograph
2. Implement four complete website languages

## Verification sources
- Viewed the generated page in the Lovable preview (desktop and mobile width) and compared it with `docs/01_requirements.md` and `docs/03_design.md`.
- Screenshot of the first usable output in Lovable: `docs/evidence/first-usable-output.png`.
- Commit history of the Lovable-connected repository `tamana-portfolio`.
