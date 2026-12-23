---
title: Repräsentativität & Stichprobengröße
---

{% from "icons.html" import icon %}

{% set w = workshops.reliability %}
{% from "anfrage.html" import anfrage_link with context %}
{% from "spickzettel.html" import spick_md with context %}

# {{ w.title }}

> **{{ w.eyebrow }}.** {{ w.tagline }}

<div class="bp-workshop__meta" style="margin: 1rem 0 1.5rem 0;">
  <span>{{ icon("kapitel") }} <strong>{{ w.chapters_count }}</strong> Kapitel</span>
  <span>{{ icon("zeit") }} Im eigenen Tempo: {{ w.duration_self }}</span>
  <span>{{ icon("gruppe") }} Geführt: auf Anfrage</span>
</div>

<div class="bp-workshop__modes" style="margin-bottom: 2rem;">

  <div class="bp-mode bp-mode--self">
    <div class="bp-mode__head">
      <span class="bp-pill bp-pill--live">Im eigenen Tempo</span>
      <strong>jederzeit</strong>
    </div>
    <p>{{ w.goal_self }}</p>
    <a class="bp-btn bp-btn--primary" href="{{ w.base }}/" target="_blank" rel="noopener">
      {{ icon("start") }} Workshop starten
    </a>
  </div>

  <div class="bp-mode bp-mode--guided">
    <div class="bp-mode__head">
      <span class="bp-pill bp-pill--live">Geführt</span>
      <strong>auf Anfrage</strong>
    </div>
    <p>{{ w.goal_guided }}</p>
    <a class="bp-btn bp-btn--ghost" href="{{ anfrage_link(w.title) }}">
      {{ icon("post") }} Geführten Workshop anfragen
    </a>
  </div>

</div>

## Worum geht es?

Eine Stichprobe ist nur so gut wie ihre **Repräsentativität** und ihre **Größe**. Dieser
Workshop zeigt, wann eine Studie tatsächlich auf die Grundgesamtheit verallgemeinert und
wann nicht. Es geht um Verzerrungen durch fehlende Daten, um p-Hacking, um die Frage, wie
viele Messungen eine gewünschte Genauigkeit kostet, und um das ehrliche Berichten von
Unsicherheit, wieder am SmartRail-Szenario.

## Für wen ist der Workshop?

{{ w.audience }}

## Kapitelübersicht

<div class="bp-carousel">
  <div class="bp-carousel__track">
    {% for ch in w.chapters %}
    <a class="bp-card" href="{{ w.base }}/{{ ch.file }}" target="_blank" rel="noopener">
      <span class="bp-card__num">{{ "%02d" | format(ch.num) }}</span>
      <span class="bp-card__tag">Kapitel {{ ch.num }}</span>
      <h3 class="bp-card__title">{{ ch.title | replace("Wahrscheinlichkeitsbegriffe", "Wahrschein&shy;lichkeits&shy;begriffe") | replace("Stichprobengröße", "Stichproben&shy;größe") | replace("Schätzgenauigkeit", "Schätz&shy;genauigkeit") | replace("Fehlinterpretationen", "Fehl&shy;interpretationen") | replace("Standardisierte", "Standardi&shy;sierte") | replace("Unstandardisierte", "Unstandardi&shy;sierte") }}</h3>
      <p class="bp-card__desc">Theorie + interaktives Beispiel im Browser.</p>
      <div class="bp-card__meta">
        <span>{{ icon("zeit") }} {{ ch.time }}</span>
      </div>
    </a>
    {% endfor %}
  </div>
</div>

## Was du danach kannst

- [x] Erklären, warum kleine Studien stark schwanken und wogegen mehr Daten helfen.
- [x] Bei jeder Studie fragen, **wer oder was fehlt** und warum.
- [x] **p-Hacking** erkennen und sagen, was davor schützt.
- [x] Abschätzen, wie viele Messungen eine gewünschte **Genauigkeit** kostet.
- [x] Ein Ergebnis **mit seiner Spanne** berichten und an einer Mindestwirkung messen.

## Format

| Aspekt      | Im eigenen Tempo                  | Geführt                                |
|-------------|-----------------------------------|----------------------------------------|
| Dauer       | {{ w.duration_self }}             | {{ w.duration_guided }}                |
| Tempo       | individuell                       | strukturiert, mit Pausen               |
| Interaktion | Browser-Apps, Fragen via Kontakt  | Live-Diskussion, Q&A, Übungsbetreuung  |
| Kosten      | kostenfrei                        | momentan kostenfrei                    |
| Termin      | jederzeit                         | nach Absprache                         |

## Begleitmaterial

- **Workshop-Seite:** [„{{ w.title }}“ öffnen]({{ w.base }}/)
- **Quellcode &amp; Issues:** [Repository auf GitHub]({{ w.repo }})

### Spickzettel

Das Wichtigste aus allen Kapiteln auf {{ spickzettel[w.key].pages }}, zum Nachschlagen und
Ausdrucken (A4 quer): {{ spick_md(spickzettel[w.key], "../") }}

Für alle drei Workshops zeigt der Spickzettel „{{ spickzettel.berichten.title }}“ auf
{{ spickzettel.berichten.pages }}, wie du ein Ergebnis mit Effekt, Unsicherheit und Bedeutung
berichtest: {{ spick_md(spickzettel.berichten, "../") }}

### Passendes Werkzeug

Für die eigene Studienplanung gibt es einen Rechner, der zu Kapitel 4 passt:

<div class="bp-carousel">
  <div class="bp-carousel__track">
    <a class="bp-card" href="{{ links.stichprobenrechner }}" target="_blank" rel="noopener">
      <span class="bp-card__tag">{{ icon("rechner") }} Werkzeug · im Browser</span>
      <h3 class="bp-card__title">Mindeststichproben-Rechner</h3>
      <p class="bp-card__desc">
        Wie groß muss deine Stichprobe sein, damit du einen Kennwert so genau schätzt, wie du
        es brauchst? Der Rechner plant die Stichprobengröße über die gewünschte Präzision.
      </p>
      <div class="bp-card__meta"><span>kostenfrei</span><span>{{ icon("extern") }} extern</span></div>
    </a>
  </div>
</div>

## Verwandte Themen

<div class="bp-pillars">
  {% for key in ["power", "reliability", "thinking"] if key != w.key %}
  {% set o = workshops[key] %}
  <a class="bp-pillar" href="../{{ o.slug }}/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">→ Workshop {{ o.number }}</div>
    <h3>{{ o.title | replace("Repräsentativität", "Repräsen&shy;tativität") | replace("Stichprobengröße", "Stichproben&shy;größe") }}</h3>
    <p>{{ o.subtitle }}{% if o.subtitle[-1] != "?" %}.{% endif %}</p>
  </a>
  {% endfor %}
  <a class="bp-pillar" href="../../fragen/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">→ Einstieg über Fragen</div>
    <h3>Fragen</h3>
    <p>Von deiner Frage direkt zum passenden Kapitel.</p>
  </a>
</div>
