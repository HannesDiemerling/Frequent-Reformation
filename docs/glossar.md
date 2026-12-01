---
title: Glossar
hide:
  - toc
---

# Glossar

Die wichtigsten Begriffe dieser Website und der Workshops, kurz erklärt. Dieselben
Erklärungen erscheinen im Fließtext, wenn du auf einen gepunktet unterstrichenen Begriff
zeigst oder tippst.

{% set sortiert = glossary | sort(attribute="id") %}
{% set ns = namespace(buchstaben=[], aktuell="") %}
{% for g in sortiert %}{% if g.id[0] not in ns.buchstaben %}{% set ns.buchstaben = ns.buchstaben + [g.id[0]] %}{% endif %}{% endfor %}

<div class="bp-glossary">
<nav class="bp-glossary__letters" aria-label="Sprungmarken nach Anfangsbuchstaben">
{% for b in ns.buchstaben %}<a href="#buchstabe-{{ b }}">{{ b | upper }}</a>{% endfor %}
</nav>
{% for g in sortiert %}
{% if g.id[0] != ns.aktuell %}
{% if ns.aktuell %}</dl>{% endif %}
<h2 class="bp-glossary__letter" id="buchstabe-{{ g.id[0] }}">{{ g.id[0] | upper }}</h2>
<dl class="bp-glossary__list">
{% set ns.aktuell = g.id[0] %}
{% endif %}
<div class="bp-glossary__entry" id="{{ g.id }}">
<dt>{{ g.term }}{% if g.auch %} <span class="bp-glossary__auch">auch: {{ g.auch | join(", ") }}</span>{% endif %}</dt>
<dd>{{ g.text }}{% if g.seite %} <a class="bp-glossary__more" href="../{{ g.seite }}">Mehr dazu →</a>{% endif %}</dd>
</div>
{% endfor %}
</dl>
</div>

Ein Begriff fehlt oder ist unklar erklärt? Schreib uns über die [Kontaktseite](kontakt.md).
