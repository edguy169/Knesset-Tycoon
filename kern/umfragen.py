"""Block F, Umfragen mit Befragten, Preisstufen, Topf der Computerparteien und Bauchgefühl (Doc v336, Umfragen).
Ü: Regionalumfragen liefern die Wahlabsicht im Milieu der Region aus dem landesweiten Modell mit dem Fehler der Region,
die Zustimmung zu einem Gesetz ist aus der Lage seiner Stufe in der Spanne des Milieus genähert."""
import math, sys
from . import waehler as W, modell as MM, finanzen as FI, spieler as SP

PREIS = {500: 25000.0, 1000: 40000.0, 2000: 70000.0, 5000: 150000.0, 10000: 270000.0}   # 75 größere Umfragen

def fehler(a, n): return 1.4 * math.sqrt(max(a * (1 - a), 1e-6) / n)
# 306 (Eichrunde 1.2, Ziel 10) Landesweite Umfragen zur Wahlabsicht gewichten nach der letzten Wahl. Wer schon einmal Likud gewählt hat, ist im Anteil
# bekannt, offen ist nur, wer seitdem wechselt. Der Fehler von einer Umfrage zur nächsten ist deshalb kleiner als bei einer reinen Stichprobe (S,
# 0,5 statt 1,4 mal). Vorher schwankte eine Liste mit 30 Sitzen allein durch den Messfehler um 4 bis 5 Sitze, echte Reihen um 1 bis 2.
# Der gemeinsame Fehler aller Institute bis zur Wahl bleibt, wie er war
MESS_LAND = float(__import__("os").environ.get("KT_MESS_LAND", "0.5"))
def fehler_land(a, n): return MESS_LAND * math.sqrt(max(a * (1 - a), 0.0) / n)

def _mess(s, a, n, f=None): return min(1.0, max(0.0, a + s.zufall.gauss(0, (f or fehler)(a, n))))

def neu(s):
    s.topf = {}; s.eigene_umfragen = {}

def _topf(s, p):
    jahr = s.datum.year
    t = s.topf.get(p)
    if not t or t["jahr"] != jahr:
        f = FI._konto(p, s)
        grenze = FI.grenze_einheiten(round(FI.partei_sitze(s).get(p, 0)), f.get("neu", False)) * s.fin_einheit
        wahljahr = s.termine.get("knesset") and s.termine["knesset"].year == jahr
        t = s.topf[p] = dict(jahr=jahr, rest=0.005 * grenze * (2 if wahljahr else 1))
    return t

def _kaufen(s, p, n, rang1_rest=0):
    """Reicht der Rest des Topfs für diese Umfrage und alle Umfragen aus Rang 1 bis zum Jahresende, wird gekauft."""
    t = _topf(s, p); f = FI._konto(p, s)
    preis = PREIS[n] * s.preis
    if f["konto"] <= 0 or t["rest"] < preis + rang1_rest * PREIS[1000] * s.preis: return False
    t["rest"] -= preis; f["konto"] -= preis; FI.buchen(s, f, "umfragen", -preis)
    return True

def _anteile_milieu():
    R = W.M.R; out = {}
    for m in W.MIL:
        tot = None; ge = 0.0
        for g, (mm, a) in enumerate(MM.GRUPPEN):
            if mm != m: continue
            x = W.M.D["anteile"][m][a] * W.M.D["beteiligung"][m][a]
            v = x * R["share_L"][g]
            tot = v if tot is None else tot + v; ge += x
        s_ = tot.sum() if tot is not None else 0
        out[m] = ({L: float(x / s_) for L, x in zip(MM.LN, tot)} if s_ else {}, ge)   # neue Listen ohne Modelllauf noch ohne Anteil
    return out

def woche(s):
    """Umfragen der Computerparteien nach Rang und Topf."""
    if not getattr(s, "umfrage_anteile", None): return
    rest_monate = max(0, 12 - s.datum.month)
    monatlich = s.datum.toordinal() % 28 < 7
    stichtag = getattr(s, "wk", None) and (s.wk["wahltag"] - s.datum).days // 7 == 13
    wahlkampf = bool(getattr(s, "wk", None))
    mil = None
    for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items():
        p = ps[0]
        if SP.ist(p): continue   # der Spieler bestellt selbst (bestellen)
        arch = s.eigene_umfragen.setdefault(p, [])
        if monatlich and _kaufen(s, p, 1000, rest_monate): arch.append((s.datum, "Wahlabsicht", _erg_wahlabsicht(s, 1000)))
        if stichtag:   # v338 (Abweichung 44) Rang 2 am Stichtag, im Wahlkampf alle 4 Wochen läuft Rang 3
            ziele = MM.ZIELMILIEUS.get(p) or []
            if not ziele: continue
            m = max(ziele, key=lambda z: sum(R["wb"] * R["anteile"][z] for R in W.M.D["regionen"].values()))
            n = 2000 if _kaufen(s, p, 2000, rest_monate) else (1000 if _kaufen(s, p, 1000, rest_monate) else 0)
            if n:
                if mil is None: mil = _anteile_milieu()
                arch.append((s.datum, "Milieu " + m, _erg_milieu(s, mil[m], n)))

def _erg_wahlabsicht(s, n):
    return {x: _mess(s, a, n, fehler_land) for x, a in (getattr(s, "umfrage_gemessen", None) or s.umfrage_echt).items()}
def _erg_milieu(s, wahr, n):
    wa, bet = wahr
    return dict(wahlabsicht={x: _mess(s, a, n) for x, a in wa.items()}, beteiligung=_mess(s, bet, n))

_GETRENNT = [None]
def getrennt(s):
    """Anteile bei getrenntem Antritt zum Ansehen, landesweit und im heutigen Zuschnitt. Rechnet am laufenden Modell und legt danach alles zurück,
    damit Nachsehen und eigene Umfragen das Spiel nicht verändern. Einmal je Woche gerechnet."""
    from . import listenereignis as LE
    from .aktionen import merken
    li = getattr(s, "listen", None) or W._START_LISTEN; k = (id(s), s.datum, repr(sorted(li.items())), len(s.chronik))
    if _GETRENNT[0] and _GETRENNT[0][0] == k: return _GETRENNT[0][1]
    st = merken.Stand(s); z = s.zufall.getstate()
    try:
        va = dict(LE.partei_anteile(s)); jetzt, _ = W.anteile_land(asc=W.setze_listen({L: list(ps) for L, ps in li.items()})); r = (va, {L: float(x) for L, x in jetzt.items()})
    finally: st.zurueck(); s.zufall.setstate(z)
    _GETRENNT[0] = (k, r); return r
def _aufgestellt(s, region, aufstellung, werte):
    """110 Dieselbe Frage mit jeder Partei einzeln oder mit den Listen vor Ort. Landesweit rechnet das Wählermodell mit getrennten Listen, in einer
    Region teilt sich jede Liste nach der Stärke ihrer Parteien auf."""
    from . import kommunal as KM
    va, jetzt = getrennt(s)
    if aufstellung == "kommunal":
        roh = KM._stimmen(region, s=s); t = sum(roh.values()) or 1.0; aus = {}
        im = {p: tuple(L) for L in (getattr(s, "kommunal_listen", None) or {}).get(region) or [] for p in L}
        for p, x in roh.items(): k = "+".join(im.get(p, (p,))); aus[k] = aus.get(k, 0.0) + x / t
        return aus
    if region is None:
        # Nach einer Wahl steht die Umfrage ein paar Wochen still, das Modell rechnet schon weiter. Beide Fragen sollen am selben Tag zusammenpassen,
        # deshalb zählt der Stand der Umfrage je Liste und aus dem Modell nur, was die Aufstellung ändert
        li = getattr(s, "listen", None) or W._START_LISTEN; um = getattr(s, "umfrage_echt", None) or {}
        fa = {p: um[L] / jetzt[L] for L, ps in li.items() if um.get(L) and jetzt.get(L) for p in ps}
        aus = {p: x * fa.get(p, 1.0) for p, x in va.items() if x > 0}; t = sum(aus.values()) or 1.0; return {p: x / t for p, x in aus.items()}
    aus = {}; li = getattr(s, "listen", None) or W._START_LISTEN
    for L, a in werte.items():
        ps = li.get(L, [L]); t = sum(va.get(p, 0) for p in ps)
        for p in ps: aus[p] = aus.get(p, 0.0) + (a * va.get(p, 0) / t if t > 0 else a / len(ps))
    return aus
def bestellen(s, p, stufe, n, milieu=None, region=None, gesetz=None, aufstellung="listen"):
    """Umfrage eines Spielers mit denselben Messfehlern wie beim Computer. Ergebnis im Archiv der Partei. Regional gelten wie beim Computer
    die Werte des Milieus im Land mit dem Fehler der Region (Ü)."""
    ort = f"Region {region} " if region else ""
    if stufe == "wahlabsicht":
        zusatz = {"einzeln": " Einzeln", "kommunal": " Kommunal"}.get(aufstellung, "")
        if region is None and zusatz: e = (s.datum, "Wahlabsicht" + zusatz, {x: _mess(s, a, n, fehler_land) for x, a in _aufgestellt(s, None, aufstellung, None).items()})
        elif region is None: e = (s.datum, "Wahlabsicht", _erg_wahlabsicht(s, n))
        else:
            mil = _anteile_milieu(); R = W.M.D["regionen"][region]; sum_ = {}
            for m, (wa, bet) in mil.items():
                for L, a in wa.items(): sum_[L] = sum_.get(L, 0.0) + a * bet * R["anteile"][m]
            t = sum(sum_.values()) or 1.0; sum_ = {L: a / t for L, a in sum_.items()}
            if zusatz: sum_ = _aufgestellt(s, region, aufstellung, sum_)
            e = (s.datum, ort + "Wahlabsicht" + zusatz, {L: _mess(s, a, n) for L, a in sum_.items()})
    elif stufe == "gesetz": e = (s.datum, f"Gesetz {gesetz}", {m: _mess(s, zustimmung(gesetz, m), n) for m in W.MIL})
    else:
        x = _erg_milieu(s, _anteile_milieu()[milieu], n)
        if stufe == "detail":
            an = W.M.D["anteile"][milieu]; x.update(anteile={a: _mess(s, v, n) for a, v in an.items()}, empoerung=max(0.0, s.empoerung[milieu] + s.zufall.gauss(0, 100 * fehler(0.5, n))),
                verdruss=max(0.0, s.verdruss[milieu] + s.zufall.gauss(0, 100 * fehler(0.5, n))), spannen={a: [round(v + s.zufall.gauss(0, 100 * fehler(0.5, n))) for v in sp[:2]] for a, sp in W.M.D["spannen"][milieu].items()},
                gewichte=dict(W.M.D["gewichte"][milieu]), **_mehr(s, milieu, n))
        e = (s.datum, ort + "Milieu " + milieu + (" Detail" if stufe == "detail" else ""), x)
    ar = s.eigene_umfragen.setdefault(p, []); s.__dict__.setdefault("umfrage_befragte", {}).setdefault(p, {})[len(ar)] = n; ar.append(e); return e

LEBENSLAGEN = ("an", "se", "al", "re", "st", "el", "so")
def _mehr(s, m, n):
    """Was das Doc für die Umfrage im Detail noch nennt, Laune je Anteil, Zufriedenheit der Lebenslagen (gelten im ganzen Land), wichtigste
    Themen und der Multiplikator fürs Internet. Bild der Parteien und Kandidaten fehlt noch."""
    from . import milieus as MI, wahlkampf as WK, themen as TH
    def f(x): return x + s.zufall.gauss(0, 100 * fehler(0.5, n))
    L = MI.laune(s); ll = getattr(s, "ll", None) or {}
    return dict(laune={a: f(L[(m, a)]) for a in MI.ANT if (m, a) in L}, lebenslagen={k: max(0.0, min(100.0, f(ll[k]))) for k in LEBENSLAGEN if k in ll},
                themen=[[t[0], TH.haltung_milieu(m, t[0])] for t in sorted(getattr(s, "themen", None) or [], key=lambda t: -TH.gewicht_milieu(m, t[0]) * TH.lage_gewicht(s).get(t[0], 1.0)) if TH.gewicht_milieu(m, t[0]) >= 0.05 and TH.haltung_milieu(m, t[0])],   # 453 nur, was dem Milieu wichtig ist
                internet=WK.INTERNET[m], fluegel=_fluegel(s, m, n))
def _fluegel(s, m, n):
    """453 Anteile der Flügel eines Milieus mit Messfehler, Milieus ohne eigene Flügel haben keine."""
    FL = (W.M.D.get("fluegel") or {}).get(m) or []; st = (getattr(s, "fl_stand", None) or {}).get(m) or [f["anteil"] for f in FL]
    if len(FL) < 2: return []
    x = [_mess(s, a, n) for a in st]; t = sum(x) or 1.0
    return [[f["name"], a / t] for f, a in zip(FL, x)]

def letzte(s, p, art="Wahlabsicht"):
    for d, a, x in reversed(s.eigene_umfragen.get(p, [])):
        if a == art: return d, x
    return None

def bauchgefuehl(s, p, g, m):
    """Zustimmung eines Milieus zu einem Gesetz in seiner heutigen Stufe, bei Zielmilieus mit dem Fehler von 1.000 Befragten,
    sonst von 250 (S). Genähert über die Lage der Stufe in der Spanne des Milieus (Ü)."""
    A = sys.modules["abgeleitet"]
    if g not in A.G or not A.G[g]["achsen"]: return 0.5
    return _mess(s, zustimmung(g, m), 1000 if m in (MM.ZIELMILIEUS.get(p) or []) else 250)

def zustimmung(g, m):
    """Wahre Zustimmung eines Milieus zum heutigen Stand eines Gesetzes, genähert über die Lage in seiner Spanne (Ü)."""
    A = sys.modules["abgeleitet"]
    if not A.G[g]["achsen"]: return 0.5
    a, e = next(iter(A.G[g]["achsen"].items()))
    wert = e["start"] if e["betrag"] else e["opts"][e["start"]][1]
    lo, hi = W.M.D["spannen"][m][a][:2]
    mitte, breite = (lo + hi) / 2, max(10.0, (hi - lo) / 2)
    return max(0.0, min(1.0, 0.5 + 0.5 * (1 - abs(wert - mitte) / breite)))

# ---- v338 (Lücke 44) Rang 2 vor Entscheidungen, Rang 3 Region im Wahlkampf, Rang 4 Gesetz ----
def vor_entscheidung(s, p):
    """Rang 2 vor jeder Entscheidung, die auf Umfragen beruht, wenn die letzte Milieu-Umfrage älter als 8 Wochen ist."""
    import datetime
    if SP.ist(p): return
    arch = s.eigene_umfragen.setdefault(p, [])
    letzte_m = max((d for d, a, x in arch if a.startswith("Milieu")), default=None)
    if letzte_m and (s.datum - letzte_m).days < 56: return
    ziele = MM.ZIELMILIEUS.get(p) or []
    if not ziele or not getattr(s, "umfrage_anteile", None): return
    m = max(ziele, key=lambda z: sum(R["wb"] * R["anteile"][z] for R in W.M.D["regionen"].values()))
    rm = max(0, 12 - s.datum.month)   # v338 (Abweichung 44) mit Rücklage für Rang 1 bis zum Jahresende
    n = 2000 if _kaufen(s, p, 2000, rm) else (1000 if _kaufen(s, p, 1000, rm) else 0)
    if not n: return
    arch.append((s.datum, "Milieu " + m, _erg_milieu(s, _anteile_milieu()[m], n)))

def region_wahlkampf(s):
    """Rang 3 in der Wahlkampffrist alle 4 Wochen, Milieu in der Region mit dem meisten Wahlkampfgeld (Ü landesweite Werte des Milieus)."""
    wk = getattr(s, "wk", None)
    if not wk or s.datum.toordinal() % 28 >= 7: return
    mil = None
    for L, d in wk["listen"].items():
        p = d["ps"][0]; Wd = wk["w"].get(L) or {}
        if SP.ist(p): continue
        feld = Wd.get("feld", {})
        if not feld: continue
        (r, m), _ = max(feld.items(), key=lambda kv: kv[1])
        if r == "*" or m not in W.MIL: continue
        # v338 (Abweichung 44) Detail mit 1.000 in der Region, wenn der Topf reicht, sonst einfach mit 500, Rücklage für Rang 1
        rm = max(0, 12 - s.datum.month)
        n = 1000 if _kaufen(s, p, 1000, rm) else (500 if _kaufen(s, p, 500, rm) else 0)
        if not n: continue
        if mil is None: mil = _anteile_milieu()
        s.eigene_umfragen.setdefault(p, []).append((s.datum, f"Region {r} Milieu {m}" + (" Detail" if n == 1000 else ""), _erg_milieu(s, mil[m], n)))

def gesetz_umfrage(s, p, g):
    """Rang 4 bevor die Partei ein eigenes Gesetz einbringt, das eine Kernachse oder ein Kerninteresse eines Milieus trifft, aus dem
    mindestens 10 % ihrer Wähler kommen, das aber nicht ihr Zielmilieu ist, wenn das Bauchgefühl dort knapp ist (0,4 bis 0,6, S)."""
    A = sys.modules["abgeleitet"]
    if g not in A.G or SP.ist(p): return
    ziele = MM.ZIELMILIEUS.get(p) or []
    L = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if p in ps), None)
    vert = (getattr(s, "wahl_milieu", {}) or {}).get(L, {}); tot = sum(vert.values()) or 1
    ax = next(iter(A.G[g]["achsen"]), None)
    for m in W.MIL:
        if m in ziele or vert.get(m, 0) / tot < 0.10: continue
        trifft = (g in A.KI_MIL and m in A.KI_MIL[g][0]) or (ax and W.M.D["gewichte"][m].get(ax, 0) >= 30)
        if not trifft: continue
        b = bauchgefuehl(s, p, g, m)
        if 0.4 <= b <= 0.6 and _kaufen(s, p, 1000, max(0, 12 - s.datum.month)):   # v338 (Abweichung 44) Rücklage für Rang 1
            s.eigene_umfragen.setdefault(p, []).append((s.datum, f"Gesetz {g} Milieu {m}", _mess(s, b, 1000)))
