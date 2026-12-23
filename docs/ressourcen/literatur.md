---
title: Literatur
---

{% from "icons.html" import icon %}

# Literatur

Eine kommentierte Auswahl. Wir konzentrieren uns auf Quellen, die wir selbst empfehlen können,
nicht auf eine erschöpfende Bibliographie.

## Lehrbücher · Bayesianische Statistik

<div class="bp-carousel">
  <div class="bp-carousel__track">

    <div class="bp-card">
      <span class="bp-card__tag">{{ icon("stern") }} Top-Empfehlung</span>
      <h3 class="bp-card__title">Statistical Rethinking</h3>
      <p class="bp-card__desc">
        Richard McElreath. CRC Press, 2nd ed. 2020. Wahrscheinlich das beste Bayes-Lehrbuch
        überhaupt, konzeptuell tief, didaktisch brillant. Mit kostenfreier Vorlesungsreihe
        auf YouTube.
      </p>
      <div class="bp-card__meta"><span>{{ icon("buch") }} Lehrbuch</span><span>R · Stan · brms</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Lehrbuch</span>
      <h3 class="bp-card__title">Doing Bayesian Data Analysis</h3>
      <p class="bp-card__desc">
        John Kruschke. Academic Press, 2nd ed. 2014. Sehr ausführlich, didaktisch
        zugänglich. Enthält viele praktische R/JAGS/Stan-Beispiele.
      </p>
      <div class="bp-card__meta"><span>{{ icon("buch") }} Lehrbuch</span><span>R · JAGS · Stan</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Standardwerk</span>
      <h3 class="bp-card__title">Bayesian Data Analysis</h3>
      <p class="bp-card__desc">
        Andrew Gelman et al., 3rd ed. 2013. Das Standardwerk, anspruchsvoller, aber
        umfassend. Kostenfrei als PDF auf Gelmans Website.
      </p>
      <div class="bp-card__meta"><span>{{ icon("buch") }} Lehrbuch</span><span>frei verfügbar</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Einstieg</span>
      <h3 class="bp-card__title">Bayesian Cognitive Modeling</h3>
      <p class="bp-card__desc">
        Lee & Wagenmakers, 2013. Bayes für die Psychologie, viele Beispiele aus der
        kognitiven Modellierung.
      </p>
      <div class="bp-card__meta"><span>{{ icon("buch") }} Lehrbuch</span><span>JAGS</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Praxisnah</span>
      <h3 class="bp-card__title">Regression and Other Stories</h3>
      <p class="bp-card__desc">
        Gelman, Hill, Vehtari (2020). Sehr praxisnah, Regression bayesianisch und
        frequentistisch. Erstklassig für angewandte Forschung.
      </p>
      <div class="bp-card__meta"><span>{{ icon("buch") }} Lehrbuch</span><span>R · stan_glm</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">{{ icon("stern") }} Deutschsprachig</span>
      <h3 class="bp-card__title">Forschungsmethoden, Datenanalyse und Statistik</h3>
      <p class="bp-card__desc">
        Thomas Schäfer (2026). Moderne Methodenlehre für Psychologie und Sozialwissenschaften.
        Springer, Berlin. Deutschsprachiges Lehrbuch mit Schwerpunkt auf Effektgrößen,
        Methodenkritik und reproduzierbarer Forschungspraxis. Eine Brücke zwischen klassischer
        Statistik-Ausbildung und aktueller Methodenreform. ISBN 978-3-662-73638-8.
      </p>
      <div class="bp-card__meta"><span>{{ icon("buch") }} Lehrbuch</span><span>Deutsch</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Forschung · Bayes</span>
      <h3 class="bp-card__title">Timo von Oertzen: Bayes-Methoden</h3>
      <p class="bp-card__desc">
        Methodenforschung zu bayesianischer Inferenz, Power und Studienplanung. Schwerpunkte
        unter anderem: bayesianische strukturelle Gleichungsmodelle, optimales Studiendesign
        und replikationsfreundliche Auswertungsstrategien. Eine der zentralen
        deutschsprachigen Stimmen für angewandte Bayes-Methodik.
      </p>
      <div class="bp-card__meta"><span>{{ icon("labor") }} Methodenforschung</span><span>Bayes · SEM · Power</span></div>
    </div>

  </div>
</div>

## Schlüssel-Papers · Kritik des p-Werts

| Paper                                                       | Worum es geht                                                           |
|-------------------------------------------------------------|-------------------------------------------------------------------------|
| **Cohen, J. (1994).** *The earth is round (p < .05).*       | Klassische Polemik gegen Schwellen-Logik                                |
| **Wasserstein & Lazar (2016).** *ASA Statement on p-values.* | Offizieller Konsens der American Statistical Association                |
| **Wasserstein, Schirm & Lazar (2019).** *Moving to a world beyond “p < 0.05”.* | Folge-Editorial mit konkreteren Empfehlungen                            |
| **Simmons, Nelson & Simonsohn (2011).** *False-Positive Psychology.* | Wie fragwürdige Forschungspraktiken (QRPs) die Falsch-positiv-Rate hochtreiben |
| **Bakan, D. (1966).** *The test of significance in psychological research.* | Frühe, prophetische Kritik                                              |
| **Meehl, P. E. (1978).** *Theoretical risks and tabular asterisks.* | Eine der prägnantesten Auseinandersetzungen mit der Signifikanz-Kultur  |

## Schlüssel-Papers · Bayes & Effektgrößen

| Paper                                                                  | Worum es geht                                                  |
|------------------------------------------------------------------------|----------------------------------------------------------------|
| **Schäfer, T. & Schwarz, M. A. (2019).** *The meaningfulness of effect sizes.* | Empirische Verteilung von Effektgrößen, wichtige Referenz     |
| **Schönbrodt & Wagenmakers (2018).** *Bayes Factor Design Analysis.*           | Stichprobenplanung für Bayes-Faktor-Designs                    |
| **Wagenmakers et al. (2018).** *Bayesian inference for psychology.*            | Sehr klare Übersicht über Bayes für die Psychologie            |
| **Kruschke & Liddell (2018).** *The Bayesian New Statistics.*                  | Bayes vs. Frequentismus für die Praxis                         |
| **Haller & Krauss (2002).** *Misinterpretations of significance.*              | Empirischer Beleg, dass selbst Methoden-Lehrende falsch interpretieren |

## Bücher · Reproduzier&shy;barkeits&shy;krise & Wissenschaftspraxis

<div class="bp-carousel">
  <div class="bp-carousel__track">

    <div class="bp-card">
      <span class="bp-card__tag">Klassiker</span>
      <h3 class="bp-card__title">The Cult of Statistical Significance</h3>
      <p class="bp-card__desc">
        Ziliak & McCloskey, 2008. Polemisch und brillant. Untertitel: <em>How the
        Standard Error Costs Us Jobs, Justice, and Lives.</em>
      </p>
      <div class="bp-card__meta"><span>{{ icon("buch") }} Buch</span><span>U Michigan Press</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Praxis</span>
      <h3 class="bp-card__title">Science Fictions</h3>
      <p class="bp-card__desc">
        Stuart Ritchie, 2020. Bestandsaufnahme der Reproduzierbarkeitskrise, zugänglich
        geschrieben, auch ohne Statistik-Vorwissen gut lesbar.
      </p>
      <div class="bp-card__meta"><span>{{ icon("buch") }} Buch</span><span>Penguin</span></div>
    </div>

    <div class="bp-card">
      <span class="bp-card__tag">Pionierwerk</span>
      <h3 class="bp-card__title">Beyond Significance Testing</h3>
      <p class="bp-card__desc">
        Rex Kline, 2nd ed. 2013. Detaillierte Analyse plus Empfehlungen für eine andere
        Berichts-Praxis.
      </p>
      <div class="bp-card__meta"><span>{{ icon("buch") }} Buch</span><span>APA Press</span></div>
    </div>

  </div>
</div>
