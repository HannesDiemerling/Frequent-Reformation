---
title: Methoden
hide:
  - toc
---

{% from "icons.html" import icon %}

{% from "spickzettel.html" import spick_md with context %}

# Methoden

Drei methodische Fragen, die jede empirische Studie beantworten sollte, und eine kritische
Diagnose dessen, was schiefläuft, wenn sie mit dem falschen Werkzeug beantwortet werden.

Den Ausgangspunkt bilden die [Probleme des p-Werts](p-werte.md): sieben verbreitete
Fehlinterpretationen, ihre praktischen Folgen und warum „signifikant“ nicht „bedeutsam“ heißt.

## Die drei methodischen Fragen

Praktisch jede empirische Studie versucht, eine dieser drei Fragen zu beantworten. Der
klassische Signifikanztest beantwortet keine davon vollständig.

<div class="bp-pillars">

  <a class="bp-pillar" href="effektgroessen/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">{{ icon(workshops.power.icon) }} FRAGE 01</div>
    <h3>Gibt es einen Effekt, und wie groß?</h3>
    <p>Antwort: <strong>Effekte &amp; Effektgrößen.</strong> →&nbsp;Mehr&nbsp;lesen</p>
  </a>

  <a class="bp-pillar" href="stichproben/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">{{ icon(workshops.reliability.icon) }} FRAGE 02</div>
    <h3>Wie verlässlich ist die Schätzung?</h3>
    <p>Antwort: <strong>Stichproben &amp; Präzision.</strong> →&nbsp;Mehr&nbsp;lesen</p>
  </a>

  <a class="bp-pillar" href="bayesian/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">{{ icon(workshops.thinking.icon) }} FRAGE 03</div>
    <h3>Was sagen die Daten über die Hypothese?</h3>
    <p>Antwort: <strong>Bayesianische Datenanalyse.</strong> →&nbsp;Mehr&nbsp;lesen</p>
  </a>

</div>

Wie du die Antworten auf alle drei Fragen in einem Ergebnissatz zusammenbringst, zeigt der Spickzettel „{{ spickzettel.berichten.title }}“ auf {{ spickzettel.berichten.pages }}: {{ spick_md(spickzettel.berichten, "../") }}

Fachbegriffe schlägst du im [Glossar](../glossar.md) nach.

!!! quote "Aus dem Projektantrag"
    *„Das übergeordnete Ziel ist, zu zeigen und zu erklären, dass der Signifikanztest für die
    Beurteilung der Evidenz von Forschungsergebnissen ungeeignet ist und dass wesentlich
    bessere Alternativen zur Verfügung stehen.“*
