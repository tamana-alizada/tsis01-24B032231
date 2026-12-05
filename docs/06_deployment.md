# Deployment and launch

**Status (2026-12-05):** the release in `src/` is ready and tested locally (24/24 automated checks PASS, `docs/04_testing.md`). It has **not yet been uploaded** to InfinityFree. The fields marked "fill in" must be completed only with real values after the upload.

## Hosting platforms (all must use HTTPS)

| Platform | Used for | HTTPS |
| --- | --- | --- |
| InfinityFree (free plan, free subdomain) | Public website | fill in: yes after checking `https://tamana-alizada.site.je/` in the browser |
| GitHub (`github.com/tamana-alizada/tsis01-24B032231`, public) | Source repository and release tag | yes |
| Lovable | Vibe-coding platform (React prototype) | yes |

No custom domain was bought. No paid hosting or subscription was used.

## Deployment steps (InfinityFree)

1. Sign in to InfinityFree → **Create Account** → choose a **free subdomain** (for example `24b032231.<free-domain>`). Wait until the account is active.
2. In the client area open the account → **SSL Certificates** → request the free certificate for the subdomain and wait until it is **Issued/Active**.
3. Open **File Manager** (or connect with FTP, e.g. FileZilla, using the FTP details shown in the client area — never commit them).
4. Go into the `htdocs` folder. Delete InfinityFree's default placeholder file (`index2.html`) if it is there.
5. Upload **everything inside** this repository's `src/` folder — not the `src` folder itself:
   `index.html`, `.htaccess`, `favicon.ico`, `robots.txt`, `assets/` (4 files), `fonts/` (6 fonts, `fonts.css`, 2 licence files).
   `.htaccess` is a hidden file: in FileZilla turn on *Server → Force showing hidden files*; in the File Manager make sure it is uploaded.
   (`.gitkeep` does not need to be uploaded.)
6. Open `https://<your-subdomain>/`. When it loads with the padlock, edit `htdocs/.htaccess` and remove the `#` from the five lines under "Force HTTPS", save, and check that `http://<your-subdomain>/` now redirects to `https://`. If the site stops loading, put the `#` back.
7. Run the checks below on the live site and record the results.

New InfinityFree subdomains can take from a few minutes up to 72 hours before they open everywhere.

## Public URL

fill in: `https://tamana-alizada.site.je/`

## Release tag

`v1.0` — created after the final commit:

```sh
git tag v1.0
git push origin v1.0
git rev-parse v1.0      # full 40-character SHA for the form and submission/04_Demo.txt
```

Final commit SHA: efa12c21c98130fb249ba2e6774dd92d27e709d4

## Launch date

fill in (2026-12-05)

## Screenshots

Local release (2026-12-05), in `docs/evidence/`:
- `site-desktop-en-full.png` — full page, desktop, English
- `t07-lang-kk.png`, `t08-lang-ru.png`, `t09-lang-en.png`, `t11-lang-fa-rtl.png` — languages
- `t16-mobile-375-en.png`, `t16-mobile-375-ru.png`, `t16-mobile-375-kk-menu.png` — mobile 375 px
- `t14-theme-dark.png` — dark theme

Deployed site — add after upload (suggested names):
- `docs/evidence/deployed-desktop-en.png` (with the `https://` address bar visible)
- `docs/evidence/deployed-mobile-kk.png`, `deployed-mobile-ru.png` (real phone)
- `docs/evidence/deployed-padlock.png`

## Checks on hosted site

Do these on the public HTTPS URL, on a computer **and** a real phone, and add each one to `docs/tests.csv` as T-25, T-26, … with category `deployed`, the real result (PASS/FAIL), date and screenshot.

| Check | Result | Notes |
| --- | --- | --- |
| Opens over `https://` with a padlock, no certificate warning | | |
| `http://` address redirects to `https://` (after step 6) | | |
| English, Kazakh, Russian (and Persian) all switch; Kazakh letters ә ғ қ ң ө ұ ү і display correctly | | |
| Language stays after refreshing the page | | |
| Every menu link scrolls to its section (desktop and phone menu) | | |
| Portrait, fonts and icons load (no missing images / plain fallback font) | | |
| LinkedIn, GitHub and SweetSaver repository links open the right pages | | |
| Phone: no sideways scrolling; menu opens and closes | | |
| Dark theme readable | | |
| Second browser (e.g. Safari or Firefox on phone) works | | |

## Hosting limitations

- Free plan: no uptime guarantee; daily hit and CPU limits; the site can be suspended for inactivity or abuse reports.
- New subdomains and SSL certificates can take time to activate.
- InfinityFree may add its own security check page for some visitors/bots on first visit.
- Static hosting only is used: no server code, database or forms (by design).
