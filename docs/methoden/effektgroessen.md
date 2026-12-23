---
title: Effekte & Effektgrößen
---

{% from "icons.html" import icon %}

{% from "spickzettel.html" import spick_md with context %}

# Effekte & Effektgrößen

> **Frage 01, beantwortet.** Gibt es einen Effekt, und wie groß? Was er für Theorie, Praxis
> und Forschungsprogramm bedeutet, ergibt sich erst aus seiner Größe, nicht aus einem p-Wert.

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
      Skalenfrei, vergleichbar über Studien hinweg. Cohens d, Hedges' g, η², r, die
      gemeinsame Sprache der Meta-Analyse.
    </p>
  </div>

</div>

## Die wichtigsten Effektgrößen-Maße

<div class="bp-carousel">
  <div class="bp-carousel__track">

    <div class="bp-card">
      <span class="bp-card__tag">Differenz</span>
      <h3 class="bp-card__title">Cohens d</h3>
      <p class="bp-card__desc">
        Differenz zweier Mittelwerte, geteilt durch die gepoolte Standardabweichung. Klassiker
        für den Vergleich zweier Gruppen.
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
      <h3 class="bp-card__title">η²&nbsp;·&nbsp;ω²&nbsp;·&nbsp;partielles&nbsp;η²</h3>
      <p class="bp-card__desc">
        Anteil aufgeklärter Varianz. η² und partielles η² sind verbreitet, überschätzen ihn aber;
        ω² und partielles ω² sind weniger verzerrt.
      </p>
      <div class="bp-card__meta"><span>mehrere Gruppen</span><span>Anteil von 0 bis 1</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Korrelation</span>
      <h3 class="bp-card__title">Pearsons r</h3>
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

## Cohens Einteilung: kein Maßstab

In Lehrbüchern und Artikeln begegnen dir für d die Zahlen 0.20, 0.50 und 0.80 als „klein“,
„mittel“ und „groß“. Sie stammen von Jacob Cohen (1988). Er selbst bot sie nur als
Verlegenheitslösung für die Power-Planung an, wenn gar nichts Besseres vorliegt, und warnte
davor, sie schematisch anzuwenden. In der Praxis werden sie trotzdem oft wie ein Naturgesetz
behandelt. Wir nennen die Zahlen hier nur, damit du sie wiedererkennst.

Als Maßstab tragen sie nicht. Forschungsfelder unterscheiden sich darin, wie groß Effekte
typischerweise ausfallen und ab wann sie praktisch zählen: Wo es um Leben und Gesundheit geht,
kann schon ein d = 0.20 viel bedeuten; wo Effekte üblicherweise größer sind, ist ein d = 0.50
nichts Besonderes. Empirische Verteilungen publizierter Effekte zeigen, dass typische Werte je
nach Teilgebiet und Studienart deutlich voneinander und von Cohens Zahlen abweichen:

- **Schäfer & Schwarz (2019).** *The meaningfulness of effect sizes in psychological research.* Frontiers in Psychology.

!!! tip "Einordnen durch Vergleich"
    Ob ein Effekt viel oder wenig ist, zeigt der Vergleich. Fehlen publizierte Vergleichswerte
    aus deinem Feld, ersetzt keine feste Grenze sie. Diese Vergleiche helfen weiter:

    - **Andere Effekte im selben Datensatz:** Wie verhält sich der Effekt zu den anderen
      Unterschieden und Zusammenhängen, die du gemessen hast?
    - **Dieselbe Größe unter anderen Bedingungen:** andere Gruppen, Zeitpunkte oder Varianten
      der Maßnahme.
    - **Der Effekt in echten Einheiten:** Rechne ihn in Minuten, Punkten oder Euro zurück und
      halte ihn gegen eine Relevanzschwelle, die du vorher inhaltlich begründet hast.
    - **Messgenauigkeit:** Wie groß ist der Effekt im Vergleich zur Unsicherheit der Messung
      und zur Breite des Intervalls?

    Gibt es publizierte Effekte aus deinem Teilgebiet, gehören sie als weiterer Vergleich dazu.

## Effektgrößen mit Unsicherheit

Eine Effektgröße ohne Intervall ist nur die halbe Geschichte. Berichte immer:

- **Punktschätzer** (z. B. d = 0.42)
- **Intervall** (z. B. 95-%-KI [0.18, 0.66] oder bayesianisch HDI [0.20, 0.65])
- **Modellannahmen** und Effektgrößen-Variante (z. B. korrigiert für kleine Stichproben)

## Welche Effektgröße wann?

| Design                              | Empfohlene Effektgröße             |
|-------------------------------------|------------------------------------|
| Vergleich zweier Mittelwerte        | Cohens d (oder Hedges' g)         |
| Vergleich mehrerer Mittelwerte (ANOVA) | ω² bzw. partielles ω² (das verbreitete partielle η² ist nach oben verzerrt) |
| Linearer Zusammenhang               | Pearsons r                         |
| Monotoner Zusammenhang, Rangdaten   | Spearmans ρ, Kendalls τ            |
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
        <span class="bp-card__tag">{{ icon(ws.icon) }} Workshop {{ ws.number }}</span>
        <h3 class="bp-card__title">{{ ch.title | replace("Wahrscheinlichkeitsbegriffe", "Wahrschein&shy;lichkeits&shy;begriffe") | replace("Stichprobengröße", "Stichproben&shy;größe") | replace("Schätzgenauigkeit", "Schätz&shy;genauigkeit") | replace("Fehlinterpretationen", "Fehl&shy;interpretationen") | replace("Standardisierte", "Standardi&shy;sierte") | replace("Unstandardisierte", "Unstandardi&shy;sierte") }}</h3>
        <p class="bp-card__desc">Theorie + interaktive Browser-App. {{ icon("extern") }} extern.</p>
        <div class="bp-card__meta"><span>{{ icon("kapitel") }} Kapitel {{ ch.num }}</span><span>{{ icon("zeit") }} {{ ch.time }}</span></div>
      </a>
    {% endfor %}
  </div>
</div>

Zum Nachschlagen fasst der Spickzettel zu {{ spickzettel.power.label }} die Kapitel auf {{ spickzettel.power.pages }} zusammen: {{ spick_md(spickzettel.power, "../") }}
