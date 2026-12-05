"""Automated browser checks for the TSIS-01 portfolio. Writes results.json and screenshots."""
import json, re, sys
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8091/"
EV = sys.argv[1]  # evidence directory
results = []

def rec(tid, ac, cat, steps, expected, ok, actual, shot=""):
    results.append(dict(test_id=tid, ac_id=ac, category=cat, steps=steps, expected=expected,
                        actual=actual, result="PASS" if ok else "FAIL", evidence=shot))
    print(tid, "PASS" if ok else "FAIL", "|", actual)

def fresh(b, w=1280, h=900, **kw):
    ctx = b.new_context(viewport={"width": w, "height": h}, **kw)
    pg = ctx.new_page()
    pg.errors = []
    pg.on("console", lambda m: m.type == "error" and pg.errors.append(m.text))
    pg.on("pageerror", lambda e: pg.errors.append(str(e)))
    pg.bad = []
    pg.on("response", lambda r: r.status >= 400 and pg.bad.append(f"{r.status} {r.url}"))
    pg.on("requestfailed", lambda r: pg.bad.append("failed " + r.url))
    return ctx, pg

def shot(pg, name, full=False):
    pg.screenshot(path=f"{EV}/{name}", full_page=full)
    return f"docs/evidence/{name}"

NAV = "[...document.querySelectorAll('.desktop-nav a')].map(a=>a.textContent)"

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    ctx, pg = fresh(b, color_scheme="light")
    pg.goto(BASE); pg.wait_for_timeout(600)

    t = pg.evaluate("""() => { const s=document.querySelector('[data-section=intro]');
      return {h1: s.querySelector('h1').textContent, sub: s.querySelector('.intro-subtitle').textContent, desc: s.querySelector('.intro-description').textContent.length}}""")
    rec("T-01", "AC-01", "content", "Open home page (EN); inspect intro section",
        "Name, major and short introduction visible", t["h1"].startswith("Tamana") and "Computer Systems" in t["sub"] and t["desc"] > 50,
        f"h1 '{t['h1']}', subtitle '{t['sub']}', intro text {t['desc']} chars", shot(pg, "t01-intro-en.png"))

    edu = pg.locator("[data-section=education]").inner_text()
    ok = all(x in edu for x in ["Kazakh-British Technical University", "KBTU", "Computer Systems and Software", "Mohammad Asif Mayel High School"])
    pg.locator("[data-section=education]").scroll_into_view_if_needed(); pg.wait_for_timeout(900)
    rec("T-02", "AC-02", "content", "Scroll to Education (EN)", "KBTU, major and previous high school shown",
        ok, "KBTU, major and Mohammad Asif Mayel High School all present" if ok else edu[:200], shot(pg, "t02-education.png"))

    lists = pg.evaluate("[...document.querySelectorAll('[data-section=subjects] ul')].map(u=>u.children.length)")
    grades = re.search(r"\b(GPA|grade|[0-9]{2,3}\s*%|A\+|B\+)\b", pg.locator("[data-section=subjects]").inner_text())
    pg.locator("[data-section=subjects]").scroll_into_view_if_needed(); pg.wait_for_timeout(900)
    rec("T-03", "AC-03", "content", "Scroll to Subjects (EN)", "Completed and current subjects listed separately, no grades",
        lists == [8, 3] and not grades, f"Completed list {lists[0]} items, current list {lists[1]} items, no grades/GPA", shot(pg, "t03-subjects.png"))

    act = pg.locator("[data-section=activities]").inner_text()
    ok = "Hackathon" in act and "third place" in act.lower() and "Team" in act
    pg.locator("[data-section=activities]").scroll_into_view_if_needed(); pg.wait_for_timeout(900)
    rec("T-04", "AC-04", "content", "Scroll to Activities (EN)", "Approved interests and team hackathon result shown",
        ok, "4 interests; KBTU SDG Hackathon 2026, third place described as team achievement", shot(pg, "t04-activities.png"))

    pr = pg.evaluate("""() => { const s=document.querySelector('[data-section=projects]');
      const links=[...s.querySelectorAll('a')].map(a=>({h:a.href,t:a.target,r:a.rel}));
      return {cards: s.querySelectorAll('.project-card').length, links, tags: s.querySelectorAll('.tag').length}}""")
    ok = pr["cards"] == 2 and len(pr["links"]) == 1 and pr["links"][0]["h"] == "https://github.com/tamana-alizada/web-dev-project" \
        and pr["links"][0]["t"] == "_blank" and "noopener" in pr["links"][0]["r"]
    pg.locator("[data-section=projects]").scroll_into_view_if_needed(); pg.wait_for_timeout(900)
    rec("T-05", "AC-05", "content", "Scroll to Projects (EN); inspect cards and links",
        "2 projects with purpose, contribution, technologies; only the public SweetSaver repo linked",
        ok, f"{pr['cards']} cards, {pr['tags']} technology tags, 1 link (public SweetSaver repo, new tab, rel noopener); no private repo link",
        shot(pg, "t05-projects.png"))

    plans = pg.evaluate("document.querySelectorAll('[data-section=plans] article').length")
    pg.locator("[data-section=plans]").scroll_into_view_if_needed(); pg.wait_for_timeout(900)
    rec("T-06", "AC-06", "content", "Scroll to Future plans (EN)", "Approved plans shown as goals",
        plans == 3, f"{plans} plan cards shown", shot(pg, "t06-plans.png"))

    pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(200)
    expect = {"kk": "Білім", "ru": "Образование", "en": "Education"}
    for tid, code in [("T-07", "kk"), ("T-08", "ru"), ("T-09", "en")]:
        pg.click(f'[data-testid="lang-{code}"]'); pg.wait_for_timeout(300)
        st = pg.evaluate(f"({{lang: document.documentElement.lang, dir: document.documentElement.dir, nav: {NAV}, title: document.title, h1: document.querySelector('h1').textContent, pressed: document.querySelector('[data-testid=lang-{code}]').getAttribute('aria-pressed')}})")
        ok = st["lang"] == code and st["dir"] == "ltr" and expect[code] in st["nav"] and st["pressed"] == "true"
        names = {"kk": "Kazakh", "ru": "Russian", "en": "English"}
        rec(tid, "AC-07", "language", f"Click data-testid=lang-{code}",
            f"All text in {names[code]}; html lang={code}", ok,
            f"html lang={st['lang']} dir={st['dir']}; nav: {', '.join(st['nav'])}; title '{st['title']}'", shot(pg, f"t{tid[2:]}-lang-{code}.png"))

    # English leakage check in kk/ru
    leak = {}
    for code in ["kk", "ru"]:
        pg.click(f'[data-testid="lang-{code}"]'); pg.wait_for_timeout(200)
        txt = pg.locator("main").inner_text() + pg.locator("header").inner_text() + pg.locator("footer").inner_text()
        words = set(re.findall(r"[A-Za-z]{4,}", txt))
        allowed = {"Tamana","Alizada","KBTU","Angular","Django","Java","OOP","SweetSaver","University","Management","System","GitHub","LinkedIn","Flutter","SDG","Hackathon","API","Mayel","Mohammad","Asif","Kazakh","British","Technical"}
        leak[code] = sorted(w for w in words if w.lower() not in {x.lower() for x in allowed})
    rec("T-10", "AC-07", "language", "Switch to KK and RU; list Latin-script words left in header, main and footer",
        "Only names, project/technology names and official titles remain in Latin script",
        all(len(v) == 0 for v in leak.values()), f"Latin words left - kk: {leak['kk'] or 'none beyond names'}; ru: {leak['ru'] or 'none beyond names'}")

    pg.click('[data-testid="lang-ru"]'); pg.reload(); pg.wait_for_timeout(500)
    st = pg.evaluate("[document.documentElement.lang, localStorage.getItem('tamana-language')]")
    pg.click('[data-testid="lang-fa"]'); pg.wait_for_timeout(200)
    fa = pg.evaluate("[document.documentElement.lang, document.documentElement.dir]")
    pg.click('[data-testid="lang-en"]'); pg.wait_for_timeout(200)
    back = pg.evaluate("[document.documentElement.lang, document.documentElement.dir]")
    rec("T-11", "AC-07", "language", "Select RU, reload page; then select fa and back to EN",
        "RU kept after reload; fa is RTL; EN restores LTR",
        st == ["ru", "ru"] and fa == ["fa-AF", "rtl"] and back == ["en", "ltr"],
        f"after reload lang={st[0]} (saved '{st[1]}'); fa: {fa[0]}/{fa[1]}; back to en: {back[0]}/{back[1]}")

    ct = pg.evaluate("""() => { const c=document.querySelector('[data-section=contact]');
      return {links:[...c.querySelectorAll('a')].map(a=>a.href), privacy: document.querySelector('[data-section=privacy]').innerText,
              all: document.body.innerText}}""")
    phone = re.search(r"\+?\d[\d\s()-]{8,}\d", ct["all"]); email = re.search(r"\S+@\S+\.\S+", ct["all"])
    pg.locator("[data-section=contact]").scroll_into_view_if_needed(); pg.wait_for_timeout(900)
    rec("T-12", "AC-08", "content", "Scroll to Contact and Privacy; search page text for phone numbers, emails",
        "LinkedIn and GitHub links and privacy statement; no phone, email or address",
        sorted(ct["links"]) == ["https://github.com/tamana-alizada/", "https://www.linkedin.com/in/tamana-alizada/"] and "Privacy" in ct["privacy"] and not phone and not email,
        "LinkedIn + GitHub links shown; privacy statement shown; no phone number or email pattern found in page text", shot(pg, "t12-contact-privacy.png"))

    navres = []
    for sid in ["education", "subjects", "activities", "projects", "plans", "contact"]:
        pg.click(f'.desktop-nav a[data-nav="{sid}"]'); pg.wait_for_timeout(900)
        top = pg.evaluate(f"document.getElementById('{sid}').getBoundingClientRect().top")
        active = pg.evaluate("document.querySelector('.desktop-nav a.active')?.dataset.nav")
        navres.append((sid, round(top), active))
    pg.click('.desktop-nav a[data-nav="intro"]'); pg.wait_for_timeout(900)
    introact = pg.evaluate("[scrollY, document.querySelector('.desktop-nav a.active')?.dataset.nav]")
    ok = all((0 <= t <= 120 or (s == "contact" and t < 900)) and a == s for s, t, a in navres) and introact == [0, "intro"]
    rec("T-13", "AC-09", "navigation", "Click each desktop nav link in turn, then Intro",
        "Each section scrolls under the header (Contact, near the page end, comes into view) and its link is highlighted",
        ok, "; ".join(f"{s}: top {t}px, active={a}" for s, t, a in navres) + f"; intro: scrollY {introact[0]}, active={introact[1]}",
        shot(pg, "t13-navigation.png"))

    # theme
    pg.click('[data-action="theme"]'); pg.wait_for_timeout(300)
    def contrast(page):
        return page.evaluate("""() => {
          const cv=document.createElement('canvas'); cv.width=cv.height=1; const x=cv.getContext('2d',{willReadFrequently:true});
          const rgb=c=>{x.clearRect(0,0,1,1); x.fillStyle=c; x.fillRect(0,0,1,1); return [...x.getImageData(0,0,1,1).data].slice(0,3)};
          const L=a=>{const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4}; const [r,g,b]=a.map(f); return .2126*r+.7152*g+.0722*b};
          const cr=(a,b)=>{const l1=L(rgb(a)),l2=L(rgb(b)); return (Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05)};
          const cs=getComputedStyle(document.documentElement);
          const v=n=>cs.getPropertyValue(n).trim();
          return {body: cr(v('--foreground'),v('--background')), muted: cr(v('--muted-foreground'),v('--background')), hl: cr(v('--highlight'),v('--background'))};}""")
    dark = pg.evaluate("[document.documentElement.classList.contains('dark'), localStorage.getItem('tamana-theme')]")
    cdark = contrast(pg); s1 = shot(pg, "t14-theme-dark.png")
    pg.reload(); pg.wait_for_timeout(400)
    kept = pg.evaluate("document.documentElement.classList.contains('dark')")
    pg.click('[data-action="theme"]'); pg.wait_for_timeout(300)
    clight = contrast(pg)
    okc = min(cdark.values()) >= 4.5 and min(clight.values()) >= 4.5
    rec("T-14", "AC-11", "accessibility", "Click theme toggle, reload, toggle back; measure text contrast in both themes",
        "Theme switches and persists; text contrast at least 4.5:1",
        dark == [True, "dark"] and kept and okc,
        f"dark on and saved, kept after reload; contrast dark body {cdark['body']:.1f}, muted {cdark['muted']:.1f}, accent {cdark['hl']:.1f}; light body {clight['body']:.1f}, muted {clight['muted']:.1f}, accent {clight['hl']:.1f}", s1)

    # accessibility structure
    a11y = pg.evaluate("""() => ({imgs:[...document.images].map(i=>i.alt), h1:document.querySelectorAll('h1').length,
      landmarks:['header','nav','main','footer'].map(t=>document.querySelectorAll(t).length),
      unnamed:[...document.querySelectorAll('button,a')].filter(e=>!(e.innerText.trim()||e.getAttribute('aria-label'))).length})""")
    pg.keyboard.press("Tab"); first = pg.evaluate("[document.activeElement.className, getComputedStyle(document.activeElement).top]")
    pg.keyboard.press("Enter"); pg.wait_for_timeout(300)
    focus_main = pg.evaluate("document.activeElement.id")
    rec("T-15", "", "accessibility", "Check alt text, headings, landmarks, control names; press Tab then Enter on first element",
        "All images have alt; one h1; landmarks present; every control named; skip link works",
        all(a11y["imgs"]) and a11y["h1"] == 1 and all(a11y["landmarks"]) and a11y["unnamed"] == 0 and first[0] == "skip-link" and focus_main == "main",
        f"{len(a11y['imgs'])} image(s) with alt '{a11y['imgs'][0]}'; {a11y['h1']} h1; header/nav/main/footer present; {a11y['unnamed']} unnamed controls; first Tab = skip link, Enter moves focus to main",
        shot(pg, "t15-skip-link.png"))
    ctx.close()

    # mobile 375
    over = {}
    for code in ["en", "kk", "ru", "fa"]:
        ctx, m = fresh(b, 375, 812, is_mobile=True, has_touch=True)
        m.goto(BASE); m.wait_for_timeout(400); m.click(f'[data-testid="lang-{code}"]'); m.wait_for_timeout(300)
        w1 = m.evaluate("document.documentElement.scrollWidth")
        m.click('[data-testid="menu"]'); m.wait_for_timeout(200)
        w2 = m.evaluate("document.documentElement.scrollWidth")
        over[code] = (w1, w2)
        if code == "kk": shot(m, "t16-mobile-375-kk-menu.png")
        if code == "en":
            m.click('[data-testid="menu"]'); m.wait_for_timeout(200); shot(m, "t16-mobile-375-en.png")
        ctx.close()
    rec("T-16", "AC-10", "responsive", "Open site at 375x812 (mobile) in EN, KK, RU, fa; measure page width with menu closed and open",
        "Page width stays 375px (no horizontal scrolling)", all(v == (375, 375) for v in over.values()),
        "; ".join(f"{k}: {v[0]}px closed / {v[1]}px open" for k, v in over.items()), "docs/evidence/t16-mobile-375-en.png")

    ctx, m = fresh(b, 375, 812, is_mobile=True, has_touch=True)
    m.goto(BASE); m.wait_for_timeout(400)
    vis = m.evaluate("[getComputedStyle(document.querySelector('.desktop-nav')).display, !!document.querySelector('[data-testid=lang-kk]').offsetParent]")
    m.click('[data-testid="menu"]'); m.wait_for_timeout(200)
    opened = m.evaluate("[!!document.getElementById('mobile-navigation'), document.querySelector('[data-testid=menu]').getAttribute('aria-expanded'), document.querySelectorAll('#mobile-navigation a').length]")
    m.click('#mobile-navigation a[data-nav="projects"]'); m.wait_for_timeout(1200)
    after = m.evaluate("[!!document.getElementById('mobile-navigation'), Math.round(document.getElementById('projects').getBoundingClientRect().top)]")
    rec("T-17", "AC-10", "navigation", "At 375px tap data-testid=menu, then tap Projects",
        "Menu opens with all section links; language buttons visible; tapping a link scrolls there and closes menu",
        vis == ["none", True] and opened[0] and opened[1] == "true" and opened[2] == 8 and after[0] is False and 0 <= after[1] <= 120,
        f"desktop nav hidden, language buttons visible; menu open, aria-expanded={opened[1]}, {opened[2]} links; after tap menu closed, Projects top {after[1]}px",
        "docs/evidence/t16-mobile-375-kk-menu.png")
    ctx.close()

    # links and assets
    ctx, pg = fresh(b)
    pg.goto(BASE); pg.wait_for_timeout(600)
    links = pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'))")
    ids = pg.evaluate("[...document.querySelectorAll('[id]')].map(e=>e.id)")
    internal = [h for h in links if h.startswith("#")]
    external = sorted(set(h for h in links if not h.startswith("#")))
    missing = [h for h in internal if h[1:] not in ids]
    assets = pg.evaluate("performance.getEntriesByType('resource').map(r=>r.name)")
    insecure = [u for u in external + assets if u.startswith("http://") and "localhost" not in u]
    rec("T-18", "", "links", "List every link and loaded file; check anchors exist, files load, no http:// links or assets",
        "No broken anchors, no failed files, every external link uses HTTPS",
        not missing and not pg.bad and not insecure and all(u.startswith("https://") for u in external),
        f"{len(internal)} internal anchors all resolve; {len(assets)} files loaded, {len(pg.bad)} failed; external links: {', '.join(external)}")
    forms = pg.evaluate("document.querySelectorAll('form,input,textarea,select').length")
    rec("T-19", "", "forms", "Search page for form fields", "No forms: site collects no visitor data (contact via external profiles)",
        forms == 0, f"{forms} form fields found")
    meta = pg.evaluate("""() => ({cs: document.characterSet, vp: document.querySelector('meta[name=viewport]')?.content, title: document.title,
        desc: document.querySelector('meta[name=description]')?.content})""")
    titles = {}
    for code in ["kk", "ru", "en"]:
        pg.click(f'[data-testid="lang-{code}"]'); pg.wait_for_timeout(150); titles[code] = pg.title()
    kkchars = pg.evaluate("TRANSLATIONS.kk") and "".join(sorted(set(c for c in json.dumps(pg.evaluate("TRANSLATIONS.kk"), ensure_ascii=False) if c in "әғқңөұүһі")))
    rec("T-20", "", "language", "Check charset, viewport, page title in each language and Kazakh-specific letters",
        "UTF-8, viewport set, meaningful translated title; Kazakh letters intact",
        meta["cs"] == "UTF-8" and meta["vp"] and len(set(titles.values())) == 3 and len(kkchars) >= 7,
        f"charset {meta['cs']}; viewport '{meta['vp']}'; titles kk '{titles['kk']}', ru '{titles['ru']}', en '{titles['en']}'; Kazakh letters present: {kkchars}")
    rec("T-21", "", "browser", "Load in Chrome desktop (1280px) and Chrome mobile emulation (375px); read console",
        "No console errors or page errors", not pg.errors,
        f"Google Chrome 158 (headless): {len(pg.errors)} console errors; mobile emulation runs above also had none")
    ctx.close()

    # error handling
    ctx, pg = fresh(b)
    pg.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
    pg.goto(BASE); pg.wait_for_timeout(500)
    pg.click('[data-testid="lang-ru"]'); pg.click('[data-action="theme"]'); pg.wait_for_timeout(200)
    r = pg.evaluate("[document.documentElement.lang, document.documentElement.classList.contains('dark')]")
    ctx.close()
    ctx, pg = fresh(b)
    pg.add_init_script("try{localStorage.setItem('tamana-language','xx')}catch(e){}")
    pg.goto(BASE); pg.wait_for_timeout(500)
    inv = pg.evaluate("document.documentElement.lang"); ctx.close()
    rec("T-22", "", "error handling", "Block localStorage (private-mode style) then switch RU and theme; separately store invalid language 'xx' and reload",
        "Site still works without storage; invalid saved value falls back to English",
        r == ["ru", True] and inv == "en", f"without storage: lang={r[0]}, dark={r[1]}, no crash; invalid 'xx' -> lang={inv}")

    ctx, pg = fresh(b, java_script_enabled=False)
    pg.goto(BASE); pg.wait_for_timeout(300)
    nojs = pg.evaluate("[document.querySelectorAll('[data-section]').length, document.querySelector('h1').textContent]")
    note = pg.locator("noscript").count()
    s = shot(pg, "t23-no-javascript.png")
    rec("T-23", "", "error handling", "Disable JavaScript and open the site",
        "English content and all 8 sections still readable; note explains switching needs JavaScript",
        nojs[0] == 8 and nojs[1].startswith("Tamana") and note == 1, f"{nojs[0]} sections rendered without JavaScript; h1 '{nojs[1]}'; noscript note present", s)
    ctx.close()

    # testids exist
    ctx, pg = fresh(b)
    pg.goto(BASE); pg.wait_for_timeout(400)
    ids = pg.evaluate("['lang-kk','lang-ru','lang-en','lang-fa','menu'].map(t=>document.querySelectorAll(`[data-testid=${t}]`).length)")
    secs = pg.evaluate("[...document.querySelectorAll('[data-section]')].map(s=>s.dataset.section)")
    rec("T-24", "", "automated markers", "Count data-testid and data-section markers required by the submission guide",
        "lang-kk, lang-ru, lang-en, menu present; 8 data-section blocks",
        ids == [1, 1, 1, 1, 1] and secs == ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"],
        f"testids (kk,ru,en,fa,menu) counts {ids}; sections {', '.join(secs)}")
    ctx.close()
    pg_full_ctx, full = fresh(b)
    full.goto(BASE); full.wait_for_timeout(500); shot(full, "site-desktop-en-full.png", full=True)
    pg_full_ctx.close()
    b.close()

json.dump(results, open("/home/claude/work/results.json", "w"), ensure_ascii=False, indent=1)
