"""Baut die Spickzettel: setzt Abbildungen (SVG, hier gerechnet) in die Vorlagen unter src/ ein
und schreibt die fertigen HTML-Dateien nach docs/cheatsheets/ (relativ zum Repo).

Aufruf:  python tools/spickzettel/build.py [Teil des Dateinamens] [--pruef ORDNER]

Mit --pruef entstehen zusätzlich Prüfvarianten (eine Seite je Datei, mit Messskript, das
freien Platz je Spalte und Überbreiten meldet) im angegebenen Ordner außerhalb von docs/.
Braucht numpy und scipy. Pillow ist optional (genaue Breite der Textunterlagen in den Abbildungen).
Die PDF-Dateien druckt danach pdf.sh. Alles Weitere steht in LIESMICH.md.
"""
import pathlib, re, html, sys
from math import sqrt
import numpy as np
from scipy import stats as st

HIER = pathlib.Path(__file__).resolve().parent
REPO = HIER.parents[1]
ZIEL = REPO / "docs" / "cheatsheets"
LOGO = "../assets/apple-touch-icon.png"   # 180 px, klein genug für Bildschirm und Druck
ICON = "../assets/favicon-32.png"

try:  # Textbreite messen, damit die weiße Unterlage hinter Beschriftungen passt
    from PIL import ImageFont
    _INTER = ImageFont.truetype(str(REPO / "docs" / "assets" / "fonts" / "inter-latin.woff2"), 100)
except Exception:  # ohne Pillow: grobe Schätzung
    _INTER = None


def textbreite(t, fett=False, px=7.7):
    """Breite eines Textes in SVG-Einheiten (Schrift Inter, Größe wie in spickzettel.css)."""
    t = html.unescape(t)
    if _INTER is not None:
        return _INTER.getlength(t) / 100 * px * (1.045 if fett else 1.0)
    return len(t) * px * (0.60 if fett else 0.56)

NAVY, TEAL, CORAL, SAND, INK = "#2A3F66", "#4FA8A0", "#E27C5C", "#E8C9A4", "#1B2436"
GRAU, HELL, LINIE = "#8C95A6", "#DDE2EA", "#C5CCD8"
SANDHELL = "#F6E9D6"


def de(x, n=1):
    return f"{x:.{n}f}".replace(".", ",").replace("-", "\u2212")


def tsd(x):
    return f"{x:,}".replace(",", ".")


class Fig:
    def __init__(self, h, label, w=180):
        self.w, self.h, self.label, self.e = w, h, label, []

    def line(self, x1, y1, x2, y2, c=INK, sw=0.6, dash=None, cap="butt"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.e.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="{cap}"{d}/>')

    def rect(self, x, y, w, h, fill=NAVY, stroke=None, sw=0.5, rx=0, op=None):
        s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        o = f' fill-opacity="{op}"' if op is not None else ""
        self.e.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" fill="{fill}"{o}{s}/>')

    def circ(self, x, y, r=1.6, fill=NAVY, stroke=None, sw=0.5, op=None):
        s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        o = f' fill-opacity="{op}"' if op is not None else ""
        self.e.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}"{o}{s}/>')

    def text(self, x, y, t, a="start", cls="", fill=None):
        # Klasse "h": weiße Unterlage, damit der Text über Punkten und Linien lesbar bleibt.
        # (Früher ein weißer Textrand über paint-order; den schreibt Chrome im PDF als zweiten
        # Textlauf, die Buchstaben stehen dann doppelt in der Textebene.)
        if "h" in cls.split():
            cls = " ".join(k for k in cls.split() if k != "h")
            w = textbreite(t, "f" in cls.split()) + 2.4
            x0 = {"start": x, "middle": x - w / 2 + 1.2, "end": x - w + 2.4}[a] - 1.2
            self.e.append(f'<rect x="{x0:.2f}" y="{y - 6.6:.2f}" width="{w:.2f}" height="8.6" rx="1" fill="#fff" fill-opacity="0.86"/>')
        c = f' class="{cls}"' if cls else ""
        f = f' style="fill:{fill}"' if fill else ""
        self.e.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{a}"{c}{f}>{t}</text>')

    def path(self, pts, c=NAVY, sw=1.0, fill="none", dash=None, op=None, close=False):
        d = "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + (" Z" if close else "")
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        o = f' fill-opacity="{op}"' if op is not None else ""
        self.e.append(f'<path d="{d}" fill="{fill}"{o} stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"{ds}/>')

    def svg(self):
        return (f'<svg viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{html.escape(self.label)}">'
                + "".join(self.e) + "</svg>")


def skala(a, b, x0, x1):
    return lambda v: x0 + (v - a) / (b - a) * (x1 - x0)


def achse_x(f, sx, y, ticks, fmt=lambda v: de(v, 0), titel=None, x0=None, x1=None):
    f.line(x0 if x0 is not None else sx(ticks[0]), y, x1 if x1 is not None else sx(ticks[-1]), y, GRAU, 0.5)
    for t in ticks:
        f.line(sx(t), y, sx(t), y + 1.8, GRAU, 0.5)
        f.text(sx(t), y + 9, fmt(t), "middle", "g")
    if titel:
        f.text((sx(ticks[0]) + sx(ticks[-1])) / 2, y + 18, titel, "middle", "g")


def ki(f, sx, y, lo, hi, m, c=NAVY, h=3.2):
    f.line(sx(lo), y, sx(hi), y, c, 2.2, cap="round")
    f.circ(sx(m), y, 2.3, "#fff", c, 1.3)


# ====================================================================== Workshop 01
def f_grenze():
    f = Fig(66, "Zwei Strecken mit gleichem Zeitgewinn von 2,1 Minuten und fast gleichem Konfidenzintervall, aber p = 0.047 und p = 0.052.")
    sx = skala(-1, 5, 12, 170)
    for ya, yb in ((12, 21), (32, 45)):
        f.line(sx(0), ya, sx(0), yb, INK, 0.5, "1.5 1.5")
    rows = [("München–Frankfurt", 4.0, "p = 0.047: „signifikant“"), ("Hamburg–Berlin", 4.1, "p = 0.052: „nicht signifikant“")]
    for i, (name, sd, p) in enumerate(rows):
        y = 9 + i * 20
        se = sd * sqrt(2 / 30); tc = st.t.ppf(.975, 58)
        f.text(2, y, name, "start", "f")
        f.text(178, y, p, "end", "f", "#B04A30" if i else "#2F6F70")
        ki(f, sx, y + 7.5, 2.1 - tc * se, 2.1 + tc * se, 2.1)
    achse_x(f, sx, 45, [-1, 0, 1, 2, 3, 4, 5], lambda v: de(v, 0), "Zeitgewinn in Minuten mit 95-%-KI")
    return f.svg()


def f_n():
    f = Fig(80, "Bei festem Zeitgewinn von 12 Sekunden wird das Konfidenzintervall mit mehr Fahrten schmaler und der p-Wert kleiner.")
    sx = skala(-110, 130, 36, 138)
    f.text(2, 8, "Fahrten", "start", "f"); f.text(178, 8, "p-Wert", "end", "f")
    f.line(sx(0), 11, sx(0), 58, INK, 0.5, "1.5 1.5")
    for i, n in enumerate([20, 500, 1000, 1740, 5000]):
        y = 16.5 + i * 9.2
        se = 180 * sqrt(2 / n); df = 2 * n - 2; tc = st.t.ppf(.975, df); p = 2 * st.t.sf(12 / se, df)
        f.text(2, y + 2.7, tsd(n))
        ki(f, sx, y, 12 - tc * se, 12 + tc * se, 12)
        f.text(178, y + 2.7, f"{p:.4f}", "end", "f" if p < .05 else "", "#B04A30" if p < .05 else None)
    achse_x(f, sx, 59, [-100, -50, 0, 50, 100], lambda v: de(v, 0), "Zeitgewinn in Sekunden mit 95-%-KI")
    return f.svg()


def glocke(sx, sy, m, s, a, b, n=90, skal=1.0):
    xs = np.linspace(a, b, n)
    return [(sx(x), sy(st.norm.pdf(x, m, s) * skal)) for x in xs]


def f_d():
    f = Fig(78, "Zwei Verteilungen der Verspätung, ohne SmartRail um 12,5 Minuten und mit SmartRail um 10,5 Minuten, Streuung 4 Minuten. Cohens d ist 0.50.")
    sx = skala(-2, 25, 6, 174); sy = skala(0, 0.1, 44, 8)
    for m, c, fill in ((12.5, GRAU, HELL), (10.5, NAVY, NAVY)):
        pts = glocke(sx, sy, m, 4, -2, 25)
        f.path([(sx(-2), sy(0))] + pts + [(sx(25), sy(0))], c, 0, fill, op=0.35 if c == GRAU else 0.16, close=True)
        f.path(pts, c, 1.1)
        f.line(sx(m), sy(0), sx(m), sy(st.norm.pdf(m, m, 4)), c, 0.6, "1.5 1.5")
    f.text(sx(6.4), 12, "mit SmartRail", "end", "f", NAVY); f.text(sx(6.4), 20.5, "M = 10,5", "end", "g")
    f.text(sx(16.6), 12, "ohne SmartRail", "start", "f", "#5A6475"); f.text(sx(16.6), 20.5, "M = 12,5", "start", "g")
    achse_x(f, sx, 44, [0, 5, 10, 15, 20, 25], lambda v: de(v, 0))
    x0 = 6; k = 8.0
    f.rect(x0, 59, 2 * k, 4.2, CORAL, rx=1); f.text(x0 + 4 * k + 3, 63, "Unterschied: 2 Minuten")
    f.rect(x0, 68.5, 4 * k, 4.2, TEAL, rx=1); f.text(x0 + 4 * k + 3, 72.5, "Streuung (SD): 4 Minuten")
    f.text(174, 63, "d = 2 ÷ 4", "end", "f"); f.text(174, 72.5, "= 0.50", "end", "f")
    return f.svg()


def f_relevanz():
    f = Fig(48, "Gemessener Zeitgewinn von 4 Sekunden neben einer Relevanzschwelle von 120 Sekunden.")
    sx = skala(0, 140, 8, 172)
    f.text(8, 8, "Gemessen: 4 Sekunden", "start", "f")
    f.rect(sx(0), 11, max(sx(4) - sx(0), 1), 4.6, NAVY, rx=0.6)
    f.text(8, 24.5, "Relevanzschwelle: 120 Sekunden", "start", "f")
    f.rect(sx(0), 27.5, sx(120) - sx(0), 4.6, SAND, rx=0.6)
    f.line(sx(120), 4, sx(120), 34, INK, 0.7, "1.5 1.5")
    achse_x(f, sx, 35, [0, 20, 40, 60, 80, 100, 120, 140], lambda v: de(v, 0))
    return f.svg()


def f_bias():
    np.random.seed(42); N = 40
    se = np.random.uniform(0.4, 2.0, N); eff = np.random.normal(2.0, se, N); sig = (eff / se) > 1.96
    order = np.argsort(eff)
    f = Fig(84, "40 Studien nach gemessenem Zeitgewinn sortiert. Die 23 signifikanten liegen überwiegend hoch, ihr Durchschnitt ist 2,53 Minuten bei einem wahren Effekt von 2 Minuten.")
    sx = skala(0, 40, 14, 176); sy = skala(-1.5, 5.5, 71, 5)
    for t in (0, 2, 4):
        f.line(14, sy(t), 176, sy(t), LINIE, 0.35)
        f.text(10, sy(t) + 2.7, de(t, 0), "end", "g")
    for r, i in enumerate(order):
        y0, y1 = sorted((sy(0), sy(eff[i])))
        if sig[i]:
            f.rect(sx(r) + 0.55, y0, 2.95, y1 - y0, NAVY)
        else:
            f.rect(sx(r) + 0.9, y0, 2.25, y1 - y0, "#fff", TEAL, 0.7)
    f.line(14, sy(0), 176, sy(0), INK, 0.5)
    f.line(14, sy(2), 176, sy(2), INK, 0.7, "1.5 1.5")
    m = eff[sig].mean()
    f.line(14, sy(m), 176, sy(m), CORAL, 1.4)
    f.text(16, 11, "nur die 23 signifikanten:", "start", "f", "#B04A30")
    f.text(16, 19.5, "Durchschnitt 2,53 Minuten", "start", "f", "#B04A30")
    f.text(176, sy(0) + 9, "gepunktet: wahrer Effekt 2 Minuten", "end", "g")
    f.rect(16, 76, 4, 4, NAVY); f.text(22, 79.8, "signifikant (gedruckt)")
    f.rect(112, 76, 4, 4, "#fff", TEAL, 0.7); f.text(118, 79.8, "nicht signifikant")
    assert sig.sum() == 23 and abs(m - 2.53) < 0.005 and abs(eff.mean() - 1.93) < 0.005
    print("  bias min max", eff.min(), eff.max())
    return f.svg()


# ====================================================================== Workshop 02
def f_fehler():
    f = Fig(83, "Drei Verteilungen von Studienergebnissen: wenige Fahrten breit um den wahren Wert, viele Fahrten schmal um den wahren Wert, einseitige Auswahl schmal neben dem wahren Wert.")
    sx = skala(-3, 8, 84, 176)
    rows = [("20 Fahrten,", "Zufallsauswahl:", "breit, Mitte stimmt", 2.5, 8 / sqrt(20), NAVY),
            ("500 Fahrten,", "Zufallsauswahl:", "schmal, Mitte stimmt", 2.5, 8 / sqrt(500), NAVY),
            ("500 Fahrten,", "einseitige Auswahl:", "schmal, Mitte daneben", 4.2, 8 / sqrt(500), CORAL)]
    for i, (a, a2, b, m, s, c) in enumerate(rows):
        base = 23 + i * 24
        sy = lambda v, base=base, s=s: base - v / st.norm.pdf(0, 0, s) * 17
        pts = glocke(sx, sy, m, s, -3, 8, 160)
        f.path([(sx(-3), base)] + pts + [(sx(8), base)], c, 0, c, op=0.2, close=True)
        f.path(pts, c, 1.0)
        f.line(84, base, 176, base, GRAU, 0.5)
        f.text(2, base - 15.5, a + " " + a2, "start", "f")
        f.text(2, base - 7, b, "start", "f" if i == 2 else "g", "#B04A30" if i == 2 else None)
    f.line(sx(2.5), 3, sx(2.5), 71, INK, 0.7, "1.5 1.5")
    achse_x(f, sx, 71, [-2, 0, 2, 4, 6, 8], lambda v: de(v, 0), None, 84, 176)
    return f.svg()


def f_dropout():
    np.random.seed(42)
    K = np.random.uniform(1, 10, 100); R = 5.25 - 0.5 * K + np.random.normal(0, 1.5, 100); E = R - R.mean() + 2.5
    b = K <= 4
    assert b.sum() == 41 and abs(E[b].mean() - 4.2) < 0.05
    f = Fig(92, "Streudiagramm von 100 Fahrten: Je höher die Streckenkomplexität, desto weniger spart SmartRail. Fehlen die Fahrten über Komplexität 4, steigt der Durchschnitt von 2,5 auf 4,2 Minuten.")
    sx = skala(1, 10, 20, 174); sy = skala(-3, 8.5, 70, 5)
    f.rect(sx(4), 5, 174 - sx(4), 65, SANDHELL)
    for t in (-2, 0, 2, 4, 6, 8):
        f.text(16, sy(t) + 2.7, de(t, 0), "end", "g")
        f.line(18, sy(t), 20, sy(t), GRAU, 0.5)
    f.line(20, sy(0), 174, sy(0), GRAU, 0.4)
    for k, e, bb in zip(K, E, b):
        if bb: f.circ(sx(k), sy(e), 1.5, NAVY)
        else: f.circ(sx(k), sy(e), 1.4, "#fff", GRAU, 0.6)
    f.line(20, sy(2.5), 174, sy(2.5), INK, 0.9)
    f.line(20, sy(E[b].mean()), 174, sy(E[b].mean()), CORAL, 1.2, "3 1.5")
    f.text(172, sy(E[b].mean()) - 2.5, "nur ausgewertete 41: 4,2", "end", "f h", "#B04A30")
    f.text(172, sy(2.5) + 9, "alle 100 Fahrten: 2,5", "end", "f h")
    f.text(172, 67, "fehlen: 59 schwierige Fahrten", "end", "f h", "#8A6A3A")
    f.line(20, 70, 174, 70, GRAU, 0.5)
    for t in range(1, 11):
        f.line(sx(t), 70, sx(t), 71.8, GRAU, 0.5); f.text(sx(t), 79, str(t), "middle", "g")
    f.text(97, 88.5, "Streckenkomplexität (1 ruhig bis 10 schwierig)", "middle", "g")
    return f.svg()


def f_phack():
    f = Fig(92, "Von 24 Auswertungspfaden liegen 2 unter 0.05. Anteil der Studien ohne echten Effekt, die trotzdem einen Treffer unter 0.05 finden: 5 Prozent bei einer festgelegten Auswertung, 32 Prozent bei 24 probierten Pfaden, 61 Prozent bei Simmons und anderen.")
    f.text(2, 8, "24 Auswertungspfade, wahrer Effekt null", "start", "f")
    for i in range(24):
        x = 5.5 + i * 7.35
        if i >= 22: f.circ(x, 15.5, 2.7, CORAL)
        else: f.circ(x, 15.5, 2.4, "#fff", GRAU, 0.7)
    f.text(2, 27, "22 Pfade über 0.05", "start", "g")
    f.text(178, 27, "2 unter 0.05", "end", "f", "#B04A30")
    f.line(2, 31.5, 178, 31.5, LINIE, 0.4)
    f.text(2, 40.5, "Kein Effekt, trotzdem ein Treffer unter 0.05", "start", "f")
    sx = skala(0, 100, 2, 150)
    rows = [(5, "eine vorher festgelegte Auswertung", NAVY), (32, "24 Pfade probiert (Simulation des Workshops)", CORAL),
            (61, "vier Freiheiten (Simmons et al., 2011)", CORAL)]
    for i, (v, t, c) in enumerate(rows):
        y = 50 + i * 15
        f.text(2, y, t, "start", "g")
        f.rect(2, y + 2.6, sx(v) - 2, 4.6, c, rx=0.8)
        f.text(sx(v) + 2.5, y + 6.9, f"{v} %", "start", "f")
    return f.svg()


def f_kurve():
    f = Fig(90, "Der Schätzfehler an der 95-Prozent-Grenze fällt mit der Zahl der Fahrten erst steil, dann flach: 28 Fahrten für 3 Minuten, 110 für 1,5, 246 für 1 und 438 für 0,75 Minuten.")
    sx = skala(0, 600, 16, 170); sy = skala(0, 5, 66, 6)
    for t in range(0, 6):
        f.line(16, sy(t), 174, sy(t), LINIE, 0.35); f.text(12, sy(t) + 2.7, str(t), "end", "g")
    ns = np.linspace(9.9, 600, 200)
    f.path([(sx(n), sy(1.96 * 8 / sqrt(n))) for n in ns], NAVY, 1.3)
    marks = ((28, 3.0, 4, 2.5, "start"), (110, 1.5, 3, -4.5, "start"), (246, 1.0, 3, 9.5, "start"), (438, 0.75, 0, -6, "middle"))
    for n, e, dx, dy, a in marks:
        f.line(sx(n), sy(0), sx(n), sy(e), CORAL, 0.6, "1.5 1.5")
    for n, e, dx, dy, a in marks:
        f.circ(sx(n), sy(e), 2.1, CORAL)
        et = de(e, 2).rstrip("0").rstrip(",")
        f.text(sx(n) + dx, sy(e) + dy, f"{et} min: {n}", a, "f h")
    achse_x(f, sx, 66, [0, 100, 200, 300, 400, 500, 600], lambda v: de(v, 0), "Zahl der Fahrten n (bei s = 8 Minuten)")
    f.text(174, 12.5, "Schätzfehler in Minuten", "end", "g h")
    return f.svg()


def f_ki_mind():
    f = Fig(66, "Konfidenzintervalle um 2,5 Minuten bei 20, 40 und 110 Fahrten. Erst bei 110 Fahrten liegt das Intervall ganz über der Mindestwirkung von 1 Minute.")
    sx = skala(-2, 7, 26, 126)
    f.rect(26, 11, sx(1) - 26, 36, SANDHELL)
    f.text(2, 8, "Fahrten", "start", "f")
    f.text(178, 8, "95-%-KI", "end", "f")
    f.line(sx(0), 11, sx(0), 47, INK, 0.5, "1.5 1.5")
    f.line(sx(1), 11, sx(1), 47, "#8A6A3A", 0.7)
    for i, n in enumerate((20, 40, 110)):
        y = 17.5 + i * 11.5
        h = 1.96 * 8 / sqrt(n)
        f.text(2, y + 2.7, str(n), "start", "f")
        ki(f, sx, y, 2.5 - h, 2.5 + h, 2.5)
        f.text(178, y + 2.7, f"{de(2.5 - h, 2)} bis {de(2.5 + h, 2)}", "end", "")
    achse_x(f, sx, 47, [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7], lambda v: de(v, 0), "eingesparte Minuten je Fahrt", 26, 126)
    return f.svg()


# ====================================================================== Workshop 03
def f_kurven_quote():
    f = Fig(86, "Plausibilitätskurven für die Pünktlichkeitsquote nach 5, 50 und 500 Fahrten: je mehr Fahrten, desto schmaler die Kurve.")
    sx = skala(0, 100, 12, 150); sy = skala(0, 1, 66, 12)
    xs = np.linspace(0.001, 0.999, 400)
    for k, n, c, sw, dash in ((3, 5, GRAU, 1.1, "3 1.5"), (41, 50, TEAL, 1.2, None), (428, 500, NAVY, 1.3, None)):
        d = st.beta.pdf(xs, k + 1, n - k + 1); d /= d.max()
        f.path([(sx(x * 100), sy(v)) for x, v in zip(xs, d)], c, sw, dash=dash)
    f.line(sx(85), 6, sx(85), 66, INK, 0.6, "1.5 1.5")
    f.text(sx(85) + 3, 10, "wahr: 85 %", "start", "g")
    f.text(sx(34), 30, "5 Fahrten:", "end", "f h", "#5A6475"); f.text(sx(34), 38.5, "22 % bis 88 %", "end", "g h")
    f.text(sx(71), 16, "50 Fahrten", "end", "f h", "#2F6F70")
    f.text(sx(89.5), 27, "500", "start", "f", NAVY); f.text(sx(89.5), 35.3, "Fahrten", "start", "f", NAVY)
    achse_x(f, sx, 66, [0, 20, 40, 60, 80, 100], lambda v: f"{v} %", "denkbare Pünktlichkeitsquote")
    return f.svg()


def f_baum():
    f = Fig(104, "Häufigkeitsbaum: Von 10.000 Betriebstagen haben 300 eine Störung, davon 285 mit Alarm. Von 9.700 Tagen ohne Störung haben 776 einen Fehlalarm. Von 1.061 Alarmen sind 285 echt.")
    def box(x, y, w, h, a, b, fill="#fff", stroke=LINIE, fa=None, fb=None, bold=True):
        f.rect(x, y, w, h, fill, stroke, 0.6, rx=1.5)
        f.text(x + w / 2, y + 8.3, a, "middle", "f", fa)
        f.text(x + w / 2, y + 16.3, b, "middle", "", fb or (fa if fa else "#5A6475"))
    box(48, 2, 84, 19, "10.000", "Betriebstage")
    box(4, 31, 80, 19, "300", "mit Störung (3 %)")
    box(96, 31, 80, 19, "9.700", "ohne Störung (97 %)")
    for x1, x2 in ((75, 45), (105, 135)):
        f.line(x1, 21, x2, 31, GRAU, 0.6)
    xs = [1, 46, 91, 136]
    lab = [("285", "Alarm"), ("15", "kein Alarm"), ("776", "Alarm"), ("8.924", "kein Alarm")]
    for i, (x, (a, b)) in enumerate(zip(xs, lab)):
        if i == 0: box(x, 64, 43, 19, a, b, NAVY, NAVY, "#fff", "#fff")
        elif i == 2: box(x, 64, 43, 19, a, b, SANDHELL, "#C9A46A", INK, INK)
        else: box(x, 64, 43, 19, a, b)
    for xa, xb in ((35, 22.5), (55, 67.5), (125, 112.5), (145, 157.5)):
        f.line(xa, 50, xb, 64, GRAU, 0.6)
    f.text(24, 60, "95 %", "end", "g"); f.text(66, 60, "5 %", "start", "g")
    f.text(114, 60, "8 %", "end", "g"); f.text(156, 60, "92 %", "start", "g")
    f.text(90, 93, "1.061 Alarme, davon 285 echt:", "middle", "")
    f.text(90, 101.5, "285 ÷ 1.061 = 26,9 %", "middle", "f")
    return f.svg()


def f_posterior():
    f = Fig(104, "Prior um 8 Minuten, Likelihood mit Spitze bei 6 Minuten und Posterior um 6,4 Minuten mit dem 95-Prozent-Glaubwürdigkeitsintervall von 4,6 bis 8,2 Minuten.")
    sx = skala(0, 14, 10, 172); sy = skala(0, 0.46, 70, 9)
    pm, ps = 6.4, sqrt(0.8)
    lo, hi = st.norm.ppf([.025, .975], pm, ps)
    xs = np.linspace(lo, hi, 60)
    f.path([(sx(lo), sy(0))] + [(sx(x), sy(st.norm.pdf(x, pm, ps))) for x in xs] + [(sx(hi), sy(0))], NAVY, 0, NAVY, op=0.18, close=True)
    f.path(glocke(sx, sy, 8, 2, 0, 14, 120), GRAU, 1.1, dash="1.2 1.6")
    f.path(glocke(sx, sy, 6, 1, 0, 14, 160), TEAL, 1.1, dash="3.5 1.8")
    f.path(glocke(sx, sy, pm, ps, 0, 14, 160), NAVY, 1.4)
    f.text(sx(4.55), 16, "Likelihood", "end", "f", "#2F6F70"); f.text(sx(4.55), 24.3, "Spitze 6, SD 1", "end", "g")
    f.text(sx(7.75), 13, "Posterior", "start", "f", NAVY); f.text(sx(7.75), 21.3, "Mitte 6,4, SD 0,9", "start", "g")
    f.text(sx(10.3), 43, "Prior", "start", "f", "#5A6475"); f.text(sx(10.3), 51.3, "Mitte 8, SD 2", "start", "g")
    achse_x(f, sx, 70, [0, 2, 4, 6, 8, 10, 12, 14], lambda v: de(v, 0))
    f.line(sx(lo), 89, sx(hi), 89, NAVY, 2.2, cap="round")
    f.text(sx(hi) + 4, 91.7, "95 %: 4,6 bis 8,2", "start", "f")
    f.text(91, 101, "durchschnittliche Einsparung θ in Minuten", "middle", "g")
    return f.svg()


def f_vorhersage():
    f = Fig(97, "Der Posterior für den Durchschnitt ist schmal, die Vorhersage für eine einzelne Fahrt ist breit: 4,6 bis 8,2 gegen 1,7 bis 11,1 Minuten.")
    sx = skala(-2, 15, 10, 172); sy = skala(0, 0.46, 58, 8)
    pm, ps = 6.4, sqrt(0.8); vs = sqrt(0.8 + 5.0)
    pts = glocke(sx, sy, pm, ps, -2, 15, 160)
    f.path([(sx(-2), sy(0))] + pts + [(sx(15), sy(0))], NAVY, 0, NAVY, op=0.18, close=True)
    f.path(pts, NAVY, 1.3)
    f.path(glocke(sx, sy, pm, vs, -2, 15, 160), CORAL, 1.3)
    f.text(sx(8.1), 14, "Posterior:", "start", "f", NAVY); f.text(sx(8.1), 22.3, "Durchschnitt θ", "start", "f", NAVY)
    f.text(sx(3.7), 28, "Vorhersage:", "end", "f", "#B04A30"); f.text(sx(3.7), 36.3, "eine Fahrt ỹ", "end", "f", "#B04A30")
    achse_x(f, sx, 58, [-2, 0, 2, 4, 6, 8, 10, 12, 14], lambda v: de(v, 0))
    f.line(sx(4.65), 74, sx(8.15), 74, NAVY, 2.2, cap="round"); f.text(sx(8.15) + 4, 76.7, "θ: 4,6 bis 8,2", "start", "f")
    f.line(sx(1.7), 84, sx(11.1), 84, CORAL, 2.2, cap="round"); f.text(sx(6.4), 94, "ỹ: 1,7 bis 11,1", "middle", "f")
    return f.svg()


def f_mcmc():
    np.random.seed(42)
    S = 5000; orte = np.zeros(S); hier = 0.0
    hl = lambda t: -0.5 * ((t - 6.4) / sqrt(0.8)) ** 2
    for i in range(S):
        v = hier + np.random.normal(0, 2.0)
        if np.random.uniform(0, 1) < np.exp(hl(v) - hl(hier)): hier = v
        orte[i] = hier
    f = Fig(88, "Links der Weg der ersten 100 Schritte eines Zufallsspaziergangs, der bei 0 beginnt und nach wenigen Schritten um 6 schwankt. Rechts das Histogramm von 5.000 Schritten, das der exakten Posterior-Kurve folgt.")
    sy = skala(0, 10, 68, 12); sx = skala(0, 100, 18, 112)
    for t in (0, 2, 4, 6, 8, 10):
        f.line(18, sy(t), 174, sy(t), LINIE, 0.35); f.text(14, sy(t) + 2.7, str(t), "end", "g")
    pts = [(sx(0), sy(0))]
    for i in range(100):
        pts.append((sx(i + 1), pts[-1][1])); pts.append((sx(i + 1), sy(min(max(orte[i], 0), 10))))
    f.path(pts, NAVY, 0.8)
    f.text(18, 8, "Weg: 100 Schritte", "start", "f")
    f.text(174, 8, "5.000 Schritte", "end", "f")
    achse_x(f, sx, 68, [0, 25, 50, 75, 100], lambda v: de(v, 0), "Schritt")
    # Histogramm quer
    kl = np.arange(0, 10.01, 0.5); h, _ = np.histogram(orte, kl, density=True)
    sh = skala(0, 0.5, 122, 174)
    for a, v in zip(kl[:-1], h):
        f.rect(122, sy(a + 0.5), sh(v) - 122, sy(a) - sy(a + 0.5) - 0.3, TEAL, op=0.55)
    ys = np.linspace(0, 10, 120)
    f.path([(sh(st.norm.pdf(y, 6.4, sqrt(0.8))), sy(y)) for y in ys], NAVY, 1.1)
    f.line(122, 12, 122, 68, GRAU, 0.5)
    f.text(148, 77, "besuchte Orte", "middle", "g"); f.text(148, 85.5, "Linie: exakt", "middle", "g")
    print("  MCMC 5000: Mitte %.2f SD %.2f; nach 6 Schritten %.1f; 200: %.2f %.2f" % (orte.mean(), orte.std(), orte[5], orte[:200].mean(), orte[:200].std()))
    return f.svg()


# ====================================================================== Querblatt
def f_faelle():
    f = Fig(112, "Vier Fälle, wie ein Intervall zur Null und zur Relevanzschwelle liegen kann: ganz über der Schwelle, über die Schwelle reichend, ganz zwischen Null und Schwelle, sehr breit.")
    sx = skala(-2, 7, 30, 172)
    f.text(sx(0) + 2.2, 8.5, "kein Effekt: 0", "end", "g")
    f.text(172, 8.5, "Schema: Effekt mit Intervall", "end", "g")
    rows = [("A", "ganz über der Schwelle", 2.6, 5.6, 4.1), ("B", "reicht unter die Schwelle", 0.3, 5.1, 2.7),
            ("C", "über 0, ganz unter der Schwelle", 0.25, 1.05, 0.65), ("D", "sehr breit, schließt 0 ein", -1.6, 6.4, 2.4)]
    for i, (k, t, lo, hi, m) in enumerate(rows):
        y = 23 + i * 19.5
        f.rect(sx(-2), y + 3, sx(2) - sx(-2), 9, SANDHELL)   # getönt: unter der Relevanzschwelle
        f.line(sx(0), y + 3, sx(0), y + 12, INK, 0.5, "1.5 1.5"); f.line(sx(2), y + 3, sx(2), y + 12, "#8A6A3A", 0.8)
        f.circ(13, y + 4.5, 5, NAVY); f.text(13, y + 7.3, k, "middle", "f", "#fff")
        f.text(24, y, t, "start", "f")
        ki(f, sx, y + 7.5, lo, hi, m)
    f.line(sx(-2), 92, 172, 92, GRAU, 0.5)
    f.line(sx(0), 92, sx(0), 94, GRAU, 0.5); f.line(sx(2), 92, sx(2), 94, "#8A6A3A", 0.8)
    f.text(sx(2), 101, "Relevanzschwelle:", "middle", "f", "#8A6A3A")
    f.text(sx(2), 109.5, "kleinster Effekt, der zählt", "middle", "g")
    f.text(172, 101, "Effekt", "end", "g")
    return f.svg()


FIGS = {k[2:]: v for k, v in globals().items() if k.startswith("f_") and callable(v)}

# ====================================================================== Seitenrahmen
FUSS = "Beyond p-values · HMU Erfurt · gefördert durch die VolkswagenStiftung · Texte und Abbildungen CC BY 4.0 · Stand Dezember 2026"

BLAETTER = {
    "workshop-01-beyond-significance": dict(
        cls="ws01", nr="Workshop 01", titel="Beyond Significance", unter="Effekte verstehen statt p-Werte ablesen",
        adr="https://hannesdiemerling.github.io/Beyond_Significance", zurueck="Zurück zum Workshop",
        seiten=["Begriffe und Regeln", "Anwenden und berichten"]),
    "workshop-02-repraesentativitaet-stichprobengroesse": dict(
        cls="ws02", nr="Workshop 02", titel="Repräsentativität &amp; Stichprobengröße", unter="Wie verlässlich verallgemeinert deine Studie?",
        adr="https://hannesdiemerling.github.io/True_Reliability", zurueck="Zurück zum Workshop",
        seiten=["Begriffe und Regeln", "Planen, prüfen, berichten"]),
    "workshop-03-denke-bayesianisch": dict(
        cls="ws03", nr="Workshop 03", titel="Denke Bayesianisch", unter="Bayesianische Intuition aufbauen",
        adr="https://hannesdiemerling.github.io/Thinking_Bayesian", zurueck="Zurück zum Workshop",
        seiten=["Vom Vorwissen zum Posterior", "Vorhersagen, rechnen, berichten"]),
    "ergebnisse-berichten": dict(
        cls="quer", nr="Alle drei Workshops", titel="Ergebnisse berichten", unter="Effekt, Unsicherheit, Bedeutung",
        adr="https://hannesdiemerling.github.io/Frequent-Reformation/workshops/", zurueck="Zu den Workshops",
        seiten=["Satzbausteine und Checkliste"]),
}

KOPF = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
{extra}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Spickzettel {nr_t}: {titel_t} · Beyond p-values</title>
<meta name="description" content="Druckbarer Spickzettel (A4 quer) von Beyond p-values: {titel_t}. {unter}.">
<link rel="icon" href="{icon}">
<link rel="stylesheet" href="spickzettel.css">
</head>
<body class="{cls}{bodyextra}">
"""

LEISTE = """<nav class="leiste" aria-label="Spickzettel">
  <img src="{logo}" alt="">
  <span class="wo">Spickzettel <span>· {nr} · {titel}</span></span>
  <a class="haupt" href="{name}.pdf" download>PDF herunterladen</a>
  <a href="{adr}">{zurueck}</a>
</nav>
"""

SEITE = """<section class="blatt" aria-label="Seite {i} von {n}">
<header class="kopf">
  <img src="{logo}" alt="Beyond p-values">
  <div class="titel">
    <div class="eyebrow">Beyond p-values · Spickzettel · {nr}</div>
    <h1>{titel} <small>· {unter}</small></h1>
  </div>
  <div class="seite"><b>{seitentitel}</b>{seitenzahl}</div>
</header>
<div class="spalten">
{inhalt}
</div>
<footer class="fuss"><span>{fuss}</span><span class="adr">{adr}</span></footer>
</section>
"""

PRUEFSKRIPT = """<script>
window.addEventListener('load', function () { document.fonts.ready.then(function () {
  var out = [], mm = 96 / 25.4;
  document.querySelectorAll('.blatt').forEach(function (b, bi) {
    var sp = b.querySelector('.spalten'), r = sp.getBoundingClientRect();
    out.push('Blatt ' + (bi + 1) + ': Spaltenhoehe ' + (r.height / mm).toFixed(1) + ' mm; Blatt scrollH-clientH ' + (b.scrollHeight - b.clientHeight));
    var cols = [];
    sp.querySelectorAll(':scope > .sp').forEach(function (s) { if (s.querySelector(':scope > .reihe')) { s.querySelectorAll(':scope > .reihe > .sp').forEach(function (x) { cols.push(x); }); } else cols.push(s); });
    cols.forEach(function (s, si) {
      var kids = s.children, used = 0, n = 0;
      for (var i = 0; i < kids.length; i++) { var k = kids[i]; var inner = 0;
        for (var j = 0; j < k.children.length; j++) { var c = k.children[j].getBoundingClientRect(); inner = Math.max(inner, c.bottom); }
        used = Math.max(used, inner); n++; }
      var bottom = r.bottom;
      out.push('  Spalte ' + (si + 1) + ': frei ' + ((bottom - used) / mm - 1.7).toFixed(1) + ' mm (' + n + ' Bloecke)');
    });
    var kl = 0; b.querySelectorAll('*').forEach(function (e) { if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline' && !e.closest('svg')) kl++; });
    out.push('  Elemente mit Ueberbreite: ' + kl);
  });
  var p = document.createElement('pre'); p.id = 'chk'; p.textContent = out.join('\\n'); document.body.appendChild(p);
}); });
</script>
"""


def baue(name, meta):
    src = (HIER / "src" / f"{name}.html").read_text(encoding="utf-8")
    def ersetze(m):
        return FIGS[m.group(1)]()
    src = re.sub(r"(\d) %", lambda m: m.group(1) + "&nbsp;%", src)
    src = re.sub(r"([pd]) (=|&lt;) (\d)", lambda m: m.group(1) + "&nbsp;" + m.group(2) + "&nbsp;" + m.group(3), src)
    src = re.sub(r"(?<![\w>-])(p-Hacking|p-Werte?s?|95-%-[A-Za-zÄÖÜäöüß]+)", lambda m: '<span class="nw">' + m.group(1) + "</span>", src)
    src = re.sub(r"\{\{fig:(\w+)\}\}", ersetze, src)
    teile = [t.strip() for t in src.split("<!--SEITE-->") if t.strip()]
    n = len(teile)
    assert n == len(meta["seiten"]), (name, n)
    nr_t = meta["nr"]; titel_t = html.unescape(meta["titel"])
    seiten = []
    for i, (inh, st_) in enumerate(zip(teile, meta["seiten"]), 1):
        zahl = f"Seite {i} von {n}" if n > 1 else "eine Seite"
        seiten.append(SEITE.format(i=i, n=n, nr=meta["nr"], titel=meta["titel"], unter=meta["unter"], seitentitel=st_,
                                   seitenzahl=zahl, inhalt=inh, fuss=FUSS, logo=LOGO, adr=meta["adr"].replace("https://", "")))
    kopf = KOPF.format(nr_t=nr_t, titel_t=html.escape(titel_t), unter=meta["unter"], cls=meta["cls"], extra="", bodyextra="", icon=ICON)
    leiste = LEISTE.format(logo=LOGO, nr=meta["nr"], titel=meta["titel"], name=name, adr=meta["adr"], zurueck=meta["zurueck"])
    ganz = kopf + leiste + "<main>\n" + "\n".join(seiten) + "</main>\n</body>\n</html>\n"
    assert "\u2014" not in ganz, "Gedankenstrich in " + name
    (ZIEL / f"{name}.html").write_text(ganz, encoding="utf-8", newline="\n")
    print("gebaut:", name, n, "Seite(n)")
    if PRUEF is None:
        return
    # Prüfvarianten: je Seite eine Datei, Blatt ohne Leiste und ohne Rand, plus Messskript
    base = f'<base href="{ZIEL.as_uri()}/">\n<style>.leiste{{display:none}} .blatt{{margin:0!important;zoom:1!important;box-shadow:none}} #chk{{display:none}} body{{background:#fff}}</style>\n'
    for i, s in enumerate(seiten, 1):
        (PRUEF / f"{name}-s{i}.html").write_text(KOPF.format(nr_t=nr_t, titel_t=titel_t, unter=meta["unter"], cls=meta["cls"], extra=base, bodyextra="", icon=ICON) + s + PRUEFSKRIPT + "</body></html>", encoding="utf-8")


PRUEF = None

if __name__ == "__main__":
    args = sys.argv[1:]
    if "--pruef" in args:
        i = args.index("--pruef")
        PRUEF = pathlib.Path(args[i + 1]).resolve()
        PRUEF.mkdir(parents=True, exist_ok=True)
        del args[i:i + 2]
    teil = args[0] if args else ""
    for name, meta in BLAETTER.items():
        if teil in name:
            baue(name, meta)
