---
title: Methodik & Dokumentation
---

# Methodik & Dokumentation

Diese Seite dokumentiert, wie die Workshops und Methoden-Inhalte entstehen, auf welchen
Standards sie beruhen und wie wir Änderungen nachvollziehbar halten. Sie dient zugleich als
Nachweis der wissenschaftlichen Sorgfalt gegenüber Förderern und Kooperationen.

## Didaktischer Aufbau

Die drei Workshops folgen einer bewussten Reihenfolge vom Problem zur Lösung:

1. **Beyond Significance** klärt, warum der p-Wert allein keine Aussage über Bedeutsamkeit
   trifft, und stellt Effektgrößen in den Mittelpunkt.
2. **Repräsentativität & Stichprobengröße** behandelt, wie verlässlich eine Stichprobe auf
   die Population verallgemeinert, und macht Verzerrung und Präzision greifbar.
3. **Denke Bayesianisch** vertieft die bayesianische Alternative: Vorwissen, Aktualisierung
   und Wahrscheinlichkeitsaussagen über Hypothesen.

Ein durchgängiges Beispiel (das fiktive SmartRail-Szenario der Deutschen Bahn) zieht sich
durch alle Kapitel, damit Methoden an einem konkreten Anwendungsfall sichtbar werden.

## Methodische Grundlagen

Die Inhalte orientieren sich an etablierten Standards der Methodenreform:

- ASA-Statement zur Interpretation von p-Werten (Wasserstein & Lazar, 2016)
- Empfehlungen zu Effektgrößen und deren Berichterstattung (APA-Richtlinien)
- Open-Science-Praktiken: Präregistrierung, offene Daten, offener Code
- Bayesianische Inferenz nach McElreath sowie etablierte Lehrbücher der Bayes-Statistik

Eine kuratierte Quellenauswahl findest du unter [Literatur](../ressourcen/literatur.md) und
[Journals](../ressourcen/journals.md).

## Technische Umsetzung

- Die Hub-Seite basiert auf **MkDocs Material**.
- Die Workshops sind in **Quarto** geschrieben und laufen als interaktive Browser-Apps über
  **Shinylive** (Python im Browser), ohne Installation.
- Die Zahlen in den Workshop-Apps rechnet offener Python-Code (NumPy, SciPy) direkt im
  Browser. Der Code liegt in den Workshop-Repositories und ist dadurch reproduzierbar.
- Für eigene Analysen empfehlen wir offene Software (JASP, jamovi, R/brms, PyMC).

## Einsatz von KI-Werkzeugen

Bei der Erstellung dieser Website und der Workshop-Materialien haben wir KI-gestützte
Werkzeuge (große Sprachmodelle) unterstützend eingesetzt: für Textentwürfe und redaktionelle
Überarbeitung, für Code der interaktiven Beispiele und als Recherchehilfe. Der Rahmen dafür:

- Die fachliche Verantwortung für alle Inhalte liegt bei den unter [Team](team.md) genannten
  Personen.
- Texte und Code werden vor der Veröffentlichung fachlich geprüft und freigegeben.
- Methodische Aussagen und Quellenangaben gleichen wir gegen die
  [Primärliteratur](../ressourcen/literatur.md) ab.
- Zahlen, Simulationen und statistische Ergebnisse stammen nicht aus Sprachmodellen, sondern
  aus der oben genannten offenen und reproduzierbaren Software.

## Versionierung und Reproduzierbarkeit

Sämtliche Inhalte werden in öffentlichen Git-Repositorys versioniert. Jede Änderung ist über
die Commit-Historie nachvollziehbar. Die Quell-Repositorys:

- Hub: [Frequent-Reformation]({{ links.repo }})
- Workshop Beyond Significance: [Beyond_Significance]({{ links.repo_power }})
- Workshop Repräsentativität & Stichprobengröße: [True_Reliability]({{ links.repo_reliability }})
- Workshop Denke Bayesianisch: [Thinking_Bayesian]({{ links.repo_thinking }})

## Änderungshistorie

Inhaltliche Meilensteine halten wir hier fest. Detaillierte Änderungen stehen in der
Commit-Historie der Repositorys.

| Datum     | Änderung                                                              |
|-----------|-----------------------------------------------------------------------|
| 12/2026   | Startseite mit drei Wegen ins Material (Workshops, Methoden, Fragen), geführte Workshops auf Anfrage, Spickzettel zum Ausdrucken, dunkles Schema auch in den Workshops, Abschluss-Parcours in jedem Workshop, neue Bausteine in den Workshop-Kapiteln (Münze oder Würfel per Klick, Knöpfe, die eine App in die Ausgangsstellung einer Aufgabe bringen) |
| 12/2026   | Glossar ergänzt, Schriften lokal eingebunden, Workshop-Angaben abgeglichen |
| 09/2026   | Transparenzhinweis zum Einsatz KI-gestützter Werkzeuge ergänzt        |
| 2026      | Projektstart, Aufbau der Hub-Seite und der drei Workshops             |

## Fehler und Feedback

Hinweise auf inhaltliche oder methodische Fehler sind ausdrücklich erwünscht. Melde sie per
E-Mail an [{{ contact.email }}](mailto:{{ contact.email }}) oder als
[GitHub Issue]({{ links.repo_issues }}). Siehe auch
die [Nutzungshinweise](../rechtliches/nutzung.md).
