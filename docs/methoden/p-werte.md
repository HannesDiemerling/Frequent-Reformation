---
title: Probleme des p-Werts
---

{% from "icons.html" import icon %}

# Probleme des p-Werts

> Eine kompakte Diagnose: was der p-Wert ist, was er **nicht** ist, und welche Konsequenzen
> seine Fehlinterpretation für Wissenschaft und Praxis hat.

<div class="bp-stats">
  <div class="bp-stat">
    <span class="bp-stat__num">7</span>
    <span class="bp-stat__label">verbreitete Fehlinterpretationen, hier einzeln richtiggestellt.</span>
  </div>
  <div class="bp-stat">
    <span class="bp-stat__num">61&nbsp;%</span>
    <span class="bp-stat__label">Falsch-positiv-Rate beim Kombinieren üblicher fragwürdiger Forschungspraktiken (QRPs).</span>
  </div>
  <div class="bp-stat">
    <span class="bp-stat__num">~&nbsp;90&nbsp;%</span>
    <span class="bp-stat__label">der Befragten aus der Psychologie (Studierende und Lehrende) stimmten mindestens einer Fehldeutung des <span class="bp-nobr">p-Werts</span> zu, unter Methodenlehrenden rund 80&nbsp;% <em>(Haller &amp; Krauss, 2002)</em>.</span>
  </div>
  <div class="bp-stat">
    <span class="bp-stat__num">.05</span>
    <span class="bp-stat__label">eine willkürliche Schwelle, die zur Trennung von „wahr“ und „falsch“ geworden ist.</span>
  </div>
</div>

## Was der p-Wert tatsächlich bedeutet

Der p-Wert ist die Wahrscheinlichkeit, **ein mindestens so extremes Ergebnis wie das beobachtete
zu sehen, wenn die Nullhypothese wahr wäre und alle Modellannahmen zutreffen**.

Er sagt **nichts** darüber,

- wie wahrscheinlich die Nullhypothese ist,
- wie wahrscheinlich deine Alternativhypothese ist,
- wie groß der gefundene Effekt ist,
- wie wichtig oder bedeutsam der Effekt ist,
- oder ob ein Effekt überhaupt existiert.

Auch darüber, wie wahrscheinlich eine Replikation gelingt, sagt er nur wenig.

## Sieben verbreitete Fehlinterpretationen

<div class="bp-faq">

  <details>
    <summary>1. „Der p-Wert ist die Wahrscheinlichkeit, dass die Nullhypothese wahr ist.“</summary>
    <p><strong>Falsch.</strong> Der p-Wert ist eine bedingte Wahrscheinlichkeit <em>der Daten</em> unter Annahme der Nullhypothese, nicht die Wahrscheinlichkeit der Hypothese selbst. Was du eigentlich wissen willst, also P(H | Daten), liefert nur die bayesianische Inferenz.</p>
  </details>

  <details>
    <summary>2. „p &lt; .05 bedeutet, der Effekt ist real.“</summary>
    <p><strong>Falsch.</strong> Selbst bei wahrer Nullhypothese produzieren per Konstruktion 5 % aller Studien einen p-Wert &lt; .05. Mit selektivem Reporting steigt diese Rate dramatisch.</p>
  </details>

  <details>
    <summary>3. „p &lt; .05 bedeutet, der Effekt ist groß oder wichtig.“</summary>
    <p><strong>Falsch.</strong> Der p-Wert hängt von Effektgröße <em>und</em> Stichprobengröße ab. Mit ausreichend großer Stichprobe wird auch ein winziger, praktisch irrelevanter Effekt signifikant.</p>
  </details>

  <details>
    <summary>4. „1 − p ist die Replikationswahrscheinlichkeit.“</summary>
    <p><strong>Falsch.</strong> Der p-Wert sagt wenig darüber, wie wahrscheinlich eine Replikation gelingt. Ob sich ein Befund replizieren lässt, hängt vor allem von der wahren Effektgröße, der Größe der neuen Stichprobe und der Qualität beider Studien ab.</p>
  </details>

  <details>
    <summary>5. „p ist die Wahrscheinlichkeit, dass das Ergebnis Zufall war.“</summary>
    <p><strong>Falsch.</strong> Der p-Wert wird unter der Annahme berechnet, dass nur der Zufall wirkt. Er kann deshalb nicht angeben, wie wahrscheinlich es ist, dass der Zufall das Ergebnis erzeugt hat.</p>
  </details>

  <details>
    <summary>6. „Nicht-signifikant bedeutet kein Effekt.“</summary>
    <p><strong>Falsch.</strong> „Absence of evidence is not evidence of absence.“ Nicht signifikante Ergebnisse können auch durch zu kleine Stichproben oder zu hohes Rauschen entstehen. Ein nicht signifikanter Test allein ist deshalb kein Beleg für die Nullhypothese. Bayesianische Analysen können Evidenz <em>für</em> die Nullhypothese quantifizieren. Auch ein Intervall, das ganz innerhalb eines begründeten Bereichs praktisch bedeutungsloser Effekte liegt, spricht gegen einen relevanten Effekt.</p>
  </details>

  <details>
    <summary>7. „Konfidenzintervalle sind eine bessere Variante des p-Werts.“</summary>
    <p><strong>Halb richtig.</strong> Richtig ist: Ein Konfidenzintervall zeigt, wie groß der Effekt geschätzt wird und wie genau diese Schätzung ist. Das ist mehr, als ein p-Wert verrät. Falsch ist die naheliegende Lesart „der wahre Wert liegt mit 95 % Wahrscheinlichkeit in diesem Intervall“. Die 95 % beschreiben das Verfahren über viele Wiederholungen, nicht das eine berechnete Intervall. Erst Glaubwürdigkeitsintervalle (HDI/CrI) aus der bayesianischen Inferenz erlauben diese Lesart.</p>
  </details>

</div>

## Warum das wichtig ist

### Publikationsbias

Signifikante Ergebnisse werden bevorzugt publiziert, die Literatur verzerrt sich systematisch.
Veröffentlichte Effekte sind deshalb im Mittel überschätzt. Wer eine Replikation mit dem
veröffentlichten Effekt plant, wählt eine zu kleine Stichprobe, und die erfasst den wahren,
kleineren Effekt oft nicht verlässlich: Die Replikation scheitert.

### Fragwürdige Forschungspraktiken (QRPs)

Die Jagd nach p &lt; .05 fördert p-Hacking, optionales Stoppen, selektives Reporting und HARKing.
Simmons et al. (2011) zeigen: Durch übliche QRPs steigt die effektive Falsch-positiv-Rate
**von 5 % auf bis zu 61 %**.

### Praktische Konsequenzen

> *„The Cult of Statistical Significance: How the Standard Error Costs Us Jobs, Justice, and Lives.“*
> Ziliak und McCloskey (2008)

Therapien, Maßnahmen und politische Entscheidungen stützen sich auf „signifikante“ Ergebnisse,
die in Wahrheit Zufallsbefunde sind oder Effekte beschreiben, die für die Praxis irrelevant
klein sind.

## Was tun?

<div class="bp-pillars">

  <a class="bp-pillar" href="../effektgroessen/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">{{ icon(workshops.power.icon) }} ALTERNATIVE 01</div>
    <h3>Effekte &amp; Effektgrößen</h3>
    <p>Effektgrößen berichten: standardisiert und unstandardisiert, immer mit einem Intervall für die Unsicherheit.</p>
  </a>

  <a class="bp-pillar" href="../stichproben/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">{{ icon(workshops.reliability.icon) }} ALTERNATIVE 02</div>
    <h3>Stichproben &amp; Präzision</h3>
    <p>Präzision planen, nicht Power: Wie schmal soll dein Intervall werden? Direkter, ehrlicher, planbarer.</p>
  </a>

  <a class="bp-pillar" href="../bayesian/" style="text-decoration:none;color:inherit;display:block;">
    <div class="bp-pillar__num">{{ icon(workshops.thinking.icon) }} ALTERNATIVE 03</div>
    <h3>Bayesianische Datenanalyse</h3>
    <p>Bayesianisch denken: Wahrscheinlich&shy;keiten für Hypothesen, die Frage, die du eigentlich stellst.</p>
  </a>

</div>

## Übungs-Kapitel: direkt anwenden

Diese Workshop-Kapitel vertiefen das Thema mit interaktiven Beispielen im Browser:

<div class="bp-carousel">
  <div class="bp-carousel__track">
    {% for ref in [
      {"workshop": "power",       "chapter": 1},
      {"workshop": "power",       "chapter": 2},
      {"workshop": "power",       "chapter": 6},
      {"workshop": "reliability", "chapter": 3}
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

## Schlüsselliteratur

| Quelle                                              | Worum es geht                                                                |
|-----------------------------------------------------|------------------------------------------------------------------------------|
| Cohen, J. (1994). The earth is round (p &lt; .05).  | Klassische Polemik gegen die Schwellen-Logik                                 |
| Wasserstein & Lazar (2016)                          | Offizieller ASA-Konsens zu p-Werten                                          |
| Simmons, Nelson & Simonsohn (2011)                  | Wie QRPs die Falsch-positiv-Rate sprengen                                    |
| Haller & Krauss (2002)                              | Empirischer Beleg, dass selbst Methoden-Lehrende falsch interpretieren       |
| Meehl, P. E. (1978)                                 | „… one of the worst things that ever happened in the history of psychology“ |

→ Vollständige Liste unter [Literatur](../ressourcen/literatur.md).

!!! tip "Mehr zum Vorhaben"
    Hintergrund und Ziele des Projekts stehen unter [Mission](../ueber/index.md). Bei Fragen nimm gern [Kontakt](../kontakt.md) auf.
