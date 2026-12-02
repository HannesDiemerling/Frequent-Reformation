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
  }

  // ============================================================
  // Init bei Page-Load und bei navigation.instant Page-Wechsel
  // ============================================================
  if (typeof document$ !== "undefined") {
    document$.subscribe(init);
  } else {
    document.addEventListener("DOMContentLoaded", init);
  }
})();
