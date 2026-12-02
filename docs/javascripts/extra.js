/* Beyond p-values, kleine UI-Helfer */

(function () {
  // ============================================================
  // GLOSSAR: Tooltip-Begriffe
  // ============================================================
  // Die Begriffe stehen NICHT mehr hier, sondern in mkdocs.yml unter
  // extra.glossary. Dieselbe Liste speist die Seite /glossar/.
  // overrides/main.html schreibt sie als JSON in jede Seite
  // (<script id="bp-glossary-data" type="application/json">), hier wird
  // daraus das Wörterbuch { Schreibweise: Erklärung } gebaut.
  //
  // Hinweise:
  // - Groß-/Kleinschreibung wird beachtet.
  // - Plural, Genitiv und Synonyme stehen je Begriff unter forms und auch.
  // - Wortgrenzen werden automatisch erkannt (auch Umlaute).
  // - In Überschriften, Links, Code-Blöcken und Header/Tabs/Footer
  //   wird NICHT umgewandelt (siehe SKIP-Regeln unten).
  // ============================================================
  function bpLoadGlossary() {
    const map = {};
    const el = document.getElementById("bp-glossary-data");
    if (!el) return map;
    let list = [];
    try {
      list = JSON.parse(el.textContent) || [];
    } catch (e) {
      return map;
    }
    list.forEach((g) => {
      if (!g || !g.term || !g.text) return;
      [g.term].concat(g.forms || [], g.auch || []).forEach((w) => {
        map[w] = g.text;
      });
    });
    return map;
  }
  const BP_GLOSSARY = bpLoadGlossary();

  // Eigennamen (Workshop-Titel aus mkdocs.yml): Begriffe innerhalb eines
  // Eigennamens bekommen keinen Tooltip, z. B. "Denke Bayesianisch".
  function bpLoadNames() {
    const el = document.getElementById("bp-names-data");
    if (!el) return [];
    try {
      return (JSON.parse(el.textContent) || []).filter(Boolean);
    } catch (e) {
      return [];
    }
  }
  const BP_NAMES = bpLoadNames();
  function bpNameRanges(text) {
    const ranges = [];
    BP_NAMES.forEach((name) => {
      let i = text.indexOf(name);
      while (i !== -1) {
        ranges.push([i, i + name.length]);
        i = text.indexOf(name, i + name.length);
      }
    });
    return ranges;
  }

  // ============================================================
  // GLOSSAR-SCANNER: wandelt Vorkommen in <abbr data-tip="…"> um
  // ============================================================
  const SKIP_TAGS = new Set([
    "SCRIPT", "STYLE", "CODE", "PRE", "KBD", "SAMP", "VAR",
    "TEXTAREA", "INPUT", "ABBR", "BUTTON",
    "H1", "H2", "H3", "H4", "H5", "H6"
  ]);
  // Tooltips erscheinen einheitlich im gesamten Fließtext. Ausgeschlossen
  // sind nur Navigations-Chrome (vor allem die großen Tabs), Überschriften
  // und kurze Label-/Badge-/Icon-Elemente, in denen ein unterstrichener
  // Fachbegriff stören oder die Optik brechen würde.
  const SKIP_ANCESTOR_SELECTOR = [
    ".md-header", ".md-tabs", ".md-footer",
    ".md-nav", ".md-search", ".md-sidebar",
    ".bp-card__title", ".bp-card__tag", ".bp-card__num", ".bp-card__meta",
    ".bp-pillar__num",
    ".bp-stat__num",
    ".bp-section-head__eyebrow",
    ".bp-hero__eyebrow",
    ".bp-pill",
    ".bp-bento__cell .icon",
    ".bp-question__icon", ".bp-question__chev",
    ".bp-question__text strong",          // Frage-Titel
    ".bp-qlink__tag", ".bp-qlink__title", ".bp-qlink__meta",
    "summary",                            // Antippen klappt auf: FAQ, Fragen-Karten
    ".md-button",                         // Material-Buttons
    ".admonition-title",                  // Kastentitel
    ".md-typeset a:not([class])",         // Textlinks (Karten-Links tragen Klassen)
    ".bp-no-tip",                         // von Hand ausgenommen
    ".tabbed-labels",                     // Beschriftungen der Inhalts-Tabs
    "th",                                 // Tabellenköpfe
    ".bp-partner", ".bp-person .role",
    ".bp-formula",
    ".bp-workshop__num", ".bp-workshop__eyebrow", ".bp-workshop__subtitle",
    ".bp-mode__head",
    ".bp-timeline__date",
    "h1, h2, h3, h4, h5, h6",
    "a[href^=\"mailto:\"]",  // mailto-CTAs nicht decorieren
    ".bp-btn",               // Buttons nicht decorieren
    ".bp-glossary",          // die Glossar-Seite erklärt die Begriffe selbst
    "code, pre, kbd, abbr"
  ].join(", ");

  // \u00AD (weiches Trennzeichen) zählt als Wortzeichen: kein Tooltip auf
  // einem Wortteil wie "Stichproben" in "Stichproben&shy;qualität".
  const WORD_RE = /[A-Za-z0-9_äöüÄÖÜß\u00AD]/;

  function buildGlossaryRegex() {
    const terms = Object.keys(BP_GLOSSARY).sort((a, b) => b.length - a.length);
    if (!terms.length) return null;
    const escaped = terms.map(t => t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
    return new RegExp("(" + escaped.join("|") + ")", "g");
  }

  function applyGlossary(root) {
    const regex = buildGlossaryRegex();
    if (!regex) return;

    const walker = document.createTreeWalker(
      root,
      NodeFilter.SHOW_TEXT,
      {
        acceptNode(node) {
          const parent = node.parentElement;
          if (!parent) return NodeFilter.FILTER_REJECT;
          if (SKIP_TAGS.has(parent.tagName)) return NodeFilter.FILTER_REJECT;
          if (parent.closest(SKIP_ANCESTOR_SELECTOR)) return NodeFilter.FILTER_REJECT;
          regex.lastIndex = 0;
          return regex.test(node.nodeValue)
            ? NodeFilter.FILTER_ACCEPT
            : NodeFilter.FILTER_REJECT;
        }
      }
    );

    const nodes = [];
    let n;
    while ((n = walker.nextNode())) nodes.push(n);

    nodes.forEach((node) => {
      const text = node.nodeValue;
      const frag = document.createDocumentFragment();
      let lastIdx = 0;
      let matched = false;
      regex.lastIndex = 0;

      const nameRanges = bpNameRanges(text);
      let m;
      while ((m = regex.exec(text)) !== null) {
        const term = m[0];
        const start = m.index;
        // Treffer liegt in einem Eigennamen: überspringen
        if (nameRanges.some((r) => start >= r[0] && start < r[1])) continue;
        const prev = text.charAt(start - 1);
        const next = text.charAt(start + term.length);
        // Wortgrenzen-Check (umlaut-aware): beidseitig kein Wortzeichen
        if (WORD_RE.test(prev) || WORD_RE.test(next)) continue;

        if (start > lastIdx) {
          frag.appendChild(document.createTextNode(text.substring(lastIdx, start)));
        }
        const abbr = document.createElement("abbr");
        abbr.setAttribute("data-tip", BP_GLOSSARY[term]);
        abbr.setAttribute("tabindex", "0");
        abbr.textContent = term;
        // Begriffe mit Bindestrich (p-Wert, Bayes-Faktor) nicht am Bindestrich
        // umbrechen: „p-“ allein am Zeilenende liest sich wie ein Fehler.
        if (term.indexOf("-") !== -1) abbr.classList.add("bp-nobreak");
        frag.appendChild(abbr);
        lastIdx = start + term.length;
        matched = true;
      }

      if (matched) {
        if (lastIdx < text.length) {
          frag.appendChild(document.createTextNode(text.substring(lastIdx)));
        }
        node.parentNode.replaceChild(frag, node);
      }
    });
  }

  // ============================================================
  // PORTAL-TOOLTIP-MANAGER
  // Eine einzige .bp-tip-Box am <body>. Vermeidet Clipping
  // innerhalb von Karten und z-index-Konflikte komplett.
  // ============================================================
  let bpTip = null;
  let bpTipTimer = null;
  let bpTipCurrent = null;

  function bpEnsureTip() {
    if (bpTip) return bpTip;
    bpTip = document.createElement("div");
    bpTip.className = "bp-tip";
    bpTip.setAttribute("role", "tooltip");
    document.body.appendChild(bpTip);
    return bpTip;
  }

  function bpShowTip(target) {
    const text = target.getAttribute("data-tip");
    if (!text) return;

    const t = bpEnsureTip();
    t.textContent = text;
    t.classList.remove("bp-tip--visible");

    // Reset für saubere Messung
    t.dataset.placement = "top";
    t.style.left = "0px";
    t.style.top = "0px";

    // Force reflow → Maße holen
    const tipRect = t.getBoundingClientRect();
    const targetRect = target.getBoundingClientRect();

    const margin = 12;
    let left = targetRect.left + targetRect.width / 2 - tipRect.width / 2;
    let top = targetRect.top - tipRect.height - 10;
    let placement = "top";

    // Nicht über den oberen Viewport-Rand → unten anzeigen
    if (top < margin) {
      top = targetRect.bottom + 10;
      placement = "bottom";
    }

    // Horizontal in den Viewport zwingen
    const minLeft = margin;
    const maxLeft = window.innerWidth - tipRect.width - margin;
    if (left < minLeft) left = minLeft;
    if (left > maxLeft) left = Math.max(minLeft, maxLeft);

    // Pfeil-X relativ zum Tooltip-Anfang (zeigt auf Term-Mitte)
    const arrowX = targetRect.left + targetRect.width / 2 - left;

    // position: fixed -> Viewport-Koordinaten, kein Scroll-Offset addieren
    t.style.left = left + "px";
    t.style.top = top + "px";
    t.dataset.placement = placement;
    t.style.setProperty("--bp-tip-arrow-x", arrowX + "px");

    bpTipCurrent = target;
    requestAnimationFrame(() => t.classList.add("bp-tip--visible"));
  }

  function bpHideTip() {
    if (bpTip) bpTip.classList.remove("bp-tip--visible");
    bpTipCurrent = null;
  }

  function bpInitTooltipDelegation() {
    if (document.body.dataset.bpTipsBound === "1") return;
    document.body.dataset.bpTipsBound = "1";

    document.addEventListener("mouseover", (e) => {
      const abbr = e.target.closest && e.target.closest("abbr[data-tip]");
      if (!abbr) return;
      clearTimeout(bpTipTimer);
      if (bpTipCurrent !== abbr) bpShowTip(abbr);
    });

    document.addEventListener("mouseout", (e) => {
      const abbr = e.target.closest && e.target.closest("abbr[data-tip]");
      if (!abbr) return;
      // Bewegt sich Maus zu Kindelement des abbr → nicht ausblenden
      if (e.relatedTarget && abbr.contains(e.relatedTarget)) return;
      bpTipTimer = setTimeout(bpHideTip, 90);
    });

    document.addEventListener("focusin", (e) => {
      const abbr = e.target.closest && e.target.closest("abbr[data-tip]");
      if (abbr) bpShowTip(abbr);
    });
    document.addEventListener("focusout", (e) => {
      const abbr = e.target.closest && e.target.closest("abbr[data-tip]");
      if (abbr) bpHideTip();
    });

    window.addEventListener("scroll", bpHideTip, { passive: true });
    window.addEventListener("resize", bpHideTip);
    document.addEventListener("click", (e) => {
      // Tap außerhalb auf Touch-Geräten → Tooltip schließen
      if (!e.target.closest || !e.target.closest("abbr[data-tip]")) bpHideTip();
    });
  }

  // ============================================================
  // REVEAL-Animation
  // ============================================================
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.style.opacity = "1";
          entry.target.style.transform = "translateY(0)";
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.08, rootMargin: "0px 0px -40px 0px" }
  );

  function initReveal() {
    // Wer im System "Bewegung reduzieren" gewählt hat, sieht alles sofort.
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const targets = document.querySelectorAll(
      ".bp-bento__cell, .bp-card, .bp-pillar, .bp-stat, .bp-person"
    );
    targets.forEach((el, i) => {
      if (el.dataset.bpReveal === "1") return;
      // Karten im Karussell nicht einblenden: Die angeschnittene Randkarte
      // erreicht die Schwelle nie und bliebe unsichtbar.
      if (el.closest(".bp-carousel")) return;
      el.dataset.bpReveal = "1";
      el.style.opacity = "0";
      el.style.transform = "translateY(16px)";
      el.style.transition =
        "opacity 0.55s cubic-bezier(0.22, 1, 0.36, 1) " +
        Math.min(i * 40, 320) +
        "ms, transform 0.55s cubic-bezier(0.22, 1, 0.36, 1) " +
        Math.min(i * 40, 320) +
        "ms";
      observer.observe(el);
    });
  }

  function init() {
    initReveal();
    // Glossar nur im Hauptinhalt anwenden, nicht in Header/Sidebar/Footer
    const main = document.querySelector(".md-content") || document.body;
    if (main && main.dataset.bpGlossaryApplied !== "1") {
      applyGlossary(main);
      main.dataset.bpGlossaryApplied = "1";
    }
    // Tooltip-Event-Delegation binden (idempotent, prüft bpTipsBound)
    bpInitTooltipDelegation();
  }

  // ============================================================
  // Init bei Page-Load und bei navigation.instant Page-Wechsel
  // ============================================================
  if (typeof document$ !== "undefined") {
    document$.subscribe(() => {
      // Bei Page-Wechsel ist der DOM frisch, also reset des "applied"-Flags
      const main = document.querySelector(".md-content");
      if (main) main.dataset.bpGlossaryApplied = "";
      init();
    });
  } else {
    document.addEventListener("DOMContentLoaded", init);
  }
})();
