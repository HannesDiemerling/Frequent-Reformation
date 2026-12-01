---
title: Denke Bayesianisch
---

{% set w = workshops.thinking %}

# {{ w.title }}

> **{{ w.eyebrow }}.** {{ w.tagline }}

<div class="bp-workshop__meta" style="margin: 1rem 0 1.5rem 0;">
  <span><strong>{{ w.chapters_count }}</strong> Kapitel</span>
  <span>· Im eigenen Tempo: {{ w.duration_self }}</span>
  <span>· Geführt: in Planung</span>
</div>

<div class="bp-workshop__modes" style="margin-bottom: 2rem;">

  <div class="bp-mode bp-mode--self">
    <div class="bp-mode__head">
      <span class="bp-pill bp-pill--live">Im eigenen Tempo</span>
      <strong>kostenfrei</strong>
    </div>
    <p>{{ w.goal_self }}</p>
    <a class="bp-btn bp-btn--primary" href="{{ w.base }}/" target="_blank" rel="noopener">
      Workshop starten →
    </a>
  </div>

  <div class="bp-mode bp-mode--guided">
    <div class="bp-mode__head">
      <span class="bp-pill bp-pill--soon">In Planung</span>
      <strong>noch nicht buchbar</strong>
    </div>
    <p>{{ w.goal_guided }}</p>
  </div>

</div>

## Worum geht es?

Bayesianische Statistik beginnt mit einer einfachen Idee: **Wahrscheinlichkeit ist ein Maß für
Überzeugung**, das sich durch Daten aktualisieren lässt. Dieser Workshop baut die Intuition
dafür von Grund auf, anschaulich am laufenden SmartRail-Szenario der Deutschen Bahn.

Du lernst, wie Prior, Likelihood und Posterior zusammenspielen, wie du ein
Glaubwürdigkeitsintervall deutest und wozu MCMC dient, wenn es keine Formel mehr gibt.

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
        <span>⏱ {{ ch.time }}</span>
      </div>
    </a>
    {% endfor %}
  </div>
</div>

## Was du danach kannst

- [x] An einem Beispiel erklären, was Wahrscheinlichkeit frequentistisch bedeutet und was bayesianisch.
- [x] Die vier Bausteine des **Bayes-Theorems** benennen.
- [x] Vorwissen als Kurve beschreiben: was ein breiter und was ein schmaler **Prior** behauptet.
- [x] Erklären, was die **Likelihood** misst und was nicht.
- [x] Vorhersagen, wohin der **Posterior** rückt, und sein Intervall in einem Satz deuten.
- [x] Begründen, warum die **Vorhersage** für den Einzelfall breiter streut als die Schätzung des Durchschnitts.
- [x] In zwei Sätzen sagen, wozu **MCMC** dient.

## Format

| Aspekt      | Im eigenen Tempo                  | Geführt (in Planung)                   |
|-------------|-----------------------------------|----------------------------------------|
| Dauer       | {{ w.duration_self }}             | {{ w.duration_guided }}                |
| Tempo       | individuell                       | strukturiert, mit Pausen               |
| Interaktion | Browser-Apps, Fragen via Kontakt  | Live-Diskussion, Q&A, Übungsbetreuung  |
| Kosten      | kostenfrei                        | noch offen                             |
| Termin      | jederzeit                         | in Planung                             |

## Begleitmaterial

- **Workshop-Seite:** [„{{ w.title }}“ öffnen]({{ w.base }}/)
- **Quellcode &amp; Issues:** [Repository auf GitHub]({{ w.repo }})
- **Foliensatz für Vortragende:** [Vortrag zu diesem Workshop]({{ links.hub_folien }}{{ w.key }}/), ca. 2 Stunden, mit Ablaufplan und Sprechernotizen

<div class="bp-soon">
  <span class="bp-pill bp-pill--soon">Geplant</span>
  <h3>Aufzeichnungen &amp; Übungs-PDFs</h3>
  <p>Geplant sind Aufzeichnungen, ein Quiz und Druckversionen für die Lehre.</p>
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
    <div class="bp-pillar__num">→ FRAGEN</div>
    <h3>Einstieg über Fragen</h3>
    <p>Von deiner Frage direkt zum passenden Kapitel.</p>
  </a>
</div>
