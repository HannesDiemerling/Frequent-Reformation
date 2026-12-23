---
title: Stichproben & Präzision
---

{% from "icons.html" import icon %}

{% from "spickzettel.html" import spick_md with context %}

# Stichproben & Präzision

> **Frage 02, beantwortet.** Wie verlässlich ist die Schätzung? Und wie gut lässt sie sich
> auf die Population übertragen? Eine ehrliche Antwort beginnt mit der Stichprobe und endet
> bei einem Glaubwürdigkeitsintervall, dessen Breite du vorab geplant hast.

## Was eine Stichprobe wirklich braucht

Eine größere Stichprobe ist nicht automatisch eine bessere. Drei Eigenschaften zählen:

<div class="bp-pillars">

  <div class="bp-pillar">
    <div class="bp-pillar__num">QUALITÄT 01</div>
    <h3>Repräsen&shy;tativität</h3>
    <p>Spiegelt die Stichprobe die Zielpopulation? Auswahl&shy;mechanismus dokumentieren, nicht erst im Diskussions-Teil.</p>
  </div>

  <div class="bp-pillar">
    <div class="bp-pillar__num">QUALITÄT 02</div>
    <h3>Daten-Integrität</h3>
    <p>Dropouts, fehlende Werte, Antwort&shy;verhalten: alles, was die effektive Stichprobe verzerrt.</p>
  </div>

  <div class="bp-pillar">
    <div class="bp-pillar__num">QUALITÄT 03</div>
    <h3>Größe</h3>
    <p>So groß wie nötig, um die Frage mit hinreichender Präzision zu beantworten. Nicht nach Daumenregel.</p>
  </div>

</div>

## Repräsentativität, meist das größere Problem

WEIRD-Stichproben (Western, Educated, Industrialized, Rich, Democratic) dominieren die
psychologische Forschung. Bevor du über Stichprobengröße nachdenkst, kläre vier Fragen:

- Wer ist deine **Zielpopulation**?
- Wie wurden Teilnehmende **ausgewählt** (Convenience-Sample, geschichtet, randomisiert)?
- Welche **systematischen Ausschlüsse** gibt es?
- Welche Verzerrungen entstehen durch **Self-Selection**?

!!! warning "Dropout ist ein Auswahlmechanismus"
    Wenn 30 % deiner Stichprobe abbrechen und das nicht zufällig geschieht, hast du keine
    repräsentative Stichprobe mehr, egal wie sorgfältig du anfangs gezogen hast.

## Stichprobengröße: drei Wege

### Weg 1: Klassische Power-Analyse (problematisch)

Fragt: *„Wie viele Teilnehmende brauche ich, um mit 80 % Wahrscheinlichkeit einen signifikanten
p-Wert zu finden, wenn der wahre Effekt d = 0.5 ist?“*

Probleme:

- setzt eine konkrete Effektgröße voraus, die du meist nicht kennst,
- plant auf „signifikant“ und nicht auf „gut geschätzt“,
- suggeriert eine Sicherheit, die nicht da ist.

### Weg 2: Präzisionsplanung (empfohlen)

Fragt: *„Wie viele Teilnehmende brauche ich, damit mein Glaubwürdigkeitsintervall für den Effekt
schmaler wird als z. B. ± 0.15?“* Die 0.15 sind die halbe Breite des Intervalls, gemessen in
Standardabweichungen, also in derselben Einheit wie Cohens d.

- direkt an die Aussagekraft gekoppelt und nicht an Schwellen,
- funktioniert auch ohne starke Vorannahmen über den Effekt,
- lässt sich transparent kommunizieren.

→ Mehr dazu in [Workshop {{ workshops.reliability.number }} · {{ workshops.reliability.title }}](../workshops/reliability.md), Kapitel 4 „{{ workshops.reliability.chapters[3].title }}“.

### Weg 3: Bayes-Faktor-Design (für Hypothesentests)

Fragt: *„Wie viele Teilnehmende brauche ich, damit der Bayes-Faktor mit hoher Wahrscheinlichkeit
eine vorab festgelegte Schwelle erreicht, falls H<sub>1</sub> stimmt?“*

- erlaubt **sequenzielle Datenerhebung** mit klaren Stopp-Regeln,
- vermeidet Ressourcen-Verschwendung,
- funktioniert symmetrisch für H<sub>0</sub> und H<sub>1</sub>.

→ Ein Werkzeug dafür ist das R-Paket BFDA, siehe [Tools & Software](../ressourcen/tools.md).

## Simulation statt Faustregel

Statt Tabellen zu konsultieren: **simuliere deine eigene Studie**. Generiere künstliche
Datensätze unter realistischen Annahmen, ziehe sie immer wieder, schau, wie sich
Punktschätzer und Intervalle verhalten.

```r
# Skizze in R: Wie genau wird der Unterschied zweier Gruppen geschätzt?
halbbreite <- function(n) {
  x <- rnorm(n, 0.0, 1)        # Kontrollgruppe
  y <- rnorm(n, 0.4, 1)        # Gruppe mit Effekt d = 0.4
  ki <- t.test(y, x)$conf.int  # 95-%-Intervall für den Unterschied
  diff(ki) / 2                 # halbe Breite: das "±" hinter der Schätzung
}
mean(replicate(1000, halbbreite(n = 60)))   # etwa 0.36: zu ungenau
mean(replicate(1000, halbbreite(n = 345)))  # etwa 0.149: Ziel erreicht
```

Für das Ziel ± 0.15 aus Weg 2 reichen 60 Personen je Gruppe also nicht, es braucht rund 345.
Als Faustformel für diesen einfachen Fall: n je Gruppe ≈ 2 · (1,96 / gewünschte Halbbreite)²,
hier 2 · (1,96 / 0,15)² ≈ 342. Das t&#8209;Intervall ist bei endlicher Fallzahl etwas breiter als
diese Näherung, deshalb leicht aufrunden: Ab 343 je Gruppe liegt die Halbbreite unter 0.15,
mit 345 bleibt etwas Luft.
Wie groß der Effekt selbst ist, ändert an der Breite des Intervalls nichts.

Die Skizze nutzt der Einfachheit halber das Konfidenzintervall aus `t.test`. Mit einem
schwachen Prior ist das Glaubwürdigkeitsintervall in diesem Fall praktisch gleich breit.

Mit 10–20 Zeilen Code bekommst du eine Antwort, die zu deiner eigenen Studie passt.

## Was du immer berichten solltest

- Geplante und tatsächlich erreichte **Stichprobengröße**
- **Auswahlmechanismus** und Dropout-Rate
- **A-priori-Begründung** für die Größe (Präzision, Bayes-Faktor-Design oder Power)
- **Sensitivitätsanalysen** für unterschiedliche Annahmen

## Übungs-Kapitel: direkt anwenden

Diese Workshop-Kapitel vertiefen das Thema mit interaktiven Beispielen im Browser:

<div class="bp-carousel">
  <div class="bp-carousel__track">
    {% for ref in [
      {"workshop": "reliability", "chapter": 1},
      {"workshop": "reliability", "chapter": 2},
      {"workshop": "reliability", "chapter": 4},
      {"workshop": "reliability", "chapter": 5}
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

Zum Nachschlagen fasst der Spickzettel zu {{ spickzettel.reliability.label }} die Kapitel auf {{ spickzettel.reliability.pages }} zusammen: {{ spick_md(spickzettel.reliability, "../") }}

## Werkzeug: Stichprobe über die Präzision planen

Für Weg 2 gibt es einen Rechner, der direkt im Browser läuft:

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

## Schlüsselliteratur

- **Maxwell, Kelley & Rausch (2008).** *Sample Size Planning for Statistical Power and Accuracy in Parameter Estimation.*
- **Schönbrodt & Wagenmakers (2018).** *Bayes Factor Design Analysis.*
- **Cumming, G. (2014).** *The New Statistics: Why and How.*

→ Vollständige Liste unter [Literatur](../ressourcen/literatur.md).
