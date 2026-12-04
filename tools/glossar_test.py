"""Testliste für den Glossar-Abgleich (docs/javascripts/glossar.js).

    python tools/glossar_test.py

Lädt glossar.js mit den Begriffen aus mkdocs.yml in Chrome (headless) und prüft
Sätze mit erwarteten Treffern und Nicht-Treffern, dazu die Regel „je Abschnitt das
erste Vorkommen“ und die Ausnahmen an einem kleinen Stück HTML. Gibt eine Tabelle
aus und endet mit Exit 1, wenn ein Fall nicht stimmt.
(Python aus C:/Users/hanne/.cache/bp-build/venv, Chrome unter Program Files.)
"""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import glossar_export as ge  # noqa: E402

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
SHY, NBSP = "\u00ad", "\u00a0"

# (Satz, erwartete Treffer als [(Wortlaut, id)]). Leere Liste = kein Treffer.
FAELLE = [
    # Grundformen und Endungen
    ("Der p-Wert sagt wenig.", [("p-Wert", "p-wert")]),
    ("Die p-Werte schwanken stark.", [("p-Werte", "p-wert")]),
    ("Ein Bayes-Faktor von 3.", [("Bayes-Faktor", "bayes-faktor")]),
    ("Bayes-Faktoren sind kein p-Wert.", [("Bayes-Faktoren", "bayes-faktor"), ("p-Wert", "p-wert")]),
    ("Der Prior bestimmt viel.", [("Prior", "prior")]),
    ("Zwei Priors im Vergleich.", [("Priors", "prior")]),
    ("Die Effekte sind klein.", [("Effekte", "effekt")]),
    ("Wegen des Effekts.", [("Effekts", "effekt")]),
    ("Effektgrößen helfen beim Vergleich.", [("Effektgrößen", "effektgroesse")]),
    ("Die Stichprobe ist klein.", [("Stichprobe", "stichprobe")]),
    ("Stichproben aus der Population.", [("Stichproben", "stichprobe"), ("Population", "population")]),
    ("Mehrere Populationen.", [("Populationen", "population")]),
    ("Des Standardfehlers wegen.", [("Standardfehlers", "standardfehler")]),
    ("Die Mittelwerte liegen nah.", [("Mittelwerte", "mittelwert")]),
    ("Die Hypothesen stehen fest.", [("Hypothesen", "hypothese")]),
    ("Verteilungen vergleichen.", [("Verteilungen", "verteilung")]),
    ("Zwei Glockenkurven.", [("Glockenkurven", "normalverteilung")]),
    ("Mehrere t-Tests.", [("t-Tests", "t-test")]),
    ("Viele Trace-Plots.", [("Trace-Plots", "trace-plot")]),
    ("Registered Reports helfen.", [("Registered Reports", "registered-report")]),
    ("Effektstärken.", [("Effektstärken", "effektstaerke")]),
    ("Meta-Analysen und eine Metaanalyse.", [("Meta-Analysen", "meta-analyse"), ("Metaanalyse", "meta-analyse")]),
    ("Die Teile des Bayes-Theorems.", [("Bayes-Theorems", "bayes-theorem")]),
    ("HDIs und ROPE.", [("HDIs", "hdi"), ("ROPE", "rope")]),
    ("Zwei QRPs.", [("QRPs", "qrp")]),
    # Adjektive mit Endungen
    ("Bayesianische Analysen.", [("Bayesianische", "bayesianisch")]),
    ("Ein bayesianisches Modell.", [("bayesianisches", "bayesianisch")]),
    ("Mit bayesianischem Vorgehen.", [("bayesianischem", "bayesianisch")]),
    ("Ein frequentistischer Test.", [("frequentistischer", "frequentistisch")]),
    ("Falsch-positive Ergebnisse.", [("Falsch-positive", "falsch-positiv")]),
    ("Ein falsch-positiver Befund.", [("falsch-positiver", "falsch-positiv")]),
    ("Das ist nicht signifikant.", [("signifikant", "signifikanz")]),
    ("Signifikante Ergebnisse.", [("Signifikante", "signifikanz")]),
    ("Eine repräsentative Stichprobe.", [("repräsentative", "repraesentativitaet"), ("Stichprobe", "stichprobe")]),
    ("Eine verzerrte Schätzung.", [("verzerrte", "verzerrung")]),
    ("Inferenzstatistische Verfahren.", [("Inferenzstatistische", "inferenzstatistik")]),
    ("Praktisch bedeutsame Effekte.", [("Praktisch bedeutsame", "praktische-bedeutsamkeit"), ("Effekte", "effekt")]),
    # Mehrwort-Begriffe und Varianten
    ("Fragwürdige Forschungspraktiken (QRPs).", [("Fragwürdige Forschungspraktiken", "qrp"), ("QRPs", "qrp")]),
    ("Die unstandardisierten Effekte.", [("unstandardisierten Effekte", "unstandardisierter-effekt")]),
    ("Die bedingte Wahrscheinlichkeit.", [("bedingte Wahrscheinlichkeit", "bedingte-wahrscheinlichkeit")]),
    ("Missings und fehlende Werte.", [("Missings", "missings"), ("fehlende Werte", "missings")]),
    ("Ein Typ-I-Fehler und ein Typ-II-Fehler.", [("Typ-I-Fehler", "alpha-fehler"), ("Typ-II-Fehler", "beta-fehler")]),
    ("Die Mindestwirkung festlegen.", [("Mindestwirkung", "relevanzschwelle")]),
    ("Die Drop-outs und Dropouts.", [("Drop-outs", "drop-out"), ("Dropouts", "drop-out")]),
    ("Das 95-%-KI reicht von 1 bis 4.", [("95-%-KI", "konfidenzintervall")]),
    ("Theta steht für den Parameter.", [("Theta", "theta"), ("Parameter", "parameter")]),
    ("η² und ω² im Vergleich.", [("η²", "eta-quadrat"), ("ω²", "omega-quadrat")]),
    ("R̂ nahe 1.", [("R̂", "r-hat")]),
    # Apostroph, geschütztes Leerzeichen, weiches Trennzeichen
    ("Cohen’s d ist bekannt.", [("Cohen’s d", "cohens-d")]),
    ("Cohens d ist bekannt.", [("Cohens d", "cohens-d")]),
    ("Cohen's" + NBSP + "d ist bekannt.", [("Cohen's" + NBSP + "d", "cohens-d")]),
    ("Hedges’ g korrigiert.", [("Hedges’ g", "hedges-g")]),
    ("Die Stichproben" + SHY + "größe wächst.", [("Stichproben" + SHY + "größe", "stichprobengroesse")]),
    ("Standard" + SHY + "abweichung.", [("Standard" + SHY + "abweichung", "standardabweichung")]),
    # Längere Begriffe vor kürzeren
    ("Die Stichprobengröße zählt.", [("Stichprobengröße", "stichprobengroesse")]),
    ("Eine Power-Analyse planen.", [("Power-Analyse", "power-analyse")]),
    ("Die Power ist gering.", [("Power", "power")]),
    ("MCMC-Konvergenz prüfen.", [("MCMC-Konvergenz", "mcmc-konvergenz")]),
    ("Der Maximum-Likelihood-Schätzer.", [("Maximum-Likelihood-Schätzer", "maximum-likelihood-schaetzer")]),
    ("Die Signifikanzschwelle liegt bei 0.05.", [("Signifikanzschwelle", "signifikanzschwelle")]),
    ("Die Nullhypothese.", [("Nullhypothese", "nullhypothese")]),
    ("Ein Streudiagramm.", [("Streudiagramm", "streudiagramm")]),
    ("Die Wahrscheinlichkeitsverteilung.", [("Wahrscheinlichkeitsverteilung", "wahrscheinlichkeitsverteilung")]),
    ("Der Publikationsbias.", [("Publikationsbias", "publikationsbias")]),
    # Bindestrich-Komposita: ein Wort, höchstens ein Tooltip
    ("Bindestrich-Komposita: Posterior-Verteilung.", [("Posterior-Verteilung", "posterior")]),
    ("Zwei Posterior-Verteilungen.", [("Posterior-Verteilungen", "posterior")]),
    ("Die Falsch-positiv-Rate steigt.", [("Falsch-positiv-Rate", "fehlalarmrate")]),
    ("Prior-Verteilung und Stichproben-Verteilung.", [("Prior", "prior"), ("Stichproben", "stichprobe")]),
    ("Eine Online-Stichprobe.", [("Stichprobe", "stichprobe")]),
    ("Die p-Wert-Grenze.", [("p-Wert", "p-wert")]),
    ("Pearsons r und Pearson's r.", [("Pearsons r", "pearsons-r"), ("Pearson's r", "pearsons-r")]),
    # Vorsatz aus Zahl und Prozent gehört zum Wort
    ("Das 95-%-Konfidenzintervall reicht weit.", [("95-%-Konfidenzintervall", "konfidenzintervall")]),
    ("Zwei 95-%-Konfidenzintervalle.", [("95-%-Konfidenzintervalle", "konfidenzintervall")]),
    ("Das 95-%-Glaubwürdigkeitsintervall.", [("95-%-Glaubwürdigkeitsintervall", "glaubwuerdigkeitsintervall")]),
    ("Das 89-%-HDI.", [("89-%-HDI", "hdi")]),
    ("Ein 95" + NBSP + "%-Konfidenzintervall.", [("95" + NBSP + "%-Konfidenzintervall", "konfidenzintervall")]),
    ("Mit 95 % Wahrscheinlichkeit.", [("Wahrscheinlichkeit", "wahrscheinlichkeit")]),
    ("Präzisions-Simulationen.", [("Präzisions", "praezision")]),
    ("SmartRail-Zahlen.", [("SmartRail", "smartrail")]),
    ("Auf Stan-Basis.", [("Stan", "stan")]),
    # Nicht-Treffer: Wortteile, andere Wörter, Groß-/Kleinschreibung
    ("Die Priorität liegt woanders.", []),
    ("Das wirkt effektiv.", []),
    ("Standard-Tests und Standards.", []),
    ("Stichproben" + SHY + "qualität zählt.", []),
    ("Mittelwertsdifferenzen.", []),
    ("Sprachmodelle.", []),
    ("KI-Assistenten nutzen wir nicht.", []),
    ("Das Wetter ist weird.", []),
    ("Die Powerbank lädt.", []),
    ("Evidenzbasiert arbeiten.", []),
    ("Eine Prioritätenliste.", []),
    ("Der Stand der Dinge.", []),
    ("Nachhypothesen sind keine.", []),
    # Eigennamen (Workshop-Titel)
    ("Denke Bayesianisch ist der Titel.", []),
    ("Repräsentativität & Stichprobengröße heißt Workshop 02.", []),
]

# Regel und Ausnahmen an Stück HTML: (Beschreibung, HTML, erwartete markierte Wörter in Reihenfolge)
DOM = [
    ("je Abschnitt das erste Vorkommen",
     "<h2>A</h2><p>Der p-Wert und die p-Werte.</p><p>Noch ein p-Wert.</p><h2>B</h2><p>Wieder der p-Wert.</p>",
     ["p-Wert", "p-Wert"]),
    ("ohne h2 einmal je Seite",
     "<p>Prior und Prior.</p><p>Priors.</p>",
     ["Prior"]),
    ("sichtbares Vorkommen vor zugeklapptem",
     "<h2>A</h2><details><summary>Lösung</summary><p>Der Prior.</p></details><p>Der Prior danach.</p>",
     ["Prior"]),
    ("nur zugeklappt: dort markieren",
     "<h2>A</h2><details><summary>Lösung</summary><p>Der Posterior.</p></details>",
     ["Posterior"]),
    ("Ausnahmen: Überschrift, Code, Link, Knopf, Formel, Tabellenkopf",
     "<h3>p-Wert</h3><p><code>p-Wert</code> <a href='#'>p-Wert</a> <button>p-Wert</button></p>"
     "<math><mi>p-Wert</mi></math><table><tr><th>p-Wert</th></tr></table>",
     []),
    ("Begriff-Kasten: kein Tooltip im Kasten, danach schon",
     "<h2>A</h2><div class='callout'><div class='callout-header'><div class='callout-title-container'>"
     "<span class='screen-reader-only'>Hinweis</span>Begriff: Prior</div></div>"
     "<div class='callout-body'><p>Der Prior ist dein Vorwissen.</p></div></div><p>Der Prior im Text.</p>",
     ["Prior"]),
    ("in Link-Karte nie, dafür das nächste Vorkommen außerhalb",
     "<h2>A</h2><a class='bp-card' href='#'><p>Zwei Priors.</p></a><p>Der Prior im Text.</p>",
     ["Prior"]),
    ("Schritt-Leiste und App",
     "<section id='deine-aufgabe'><h2>Deine Aufgabe</h2><ol><li>Prior</li></ol><div class='ws-schritte'>Prior</div>"
     "<div class='ws-appbox'>Prior</div></section>",
     []),
    ("über Inline-Markup verteilt: bleibt unmarkiert (bekannte Grenze)",
     "<p><strong>p</strong>-Wert</p>",
     []),
]

SEITE = """<!doctype html><html><head><meta charset="utf-8"></head><body>
<main class="content" id="w"></main><pre id="ergebnis"></pre>
<script>%(engine)s</script>
<script>
var D = %(daten)s, F = %(faelle)s, DOM = %(dom)s, out = {faelle: [], dom: []};
bpGlossar.laden(D);
F.forEach(function (f) {
  out.faelle.push(bpGlossar.treffer(f[0]).map(function (h) { return [h.wort, h.id]; }));
});
DOM.forEach(function (t) {
  var w = document.getElementById("w");
  w.innerHTML = t[1];
  w.dataset.bpGlossaryApplied = "";
  bpGlossar.anwenden(w);
  out.dom.push(Array.prototype.map.call(w.querySelectorAll("abbr.bp-begriff"), function (a) { return a.textContent; }));
});
document.getElementById("ergebnis").textContent = JSON.stringify(out);
</script></body></html>"""


def main():
    daten = ge.daten(ge.mkdocs_extra())
    engine = (ge.HUB / "docs/javascripts/glossar.js").read_text(encoding="utf-8")
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="glt"))
    try:
        html = SEITE % {"engine": engine, "daten": json.dumps(daten, ensure_ascii=False),
                        "faelle": json.dumps(FAELLE, ensure_ascii=False), "dom": json.dumps(DOM, ensure_ascii=False)}
        (tmp / "t.html").write_text(html, encoding="utf-8")
        r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={tmp / 'p'}",
                            "--virtual-time-budget=5000", "--dump-dom", (tmp / "t.html").as_uri()],
                           capture_output=True, timeout=120)
        dom = r.stdout.decode("utf-8", "replace")
        a = dom.index('<pre id="ergebnis">') + len('<pre id="ergebnis">')
        import html as h
        res = json.loads(h.unescape(dom[a:dom.index("</pre>", a)]))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    fehler = 0
    print(f"{'ok':4} {'Satz':58} erwartet -> gefunden")
    for (satz, soll), ist in zip(FAELLE, res["faelle"]):
        soll = [list(x) for x in soll]
        ok = soll == ist
        fehler += not ok
        zeig = lambda xs: ", ".join(f"{w}={i}" for w, i in xs) or "nichts"
        print(f"{'ok' if ok else 'FEHL':4} {satz.replace(SHY, '-').replace(NBSP, '~')[:58]:58} "
              f"{zeig(soll)}" + ("" if ok else f"  ->  {zeig(ist)}"))
    print()
    for (name, _, soll), ist in zip(DOM, res["dom"]):
        ok = soll == ist
        fehler += not ok
        print(f"{'ok' if ok else 'FEHL':4} {name:58} {soll}" + ("" if ok else f"  ->  {ist}"))
    n = len(FAELLE) + len(DOM)
    treffer = sum(1 for _, s in FAELLE if s)
    print(f"\n{n - fehler} von {n} Fällen richtig ({len(FAELLE)} Sätze, davon {treffer} mit und "
          f"{len(FAELLE) - treffer} ohne erwarteten Treffer, {len(DOM)} HTML-Fälle).")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
