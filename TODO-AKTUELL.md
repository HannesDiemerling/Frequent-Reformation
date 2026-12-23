# Beyond p-values · Arbeitsstand und Icons

Stand 23. Dezember 2026. Die ursprüngliche Besprechungsliste in `TODO.md` bleibt erhalten.
Grundlage sind die Quellen auf `main` (Hub `748f229`), der lokale Build und die öffentlichen Projektseiten.

## Abgleich der alten Liste

| Punkte | Stand im Hub |
| --- | --- |
| 1, 5 | Glossarbegriffe erben die Textfarbe. Die Linie ist durchgezogen, im hellen Schema blau, auf dunklen Flächen in Textfarbe. |
| 2, 4, 12 | „Drei Wege ins Material“ ist als gemeinsame Überschrift geblieben. Workshops, Methoden und Fragen folgen als Unterabschnitte. Das doppelte Kartenraster entfällt. |
| 3, 6 | Der Projektkontakt geht an Hannes. Die Anfragen für geführte Workshops öffnen eine vorausgefüllte E-Mail. Die institutionellen Adressen bleiben getrennt. |
| 7, 8 | Die Workshop-Übersicht führt direkt zu den Angeboten. Folien bleiben separat erreichbar. Kosten stehen am Einstieg und in den Format-Tabellen, geführt „momentan kostenfrei“. Der externe Rechner hat einen eigenen Kostenhinweis. |
| 9, 10, 15 | Keine Ankündigung geplanter Angebote oder vorgelagerte Abfrage im Hub. „Fragen“ ist ein freiwilliger Einstieg. |
| 11 | Ab 1600 px bleibt die Grundschrift bei 125 %, die maximale Rasterbreite bei 1220 px. |
| 13 | Die drei methodischen Fragen haben auf Start- und Methodenseite denselben Wortlaut. |
| 14 | Das Springer-Lehrbuch von Thomas Schäfer steht in der Literatur mit Ausgabe 2026 und ISBN. |

## Auftrag für die Website

- [x] Ausgangszustand mit strengem MkDocs-Build sichern. Glossarkopien in allen drei Workshop-Repositories abgleichen und Glossartests ausführen.
- [x] Quarto 1.8.26 in einer Arbeitskopie prüfen. Die fünf Decks, 113 QR-Codes und 23 Demoquellen wurden neu erzeugt.
- [x] Vier Startseiten und Folienübersicht öffentlich abrufen. Den Inhalt des veröffentlichten Glossars mit dem lokalen Build vergleichen.
- [x] Vorschau für Hell und Dunkel zeigen. Gewählt sind zweifarbige Themenmotive und schlichte kleine Linienicons.
- [x] Eine lokale SVG-Quelle anlegen. Die Symbole sind dekorativ, bleiben aus der Tab-Reihenfolge und ergänzen die Textbeschriftungen.
- [x] Workshops und Methoden über dieselben drei Motive verbinden. Zehn Fragekarten mit passenden Symbolen versehen.
- [x] Kapitel, Dauer, Verweise, Ressourcen, Spickzettel und E-Mail vereinheitlichen. Betriebssysteme mit lesbaren Namen auszeichnen.
- [x] Gebaute Seiten mit Ausgangsstand vergleichen. Links, Sprungziele, E-Mail-Vorlagen, Workshop-Daten und Suchindex prüfen.
- [x] Darstellung im Browser bei schmalen und breiten Fenstern in beiden Farbschemata prüfen. Interaktionen und Glossar erneut testen.

## Prüfergebnis vom 23. Dezember

- **Hub** · Strenger Build vor und nach dem Umbau erfolgreich. 30 Motive an 286 Stellen auf 18 Seiten. Bei allen 26 Inhaltsseiten sind Linkziele, interne Anker und die 184 Titel und Ziele des Suchindex erhalten. Alle sechs Mailvorlagen stimmen mit den Kontaktdaten und dem jeweiligen Workshop überein.
- **Browser** · In Chrome wurden pro Schema 26 Seiten bei 320, 360, 390, 480, 600, 720, 820, 960, 1024, 1220, 1366 und 1920 px gemessen. Die erste Runde zeigte bei 320 px zu breite Zeitangaben und Fragetexte. Nach der Korrektur gab es bei den geprüften Elementen keine Überläufe. Sichtprüfung anhand ausgewählter Aufnahmen. Alle zehn Fragen ließen sich auf- und zuklappen. Glossar per Fokus und Escape geprüft, außerdem 104 von 104 Glossartests bestanden.
- **Begleitmaterial** · Alle 18 Kapiteltitel und Zeitangaben stimmen mit den Nachbarprojekten überein. Das gemeinsame Workshop-Stylesheet in SCSS unterscheidet sich wie vorgesehen in der Akzentfarbe. Alle aktiven QR-Bildverweise in den neu gebauten Decks haben eine Datei. Die vier Spickzettel sind unverändert, zusammen sieben PDF-Seiten in A4 quer.
- **Grenzen** · Kein vollständiger Durchlauf aller Workshop-Apps, keine Tests auf echter Mobilhardware oder in Safari und Firefox. Externe Links wurden mit dem bisherigen Stand verglichen, die Projektseiten zusätzlich abgerufen. Keine Veröffentlichung.

## Pflege und Prüfschritte

Die Vektoren stehen in `docs/_includes/icons.html`. Mit `{% from "icons.html" import icon %}` einbinden und zum Beispiel `{{ icon("zeit") }} 15 min` verwenden. Die Motive für Workshops und Fragen stehen unter `extra.workshops` und `extra.questions` in `mkdocs.yml`. Größen, Farben und Umbrüche regelt `docs/stylesheets/extra.css`. Alle Symbole werden beim Bauen direkt ins HTML eingesetzt.

Für einen erneuten Test aus dem Projektstamm in der Bauumgebung ausführen. Für den Glossartest werden Chrome und die lokale Python-Umgebung benötigt. Der Kopienvergleich setzt die drei Workshop-Ordner neben diesem Repository voraus.

```powershell
python -m mkdocs build --strict -d site/pruefung/nachher
python tools/icons_test.py site/pruefung/nachher
python tools/glossar_export.py --check
python tools/glossar_test.py
git diff --check
```

Zusätzlich im Browser prüfen, ob alle zehn Fragen auf- und zuklappen, die E-Mail-Links zum richtigen Workshop gehören und die Symbole bei schmalen Karten genug Platz für die Beschriftung lassen. Dazu die Startseite, Workshop 02, die Intervallfrage und die Ressourcen in beiden Schemata öffnen.

## Abgrenzung

Die drei externen Workshops liefern die Kapitel. Ihre Apps, die Foliensätze und die Druckblätter behalten ihre eigenen Bedienelemente. Das Hub-Logo, Förderlogos und die Navigation von Material bleiben unverändert.

## Weiter zu klären

- [ ] Förderkennzeichen der VolkswagenStiftung ergänzen, sobald es vorliegt.
- [ ] Die alte Nummerierung in den Evaluationsergebnissen vor einer workshopbezogenen Auswertung bestätigen. Die Fragebögen 1 und 2 betreffen Bayes und Effektgrößen. Für den dritten Ergebnisteil fehlen hier die Rohdaten.
- [ ] Bei Bedarf ältere Exporte in `folien/_export/` aus den aktuellen Quellen erneuern. Sie gehören nicht zum automatischen Deployment.
