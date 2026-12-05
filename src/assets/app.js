/* Page renderer: builds the page markup from one language's dictionary (assets/translations.js).
   Used in the browser for language switching; index.html contains the same markup prerendered in English.
   Icons: Lucide (https://lucide.dev), ISC License, Copyright (c) Lucide Contributors. */
var ICONS = {
  arrowDown: '<path d="M12 5v14"/><path d="m19 12-7 7-7-7"/>',
  arrowRight: '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
  arrowUpRight: '<path d="M7 7h10v10"/><path d="M7 17 17 7"/>',
  bookOpen: '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
  code: '<path d="m18 16 4-4-4-4"/><path d="m6 8-4 4 4 4"/><path d="m14.5 4-5 16"/>',
  github: '<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>',
  graduationCap: '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',
  heartHandshake: '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/><path d="M12 5 9.04 7.96a2.17 2.17 0 0 0 0 3.08c.82.82 2.13.85 3 .07l2.07-1.9a2.82 2.82 0 0 1 3.79 0l2.96 2.66"/><path d="m18 15-2-2"/><path d="m15 18-2-2"/>',
  languages: '<path d="m5 8 6 6"/><path d="m4 14 6-6 2-3"/><path d="M2 5h12"/><path d="M7 2h1"/><path d="m22 22-5-10-5 10"/><path d="M14 18h6"/>',
  linkedin: '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
  menu: '<line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="18" y2="18"/>',
  monitor: '<rect width="20" height="14" x="2" y="3" rx="2"/><line x1="8" x2="16" y1="21" y2="21"/><line x1="12" x2="12" y1="17" y2="21"/>',
  moon: '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
  shieldCheck: '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
  sprout: '<path d="M7 20h10"/><path d="M10 20c5.5-2.5.8-6.4 3-10"/><path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8z"/><path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>',
  trophy: '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>',
  x: '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>'
};

function icon(name, size) {
  var s = size ? ' width="' + size + '" height="' + size + '"' : ' width="24" height="24"';
  return '<svg xmlns="http://www.w3.org/2000/svg"' + s + ' viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICONS[name] + '</svg>';
}

function esc(value) {
  return String(value).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

var LANGUAGE_OPTIONS = [
  { code: "en", shortLabel: "EN", name: "English" },
  { code: "kk", shortLabel: "KK", name: "Қазақша" },
  { code: "ru", shortLabel: "RU", name: "Русский" },
  { code: "fa", shortLabel: "فارسی", name: "فارسی" }
];
var LANGUAGE_SETTINGS = {
  en: { htmlLang: "en", direction: "ltr" },
  kk: { htmlLang: "kk", direction: "ltr" },
  ru: { htmlLang: "ru", direction: "ltr" },
  fa: { htmlLang: "fa-AF", direction: "rtl" }
};
var PLAN_ICONS = ["code", "heartHandshake", "bookOpen"];
var INTEREST_ICONS = ["code", "monitor", "languages", "heartHandshake"];

function heading(number, text) {
  return '<div class="section-heading"><span class="section-number">' + number + ' /</span><h2>' + esc(text) + '</h2><span class="section-line"></span></div>';
}

function navLinks(c, active) {
  return c.navigation.map(function (item) {
    var on = item.id === active;
    return '<a href="#' + item.id + '" data-nav="' + item.id + '" class="nav-link' + (on ? " active" : "") + '"' + (on ? ' aria-current="location"' : "") + '>' + esc(item.label) + '</a>';
  }).join("");
}

/* Renders everything inside <body>. state: { lang, dark, menuOpen, active } */
function renderPage(c, links, state) {
  var themeLabel = state.dark ? c.accessibility.lightTheme : c.accessibility.darkTheme;
  var langButtons = LANGUAGE_OPTIONS.map(function (o) {
    return '<button type="button" class="btn btn-ghost" data-testid="lang-' + o.code + '" data-lang="' + o.code + '" aria-pressed="' + (state.lang === o.code) + '" aria-label="' + esc(c.accessibility.language + ": " + o.name) + '" title="' + esc(o.name) + '">' + esc(o.shortLabel) + '</button>';
  }).join("");

  var header =
    '<a class="skip-link" href="#main">' + esc(c.accessibility.skipToContent) + '</a>' +
    '<header class="site-header"><div class="site-container header-inner">' +
      '<a href="#intro" class="wordmark" aria-label="' + esc(c.accessibility.intro) + '">ta<span>.</span></a>' +
      '<nav class="desktop-nav flex items-center gap-6" aria-label="' + esc(c.accessibility.mainNavigation) + '">' + navLinks(c, state.active) + '</nav>' +
      '<div class="flex items-center gap-2">' +
        '<div class="language-controls" role="group" aria-label="' + esc(c.accessibility.language) + '">' + langButtons + '</div>' +
        '<button type="button" class="btn btn-ghost btn-icon" data-action="theme" aria-label="' + esc(themeLabel) + '" title="' + esc(themeLabel) + '">' + icon(state.dark ? "sun" : "moon") + '</button>' +
        '<button type="button" class="btn btn-ghost btn-icon menu-control" data-testid="menu" data-action="menu" aria-label="' + esc(state.menuOpen ? c.accessibility.closeMenu : c.accessibility.openMenu) + '" aria-expanded="' + state.menuOpen + '" aria-controls="mobile-navigation">' + icon(state.menuOpen ? "x" : "menu") + '</button>' +
      '</div></div>' +
      (state.menuOpen ? '<nav id="mobile-navigation" class="site-container mobile-nav" aria-label="' + esc(c.accessibility.mobileNavigation) + '">' + navLinks(c, state.active) + '<a href="#privacy" data-nav="privacy" class="nav-link">' + esc(c.privacy.linkLabel) + '</a></nav>' : "") +
    '</header>';

  var ext = ' target="_blank" rel="noopener noreferrer"';

  var intro =
    '<section id="intro" data-section="intro" class="intro-band"><div class="site-container"><div class="intro-grid"><div>' +
      '<div class="eyebrow">' + esc(c.intro.eyebrow) + '</div>' +
      '<h1 class="intro-title">' + esc(c.name.first) + ' <span>' + esc(c.name.last) + '<span class="inline text-highlight">.</span></span></h1>' +
      '<p class="intro-subtitle">' + esc(c.intro.subtitle) + '</p>' +
      '<p class="intro-description">' + esc(c.intro.description) + '</p>' +
      '<div class="intro-actions"><a class="btn btn-default" href="#projects">' + esc(c.intro.projectsButton) + ' ' + icon("arrowUpRight") + '</a><a class="btn btn-outline" href="#contact">' + esc(c.intro.contactButton) + ' ' + icon("arrowRight") + '</a></div>' +
      '<div class="intro-socials">' +
        '<a href="' + esc(links.github) + '"' + ext + ' aria-label="' + esc(c.accessibility.github) + '" title="GitHub">' + icon("github", 19) + '</a>' +
        '<a href="' + esc(links.linkedin) + '"' + ext + ' aria-label="' + esc(c.accessibility.linkedin) + '" title="LinkedIn">' + icon("linkedin", 19) + '</a>' +
        '<span class="h-4 border-s"></span><span class="text-xs">' + esc(c.intro.tagline) + '</span>' +
      '</div></div>' +
      '<div class="portrait-wrap"><img class="portrait" src="assets/profile-photo.jpg" alt="' + esc(c.accessibility.portrait) + '" width="342" height="342" fetchpriority="high"></div>' +
    '</div><div class="intro-bottom"><span>' + esc(c.intro.bottomLine) + '</span><a href="#education" class="flex items-center gap-2">' + esc(c.intro.discoverMore) + ' ' + icon("arrowDown", 13) + '</a></div></div></section>';

  var education =
    '<section id="education" data-section="education" class="section"><div class="site-container">' + heading("01", c.education.heading) + '<div class="education-grid">' +
      '<article class="education-item"><div class="education-icon">' + icon("graduationCap", 23) + '</div><div><span class="item-eyebrow">' + esc(c.education.universityEyebrow) + '</span><h3>' + esc(c.education.university) + ' <span class="text-muted-foreground">(' + esc(c.education.universityAbbreviation) + ')</span></h3><p>' + esc(c.intro.subtitle) + '</p></div></article>' +
      '<article class="education-item"><div class="education-icon">' + icon("bookOpen", 23) + '</div><div><span class="item-eyebrow">' + esc(c.education.schoolEyebrow) + '</span><h3>' + esc(c.education.school) + '</h3><p>' + esc(c.education.schoolDescription) + '</p></div></article>' +
    '</div></div></section>';

  var subjects =
    '<section id="subjects" data-section="subjects" class="section"><div class="site-container">' + heading("02", c.subjects.heading) + '<div class="education-grid">' +
      [{ t: c.subjects.completed, s: c.subjects.completedSubjects }, { t: c.subjects.current, s: c.subjects.currentSubjects }].map(function (g) {
        return '<div><h3 class="font-semibold">' + esc(g.t) + '</h3><ul class="mt-4 space-y-2 text-sm text-muted-foreground">' + g.s.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join("") + '</ul></div>';
      }).join("") +
    '</div></div></section>';

  var activities =
    '<section id="activities" data-section="activities" class="section"><div class="site-container">' + heading("03", c.activities.heading) + '<div class="activities-grid">' +
      '<div><p class="section-description">' + esc(c.activities.description) + '</p><div class="interest-list">' +
        c.activities.interests.map(function (x, i) { return '<div class="interest">' + icon(INTEREST_ICONS[i] || "code") + esc(x) + '</div>'; }).join("") +
      '</div></div>' +
      '<article class="achievement"><span class="item-eyebrow">' + esc(c.activities.achievementEyebrow) + '</span><h3>' + esc(c.activities.achievementTitle) + '</h3><p>' + esc(c.activities.achievementDescription) + '</p><span class="achievement-badge">' + icon("trophy", 15) + esc(c.activities.achievementBadge) + '</span></article>' +
    '</div></div></section>';

  var projects =
    '<section id="projects" data-section="projects" class="section section-tinted"><div class="site-container">' + heading("04", c.projects.heading) + '<p class="section-description">' + esc(c.projects.description) + '</p><div class="projects-grid">' +
      c.projects.items.map(function (p) {
        return '<article class="project-card"><div class="project-art ' + esc(p.id) + '" aria-hidden="true"><span class="project-art-label">' + esc(p.artLabel) + '</span><div class="project-symbol">' + icon(p.id === "sweetsaver" ? "sprout" : "graduationCap") + '<div><strong>' + esc(p.artTitle) + '</strong><p>' + esc(p.artSubtitle) + '</p></div></div></div>' +
          '<div class="project-body"><span class="project-type">' + esc(p.type) + '</span><h3>' + esc(p.title) + '</h3><p>' + esc(p.description) + '</p><h4>' + esc(c.projects.contributionHeading) + '</h4><p>' + esc(p.contribution) + '</p><div class="tag-list">' +
          p.tags.map(function (t) { return '<span class="tag">' + esc(t) + '</span>'; }).join("") + '</div>' + (p.id === "sweetsaver" && links.sweetsaverRepo ? '<a class="project-link" href="' + esc(links.sweetsaverRepo) + '"' + ext + ' aria-label="' + esc(c.projects.repositoryAria) + '">' + icon("github", 15) + esc(c.projects.repositoryLabel) + icon("arrowUpRight", 13) + '</a>' : "") + '</div></article>';
      }).join("") +
    '</div></div></section>';

  var plans =
    '<section id="plans" data-section="plans" class="section"><div class="site-container">' + heading("05", c.plans.heading) + '<p class="section-description">' + esc(c.plans.description) + '</p><div class="plans-grid">' +
      c.plans.items.map(function (p, i) {
        return '<article class="education-item"><div class="education-icon">' + icon(PLAN_ICONS[i] || "arrowRight", 22) + '</div><div><span class="item-eyebrow">' + esc(c.plans.eyebrow) + ' ' + String(i + 1).padStart(2, "0") + '</span><h3>' + esc(p.title) + '</h3><p>' + esc(p.description) + '</p></div></article>';
      }).join("") +
    '</div></div></section>';

  var contact =
    '<section id="contact" data-section="contact" class="section"><div class="site-container">' + heading("06", c.contact.heading) + '<div class="contact-layout"><div><h3>' + esc(c.contact.title) + '<span class="text-highlight">.</span></h3><p>' + esc(c.contact.description) + '</p></div>' +
      '<div class="contact-links"><a class="btn btn-default" href="' + esc(links.linkedin) + '"' + ext + '>' + icon("linkedin") + 'LinkedIn' + icon("arrowUpRight") + '</a><a class="btn btn-outline" href="' + esc(links.github) + '"' + ext + '>' + icon("github") + 'GitHub' + icon("arrowUpRight") + '</a></div>' +
    '</div></div></section>';

  var privacy =
    '<section id="privacy" data-section="privacy" class="privacy-section"><div class="site-container privacy-content">' + icon("shieldCheck", 18) + '<p><strong>' + esc(c.privacy.title) + '</strong> ' + esc(c.privacy.description) + '</p></div></section>';

  var footer =
    '<footer class="site-footer"><div class="site-container footer-inner"><span>' + esc(c.footer.copyright) + '</span><span class="flex items-center gap-2">' + icon("code", 13) + esc(c.footer.builtWith) + '</span><a href="#intro" class="flex items-center gap-2">' + esc(c.footer.backToTop) + ' ' + icon("arrowUpRight", 13) + '</a></div></footer>';

  return header + '<main id="main" tabindex="-1">' + intro + education + subjects + activities + projects + plans + contact + privacy + '</main>' + footer;
}

/* Browser behaviour: theme, language, mobile menu and active-section highlighting. */
(function () {
  var root = document.documentElement;
  var app = document.getElementById("app");
  var state = { lang: "en", dark: false, menuOpen: false, active: "intro" };

  function store(key, value) { try { localStorage.setItem(key, value); } catch (e) { /* storage may be unavailable */ } }
  function load(key) { try { return localStorage.getItem(key); } catch (e) { return null; } }

  var prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  var savedTheme = load("tamana-theme");
  state.dark = savedTheme ? savedTheme === "dark" : prefersDark;
  var savedLang = load("tamana-language");
  if (savedLang && Object.prototype.hasOwnProperty.call(TRANSLATIONS, savedLang)) state.lang = savedLang; /* invalid values fall back to English */

  function applyMeta() {
    var c = TRANSLATIONS[state.lang];
    var s = LANGUAGE_SETTINGS[state.lang];
    root.lang = s.htmlLang;
    root.dir = s.direction;
    root.classList.toggle("dark", state.dark);
    document.title = c.metadata.title;
    var meta = [
      ['name="description"', c.metadata.description],
      ['name="author"', c.name.full],
      ['property="og:title"', c.metadata.ogTitle],
      ['property="og:description"', c.metadata.ogDescription]
    ];
    meta.forEach(function (m) {
      document.querySelectorAll("meta[" + m[0] + "]").forEach(function (el) { el.setAttribute("content", m[1]); });
    });
  }

  function render() {
    app.innerHTML = renderPage(TRANSLATIONS[state.lang], LINKS, state);
    applyMeta();
    observeSections();
  }

  function setActive(id) {
    if (id === state.active) return;
    state.active = id;
    document.querySelectorAll("[data-nav]").forEach(function (a) {
      var on = a.getAttribute("data-nav") === id && id !== "privacy";
      a.classList.toggle("active", on);
      if (on) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current");
    });
  }

  app.addEventListener("click", function (event) {
    var target = event.target.closest("button, a");
    if (!target) return;
    var lang = target.getAttribute("data-lang");
    if (lang) { state.lang = lang; store("tamana-language", lang); render(); return; }
    var action = target.getAttribute("data-action");
    if (action === "theme") { state.dark = !state.dark; store("tamana-theme", state.dark ? "dark" : "light"); render(); return; }
    if (action === "menu") { state.menuOpen = !state.menuOpen; render(); return; }
    var nav = target.getAttribute("data-nav");
    if (nav) {
      if (state.menuOpen) { state.menuOpen = false; state.active = nav === "privacy" ? state.active : nav; render(); }
      else if (nav !== "privacy") setActive(nav);
    }
  });

  var visible = {};
  var observer = null;
  function updateActive() {
    if (window.scrollY === 0) { setActive("intro"); return; }
    var entries = Object.keys(visible).map(function (k) { return visible[k]; })
      .sort(function (a, b) { return a.boundingClientRect.top - b.boundingClientRect.top; });
    var atBottom = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
    if (atBottom) {
      /* The last sections cannot scroll to the top of the screen: highlight the lowest visible menu section. */
      var navIds = TRANSLATIONS[state.lang].navigation.map(function (n) { return n.id; });
      var onScreen = navIds.filter(function (id) {
        var el = document.getElementById(id);
        return el && el.getBoundingClientRect().top < window.innerHeight * 0.75;
      });
      if (onScreen.length) { setActive(onScreen[onScreen.length - 1]); return; }
    }
    if (entries[0]) setActive(entries[0].target.id);
  }
  function observeSections() {
    if (!("IntersectionObserver" in window)) return;
    if (observer) observer.disconnect();
    visible = {};
    observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) visible[e.target.id] = e; else delete visible[e.target.id];
      });
      updateActive();
    }, { rootMargin: "-15% 0px -55% 0px" });
    document.querySelectorAll("[data-section]").forEach(function (s) { observer.observe(s); });
  }
  window.addEventListener("scroll", updateActive, { passive: true });

  render();
  updateActive();
})();
