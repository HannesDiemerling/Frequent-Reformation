---
title: Bayesianische Datenanalyse
---

{% from "icons.html" import icon %}

{% from "spickzettel.html" import spick_md with context %}

# Bayesianische Datenanalyse

> **Frage 03, beantwortet.** Was sagen die Daten über die Hypothese? Wie stark sprechen sie
> für oder gegen sie? Bayesianische Methoden geben dir genau diese Antwort, als
> Wahrscheinlichkeit oder als Verhältnis der Evidenz, nicht als binäres Urteil.

## Die Grundidee in einem Satz

> **Aktualisiere deine Überzeugung über eine Hypothese, indem du Vorwissen und Daten
> kombinierst, und beschreibe das Ergebnis als Wahrscheinlichkeitsverteilung.**

Mathematisch:

<div class="bp-formula" role="math" aria-label="P von H gegeben D ist gleich P von D gegeben H mal P von H, geteilt durch P von D">
  <span><i>P</i>(<i>H</i> | <i>D</i>)</span>
  <span class="bp-formula__op">=</span>
  <span class="bp-frac">
    <span class="bp-frac__num"><i>P</i>(<i>D</i> | <i>H</i>) · <i>P</i>(<i>H</i>)</span>
    <span class="bp-frac__den"><i>P</i>(<i>D</i>)</span>
  </span>
</div>

Dabei steht *H* für die Hypothese und *D* für die Daten. Der senkrechte Strich heißt
„gegeben“: *P*(*H* | *D*) ist die Wahrscheinlichkeit der Hypothese, wenn die Daten vorliegen.

In Worten: **Posterior = (Likelihood × Prior) / Evidenz**.

## Drei Bausteine

<div class="bp-pillars">

  <div class="bp-pillar">
    <div class="bp-pillar__num">BAUSTEIN 01</div>
    <h3>Prior</h3>
    <p>Was glaubst du über die Hypothese, bevor du die Daten siehst? Kann von „uninformativ“ bis „stark theoriegestützt“ reichen.</p>
  </div>

  <div class="bp-pillar">
    <div class="bp-pillar__num">BAUSTEIN 02</div>
    <h3>Likelihood</h3>
    <p>Wie wahrscheinlich sind deine Daten unter verschiedenen möglichen Parameterwerten? Genau das, was auch klassische Inferenz nutzt.</p>
  </div>

  <div class="bp-pillar">
    <div class="bp-pillar__num">BAUSTEIN 03</div>
    <h3>Posterior</h3>
    <p>Deine aktualisierte Überzeugung, die Verteilung, die du für Schlüsse, Punktschätzer und Intervalle verwendest.</p>
  </div>

</div>

## Was du daraus bekommst

### 1. Punktschätzer mit echtem Intervall

Statt eines Konfidenzintervalls (das viele falsch interpretieren) erhältst du ein
**Glaubwürdigkeitsintervall (Credible Interval)**, und es bedeutet das, was die Intuition
vermutet: *„Gegeben Modell und Prior liegt der wahre Wert mit 95 % Wahrscheinlichkeit im
Intervall.“* Das **HDI** (Highest Density Interval) ist die schmalste Variante davon: der
kürzeste Bereich, der 95 % der Posterior-Wahrscheinlichkeit enthält.

### 2. Bayes-Faktor

Das Verhältnis der Wahrscheinlichkeit deiner Daten unter zwei Hypothesen:

<div class="bp-formula" role="math" aria-label="B F eins null ist gleich P von D gegeben H eins, geteilt durch P von D gegeben H null">
  <span>BF<sub>10</sub></span>
  <span class="bp-formula__op">=</span>
  <span class="bp-frac">
    <span class="bp-frac__num"><i>P</i>(<i>D</i> | <i>H</i><sub>1</sub>)</span>
    <span class="bp-frac__den"><i>P</i>(<i>D</i> | <i>H</i><sub>0</sub>)</span>
  </span>
</div>

| BF<sub>10</sub> | Sprechweise (Lee & Wagenmakers, 2013) |
|----------|----------------------------------|
| 1&#8288;–&#8288;3 | Anekdotische Evidenz für H<sub>1</sub>      |
| 3&#8288;–&#8288;10 | Moderate Evidenz                 |
| 10&#8288;–&#8288;30 | Starke Evidenz                   |
| 30&#8288;–&#8288;100 | Sehr starke Evidenz              |
| > 100    | Extreme Evidenz                  |

Die Stufen sind eine sprachliche Konvention nach Lee & Wagenmakers (2013): keine Schwellen,
kein Entscheidungsautomat. Berichte immer den Bayes-Faktor selbst und ordne ihn im Kontext
deiner Fragestellung ein.

Symmetrisch funktionieren die gleichen Stufen für **BF<sub>01</sub>**, also Evidenz **für** die
Nullhypothese. Genau das ist eine Stärke, die der Signifikanztest nicht hat.

### 3. Posterior-Wahrscheinlichkeiten

Direkte Aussagen wie *„Mit 87 % Wahrscheinlichkeit ist der Effekt mindestens d = 0.3.“*,
formuliert in genau der Sprache, die Forschende, Anwendende und Öffentlichkeit
verstehen.

## Ein typischer Workflow

<div class="bp-timeline">
  <div class="bp-timeline__item">
    <div class="bp-timeline__date">Schritt 01</div>
    <h3 class="bp-timeline__title">Modell spezifizieren</h3>
    <p>Likelihood, Parameter, Priors. Das Modell muss zur Frage passen, nicht zur Software.</p>
  </div>
  <div class="bp-timeline__item">
    <div class="bp-timeline__date">Schritt 02</div>
    <h3 class="bp-timeline__title">Prior-Predictive Check</h3>
    <p>Generiere Daten aus dem Prior. Sieht das plausibel aus? Falls nein: Prior schärfen oder Modell überdenken.</p>
  </div>
  <div class="bp-timeline__item">
    <div class="bp-timeline__date">Schritt 03</div>
    <h3 class="bp-timeline__title">Inferenz durchführen</h3>
    <p>MCMC (Stan/PyMC), Variational Inference oder analytisch, je nach Modell.</p>
  </div>
  <div class="bp-timeline__item">
    <div class="bp-timeline__date">Schritt 04</div>
    <h3 class="bp-timeline__title">Diagnostik</h3>
    <p>Konvergenz prüfen (R̂, ESS, Trace-Plots). Ohne saubere Diagnostik ist der Posterior nicht belastbar.</p>
  </div>
  <div class="bp-timeline__item">
    <div class="bp-timeline__date">Schritt 05</div>
    <h3 class="bp-timeline__title">Posterior-Predictive Check</h3>
    <p>Repliziert das Modell die Daten? Wo nicht? Modellkritik gehört zum bayesianischen Workflow.</p>
  </div>
  <div class="bp-timeline__item">
    <div class="bp-timeline__date">Schritt 06</div>
    <h3 class="bp-timeline__title">Schlüsse formulieren</h3>
    <p>Effekt, Glaubwürdigkeitsintervall, ggf. Bayes-Faktor, und alles als Wahrscheinlichkeitsaussage.</p>
  </div>
</div>

## Software: womit anfangen?

=== "Einsteigende: JASP / jamovi"

    Beide Programme bieten **klickbare Bayes-Tests** (t-Test, ANOVA, Korrelation, Regression)
    mit sinnvollen Default-Priors. Ideal für die Lehre, für erste eigene Analysen und für
    Forschende, die keine Programmiersprache lernen möchten.

    [JASP herunterladen]({{ links.jasp }}){ .md-button }
    [jamovi herunterladen]({{ links.jamovi }}){ .md-button }

=== "Fortgeschritten: R / brms"

    Für komplexere Modelle (hierarchisch, multivariat, nicht-linear) ist **`brms`**
    (auf Stan-Basis) der Goldstandard im R-Universum.

    ```r
    library(brms)
    fit <- brm(y ~ x + (1 | id), data = dat, family = gaussian())
    summary(fit)
    ```

    [brms-Dokumentation öffnen]({{ links.brms }}){ .md-button }

=== "Power-User: Stan / PyMC"

    **Stan** und **PyMC** geben dir vollständige Modellspezifikation. Maximale Flexibilität,
    aber höhere Einstiegshürde.

    [Stan]({{ links.stan }}){ .md-button }
    [PyMC]({{ links.pymc }}){ .md-button }

## Häufige Sorgen: kurz beantwortet

<div class="bp-faq">

  <details>
    <summary>„Aber Priors sind doch subjektiv!“</summary>
    <p>Jede statistische Analyse trifft Annahmen, Priors machen sie nur explizit. Sensitivitätsanalysen zeigen, wie stark die Schlüsse vom Prior abhängen. Bei der Schätzung eines Effekts verliert der Prior an Gewicht, je mehr Daten vorliegen. Für den Bayes-Faktor gilt das nicht: Er bleibt vom Prior abhängig, deshalb gehört die Sensitivitätsanalyse dort immer dazu.</p>
  </details>

  <details>
    <summary>„Brauche ich einen Supercomputer?“</summary>
    <p>Nein. Standardmodelle laufen in Sekunden bis Minuten auf einem normalen Notebook. Auch komplexere Modelle sind heute alltagstauglich, die Hardware ist selten der Engpass.</p>
  </details>

  <details>
    <summary>„Was sage ich Begutachtenden, die mit Bayes nicht vertraut sind?“</summary>
    <p>Berichte Effektgröße und HDI immer in der intuitiven Sprache, biete den Bayes-Faktor zusätzlich an und verweise auf das ASA-Statement sowie das Editorial von <em>Basic and Applied Social Psychology</em>. Die Seite <a href="../../ressourcen/literatur/">Literatur</a> liefert die Referenzen.</p>
  </details>

  <details>
    <summary>„Kann ich beides berichten, Bayes und p-Wert?“</summary>
    <p>Ja, in vielen Journals ist das aktuell der pragmatische Weg. Beide beantworten verschiedene Fragen: Der p-Wert sagt, wie überraschend die Daten wären, wenn die Nullhypothese gilt. Der Bayes-Faktor sagt, wie viel besser die eine Hypothese die Daten vorhersagt als die andere. Deshalb können sie auseinanderfallen, vor allem bei großen Stichproben: Ein kleiner p-Wert kann mit einem Bayes-Faktor zugunsten der Nullhypothese zusammentreffen (Lindley-Paradox). Berichte dann beide und erkläre, welche Frage jede Zahl beantwortet.</p>
  </details>

</div>

## Übungs-Kapitel: direkt anwenden

Diese Workshop-Kapitel vertiefen das Thema mit interaktiven Beispielen im Browser:

<div class="bp-carousel">
  <div class="bp-carousel__track">
    {% for ref in [
      {"workshop": "thinking", "chapter": 2},
      {"workshop": "thinking", "chapter": 3},
      {"workshop": "thinking", "chapter": 4},
      {"workshop": "thinking", "chapter": 5},
      {"workshop": "thinking", "chapter": 6},
      {"workshop": "thinking", "chapter": 7}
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

Zum Nachschlagen fasst der Spickzettel zu {{ spickzettel.thinking.label }} die Kapitel auf {{ spickzettel.thinking.pages }} zusammen: {{ spick_md(spickzettel.thinking, "../") }}

## Schlüsselliteratur

- **McElreath, R. (2020).** *Statistical Rethinking* (2nd ed.). CRC Press.
- **Kruschke, J. (2014).** *Doing Bayesian Data Analysis* (2nd ed.).
- **Lee, M. D. & Wagenmakers, E.-J. (2013).** *Bayesian Cognitive Modeling.*
- **Gelman, A. et al. (2013).** *Bayesian Data Analysis* (3rd ed.).

→ Vollständige Liste unter [Literatur](../ressourcen/literatur.md).
