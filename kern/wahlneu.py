"""Wahlmodell 1.2 (Doc Wahlmodell Vorschlag v7, Regeln von Pascal vom 31. Dezember 2026). Gerechnet wird je Zelle aus Milieu, Anteil
und Flügel.

1. Ideologie sortiert vor, die Zielmilieus der Partei geben in derselben Runde Bonus oder Abzug nach dem Verhältnis. Nie eine Sperre.
2. Parteiidentifikation gibt das Grundgewicht. Bei Personenparteien ist sie die Bindung an den Chef.
3. Beliebte Politiker kommen eigenständig dazu, das Thema und die Zufriedenheit mit der Partei verändern das Gewicht.
4. Die Stimmen verteilen sich im Verhältnis der Gewichte.
Vor der Wahl drei Söge nebeneinander (Ministerpräsident, Flügel und Milieu, Hürde) und die Rettung an der Hürde. Pragmatische folgen
den Sögen am meisten, Kompromisslose am wenigsten, bei der Rettung umgekehrt.

Die Stärken (S) sind am 31. Dezember 2026 so gesucht, dass das Modell die Wahl 2015 und wer wen wählt möglichst ohne Ausgangswerte trifft
(uebergabe/eich12/suche.py). Wie sie über die Jahre wirken, zeigt die Eichrunde. Messschalter KT_AUS=wahlmodell_neu rechnet wie bis 1.1."""
import json, math, os, random, sys
import numpy as np

AN = "wahlmodell_neu" not in (os.environ.get("KT_AUS") or "").split(",")
WERT = dict(
    sd=15.5,                                   # Weichheit der Grenzen in Punkten
    haupt=1.5, neben=1.25,                     # eigenes Milieu als Haupt- oder Nebenmilieu der Partei
    basis=4.9,                                 # Grundgewicht ohne Bindung und ohne bekannte Köpfe
    chef=0.42, chef_person=0.95, leute=0.4,     # je Punkt Beliebtheit über 30 mal Bekanntheit
    fremde_koepfe=0.6,                         # wie stark eine feste, zufriedene Bindung fremde Köpfe entwertet, 0 aus
    vertreten=1.0, weit=20.0,                  # Milieu ohne Partei, Zuschlag aufs Gewicht und Punkte Toleranz bei der Ideologie
    laune=1.0,                                 # Zufriedenheit, Wahlkampf, Thema und Ausgangswert als Hochzahl
    neu=15.0, neu_fremd=0.5, neu_unmut=0.6,    # Neuheitsbonus einer neuen Partei als Faktor, Teil außerhalb ihrer Zielmilieus, Unzufriedenheit, ab der niemand mehr fest gebunden ist
    # 307 (Eichrunde 1.2, Ziel 3) wie stark der Abstand auch innerhalb der Schmerzgrenze zählt. Ohne ihn war jede Partei innerhalb der Grenze gleich
    # gut, ein Schwenk um 20 Punkte bei Nation und Sicherheit bewegte 7 % der Wähler einer Partei, ein um 15 Punkte beliebterer Chef 10 %. Mit 2
    # sind es 15 % gegen 8 bis 10 %, und die Wahl 2015 passt ohne Ausgangswerte fast gleich gut (Kulanu und Likud besser)
    naehe=2.0,
    # 337 (Pascal, 2. Januar 2027) Sockel nach der Bekanntheit des bekanntesten Politikers der Partei, von sockel_unten bis bekannt, 0 aus,
    # dann bekommt jede Partei denselben Sockel (basis)
    bekannt=15.0, sockel_unten=2.0,
    radikal=3.0,                               # 330 wie viel ein Rand gewinnt, wenn sein Milieu um 15 Punkte in seine Richtung rückt
    loesen=0.02,                               # Bindung, die ein ganz unzufriedenes Milieu je Monat verliert
    person_laune=60.0,                         # Personenpartei, Zufriedenheit zählt über den Chef, Punkte Beliebtheit je Einheit
    eignung=1.0,                               # wie stark die Eignung des Kandidaten neben der Stärke der Partei zählt, 0 aus
    mp=1.2, fluegel=0.12, milieu=0.145,        # Zuschlag der Söge
    huerde=0.5, rettung=0.8,                   # Abzug bei sicherem Scheitern, Zuschlag bei halber Chance
    waehlbar=0.31,                             # Teil der besten Ideologie im Flügel, ab dem eine Partei als wählbar gilt
    rat_prinz=0.25, rat_kompr=0.1,             # wer einem Rat folgt, gibt Parteien ohne Rat nur diesen Teil
    ort=0.5)                                   # Sog zur stärksten Partei des Lagers vor Ort
if os.environ.get("KT_WAHLNEU"): WERT.update(json.loads(os.environ["KT_WAHLNEU"]))   # nur zum Messen und Eichen
SOG_ANT = {"prag": 1.0, "prinz": 0.5, "kompr": 0.25}
RETT_ANT = {"prag": 0.25, "prinz": 0.5, "kompr": 1.0}
TYP_STAERKE = {"Klientel": 1.5, "Programm": 1.0, "Protest": 0.75, "Brücke": 0.75, "Personen": 0.5}   # wie stark Zielmilieus zählen
NAEHE_STUFE = {"kern": 1.0, "neben": 0.5}   # 307
REL_F = {2: 1.2, 1: 1.1, 0: 1.0, -1: 0.5, -2: 0.2}
TYP_START = {"Likud": "Programm", "Awoda": "Programm", "Hatnua": "Personen", "Hadash": "Programm", "Ra'am": "Klientel", "Balad": "Programm", "Ta'al": "Personen",
             "Yesh Atid": "Personen", "Kulanu": "Personen", "Jüdisches Heim": "Programm", "Tkuma": "Programm", "Shas": "Klientel", "Yisrael Beiteinu": "Personen",
             "UTJ": "Klientel", "Meretz": "Programm", "Otzma": "Programm", "Zehut": "Personen", "Yachad": "Klientel"}
HOCH = 6      # wie klar die Stärkste vorn liegen muss, damit sie allein zieht. Zwei gleich starke teilen sich den Sog
LEUTE = {}    # Partei -> [(Name, Bekanntheit, Milieu, Beliebtheit je Milieu, Chef)], gesetzt von leute_setzen
EIGNUNG = {}  # Liste -> Faktor der Eignung ihres besten Kandidaten, gesetzt von waehler.amt_setzen
SITZE = {}    # Liste -> Sitze im Schnitt der Umfragen, gesetzt von waehler.amt_setzen
_START = {}

def _W():
    from . import waehler as W
    return W

# ---- Beliebtheit je Milieu ----
STUFE_BEL = {2: 70.0, 1: 60.0, 0: 50.0, -1: 40.0, -2: 30.0}
def _start_lesen():
    if not _START:
        d = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten", "politiker_2015.json"), encoding="utf-8"))
        for p in (d if isinstance(d, list) else next(iter(d.values()))): _START[p["name"]] = p.get("bel_milieu") or {}; _START.setdefault("\0bel", {})[p["name"]] = float(_W()._mm.ANSEHEN_EIGNUNG.get(p["name"], p["bel"]))
    return _START
def startwert(milieu, m, pos, name=None):
    """69 (Formel von Pascal, Zahlen angenommen am 31. Dezember 2026). Eigenes Milieu 70, sonst nach dem Verhältnis, danach die Lage in
    den Spannen. Kernachse dreifach, Nebenachse doppelt, Randachse einfach gewichtet, überall in der Spanne +5, sonst −1 je 3 Punkte
    gewichteter Abstand, zwischen 5 und 95. Wer 2015 noch nicht dabei war, würfelt einmal bis zu 8 Punkte, gleich für alle Milieus."""
    h = _start_lesen(); hand = h.get(name) or {}
    if m in hand: return float(hand[m])
    W = _W(); D = W.M.D
    x = 70.0 if m == milieu else STUFE_BEL[max(-2, min(2, int(round(W._mm.REL_MIL.get(m, {}).get(milieu, 0)))))]
    if pos:
        d = t = 0.0
        for a in W.ACH:
            lo, hi = D["spannen"][m][a][:2]; w = {"kern": 3, "neben": 2, "rand": 1}[W.M.stufe(m, a)]
            t += w; d += w * max(lo - pos.get(a, 0.0), pos.get(a, 0.0) - hi, 0.0)
        x += 5.0 if d <= 0 else -d / t / 3.0
    if name and name not in h: x += random.Random(name).uniform(-8.0, 8.0)
    return max(5.0, min(95.0, x))
def beliebtheit(p, m):
    """Beliebtheit eines Politikers im Milieu, fester Startwert plus was sein Handeln seither bewegt hat."""
    b = (p.get("bel_start") or {}).get(m)
    if b is None: b = startwert(p.get("milieu"), m, p.get("pos"), p.get("name"))
    return max(1.0, min(99.0, b + (p.get("bel_m") or {}).get(m, 0.0)))
def gewicht_land():
    W = _W(); reg = W.M.D["regionen"].values(); t = sum(R["wb"] for R in reg) or 1
    return {m: sum(R["wb"] * R["anteile"][m] for R in reg) / t for m in W.MIL}
def schnitt_setzen(p):
    """Es gibt keinen eigenen Landeswert mehr. bel und ruhe sind der Schnitt der acht Milieus nach ihrer Größe, für alles, was nur einen
    Wert braucht (Vorsitz, Rückhalt, Verlauf)."""
    if not p.get("bel_start"): return
    g = gewicht_land(); rm = p.get("ruhe_m") or {}
    p["bel"] = sum(g[m] * beliebtheit(p, m) for m in g)
    p["ruhe"] = sum(g[m] * max(1.0, min(99.0, p["bel_start"][m] + rm.get(m, 0.0))) for m in g)
def start_setzen(p):
    """Startwerte je Milieu, einmal je Politiker. Was der alte Landeswert (Spielstand vor 1.2, Editor) von den Startdaten abweicht, geht
    als Versatz in alle Milieus."""
    W = _W(); d = _start_lesen()
    p["bel_start"] = {m: startwert(p.get("milieu"), m, p.get("pos"), p.get("name")) for m in W.MIL}
    alt = d.get("\0bel", {}).get(p.get("name"))
    if alt is not None:
        x = max(-30.0, min(30.0, float(p["bel"]) - alt))
        if abs(x) > 0.5:
            bm = p.setdefault("bel_m", {}); rm = p.setdefault("ruhe_m", {})
            for m in W.MIL: bm[m] = bm.get(m, 0.0) + x; rm[m] = max(-30.0, min(30.0, rm.get(m, 0.0) + x / 2))
    schnitt_setzen(p)
def leute_setzen(s):
    W = _W(); LEUTE.clear()
    for p in s.politiker:
        if p.get("status") != "aktiv" or p.get("partei") not in W.PARTEIEN: continue
        if len(p.get("bel_start") or {}) != len(W.MIL):
            start_setzen(p)
        LEUTE.setdefault(p["partei"], []).append((p["name"], float(p["bek"]), p.get("milieu"), {m: beliebtheit(p, m) for m in W.MIL}, bool(p.get("chef"))))
def _leute(p):
    """Köpfe der Partei. Vor dem ersten Spiel und bei einer gedachten Partei nur der Chef mit seinen vier Werten."""
    W = _W(); x = LEUTE.get(p)
    c = W.CHEF_AKTUELL.get(p) or W._CHEFS.get(p)
    if x and (not c or any(q[4] and q[0] == c[0] for q in x) or p != "__probe__"): return x
    if not c: return []
    PE = sys.modules.get("kern.personen"); sp = PE._SPIEL[0] if PE else None
    q = next((x for x in sp.politiker if x["name"] == c[0]), None) if sp is not None else None
    if q: return [(c[0], float(c[1]), c[3], {m: beliebtheit(q, m) for m in W.MIL}, True)]
    pos = W._mm.KAND_POS.get(p) or W.M.D["positionen"].get(p)
    return [(c[0], float(c[1]), c[3], {m: startwert(c[3], m, pos, c[0]) for m in W.MIL}, True)]

def abnehmend(werte):
    """Der stärkste voll, jeder weitere halb so viel, zusammen höchstens das Doppelte (dieselbe Regel wie im Wahlkampf)."""
    w = sorted((x for x in werte if x > 0), reverse=True)
    return min(sum(x * 0.5 ** i for i, x in enumerate(w)), 2 * w[0]) if w else 0.0

# ---- Zielmilieus ----
def typ(p):
    A = sys.modules.get("abgeleitet"); return (getattr(A, "TYP", None) or {}).get(p) or TYP_START.get(p, "Programm")
def _chef_milieu(p):
    """Milieu des Chefs wie in _leute, ohne seine Beliebtheit auszurechnen."""
    W = _W(); x = LEUTE.get(p); c = W.CHEF_AKTUELL.get(p) or W._CHEFS.get(p)
    if x and (not c or any(q[4] and q[0] == c[0] for q in x) or p != "__probe__"): return next((q[2] for q in x if q[4]), None)
    return c[3] if c else None
def hauptmilieu(p):
    W = _W(); z = W._mm.ZIELMILIEUS.get(p) or []
    if typ(p) == "Personen":
        c = _chef_milieu(p)
        if c in W.MIL: return c
    h = W._mm.HAUPTZIEL.get(p)
    if h in z: return h
    if not z: return None
    h = z[0] if len(z) == 1 else haupt_vorschlag(p, z, neu=h is None); W._mm.HAUPTZIEL[p] = h; return h
def haupt_vorschlag(p, z, neu=True):
    """Regel für Parteien des Computers (Pascal, 31. Dezember 2026). Eine neue Partei nimmt das Milieu ihres Gründers, wenn es zu den Zielmilieus
    gehört, sonst das Zielmilieu, aus dem die meisten ihrer Wähler kommen. Fällt das Hauptmilieu später weg, gelten zuerst die Wähler."""
    from .finanzen import _S
    s = _S[0] if _S else None
    d = (getattr(s, "wahl_milieu_partei", None) or {}).get(p) or {}; viele = max(z, key=lambda m: d.get(m, 0.0)) if any(d.get(m, 0.0) > 0 for m in z) else None
    c = next((q for q in getattr(s, "politiker", None) or () if q.get("partei") == p and q.get("chef")), None); ch = c["milieu"] if c and c["milieu"] in z else None
    return (ch or viele or z[0]) if neu else (viele or ch or z[0])
def _rel_stufe(r):
    lo = max(-2, min(2, math.floor(r))); hi = min(2, lo + 1)
    return REL_F[lo] + (REL_F[hi] - REL_F[lo]) * max(0.0, min(1.0, r - lo))
def milieu_faktor(m, p, ueber=None):
    """Haupt- oder Nebenmilieu Bonus, sonst nach dem Verhältnis zu den Zielmilieus, das Hauptmilieu zählt doppelt. ueber ist das
    verwandte Milieu eines Flügels, seine Wähler sehen fremde Parteien wie dieses."""
    W = _W(); z = W._mm.ZIELMILIEUS.get(p) or []; h = hauptmilieu(p); k = TYP_STAERKE.get(typ(p), 1.0)
    def f(mm):
        if mm == h: return WERT["haupt"]
        if mm in z: return WERT["neben"]
        if not z: return 1.0
        rel = W._mm.VERHAELTNIS; g = [(2.0 if x == h else 1.0, rel.get((mm, x), 0) * W._mm.REL_FAKTOR.get(p, 1.0)) for x in z]
        return _rel_stufe(sum(a * b for a, b in g) / sum(a for a, _ in g))
    x = f(m) if not ueber else max(f(ueber), 1e-9)
    return x ** k
def ohne_partei():
    """Milieus, die keine Partei mit Sitzen als Ziel hat. Eine Kleinstpartei ohne Sitz zählt nicht."""
    W = _W(); hat = {z for p, zs in W._mm.ZIELMILIEUS.items() if p in W.PARTEIEN and p not in W.AUS_PARTEIEN and not W.SICHT.get(p) for z in zs}
    return [m for m in W.MIL if m not in hat]
def vertretung(m, p):
    """Wie gut die Köpfe der Partei aus diesem Milieu es vertreten, 1 ist Bekanntheit 25 und Beliebtheit 70, höchstens 2."""
    return min(2.0, abnehmend([q[1] / 25.0 * max(0.0, (q[3].get(m, 0.0) - 30.0) / 40.0) for q in _leute(p) if q[2] == m]))

def _PHI(z): return np.array([0.5 * (1.0 + math.erf(x / 1.4142135623730951)) for x in np.ravel(z)]).reshape(np.shape(z))
def _mitte(D, m, a, fl, x, lage):
    lo, hi = D["spannen"][m][x][:2]
    t0, t1 = fl.get("teil", {}).get(x, (0.0, 1.0)); lo, hi = lo + (hi - lo) * t0, lo + (hi - lo) * t1
    if x in fl.get("bereich", {}): lo, hi = fl["bereich"][x]
    r = fl["richtung"][x]
    if r == 0: return (lo + hi) / 2
    o, mo = (hi, lo) if r > 0 else (lo, hi)
    return mo + (o - mo) * lage[a]

_SPEICHER = {}
def _ideologie(frei, vertr):
    """Ideologische Nähe je Gruppe, Flügel und Partei, 0 bis 1. Wichtigkeit einer Achse wirkt als Hochzahl."""
    W = _W(); mm = W._mm; D = W.M.D; FL = D["fluegel"]; F = max(len(v) for v in FL.values()); GR = W.GRUPPEN; PA = W.PARTEIEN
    imp = tuple(float(W.P.get("imp_" + x, 1.0)) / (2.0 if x == "S" else 1.0) for x in W.ACH)
    key = (repr([[D["positionen"][p][x] for x in W.ACH] for p in PA]), repr(D["spannen"]), repr(D["gewichte"]), tuple(PA), imp, WERT["sd"], WERT["weit"], WERT["naehe"], tuple(GR),
           repr({m: [{k: v for k, v in f.items() if k != "anteil"} for f in fs] for m, fs in FL.items()}), repr(sorted((k, round(v, 4)) for k, v in vertr.items())))
    q = _SPEICHER.get(key)
    if q is not None: return q
    pos = np.array([[D["positionen"][p][x] for x in W.ACH] for p in PA], float)
    q = np.zeros((len(GR), F, len(PA)))
    for g, (m, a) in enumerate(GR):
        weit = WERT["weit"] * np.array([vertr.get((m, p), 0.0) for p in PA]) if m in frei else 0.0
        for f, fl in enumerate(FL[m]):
            y = np.ones(len(PA))
            for i, x in enumerate(W.ACH):
                st = W.M.stufe(m, x)
                if st == "rand": continue
                c = _mitte(D, m, a, fl, x, mm.LAGE); lim = mm.SCHMERZ[st][a] + weit; d = pos[:, i]
                y = y * np.maximum(1e-6, _PHI((d + lim - c) / WERT["sd"]) - _PHI((d - lim - c) / WERT["sd"])) ** imp[i]
                if WERT["naehe"]: y = y * np.exp(-WERT["naehe"] * imp[i] * NAEHE_STUFE[st] * (np.maximum(0.0, np.abs(d - c) - weit) / 100.0) ** 2)   # 307
            q[g, f] = y
    if len(_SPEICHER) > 16: _SPEICHER.clear()
    _SPEICHER[key] = q; q.flags.writeable = False
    return q

def _zug(st):
    """Anteil am Sog je Liste, die stärkste bekommt fast alles, gleich starke teilen."""
    x = np.asarray(st, float); t = x.max() if len(x) else 0.0
    if t <= 0: return np.zeros(len(x))
    y = (x / t) ** HOCH; return y / y.sum()

def _lage(m):
    """Mittlere Lage eines Milieus auf seinen Achsen über alle Flügel und Anteile, mit den Spannen und Flügeln von heute."""
    W = _W(); D = W.M.D; FL = D["fluegel"][m]; t = sum(f["anteil"] for f in FL) or 1.0; an = D["anteile"][m]; ta = sum(an.get(a, 0.0) for a in W._mm.ANT) or 1.0
    return {x: sum(f["anteil"] / t * an.get(a, 0.0) / ta * _mitte(D, m, a, f, x, W._mm.LAGE) for f in FL for a in W._mm.ANT) for x in "SN"}
def radikalisierung():
    """330 (Regel von Pascal, 1. Januar 2027) Je radikaler die Stimmung, desto mehr Wähler ziehen die Parteien am äußeren Rand überhaupt in Betracht.
    Gemessen wird, wie weit ein Milieu bei Sicherheit und Nation seit dem Start gerückt ist (Stimmung nach Anschlägen, Flügel, Anteile). Wer in
    dieser Richtung am äußeren Ende seiner Spannen steht, gewinnt an Gewicht, mit dem Quadrat der Verschiebung (S), ruhige Zeiten ändern fast
    nichts. Gilt für jede Partei, jedes Milieu und beide Richtungen. Strömung und Flügel allein reichten nicht, mit einer um 35 Punkte härteren
    Stimmung und dreimal so großen radikalen Flügeln kam Otzma nur von 1,6 auf 3,0 %. Es gilt
    nur in Flügeln, die selbst in diese Richtung ziehen, und zwar bei Sicherheit und Nation, im Friedenslager und in der Liberalen Mitte nicht. Gibt Milieu -> (Verschiebung, {Partei: Faktor})."""
    W = _W()
    PE = sys.modules.get("kern.personen"); s = PE._SPIEL[0] if PE else None; k = WERT["radikal"]
    if not k or s is None or not hasattr(s, "termine"): return {}
    if getattr(s, "lage0", None) is None: s.lage0 = {m: _lage(m) for m in W.MIL}
    out = {}
    for m in W.MIL:
        jetzt = _lage(m); d = sum(jetzt[x] - s.lage0[m][x] for x in "SN")
        if abs(d) < 3.0: continue
        r = {}
        for p in W.PARTEIEN:
            y = 0.0
            for x in "SN":
                lo, hi = (getattr(s, "spannen0", None) or {}).get(m, {}).get(x) or W.M.D["spannen"][m][x][:2]
                y += max(-1.0, min(1.0, (W.M.D["positionen"][p][x] - (lo + hi) / 2) / max(1.0, (hi - lo) / 2))) * (1 if d > 0 else -1) / 2
            if y > 0.5: r[p] = 1.0 + k * (d / 15.0) ** 2 * (y - 0.5) / 0.5
        if r: out[m] = (d, r)
    return out
def grundgewicht(Q):
    """Gewicht je Gruppe, Flügel und Partei ohne Söge, dazu die Ideologie."""
    W = _W(); mm = W._mm; D = W.M.D; PA = W.PARTEIEN; GR = W.GRUPPEN; FL = D["fluegel"]; F = max(len(v) for v in FL.values()); Pn = len(PA); G = len(GR)
    frei = ohne_partei(); vertr = {(m, p): vertretung(m, p) for m in frei for p in PA}
    q = _ideologie(frei, vertr)
    B = np.array(Q["fix_B"], float); kf = W.M._konz_f(F); cap = np.array([mm.OBERGRENZE[a] for m, a in GR], float)
    bind = np.minimum(cap[:, None, None], B[:, :, None] * kf).transpose(0, 2, 1)   # (G,F,P)
    person = np.array([typ(p) == "Personen" for p in PA])
    zf = np.zeros((G, Pn))
    if Q.get("zusatz") is not None: zf = zf + np.asarray(Q["zusatz"], float)
    fest = np.zeros((G, Pn))
    for k in ("wk", "asc_versatz"):
        if Q.get(k) is not None: fest = fest + np.asarray(Q[k], float)
    # 266 (Pascal, 31. Dezember 2026, gegen eine Partei mit viel Parteiidentifikation und zufriedenen Leuten ist schwer anzukommen) Der Reiz des
    # Neuen zieht nur bei Wählern, die keine feste Partei haben oder mit ihr unzufrieden sind. Bindung mal Zufriedenheit der stärksten Partei
    fest_an = np.clip(B[:, :Pn] / cap[:, None], 0.0, 1.0) * np.clip(1.0 + zf / WERT["neu_unmut"], 0.0, 1.0)
    def offen(g, j): return max(0.0, 1.0 - max((fest_an[g, i] for i in range(Pn) if i != j), default=0.0))
    for j, p in enumerate(PA):   # 240 der Neuheitsbonus zählt in vollen Milieus weniger
        dr = W.NEU_DRANG.get(p) or {}; rest = W.PARTEI_ASC.get(p, 0.0) if p == "__probe__" else W.NEU_REST.get(p, 0.0)
        if rest > 0:   # 258 eigenes Gewicht, sonst schwächt jede Änderung an der Zufriedenheit auch die neuen Parteien
            # 268 Gerade Linie statt Hochzahl, höchstens der volle Bonus. Als Hochzahl holte ein unbekannter Gründer bei lauter Unzufriedenen
            # das Hundertfache und 53 Sitze aus dem Stand. Außerhalb der eigenen Zielmilieus zählt das Neue nur zum Teil
            x_ = min(1.0, rest / max(1e-9, W.NEU_BONUS)); z_ = mm.ZIELMILIEUS.get(p) or ()
            for g, (m, a) in enumerate(GR): fest[g, j] += math.log1p(WERT["neu"] * x_ * dr.get(m, 1.0) * offen(g, j) * (1.0 if m in z_ else WERT["neu_fremd"])) / WERT["laune"] - rest
    # Köpfe. Der Chef zählt außerhalb der Reihe, bei Personenparteien steckt in ihm auch die Zufriedenheit mit der Partei
    kopf = np.zeros((G, Pn)); chefwert = np.ones((G, Pn))
    for j, p in enumerate(PA):
        L = _leute(p); ch = next((x for x in L if x[4]), None)
        for g, (m, a) in enumerate(GR):
            v = 0.0
            if ch:
                b = ch[3].get(m, 50.0) + (WERT["person_laune"] * zf[g, j] if person[j] else 0.0)
                v += (WERT["chef_person"] if person[j] else WERT["chef"]) * max(0.0, b - 30.0) * ch[1] / 100.0
                if person[j]: chefwert[g, j] = max(0.0, min(1.25, (b - 30.0) / 40.0))
            elif person[j]: chefwert[g, j] = 0.5
            kopf[g, j] = v + WERT["leute"] * abnehmend([max(0.0, x[3].get(m, 50.0) - 30.0) * x[1] / 100.0 for x in L if x is not ch])
    # 267 (Pascal, 31. Dezember 2026, wer mit dem Likud zufrieden ist, braucht keinen Likud 2.0 mit einem Chef, der weniger vorzuweisen hat) Bei
    # Wählern, die fest und zufrieden an einer Partei hängen, zählen fremde Köpfe weniger, um den Vorsprung dieser Bindung vor der eigenen
    if WERT["fremde_koepfe"]:
        eigen = fest_an; best = eigen.max(-1, keepdims=True); zweit = np.sort(eigen, -1)[:, -2][:, None]
        andere = np.where(eigen >= best, zweit, best)
        kopf = kopf * (1.0 - WERT["fremde_koepfe"] * np.clip(andere - eigen, 0.0, 1.0))
    sockel = WERT["basis"]
    if WERT["bekannt"]: sockel = (WERT["sockel_unten"] + (WERT["bekannt"] - WERT["sockel_unten"]) * np.array([max((x[1] for x in _leute(p)), default=0.0) / 100.0 for p in PA]))[None, None, :]
    w = sockel + bind * chefwert[:, None, :] + kopf[:, None, :]
    lz = np.where(person[None, :], 0.0, zf)
    ki = W.M._ki(); hoch = WERT["laune"] * (lz + fest)
    tl = W.TEILUNG_F[0] if Q.get("teilung_f") is not None else None   # ähnliche Parteien teilen sich die ungebundenen Wähler, unbekannte zählen nur zum Teil
    out = np.zeros((G, F, Pn)); _mf = {}; rad = radikalisierung()
    for g, (m, a) in enumerate(GR):
        for f, fl in enumerate(FL[m]):
            ue = mm._verwandt(D, m, f)
            mf = _mf.get((m, ue))   # für alle drei Anteile dasselbe
            if mf is None: mf = _mf[(m, ue)] = np.array([milieu_faktor(m, p, ue) for p in PA])
            if m in frei: mf = mf * np.array([1.0 + WERT["vertreten"] * vertr[(m, p)] for p in PA])
            kk = ki[GR.index((ue, a))] if (ue and mm._VERWANDT_KI and (ue, a) in GR) else ki[g]
            e = hoch[g] + W.P["gamma"] * kk
            if tl is not None: e = e + np.asarray(tl)[g, :, f]
            elif Q.get("teilung") is not None: e = e + np.asarray(Q["teilung"])[g]
            if m in rad and sum(fl["richtung"].get(x, 0) for x in "SN") * (1 if rad[m][0] > 0 else -1) > 1: mf = mf * np.array([rad[m][1].get(p, 1.0) for p in PA])   # 330 nur Flügel, die selbst in diese Richtung ziehen
            y = q[g, f] * mf * w[g, f] * np.exp(np.clip(e, -60.0, 20.0))
            if mm.RAT and m == "Ultraorthodoxe" and a != "prag" and not (mm._rat_nach_fluegel(D, m) and f != mm.RAT_FLUEGEL.get(m, 0)):
                y = y * np.array([1.0 if (p in mm.RAT and p != "Ra'am") else WERT["rat_" + a] for p in PA])
            out[g, f] = y
    return out, q
def _listenabzug(w, q):
    """Eine gemeinsame Liste sehen die Wähler als Ganzes. Ist ein Partner für den Flügel nicht wählbar, verliert die ganze Liste."""
    W = _W(); w = w.copy(); top = np.maximum(q.max(-1), 1e-12)
    for L, ps in W.LISTEN.items():
        js = [W.PARTEIEN.index(p) for p in ps]
        if len(js) < 2: continue
        t = np.minimum(1.0, q[:, :, js].min(-1) / (WERT["waehlbar"] * top))
        w[:, :, js] *= (0.5 + 0.5 * t)[:, :, None]
    return w

def _norm(w):
    t = w.sum(-1, keepdims=True); return np.where(t > 0, w / np.where(t > 0, t, 1.0), 0.0)
def _zellgewicht():
    """Wähler je Gruppe und Flügel."""
    W = _W(); D = W.M.D; FL = D["fluegel"]; F = max(len(v) for v in FL.values()); z = np.zeros((len(W.GRUPPEN), F)); gf = np.zeros_like(z)
    for g, (m, a) in enumerate(W.GRUPPEN):
        t = sum(f["anteil"] for f in FL[m]) or 1.0
        for f, fl in enumerate(FL[m]): gf[g, f] = fl["anteil"] / t
        z[g] = gf[g] * D["anteile"][m].get(a, 0.0) * D["beteiligung"][m].get(a, 1.0)
    return z, gf
def _lager():
    """Lager je Liste, A und B von der Wahl des Regierungschefs, O ohne Lager."""
    W = _W(); return [W.AMT_LAGER.get(L, "O") for L in W.LN]

def eignung(ps):
    """284 Wem man das Amt zutraut, der beste Chef der Liste, Bekanntheit mal Beliebtheit im eigenen Milieu, 1 bei Beliebtheit 75 und voller
    Bekanntheit. Als Faktor zwischen 0,5 (unbekannt) und 1,125, eine doppelt so starke Partei verliert die Führung also kaum."""
    b = 0.0
    for p in ps:
        for n, bek, m_, bel, chef in _leute(p):
            if chef: b = max(b, bek / 100.0 * max(0.0, (bel.get(m_, 50.0) - 35.0) / 40.0))
    return (0.5 + 0.5 * min(1.25, b)) ** WERT["eignung"]

def soege(w, q, staerke):
    """Die drei Söge und die Rettung auf die Gewichte w (Gruppe, Flügel, Partei)."""
    W = _W(); GR = W.GRUPPEN; LN = W.LN; plist = np.array([int(x) for x in W.P_LISTE[:len(W.PARTEIEN)]]); nL = len(LN)
    M_ = np.zeros((nL, len(plist))); M_[plist, np.arange(len(plist))] = 1.0
    z, _ = _zellgewicht(); sh = _norm(w) @ M_.T; lag = _lager()                     # (G,F,L)
    ql = np.where(M_[None, None] > 0, q[:, :, None, :], 0.0).max(-1); ql = ql / np.maximum(ql.max(-1, keepdims=True), 1e-12)
    sitze = np.array([float(SITZE.get(L, 0.0)) for L in LN]); knapp = float(W.AMT_KNAPP[0]); f_ = np.ones(w.shape[:2] + (nL,))
    pf = np.zeros(nL); re = np.zeros(nL)
    for p, x in W.WIRK.items():
        if p in W.PARTEIEN: l = plist[W.PARTEIEN.index(p)]; pf[l] = max(pf[l], -x / 0.4); re[l] = max(re[l], 4.0 * W.RETT.get(p, 0.0))
    je_m = {}; je_f = {}
    for g, (m, a) in enumerate(GR):
        je_m[m] = je_m.get(m, 0.0) + (z[g][:, None] * sh[g]).sum(0)
        for f in range(w.shape[1]): je_f[(m, f)] = je_f.get((m, f), 0.0) + z[g, f] * sh[g, f]
    gruppen = {c: [l for l in range(nL) if lag[l] == c] for c in set(lag)}
    folgt = lambda m, a, f: W._mm.RAT and m == "Ultraorthodoxe" and a != "prag" and f == 0
    for g, (m, a) in enumerate(GR):
        an = SOG_ANT[a] * staerke
        for f in range(w.shape[1]):
            if z[g, f] <= 0: continue
            for c, ls in gruppen.items():
                if c != "O" and not folgt(m, a, f):
                    s_ = _zug([sitze[l] * EIGNUNG.get(LN[l], 1.0) if ql[g, f, l] >= WERT["waehlbar"] else 0.0 for l in ls]); f_[g, f, ls] *= 1.0 + WERT["mp"] * knapp * an * s_
                f_[g, f, ls] *= 1.0 + WERT["fluegel"] * an * _zug(je_f[(m, f)][ls])
                f_[g, f, ls] *= 1.0 + WERT["milieu"] * an * _zug(je_m[m][ls])
            if not folgt(m, a, f):
                f_[g, f] *= 1.0 - WERT["huerde"] * an * pf
            f_[g, f] *= 1.0 + WERT["rettung"] * staerke * RETT_ANT[a] * re * (ql[g, f] >= WERT["waehlbar"])
    return w * f_[:, :, plist]

def _themen(sh, q):
    """Themenwähler (CL), ein Teil der Gruppe wählt die Partei wegen ihres Themas, nur wo sie wählbar ist."""
    W = _W()
    for p, tx in W._mm.THEMA_WAEHLER.items():
        if p not in W.PARTEIEN: continue
        j = W.PARTEIEN.index(p)
        for g, gr in enumerate(W.GRUPPEN):
            x = tx.get(tuple(gr))
            if not x: continue
            v = x * (q[g, :, j] >= WERT["waehlbar"] * q[g].max(-1)); sh[g] *= (1.0 - v)[:, None]; sh[g, :, j] += v
    return sh

# 340 Nach der Wahl antworten die Leute zuerst noch so, wie sie gewählt haben. Was die Söge am Wahltag bei jeder Partei bewirkt haben, bleibt
# bei dieser Partei und klingt ab (kern/spiel.py). Neu verteilt wird nicht, sonst zieht nach dem Ende einer gemeinsamen Liste der neue
# Kandidat des Lagers alle anderen leer (gemessen, Partei Gantz nach der Wahl 2021 von 11 auf 33 Sitze)
NACHWAHL = {}   # leer oder {"staerke": 0 bis 1, "parteien": [...], "f": (Gruppe, Flügel, Partei)}
def nachwahl(w, teil):
    x = NACHWAHL.get("staerke", 0.0) * teil
    if x < 0.01: return w
    f = np.asarray(NACHWAHL["f"], float); PA = _W().PARTEIEN
    if f.shape[0] != w.shape[0]: return w
    w = w.copy(); n = min(f.shape[1], w.shape[1])
    for i, p in enumerate(NACHWAHL["parteien"]):
        if p in PA: w[:, :n, PA.index(p)] *= f[:, :n, i] ** x
    return w

def rechne(Q, V):
    """Ergebnis in derselben Form wie modell.gleichgewicht. share_P0 ist die Wahl ohne die landesweiten Söge (für die Städte)."""
    W = _W(); G = len(W.GRUPPEN); Pn = len(W.PARTEIEN); nL = len(W.LN)
    w0, q = grundgewicht(Q); wl = _listenabzug(w0, q)
    st = float(W.AMT_AKTIV[0]) if W.AMT_AKTIV[0] else 0.0
    wn = nachwahl(wl, 1.0 - min(1.0, st)) if NACHWAHL else wl
    w = soege(wn, q, st) if st > 0 else wn
    sog = np.where(wl > 0, w / np.where(wl > 0, wl, 1.0), 1.0) if st > 0 else None
    z, gf = _zellgewicht()
    # wer keine Partei in seinen Grenzen findet, bleibt zu Hause (wie bisher, dieselbe Rechnung)
    ok = V.get("ok")
    verf = (ok.any(1) * V["wts"]).sum(-1) if ok is not None else np.ones(G)
    x = _themen(_norm(w), q); x0 = _themen(_norm(w0), q)
    if W.AUS_PARTEIEN:
        weg = [j for j, p in enumerate(W.PARTEIEN) if p in W.AUS_PARTEIEN]; x[:, :, weg] = 0.0; x = _norm(x); x0[:, :, weg] = 0.0; x0 = _norm(x0)
    sp = (x * gf[:, :, None]).sum(1) * verf[:, None]; sp0 = (x0 * gf[:, :, None]).sum(1) * verf[:, None]
    sl = np.zeros((G, nL))
    for j in range(Pn): sl[:, int(W.P_LISTE[j])] += sp[:, j]
    return dict(share_L=sl, share_P=sp, share_PF=x * verf[:, None, None], share_P0=sp0, share_PF0=x0, verf=verf, B=np.array(Q["fix_B"], float), it=1, sog=sog)

# ---- Städte (100) ----
def oertlich(r):
    """Stimmen je Gruppe und Partei in einer Stadt oder Region, ohne die landesweiten Söge. Gezogen wird zur Partei, die im Lager vor Ort
    die besten Chancen hat, gerechnet aus der Mischung der Milieus vor Ort."""
    W = _W(); R = W.M.R; x0 = R.get("share_PF0")
    if x0 is None or x0.shape[2] != len(W.PARTEIEN): return None
    D = W.M.D; Rg = D["regionen"][r]; z, gf = _zellgewicht(); lager = {p: "O" for p in W.PARTEIEN}
    for L, ps in W.LISTEN.items():
        for p in ps: lager[p] = W.AMT_LAGER.get(L, "O")
    st = np.zeros(len(W.PARTEIEN))
    for g, (m, a) in enumerate(W.GRUPPEN): st += Rg["anteile"][m] * (z[g][:, None] * x0[g]).sum(0)
    f = np.zeros(len(W.PARTEIEN))
    for c in set(lager.values()):
        js = [j for j, p in enumerate(W.PARTEIEN) if lager[p] == c]; f[js] = _zug(st[js])
    out = np.zeros((len(W.GRUPPEN), len(W.PARTEIEN)))
    for g, (m, a) in enumerate(W.GRUPPEN):
        out[g] = (_norm(x0[g] * (1.0 + WERT["ort"] * SOG_ANT[a] * f)) * gf[g][:, None]).sum(0) * R["verf"][g]
    return out

# ---- Bindung ----
def bindung_woche(s):
    """Alle 4 Wochen. Ein unzufriedenes Milieu löst sich langsam von seiner Partei, ein zufriedenes, das sie wählt, bindet sich langsam
    enger. Bei voller Unzufriedenheit (Zufriedenheit −1) 2 % der Bindung je Monat, nach oben ein Viertel davon (S)."""
    W = _W(); Z = W.ZUSATZ; R = W.M.R
    if not AN or Z is None or Z.shape[1] != len(W.PARTEIEN) or R is None or R["share_P"].shape[1] != len(W.PARTEIEN): return
    for (m, p) in list(W.PAARE):
        if p not in W.PARTEIEN: continue
        j = W.PARTEIEN.index(p); an = W.M.D["anteile"][m]
        gs = [g for g, x in enumerate(W.GRUPPEN) if x[0] == m]; t = sum(an.get(W.GRUPPEN[g][1], 0.0) for g in gs) or 1.0
        z = max(-1.0, min(1.0, sum(an.get(W.GRUPPEN[g][1], 0.0) * float(Z[g, j]) for g in gs) / t))
        b = W.fl_werte(m, p)
        if z < 0: W.fl_setzen(m, p, b * (1.0 + WERT["loesen"] * z))
        elif z > 0 and b.max() > 0: W.fl_setzen(m, p, b + 0.005 * z * (1.0 - b) * np.minimum(1.0, 2.0 * float(np.mean([R["share_P"][g, j] for g in gs]))))
def zufriedenheit(p, m):
    """Zufriedenheit des Milieus mit der Partei, 0 bis 100, 50 ist unentschieden. Getrennt von der Beliebtheit des Chefs."""
    W = _W(); Z = W.ZUSATZ
    if Z is None or p not in W.PARTEIEN or Z.shape[1] != len(W.PARTEIEN): return 50.0
    an = W.M.D["anteile"][m]; j = W.PARTEIEN.index(p); gs = [g for g, x in enumerate(W.GRUPPEN) if x[0] == m]; t = sum(an.get(W.GRUPPEN[g][1], 0.0) for g in gs) or 1.0
    return 50.0 + 50.0 * math.tanh(sum(an.get(W.GRUPPEN[g][1], 0.0) * float(Z[g, j]) for g in gs) / t)
