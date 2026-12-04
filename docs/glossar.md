---
title: Glossar
hide:
  - toc
---

# Glossar

Die wichtigsten Begriffe dieser Website und der Workshops, kurz erklärt. Dieselben
Erklärungen erscheinen im Fließtext, wenn du auf einen unterstrichenen Begriff
zeigst oder tippst: in jedem Abschnitt beim ersten Vorkommen.

Die drei Workshops verwenden dieselben Begriffe und dieselben Erklärungen. Auch dort
erscheinen sie beim Zeigen oder Antippen, und ihre Seiten „Begriffe und Formeln“ verweisen
bei jedem Begriff auf seinen Eintrag hier.

{# sortierung setzt tools/glossar_export.py (Hook): ä wie a, η² unter E #}
{% set sortiert = glossary | sort(attribute="sortierung") %}
{% set ns = namespace(buchstaben=[], aktuell="") %}
{% for g in sortiert %}{% if g.sortierung[0] not in ns.buchstaben %}{% set ns.buchstaben = ns.buchstaben + [g.sortierung[0]] %}{% endif %}{% endfor %}

<div class="bp-glossary">
<nav class="bp-glossary__letters" aria-label="Sprungmarken nach Anfangsbuchstaben">
{% for b in ns.buchstaben %}<a href="#buchstabe-{{ b }}">{{ b | upper }}</a>{% endfor %}
</nav>
{% for g in sortiert %}
{% if g.sortierung[0] != ns.aktuell %}
{% if ns.aktuell %}</dl>{% endif %}
<h2 class="bp-glossary__letter" id="buchstabe-{{ g.sortierung[0] }}">{{ g.sortierung[0] | upper }}</h2>
<dl class="bp-glossary__list">
{% set ns.aktuell = g.sortierung[0] %}
{% endif %}
<div class="bp-glossary__entry" id="{{ g.id }}">
<dt>{{ g.term }}{% if g.auch %} <span class="bp-glossary__auch">auch: {{ g.auch | join(", ") }}</span>{% endif %}</dt>
<dd>{{ g.text | replace("p-Wert", '<span class="bp-nobr">p-Wert</span>') | replace("R-Basis", '<span class="bp-nobr">R-Basis</span>') }}{% if g.seite %} <a class="bp-glossary__more" href="../{{ g.seite }}">Mehr dazu →</a>{% endif %}</dd>
</div>
{% endfor %}
</dl>
</div>

Ein Begriff fehlt oder ist unklar erklärt? Schreib uns über die Seite [Kontakt](kontakt.md).
