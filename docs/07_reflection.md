# Reflection (400-600 words)

## From first prompt to launch

I started by writing the requirements, the content and privacy rules, and the design, before generating any code. Because of this my first Lovable prompt was long and specific: it listed the eight sections, the facts I had approved, the colours, the portrait and the `data-testid` and `data-section` markers. Lovable did not just generate a page. It first asked me for my photograph, my real subjects and my future plans, and it used only what I gave it.

The first version worked only in English and had a floating label over my photo. Over the next prompts I removed the label and added Kazakh, Russian and Persian/Dari with right-to-left layout. Then I noticed that my name stayed in Latin letters in every language, so I fixed it. After that I asked Lovable to review its own work and report PASS, FAIL or NOT TESTED. The review found 37 unused packages and dozens of unused files from the template. It also found a Latin "KBTU" on the Kazakh and Russian pages and a wrong highlighted menu link. I approved these fixes, but I also learned that the agent can be wrong: it first said 38 packages and corrected itself only after re-checking.

The biggest change came at deployment. Lovable builds a React/TanStack Start application, but InfinityFree only serves static files, and the static build could not be run inside Lovable. I used Claude to convert the page into plain HTML, CSS and JavaScript with the same design and text. Then I asked Claude to review the whole repository against the two assignment documents. This review found that the static version had lost the required test markers, that the favicon was still the Lovable logo, and that the skip link and the SweetSaver repository link were missing.

## What I verified

I did not want to trust "all tests passed" messages, so a script drove a real Chrome browser through 24 tests covering all eleven acceptance criteria and the guide's rules. The first run failed twice. One failure was a real bug: clicking Contact highlighted Future plans, because the page ends before Contact reaches the top. The other failure was a mistake in the test itself. The first fix for the bug also failed, which showed me why re-testing matters. I also checked contrast in both themes, the 375 px layout in all four languages, and the site with storage blocked and with JavaScript turned off. I scanned the repository history for secrets.

## Remaining limitations

The site is one static page, so changing the language or theme needs JavaScript; without it only English is shown. Preferences are saved only in the visitor's browser. Persian uses the device's system font. Free hosting has no uptime guarantee. My personal email is visible in older commit metadata. 

## Next improvement

Next, I would like to add short case studies with screenshots for each project, after checking that they contain no private data. I would also add a professional email address created only for the portfolio, and set up automatic checks that run on every commit.
