---
id: 2
date: 2026-12-05
tool: Lovable
model: not shown by Lovable
stage: implementation
---
## Prompt summary
Asked Lovable to make only two changes without redesigning: remove the floating label over my photo, and implement four complete languages (EN, KK, RU, Persian/Dari with RTL), with `localStorage`, correct `lang`/`dir`, required `data-testid` markers and a test list to run before finishing.

## Exact prompt
I am happy with the current portfolio design and overall implementation. I do NOT want you to redesign the website or change its visual identity.

Please make only the following two improvements while preserving the existing layout, colors, typography, animations, responsive behavior, navigation and functionality.

## 1. Remove the floating label above my profile photograph

In the homepage hero section, there is a small floating banner overlapping the bottom-right area of my profile photograph. It displays:

"Computer Systems & Software"

Please remove this entire floating banner.

Important:
- Do not remove my profile photograph.
- Do not remove the academic descriptor "Computer Systems and Software" beneath my name.
- Do not replace the banner with another label.
- Preserve the photograph's current circular crop, size, position and styling.
- Keep the overall hero section balanced after removing the banner.

## 2. Implement four complete website languages

Currently, English works, but Kazakh and Russian are not fully translated.

I want four fully functional language options:

1. English — EN
2. Kazakh — KK
3. Russian — RU
4. Persian/Dari — فارسی

English, Kazakh and Russian are mandatory for my university assignment. Persian/Dari is an additional language I personally want to support.

### Translation requirements

Translate the entire website, not just the navigation menu.

This includes:
- Navigation labels.
- Hero section.
- Introduction.
- Education.
- Completed subjects.
- Currently studying subjects.
- Activities and achievements.
- Project descriptions.
- Skills and technologies.
- Future plans.
- Contact section.
- Privacy statement.
- Buttons, labels and messages.
- Footer.
- Accessibility labels and page metadata where appropriate.

Do not leave any English text visible when Kazakh, Russian or Persian/Dari is selected, except for proper names, official university names, project names, technology names and other terms that should appropriately remain in their original form.

### Persian/Dari requirements

Persian/Dari must use right-to-left (RTL) text direction.

When Persian/Dari is selected:
- Set the document language to fa-AF.
- Set the appropriate text direction to RTL.
- Ensure navigation, headings, paragraphs, buttons and layout remain readable.
- Adjust text alignment and spacing appropriately.
- Keep the profile photograph and visual design intact.
- Avoid breaking the desktop and mobile layouts.

When English, Kazakh or Russian is selected:
- Restore left-to-right (LTR) direction.
- Set the correct HTML language attribute.

### Language selector

Add the fourth option to the existing language selector.

Keep the current visual style of the language buttons. Make all four options accessible on desktop and mobile.

Use these identifiers:
- English: data-testid="lang-en"
- Kazakh: data-testid="lang-kk"
- Russian: data-testid="lang-ru"
- Persian/Dari: data-testid="lang-fa"

Do not remove or rename the existing required test identifiers.

### Technical implementation

Use a structured translation dictionary or equivalent maintainable localization architecture.

Requirements:
- All four languages must work across the entire website.
- Switching languages must update the content immediately without reloading the page.
- Switching language must not send the visitor back to the homepage if they are viewing another section.
- Save the selected language in localStorage.
- Restore the selected language when the visitor returns.
- Ensure the correct HTML lang and dir attributes are updated.
- Ensure Persian/Dari RTL styling does not affect the other three languages.

Do not use incomplete machine translations or placeholder text. Use natural, professional translations that preserve the meaning of the original English content. Keep personal names, university names, achievements and project descriptions factually consistent across all languages.

## 3. Preserve existing project requirements

Do not change:
- My name: Tamana Alizada.
- My professional photograph.
- My education information.
- My verified academic subjects.
- My project descriptions and actual contributions.
- The team-based third-place achievement at KBTU SDG Hackathon 2026.
- My LinkedIn and GitHub links.
- The privacy restrictions.
- The existing light/dark theme functionality.
- The existing responsive design.

Do not invent personal information, email addresses, phone numbers, awards, qualifications or project achievements.

Keep all eight required data-section attributes:
intro, education, subjects, activities, projects, plans, contact and privacy.

## 4. Test before finishing

After implementation, verify:

1. English works throughout the website.
2. Kazakh works throughout the website.
3. Russian works throughout the website.
4. Persian/Dari works throughout the website.
5. Persian/Dari uses RTL correctly.
6. Switching back to English, Kazakh or Russian restores LTR.
7. Language preference persists after refreshing the page.
8. All four language buttons work on desktop and mobile.
9. Navigation still works.
10. Light/dark theme still works.
11. The website remains responsive at 375px width.
12. No horizontal scrolling or broken layouts are introduced.

Run the available build and report any errors.

At the end, summarize exactly what you changed, which files you modified, and the actual test results.

Do not redesign the website or introduce unrelated features.


## Complete response
Removed the photo banner and added complete EN/KK/RU/fa-AF RTL localization across portfolio-page.tsx, portfolio.ts, i18n.ts, translations/{en,kk,ru,fa}.ts, __root.tsx, styles.css, related tests, AGENTS.md and roadmap.md; the build and all 15 tests passed, and live desktop/375px checks confirmed language persistence, navigation, dark mode, no console errors and no horizontal overflow.

## Output used
Lovable commit `059870e` "Add four-language portfolio localization": translation dictionaries `translations/{en,kk,ru,fa}.ts`, language buttons, RTL styles; floating label removed. These dictionaries are the source of today's `src/assets/translations.js`.

## Problems found
Even there was translation - Full name was not translated. Tamana Alizada remained in all languages. 

## Changes made
1. Full name should be displayed in the chosen language, rather than English everywhere.

## Verification sources
- Switched all four languages in the Lovable preview myself — this is how I found the name problem (see Problems found).
- Lovable's own report: build and 15 tests passed (not re-run by me in Lovable).
- Screenshot `docs/evidence/second-usable-output.png` (Persian version still showing the Latin name).
