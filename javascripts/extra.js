/* Beyond p-values, kleine UI-Helfer */

(function () {
  // Glossar-Tooltips: eigene Datei javascripts/glossar.js (gemeinsam mit den
  // drei Workshops, siehe tools/glossar_export.py).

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
      ".bp-card, .bp-pillar, .bp-stat, .bp-person"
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
  }

  // ============================================================
  // Hell/dunkel aus einem anderen Tab übernehmen
  // ============================================================
  // Material speichert die Wahl im localStorage unter „<Pfad der Site>.__palette“,
  // als {"index":1,"color":{"media":"","scheme":"slate",…}}. Die drei Workshops
  // schreiben denselben Schlüssel (assets/kopf.html). Ändert ein anderer Tab die
  // Wahl, meldet der Browser das hier per „storage“, ohne Neuladen. Dann wird der
  // passende Umschalter ausgelöst: Material setzt wie beim Klick die Attribute am
  // <body>, zeigt den richtigen Knopf und speichert. Hört Material nicht zu,
  // setzt der Rückfall dieselben Attribute und den Knopf selbst.
  // Nur der eigene Schlüssel zählt, nicht der einer anderen Site derselben
  // Origin. Der Pfad kommt aus derselben Quelle wie bei Material
  // (__md_scope im Kopf jeder Seite): im Betrieb „/Frequent-Reformation/“,
  // lokal bei „mkdocs serve“ „/“.
  function paletteSchluessel() {
    var scope = window.__md_scope;
    return (scope && scope.pathname ? scope.pathname : "/") + ".__palette";
  }
  function schemaAusAnderemTab(e) {
    if (e.key !== paletteSchluessel() || !e.newValue) return;
    var p;
    try { p = JSON.parse(e.newValue); } catch (err) { return; }
    var farbe = p && p.color;
    if (!farbe || typeof farbe !== "object") return;
    var schema = farbe.scheme;
    if (farbe.media === "(prefers-color-scheme)" && window.matchMedia) {
      schema = window.matchMedia("(prefers-color-scheme: dark)").matches ? "slate" : "default";
    }
    if (typeof schema !== "string" || !document.body) return;
    if (document.body.getAttribute("data-md-color-scheme") === schema) return;

    const knoepfe = Array.prototype.slice.call(
      document.querySelectorAll('input.md-option[name="__palette"]')
    );
    const ziel = knoepfe.find((k) => k.getAttribute("data-md-color-scheme") === schema);
    if (!ziel) return; // unbekanntes Schema: nichts ändern

    ziel.checked = true;
    ziel.dispatchEvent(new Event("change", { bubbles: true }));

    if (document.body.getAttribute("data-md-color-scheme") !== schema) {
      ["media", "scheme", "primary", "accent"].forEach((k) => {
        document.body.setAttribute("data-md-color-" + k, ziel.getAttribute("data-md-color-" + k) || "");
      });
      knoepfe.forEach((k) => {
        const knopf = k.nextElementSibling;
        if (knopf && knopf.tagName === "LABEL") knopf.hidden = k !== ziel;
      });
    }
  }
  window.addEventListener("storage", schemaAusAnderemTab);

  // ============================================================
  // Init bei Page-Load und bei navigation.instant Page-Wechsel
  // ============================================================
  if (typeof document$ !== "undefined") {
    document$.subscribe(init);
  } else {
    document.addEventListener("DOMContentLoaded", init);
  }
})();
