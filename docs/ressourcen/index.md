---
title: Ressourcen
hide:
  - toc
---

{% from "icons.html" import icon %}

{% from "spickzettel.html" import spick_md with context %}

# Ressourcen

Eine kuratierte Sammlung: Software, Bücher, Papers, Talks und Datensätze, alles, was wir
selbst nutzen oder mit gutem Gewissen weiterempfehlen.

- {{ icon("software") }} **[Tools & Software](tools.md):** JASP, jamovi, brms, PyMC, Stan und mehr, mit Empfehlung,
  wann man was wählt.
- {{ icon("buch") }} **[Literatur](literatur.md):** Bücher, Papers und Lehrbücher, kommentiert.
- {{ icon("journal") }} **[Journals](journals.md):** Wo du bayesianisch oder ohne p-Werte veröffentlichen kannst.
- {{ icon("video") }} **[Videos & Talks](videos.md):** Vorlesungen, Konferenzbeiträge und Podcasts.
- {{ icon("daten") }} **[Datensätze](datensaetze.md):** Empfohlene Quellen für offene Datensätze für Lehre und
  Übung.

## Spickzettel

Zu jedem Workshop ein Blatt zum Nachschlagen und Ausdrucken (A4 quer), dazu eines für alle drei
Workshops. Jedes gibt es als Ansicht im Browser und als PDF.

{% for key in ["power", "reliability", "thinking", "berichten"] -%}
{% set s = spickzettel[key] -%}
- **{{ s.label }}:** {{ s.desc }} {{ spick_md(s, "../") }}
{% endfor %}

<div class="bp-callout">
  <div style="grid-column: 1 / -1; text-align: center;">
    <h3>Du kennst eine Ressource, die hier fehlen sollte?</h3>
    <p>Schick uns deinen Vorschlag: Buch, Paper, Tool oder Talk. Wir prüfen ihn für die nächste Aktualisierung.</p>
    <a class="bp-btn bp-btn--primary" href="../kontakt/">Vorschlag senden →</a>
  </div>
</div>
