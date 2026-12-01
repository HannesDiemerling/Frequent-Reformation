---
title: Denke Bayesianisch
---

{% set w = workshops.thinking %}

# {{ w.title }}

> **{{ w.eyebrow }}.** {{ w.tagline }}

<div class="bp-workshop__meta" style="margin: 1rem 0 1.5rem 0;">
  <span><strong>{{ w.chapters_count }}</strong> Kapitel</span>
  <span>· Im eigenen Tempo: {{ w.duration_self }}</span>
  <span>· Geführt: {{ w.duration_guided }}</span>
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
    <p>{{ w.goal_guided }} Dieses Format ist in Planung.</p>
  </div>

</div>

## Worum geht es?

Bayesianische Statistik beginnt mit einer einfachen Idee: **Wahrscheinlichkeit ist ein Maß für
Überzeugung**, das sich durch Daten aktualisieren lässt. Dieser Workshop baut die Intuition
dafür von Grund auf, anschaulich am laufenden SmartRail-Szenario der Deutschen Bahn.

Du lernst, wie Prior, Likelihood und Posterior zusammenspielen, wie du Glaubwürdigkeitsintervalle
korrekt interpretierst und warum MCMC die Brücke von Theorie zur praktischen Anwendung ist.

## Für wen ist der Workshop?

{{ w.audience }}

## Kapitelübersicht

<div class="bp-carousel">
  <div class="bp-carousel__track">
    {% for ch in w.chapters %}
    <a class="bp-card" href="{{ w.base }}/{{ ch.file }}" target="_blank" rel="noopener">
      <span class="bp-card__num">{{ "%02d" | format(ch.num) }}</span>
      <span class="bp-card__tag">Kapitel {{ ch.num }}</span>
      <h3 class="bp-card__title">{{ ch.title | replace("Wahrscheinlichkeitsbegriffe", "Wahrscheinlichkeits&shy;begriffe") }}</h3>
      <p class="bp-card__desc">Theorie + interaktives Beispiel im Browser.</p>
      <div class="bp-card__meta">
        <span>⏱ {{ ch.time }}</span>
      </div>
    </a>
    {% endfor %}
  </div>
</div>

## Was du danach kannst

- [x] Den Unterschied zwischen frequentistischer und bayesianischer Wahrscheinlichkeit erklären.
- [x] Das **Bayes-Theorem** Schritt für Schritt anwenden: Prior, Likelihood, Posterior.
- [x] Die Wahl eines Priors begründen und seine Wirkung einschätzen.
- [x] Glaubwürdigkeitsintervalle richtig **lesen, berichten und kommunizieren**.
- [x] Posterior-Predictive-Verteilungen für **Vorhersagen** nutzen.
- [x] Die Rolle von **MCMC** verstehen, wenn analytische Lösungen versagen.

## Format

| Aspekt      | Im eigenen Tempo                  | Geführt (in Planung)                   |
|-------------|-----------------------------------|----------------------------------------|
| Dauer       | {{ w.duration_self }}             | {{ w.duration_guided }}                |
| Tempo       | individuell                       | strukturiert, mit Pausen               |
| Interaktion | Browser-Apps, Fragen via Kontakt  | Live-Diskussion, Q&A, Übungsbetreuung  |
| Kosten      | kostenfrei                        | noch offen                             |
| Termin      | jederzeit                         | in Planung                             |

## Begleitmaterial

- **Workshop-Seite (Quarto):** [{{ w.base }}/]({{ w.base }}/)
- **Quellcode &amp; Issues:** [{{ w.repo }}]({{ w.repo }})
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
    <p>Konkrete Fragen → passende Kapitel und Methoden.</p>
  </a>
</div>
