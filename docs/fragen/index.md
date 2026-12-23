---
title: Fragen
hide:
  - toc
---

{% from "icons.html" import icon %}

<section class="bp-hero" style="padding: 3.5rem 2rem 4rem 2rem;">
  <div class="bp-hero__inner" style="grid-template-columns: 1fr;">
    <div>
      <span class="bp-hero__eyebrow"><span class="dot"></span> Themenzentrierter Einstieg</span>
      <h1>Was willst du <span class="grad">wirklich wissen?</span></h1>
      <p class="bp-hero__lead">
        Statt durch Methoden-Kapitel zu blättern, starte mit deiner Frage. Jede Karte führt
        dich ohne Umwege zu den passenden Workshop-Kapiteln und Methoden-Seiten.
      </p>
    </div>
  </div>
</section>

## Wähle deine Frage

<div class="bp-questions">

{% for q in questions %}
  <details class="bp-question{% if q.tone %} tone-{{ q.tone }}{% endif %}" id="{{ q.key }}">
    <summary>
      <span class="bp-question__icon">{{ icon(q.icon) }}</span>
      <span class="bp-question__text">
        <strong>{{ q.title | replace("p-Wert", '<span class="bp-nobr">p-Wert</span>') | replace(" %", "&nbsp;%") }}</strong>
        <span class="bp-question__lead">{{ q.lead | replace(" %", "&nbsp;%") | replace("Glaubwürdigkeitsintervall", "Glaubwürdigkeits&shy;intervall") }}</span>
      </span>
      <span class="bp-question__chev">+</span>
    </summary>
    <div class="bp-question__body">
      <p class="bp-question__hint">Direkt einsteigen: die Workshop-Kapitel öffnen sich in einem neuen Tab.</p>
      <div class="bp-question__links">
        {% for l in q.links %}
          {% if l.type == "chapter" %}
            {% set ws = workshops[l.workshop] %}
            {% set ch = ws.chapters[l.chapter - 1] %}
            <a class="bp-qlink bp-qlink--chapter" href="{{ ws.base }}/{{ ch.file }}" target="_blank" rel="noopener">
              <span class="bp-qlink__tag">Workshop {{ ws.number }} · Kapitel {{ ch.num }}</span>
              <span class="bp-qlink__title">{% if l.prefix %}{{ l.prefix }}: {% endif %}{{ ch.title | replace("Wahrscheinlichkeitsbegriffe", "Wahrschein&shy;lichkeits&shy;begriffe") | replace("Stichprobengröße", "Stichproben&shy;größe") | replace("Schätzgenauigkeit", "Schätz&shy;genauigkeit") | replace("Fehlinterpretationen", "Fehl&shy;interpretationen") | replace("Standardisierte", "Standardi&shy;sierte") | replace("Unstandardisierte", "Unstandardi&shy;sierte") }}</span>
              <span class="bp-qlink__meta">{{ icon("zeit") }} {{ ch.time }} · {{ icon("extern") }} extern</span>
            </a>
          {% elif l.type == "method" %}
            <a class="bp-qlink bp-qlink--method" href="../{{ l.path }}">
              <span class="bp-qlink__tag">Methoden-Vertiefung</span>
              <span class="bp-qlink__title">{{ l.label | replace("p-Werts", '<span class="bp-nobr">p-Werts</span>') }}</span>
              <span class="bp-qlink__meta">{{ icon("buch") }} Lesedauer 10–20 min</span>
            </a>
          {% endif %}
        {% endfor %}
      </div>
    </div>
  </details>
{% endfor %}

</div>

Wenn keine Frage passt, steig über die [Workshops](../workshops/index.md) oder die
[Methoden](../methoden/index.md) ein oder [schreib uns](../kontakt.md).
