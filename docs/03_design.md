# T3 — Software Design and UML

**Project:** Personal portfolio website  
**Repository:** `tsis01-24B032231`  
**Status:** Design baseline — single-page architecture and portrait-based hero approved by the student; implemented in `src/` (see §4.4 "As built"); teacher design checkpoint approval is pending  
**Design approach:** Single-page, responsive, multilingual modern developer portfolio

## 1. Design goals

The portfolio will present the student's education, selected coursework, activities, achievements, software projects, future plans and professional links. It must support Kazakh (`kk`), Russian (`ru`) and English (`en`), work on desktop and mobile, and provide a light/dark theme toggle. The student selected a modern developer portfolio direction: technical, structured and confident, while remaining readable and professional.

The design prioritizes:
- A modern developer-focused visual identity with structured layouts, clear technical hierarchy and confident but restrained accents.
- Clear information hierarchy and fast access to portfolio sections.
- Consistent content structure across all three languages.
- Readability, keyboard access, visible focus states and sufficient contrast.
- Responsive layout without horizontal scrolling at 375px width.
- Minimal collection and storage of visitor data.

## 2. Information architecture and sitemap

The student approved the single-page portfolio approach. The primary navigation uses in-page anchors and links to these sections:

1. Introduction (`#intro`)
2. Education (`#education`)
3. Selected subjects (`#subjects`)
4. Activities and achievements (`#activities`)
5. Projects (`#projects`)
6. Future plans (`#plans`)
7. Contact (`#contact`)
8. Privacy statement (`#privacy`)

The language selector and theme toggle are global controls in the header. On mobile, the section navigation collapses behind a menu button; the language buttons and theme toggle stay visible in the compact header, so the language can be changed from anywhere without opening the menu.

Editable sitemap source: `docs/diagrams/sitemap.mmd`.

## 3. Low-fidelity wireframes

The wireframes describe structure and hierarchy, not final visual styling.

### 3.1 Desktop layout

- Hero layout: two columns. The left column displays **Tamana Alizada** as the main heading, a short introduction and action buttons. The right column displays the student's supplied professional portrait in a circular crop. A separate technology section/panel may appear lower on the page; it must not replace the approved portrait in the hero. Avoid proficiency labels or skill ratings unless separately evidenced.
- Header: wordmark/name, horizontal section navigation, language selector, theme toggle.
- Intro hero: display the name **Tamana Alizada** as the main headline (instead of using “Computer Systems and Software Student” as the headline); add a concise supporting introduction and primary project/contact actions. Place the supplied professional portrait beside the text in a two-column layout on desktop. On mobile, stack the text and portrait vertically, with the portrait centered and sized to fit the screen.
- Education: KBTU, major, previous school.
- Subjects: selected completed coursework and a separate currently-studying group.
- Activities: interests, volunteering, KBTU SDG Hackathon 2026 team third-place achievement.
- Projects: two clearly differentiated project cards. SweetSaver: explain the food-waste reduction marketplace, show the student's specific login/initial screen, profile and cart contributions, and link to the public repository. University Management System: explain the Java/OOP university management application and selected verified features; do not show a private repository URL or demo credentials.
- Future plans: study and career goals.
- Contact: LinkedIn and GitHub.
- Privacy: short statement describing what the site does and does not collect.
- Footer: repeated navigation and copyright/ownership note.

### 3.2 Mobile layout

- Hero content stacks vertically: **Tamana Alizada**, introduction and action buttons, followed by the centered professional portrait.
- Compact header with menu button, language selector and theme toggle.
- Navigation menu expands vertically and closes after selecting a section.
- All sections stack in one column.
- Project cards stack vertically.
- Buttons and controls have touch-friendly spacing.
- No horizontal scrolling at 375px width.

Editable wireframe sources:
- `docs/diagrams/wireframe-desktop.svg` and `wireframe-mobile.svg` — box-layout low-fidelity wireframes (PNG renders alongside)
- `docs/diagrams/wireframe-desktop.mmd` and `wireframe-mobile.mmd` — the same structure as Mermaid flowcharts (renders `*-flow.png`)

### 3.3 Portrait asset and presentation

- The student supplied the professional portrait for use in the public portfolio.
- Planned repository path: `src/assets/profile-photo.jpg`. The T3 package includes a copy under `assets/profile-photo.jpg`; copy it to the planned repository path during implementation.
- Display it as a circular portrait using a fixed square frame, `object-fit: cover` and `border-radius: 50%`. Keep the face centered and ensure the crop clips the image's outer black corners rather than displaying them as part of the portrait.
- Suggested accessible alternative text: `Portrait of Tamana Alizada`.
- Do not apply AI face edits, identity changes, or cosmetic transformations. Check that the final crop does not expose unwanted background details before deployment.
- Content ownership/source record: student-provided photograph; public display selected by the student for this portfolio. Record the final asset in `docs/02_content_privacy.md` as a public portfolio asset and retain the original privately.

## 4. Architecture

### 4.1 Proposed architecture

Use a static client-side website hosted on InfinityFree:
- **Presentation layer:** semantic HTML sections and accessible controls.
- **Styling layer:** modular CSS for layout, typography, responsive breakpoints, focus states and theme variables. Visual system: deep navy as the primary brand color, white/light surfaces, charcoal/navy dark surfaces, subtle blue accents, modern sans-serif typography, generous spacing and clearly structured project cards.
- **Interaction layer:** vanilla JavaScript for navigation menu, language selection, theme toggle and section behavior.
- **Content layer:** translation dictionaries keyed by `kk`, `ru` and `en`; content remains separate from layout and interaction logic.
- **Persistence:** browser `localStorage` stores only the visitor's chosen language and theme. No personal visitor data, passwords or private profile information is stored.
- **Hosting:** static files uploaded to the InfinityFree `htdocs` directory and accessed over HTTPS.

No database or backend is required for the planned portfolio. The contact section uses external professional profile links rather than collecting form submissions. If a contact form is added later, it requires a separate privacy, validation and backend design review.

### 4.2 Component/page structure

The single HTML page is organized into reusable semantic regions:
- `SiteHeader`: brand, primary navigation, language controls and theme toggle.
- `MobileNavigation`: collapsible navigation for small screens.
- `IntroSection`
- `EducationSection`
- `SubjectsSection`
- `ActivitiesSection`
- `ProjectsSection`
- `PlansSection`
- `ContactSection`
- `PrivacySection`
- `SiteFooter`

JavaScript modules/functions:
- `setLanguage(languageCode)`: updates visible translated text and `<html lang>`.
- `loadSavedPreferences()`: restores valid language/theme preferences.
- `setTheme(themeName)`: applies the theme and persists the preference.
- `toggleMobileMenu()`: opens/closes the mobile navigation.
- `closeMobileMenu()`: closes it after a navigation selection.

The names above describe planned responsibilities; the implemented names are listed in §4.4.

## 4.3 Project card content and interaction

Each project card should contain:
- Project title and a one-sentence purpose.
- Technology labels, limited to technologies verified for that project.
- A concise description of the student's own contribution, clearly separated from the overall team outcome.
- A repository action only when the repository is public and approved for publication.

SweetSaver card:
- Purpose: a multi-vendor platform intended to help bakeries and dessert shops sell leftover products at discounted prices, reducing food waste.
- Student contribution: worked across frontend, backend, database and API integration as part of the team; specifically worked on the first screen after login, user profile and shopping cart screens.
- Public repository: `https://github.com/tamana-alizada/web-dev-project`.

University Management System card:
- Purpose: a Java console application for managing university users and academic processes.
- Selected features: role-based user types, course and enrollment records, marks/transcripts, university communication features, research profiles/projects and file-based persistence.
- Repository is private; do not display a repository URL, demo credentials or seeded account details.

## 4.4 As built (T4 implementation)

The design above was implemented first in Lovable as a React/TanStack Start app, then delivered as plain static files because InfinityFree serves static files only (`ai/exchange-06.md`, `exchange-07.md`):

| File | Role (layer) |
| --- | --- |
| `src/index.html` | Page shell: `<meta charset="utf-8">`, viewport, title, description, stylesheet and script links; the full page prerendered in English so it is readable without JavaScript. |
| `src/assets/translations.js` | **Content layer.** `TRANSLATIONS` = one dictionary per language (`en`, `kk`, `ru`, `fa`) with identical keys: names, navigation, every section's text, accessibility labels, metadata. `LINKS` = LinkedIn, GitHub and SweetSaver repository URLs. |
| `src/assets/app.js` | **Interaction layer.** `renderPage(dictionary, links, state)` builds the header, the eight sections and the footer from one dictionary (all text escaped by `esc()`); `applyMeta()` sets `<html lang/dir>`, title and meta tags; click handling for `data-testid="lang-*"`, the theme button and `data-testid="menu"`; `updateActive()` + IntersectionObserver highlight the current section. |
| `src/assets/styles.css` | **Styling layer.** Reset, CSS variables for light (`:root`) and dark (`.dark`) themes, layout, breakpoints at 1000 px and 640 px, focus and skip-link styles, reduced-motion rule. |
| `src/fonts/` | Self-hosted DM Sans and IBM Plex Mono (no external font service). |
| `src/.htaccess` | UTF-8 charset, index file, basic security headers, HTTPS redirect (enabled after SSL is active). |

Language switching: a click on a language button sets the state, saves `tamana-language` in `localStorage`, re-renders the page from that dictionary and updates `<html lang>` (`kk`, `ru`, `en`, or `fa-AF` with `dir="rtl"`). Because the page is re-rendered in place, the visitor stays at the same scroll position (no reload, not sent back to the top). Theme: toggles the `dark` class on `<html>` and saves `tamana-theme`; a tiny inline script in `<head>` applies the saved theme before the page paints.

## 5. Navigation and multilingual behavior

- Section links use stable anchors and preserve the single-page structure.
- The language selector is always visible in the header, on desktop and on small screens.
- Language buttons must use `data-testid="lang-kk"`, `data-testid="lang-ru"` and `data-testid="lang-en"`.
- The mobile menu button must use `data-testid="menu"`.
- Changing language updates all essential visible content, navigation labels, button text and metadata, and updates the root `<html lang>` attribute to exactly `kk`, `ru` or `en`.
- The selected language is saved in `localStorage`; invalid stored values fall back to English.
- Translation dictionaries use matching keys so that the same sections and controls exist in each language.

## 6. Visual system

- Main headline: “Tamana Alizada”.
- Supporting academic descriptor: “Computer Systems and Software” (not used as the main headline).
- Hero composition: two columns on desktop; vertically stacked on mobile.
- Hero portrait: student-provided professional photograph, circular crop, face centered, with a subtle border or shadow only if it maintains contrast.
- Main headline: “Tamana Alizada”; supporting academic descriptor: “Computer Systems and Software”.
- Use deep navy, white/light surfaces, charcoal/navy dark surfaces and restrained blue accents.
- Use clean sans-serif typography, strong heading hierarchy, clear spacing and consistent card styling.
- Technology labels, if displayed in a separate panel or section, should be grouped under Programming, Frameworks, and Core concepts and tools. Do not add numeric skill ratings, proficiency bars or unsupported seniority claims.

## 7. Storage and privacy approach

- No server-side database is planned.
- `localStorage` is limited to non-sensitive UI preferences: selected language and light/dark theme.
- Do not store credentials, student ID, grades, GPA, private repository URLs or personal documents.
- Do not add analytics, tracking pixels or third-party embeds unless their privacy impact and licensing are reviewed.
- External links should use HTTPS and be clearly identifiable.
- No personal phone number or home address is displayed.

## 8. Design decisions and trade-offs

| ID | Decision | Benefit | Trade-off / risk | Mitigation |
|---|---|---|---|---|
| DD-01 | Use a single-page portfolio with anchored sections. | Simple navigation, consistent language switching and a compact information architecture. | Long page can require scrolling; deep links to separate pages are unavailable. | Use a sticky/clear navigation, section headings, skip link and back-to-top behavior if needed. |
| DD-02 | Use static HTML, CSS and vanilla JavaScript without a database. | Low hosting complexity, fewer dependencies, no server-side personal-data storage and suitable for free static hosting. | Dynamic features and contact form processing are limited. | Use professional profile links; add backend functionality only after a separate design and privacy review. |
| DD-03 | Store language and theme preferences in `localStorage`. | Preferences persist between visits without accounts. | Preferences are device/browser-specific and may be unavailable in private browsing. | Provide sensible defaults and handle storage errors gracefully. |
| DD-04 | Keep all three languages in structured translation dictionaries. | Consistent layout and easier completeness checks. | Translation keys can be missed or translations can differ in length. | Maintain a translation checklist and test long labels on mobile. |
| DD-05 | Provide light and dark themes using CSS variables. | Supports readability preferences and a consistent visual system. | Both themes require contrast and component-state testing. | Check text, links, focus rings, borders and disabled states in both themes. |
| DD-06 | Deliver the Lovable React prototype as plain static HTML/CSS/JS rather than running the React/TanStack build. | Works on InfinityFree (static files only); no build tools or packages needed; small and fast (≈ 650 KB, 11 files). | The static files no longer update automatically from Lovable; later Lovable edits must be re-applied by hand. | Kept the text in one `translations.js` with the same keys as the Lovable dictionaries; documented the workflow in `AGENTS.md`. |

## 9. Accessibility and responsive design rules

- Use semantic landmarks (`header`, `nav`, `main`, `section`, `footer`) and a logical heading hierarchy.
- Provide a skip-to-content link.
- All interactive controls must be keyboard accessible and show visible focus.
- Use descriptive link text and meaningful `alt` text for informative images; decorative images use empty alt text.
- Do not communicate state by color alone.
- Respect `prefers-reduced-motion` and avoid unnecessary animation.
- Use responsive CSS with a mobile breakpoint appropriate to the content; verify at 375px and desktop widths.
- Ensure sufficient color contrast in both themes.
- Set UTF-8 and viewport metadata.

## 10. Traceability to assignment design requirements

| Assignment requirement | Design evidence |
|---|---|
| Sitemap | `diagrams/sitemap.mmd` |
| Desktop low-fidelity wireframe | `diagrams/wireframe-desktop.svg` (+ `.mmd`) |
| Mobile low-fidelity wireframe | `diagrams/wireframe-mobile.svg` (+ `.mmd`) |
| Use-case or sequence diagram | `diagrams/use-case.puml` |
| Component or class diagram | `diagrams/component-diagram.puml` |
| Architecture explanation | Section 4 |
| Page/component structure | Section 4.2 |
| Navigation and language switching | Section 5 |
| Storage approach | Section 7 |
| At least two design decisions with trade-offs | Section 8 |
| Implemented structure | Section 4.4 |

## 11. Review status and checkpoint

This is a proposed design baseline prepared for review. It must be checked against the actual implementation during T4 and approved at teacher supervision Checkpoint #02 (Design approval). Do not record teacher approval until it has actually occurred.

**Student review:** single-page information architecture approved; modern developer portfolio direction approved; two-column desktop hero and vertically stacked mobile hero approved; main hero heading will be “Tamana Alizada”; student-provided professional portrait approved for placement beside the name on desktop and below the introductory content on mobile  
**Teacher Checkpoint #02:** pending  
**Implementation status:** implemented and tested locally on 2026-12-05 (`docs/04_testing.md`, 24/24 automated checks PASS)
