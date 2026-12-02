---
title: Effekte & Effektgrößen
---

# Effekte & Effektgrößen

> **Frage 01, beantwortet.** Wie groß ist der Effekt? Was er für Theorie, Praxis und
> Forschungsprogramm bedeutet, ergibt sich erst aus dieser Größe, nicht aus einem p-Wert.

## Warum Effektgrößen?

Ein p-Wert verrät dir, wie überraschend deine Daten unter einer Annahme wären, aber **nicht**,
wie groß der Unterschied oder Zusammenhang tatsächlich ist. Genau das ist jedoch die Frage,
die für Theoriebildung und Praxisentscheidungen zählt.

!!! quote "Cohen, 1990"
    *„The primary product of a research inquiry is one or more measures of effect size, not p values.“*

## Zwei Familien

<div class="bp-pillars">

  <div class="bp-pillar">
    <div class="bp-pillar__num">FAMILIE 01</div>
    <h3>Unstandardisierte Effekte</h3>
    <p>
      In den Einheiten deiner Messung. Z. B. „die Therapie reduziert Depressionswerte im
      BDI-II um 4,2 Punkte“. Direkt interpretierbar, wenn deine Skala gut bekannt ist.
    </p>
  </div>

  <div class="bp-pillar">
    <div class="bp-pillar__num">FAMILIE 02</div>
    <h3>Standardisierte Effektgrößen</h3>
    <p>
      Skalenfrei, vergleichbar über Studien hinweg. Cohen's d, Hedges' g, η², r, die
      gemeinsame Sprache der Meta-Analyse.
    </p>
  </div>

</div>

## Die wichtigsten Effektgrößen-Maße

<div class="bp-carousel">
  <div class="bp-carousel__track">

    <div class="bp-card">
      <span class="bp-card__tag">Differenz</span>
      <h3 class="bp-card__title">Cohen's d</h3>
      <p class="bp-card__desc">
        Differenz zweier Mittelwerte, geteilt durch die gepoolte Standardabweichung. Klassiker
        für Vergleich zweier Gruppen.
      </p>
      <div class="bp-card__meta"><span>zwei Gruppen</span><span>in SD-Einheiten</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Korrigiert</span>
      <h3 class="bp-card__title">Hedges' g</h3>
      <p class="bp-card__desc">
        Variante von d mit Korrektur für kleine Stichproben. In der Meta-Analyse oft
        bevorzugt.
      </p>
      <div class="bp-card__meta"><span>für kleine Stichproben</span><span>≈ d für n &gt; 50</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">ANOVA</span>
      <h3 class="bp-card__title">η²&nbsp;·&nbsp;ω²&nbsp;·&nbsp;partial η²</h3>
      <p class="bp-card__desc">
        Anteil aufgeklärter Varianz. ω² ist weniger verzerrt; partial η² wird in mehrfaktoriellen
        Designs berichtet.
      </p>
      <div class="bp-card__meta"><span>mehrere Gruppen</span><span>Anteil von 0 bis 1</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Korrelation</span>
      <h3 class="bp-card__title">Pearson's r</h3>
      <p class="bp-card__desc">
        Stärke und Richtung eines linearen Zusammenhangs zweier Variablen.
      </p>
      <div class="bp-card__meta"><span>zwei Variablen</span><span>von −1 bis +1</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Kategorial</span>
      <h3 class="bp-card__title">Odds Ratio&nbsp;·&nbsp;Risk Ratio</h3>
      <p class="bp-card__desc">
        Standard für binäre Outcomes, vor allem in Medizin und Epidemiologie.
      </p>
      <div class="bp-card__meta"><span>Log-Skala empfohlen</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Robust</span>
      <h3 class="bp-card__title">Common Language Effect Size</h3>
      <p class="bp-card__desc">
        Wahrscheinlichkeit, dass ein zufälliger Wert aus Gruppe A größer ist als aus Gruppe B.
        Sehr gut kommunizierbar.
      </p>
      <div class="bp-card__meta"><span>0.50 = Zufall</span><span>0.71 ≈ d 0.8</span></div>
    </div>

  </div>
</div>

## Cohens Klassifikation: mit Vorbehalt

Jacob Cohen schlug 1988 die Einteilung klein/mittel/groß vor (für d etwa 0.2, 0.5 und 0.8),
als grobe Orientierung, **wenn keine fachspezifischen Vergleichswerte vorliegen**. In der
Praxis wird sie häufig wie ein Naturgesetz behandelt. Wir nennen die Zahlen hier nur, damit du
sie wiedererkennst. Als Urteil über einen Effekt taugen sie nicht.

!!! warning "Domänenwissen schlägt Faustregel"
    Was als „klein“ oder „groß“ gilt, hängt vom Forschungsfeld ab. Wo es um Leben und
    Gesundheit geht, kann schon ein d = 0.2 viel bedeuten. Wo ein Feld üblicherweise größere
    Effekte findet, ist ein d = 0.5 nichts Besonderes. **Vergleiche immer mit publizierten
    Effekten in deiner Subdisziplin und frage nach dem praktischen Nutzen.**

Empirische Verteilungen für viele Subdisziplinen findest du in:

- **Schäfer & Schwarz (2019).** *The meaningfulness of effect sizes in psychological research.* Frontiers in Psychology.

## Effektgrößen mit Unsicherheit

Eine Effektgröße ohne Intervall ist nur die halbe Geschichte. Berichte immer:

- **Punktschätzer** (z. B. d = 0.42)
- **Intervall** (z. B. 95-%-KI [0.18, 0.66] oder bayesianisch HDI [0.20, 0.65])
- **Modellannahmen** und Effektgrößen-Variante (z. B. korrigiert für kleine Stichproben)

## Cheatsheet: welche Effektgröße wann?

| Design                              | Empfohlene Effektgröße             |
|-------------------------------------|------------------------------------|
| Vergleich zweier Mittelwerte        | Cohen's d (oder Hedges' g)         |
| Vergleich mehrerer Mittelwerte (ANOVA) | ω² oder partial η²                 |
| Linearer Zusammenhang               | Pearson's r                        |
| Monotoner Zusammenhang, Rangdaten   | Spearman's ρ, Kendall's τ          |
| 2×2-Tabelle                         | Odds Ratio, Phi                    |
| Klinische Risiken                   | Risk Ratio, Number Needed to Treat |
| Kommunikation für Laien             | Common Language Effect Size        |

## Bayesianisches Pendant

Auch im bayesianischen Workflow sind Effektgrößen zentral. Du erhältst sie als
**Posterior-Verteilung über den Effekt** (nicht nur als Punktschätzer). Damit lassen sich
direkt Aussagen formulieren wie: *„Mit 87 % Wahrscheinlichkeit ist der Effekt mindestens d = 0.3.“*

→ Mehr dazu in der [Bayesianischen Datenanalyse](bayesian.md).

## Übungs-Kapitel: direkt anwenden

Diese Workshop-Kapitel vertiefen das Thema mit interaktiven Beispielen im Browser:

<div class="bp-carousel">
  <div class="bp-carousel__track">
    {% for ref in [
      {"workshop": "power", "chapter": 3},
      {"workshop": "power", "chapter": 4},
      {"workshop": "power", "chapter": 5},
      {"workshop": "power", "chapter": 2}
    ] %}
      {% set ws = workshops[ref.workshop] %}
      {% set ch = ws.chapters[ref.chapter - 1] %}
      <a class="bp-card" href="{{ ws.base }}/{{ ch.file }}" target="_blank" rel="noopener">
        <span class="bp-card__num">{{ "%02d" | format(ch.num) }}</span>
        <span class="bp-card__tag">Workshop {{ ws.number }}</span>
        <h3 class="bp-card__title">{{ ch.title | replace("Wahrscheinlichkeitsbegriffe", "Wahrschein&shy;lichkeits&shy;begriffe") | replace("Stichprobengröße", "Stichproben&shy;größe") | replace("Schätzgenauigkeit", "Schätz&shy;genauigkeit") | replace("Fehlinterpretationen", "Fehl&shy;interpretationen") | replace("Standardisierte", "Standardi&shy;sierte") | replace("Unstandardisierte", "Unstandardi&shy;sierte") }}</h3>
        <p class="bp-card__desc">Theorie + interaktive Browser-App. ↗ extern.</p>
        <div class="bp-card__meta"><span>Kapitel {{ ch.num }}</span><span>⏱ {{ ch.time }}</span></div>
      </a>
    {% endfor %}
  </div>
</div>

<div class="bp-soon">
  <span class="bp-pill bp-pill--soon">Geplant</span>
  <h3>Effektgrößen-Rechner</h3>
  <p>Geplant ist ein Rechner im Browser, mit dem du Effektgrößen aus üblichen Kennwerten (t, F, χ², r) umrechnen und darstellen kannst.</p>
</div>
