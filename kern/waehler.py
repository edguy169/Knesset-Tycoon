"""Wählermodell des Spielkerns, Stand der Eichung ar1 (Konzept v322, Wählermodell mit Wählergruppen).
Übernommen aus dem Rechentest (bind_eich3.py), ohne Optimierer. Liefert Stimmenanteile je Liste."""
import json, copy, os
import numpy as np
from .modell import *
from . import modell as _modell
_DATEN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten")
def aendern(D, aend):
    D = copy.deepcopy(D)
    for path, val in aend.items():
        ks = path.split("/"); d = D
        for k in ks[:-1]: d = d.setdefault(k, {})
        d[ks[-1]] = val
    return D
E = json.load(open(os.path.join(_DATEN, "final_v2.json"), encoding="utf-8"))
ASC = True
EXTRA = json.load(open(os.path.join(_DATEN, "einstellungen_ar1.json"), encoding="utf-8"))
TAG = "spiel"
if "A" in EXTRA: E["A"].update(EXTRA.pop("A"))
setze_wbet(EXTRA.pop("wbet", {}))
P = {k: v for k, v in E["P"].items() if k not in ("asc", "fix_B")}; P.update(EXTRA)
BOX = float(EXTRA.pop("box", 1.0)); P.pop("box", None)
GEW_LAND = float(EXTRA.pop("gew_land", 4.0)); ASC_STRAFE = float(EXTRA.pop("asc_strafe", 1.0))
P.pop("gew_land", None); P.pop("asc_strafe", None)
AUSN = EXTRA.pop("ausnahme", {}) if "ausnahme" in EXTRA else {}
SDF = EXTRA.pop("sd_faktor", {}) if "sd_faktor" in EXTRA else {}
P.pop("ausnahme", None); P.pop("sd_faktor", None)
M = Modell(aendern(D0, E["A"]))
def vorb(PP):
    if not SDF: return M.vorbereiten(PP)
    # Streuung je Milieu: Gruppen einzeln mit eigenem sd vorbereiten
    Vs = {}
    for f in set(SDF.values()) | {1.0}:
        Vs[f] = M.vorbereiten(dict(PP, sd_kern=PP["sd_kern"] * f, sd_rand=PP["sd_rand"] * f))
    V = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in Vs[1.0].items()}
    for g, (m, a) in enumerate(GRUPPEN):
        f = SDF.get(m, 1.0)
        for k in ("issue", "ok", "wts"):
            V[k][g] = Vs[f][k][g]
    return V
AKT = bool(EXTRA.pop("aktuell", False)); P.pop("aktuell", None)
FIX_UT = EXTRA.pop("fix_ut", None); P.pop("fix_ut", None)
REG = {"Likud", "Yisrael Beiteinu", "Jüdisches Heim", "Tkuma", "Yesh Atid", "Hatnua"}
cwv = np.array([P["cw_" + a] for (m, a) in GRUPPEN])
GOV = np.array([[-cwv[g] * (p in REG) for p in PARTEIEN] for g in range(len(GRUPPEN))])
THEMEN = {  # Gesetz: (Achse, Haltung je Milieu aus Spanne und Status quo, Lebenslagen oder Kerninteresse)
  "Nationalstaatsgesetz": ("N", {"Säkulares Zentrum": -1, "Säkulare Peripherie": 1, "Traditionelle": 1, "Nationalreligiöse": 1,
                                  "Ultraorthodoxe": 1, "Russischsprachige": 1, "Arabische Bürger": -1, "Drusen": -1}),
  "Wehrdienst für Ultraorthodoxe": ("R", {"Säkulares Zentrum": 1, "Säkulare Peripherie": 1, "Traditionelle": 1, "Nationalreligiöse": 1,
                                  "Ultraorthodoxe": -1, "Russischsprachige": 1, "Arabische Bürger": 0, "Drusen": 1}),
  "Subventionen": ("W", {"Säkulares Zentrum": -1, "Säkulare Peripherie": 1, "Traditionelle": 1, "Nationalreligiöse": -1,
                                  "Ultraorthodoxe": 1, "Russischsprachige": -1, "Arabische Bürger": 1, "Drusen": 1})}
KI = {k["gesetz"]: k for k in M.D["kerninteressen"]}
def stufe_f(m, x):
    w = M.D["gewichte"][m][x]; return 1.0 if w >= 30 else (2 / 3 if w >= 20 else 1 / 3)
TOP = np.zeros((len(GRUPPEN), len(PARTEIEN)))
for gz, (ax, hal) in THEMEN.items():
    k = KI[gz]
    for g, (m, a) in enumerate(GRUPPEN):
        f = 1.0 if m in k["milieus"] else stufe_f(m, ax)
        for j, p in enumerate(PARTEIEN):
            TOP[g, j] += f * cwv[g] * hal[m] * k["parteien"][KURZ[p]]
V = vorb(P)
AUSN_FREI = EXTRA.pop("ausn_frei", False); P.pop("ausn_frei", None)
V2 = vorb({k: v for k, v in P.items() if k not in ("rel_grenze", "klientel", "rel_grenze_anteil")}) if AUSN else None
if V2 is not None and AUSN_FREI: V2["ok"] = np.ones_like(V2["ok"], dtype=bool)
if V2 is not None and AUSN_FREI in ("patronage", "patronage2", "patronage3"): V2["issue"] = np.zeros_like(V2["issue"])
s_g = np.array([AUSN.get(m + "|" + a, AUSN.get(m, 0.0)) for (m, a) in GRUPPEN])
KAND = {"Säkulares Zentrum": ["Awoda", "Hatnua", "Yesh Atid", "Meretz", "Likud"],
        "Säkulare Peripherie": ["Likud", "Awoda", "Yisrael Beiteinu", "Yesh Atid", "Shas"],
        "Traditionelle": ["Likud", "Shas", "Awoda", "Yesh Atid"],
        "Nationalreligiöse": ["Jüdisches Heim", "Tkuma", "Likud", "Otzma"],
        "Ultraorthodoxe": ["UTJ", "Shas"],
        "Russischsprachige": ["Yisrael Beiteinu", "Likud", "Yesh Atid", "Awoda"],
        "Arabische Bürger": ["Hadash", "Ra'am", "Balad", "Ta'al", "Awoda", "Meretz"],
        "Drusen": ["Likud", "Yisrael Beiteinu", "Awoda", "Hadash", "Shas"]}
ANKER = {"Säkulares Zentrum": "Awoda", "Säkulare Peripherie": "Likud", "Traditionelle": "Likud", "Nationalreligiöse": "Jüdisches Heim",
         "Ultraorthodoxe": "UTJ", "Russischsprachige": "Yisrael Beiteinu", "Arabische Bürger": "Hadash"}
PAARE = [(m, p) for m in KAND for p in KAND[m]]
VGM = EXTRA.pop("vg_mod", {}) if "vg_mod" in EXTRA else {}
P.pop("vg_mod", None)
f0 = np.array([VGM.get(m + "|" + p, E["vg"].get(m, {}).get(p, 0.2)) for m, p in PAARE])
cap = V["cap"]
def B_aus(f):
    B = np.zeros((len(GRUPPEN), len(PARTEIEN)))
    for (m, p), x in zip(PAARE, f):
        for a in ANT:
            g = GRUPPEN.index((m, a)); B[g, PARTEIEN.index(p)] = cap[g] * x
    return B
STADT_Y = {c: anteile(np.array([R[L] for L in LN], float)) for c, R in STAEDTE.items()}
SEK_Y = {k: anteile(np.array([R[L] for L in LN], float)) for k, R in SEKTOREN.items()}
def setze(f, asc):
    Q = dict(P, fix_B=B_aus(f).tolist(), asc=dict(zip(LN, asc)))
    if ASC_VERSATZ or ASC_ZIEL:   # v337 (55) Ausgangswert je Partei, (49) Juniorpartei in ihren Zielgruppen
        Q["asc_versatz"] = [[ASC_ZIEL.get(p, ASC_VERSATZ.get(p, 0.0)) if m in _mm.ZIELMILIEUS.get(p, []) else ASC_VERSATZ.get(p, 0.0)
                             for p in PARTEIEN] for (m, a) in _mm.GRUPPEN]
    if WAHLKAMPF: Q["wk"] = [[WAHLKAMPF.get((m, p), 0.0) for p in PARTEIEN] for (m, a) in _mm.GRUPPEN]   # v337 (D) Zuspruch
    if WIRK: Q["wirk"] = [WIRK.get(p, 0.0) for p in PARTEIEN]   # v337 (C) Wirksamkeit
    if AKT: Q["zusatz"] = (UT[0] * GOV + UT[1] * TOP).tolist()
    if ZUSATZ is not None: Q["zusatz"] = ZUSATZ.tolist()   # Laune bei der Wahl (Spielkern)
    R1 = M.gleichgewicht(Q, V)
    if V2 is not None:
        if AUSN_FREI == "patronage3":
            Q_ = dict(Q, fix_B=np.zeros((len(GRUPPEN), len(PARTEIEN))).tolist(), asc={}, gamma=0.0, lam_neg=0.0, zusatz=None)
        elif AUSN_FREI == "patronage2":
            Q_ = dict(Q, fix_B=np.zeros((len(GRUPPEN), len(PARTEIEN))).tolist())
        else:
            Q_ = Q
        R2 = M.gleichgewicht(Q_, V2)
        for k in ("share_L", "share_P"):
            R1[k] = (1 - s_g[:, None]) * R1[k] + s_g[:, None] * R2[k]
        R1["verf"] = (1 - s_g) * R1["verf"] + s_g * R2["verf"]
    M.R = R1
UT = [0.0, 0.0]
NUT = 2 if (AKT and FIX_UT is None) else 0
if AKT and FIX_UT is not None: UT[:] = FIX_UT

X = json.load(open(os.path.join(_DATEN, "exakt_ar1.json"), encoding="utf-8"))
VG = np.array([X["vg"].get(m, {}).get(p, 0.0) for m, p in PAARE])
ASC_START = {L: X["P"]["asc"][L] for L in LN}

ASC_AKTUELL = None   # Ausgangswerte der aktuellen Listen
ZUSATZ = None   # Nutzen je Gruppe und Partei aus der Laune, gesetzt vom Modul milieus

def anteile_land(asc=None, vg=None):
    """Stimmenanteile je Liste (Summe 1, ohne andere Listen) für das ganze Land."""
    a = (ASC_AKTUELL or ASC_START) if asc is None else asc
    setze(globals()["VG"] if vg is None else vg, np.array([a[L] for L in LN]))
    st, bet, mil = M.land()
    return dict(zip(LN, anteile(st))), bet

# ---- Listen frei setzen (Konzept v322, Ausgangswert bei geteilten und neuen Listen) ----
import math as _math
from . import modell as _mm
_START_LISTEN = {L: list(ps) for L, ps in LISTEN.items()}
SCHLUESSEL = {"Awoda": 19, "Hatnua": 5, "Hadash": 5, "Ra'am": 3, "Balad": 3, "Ta'al": 2, "Jüdisches Heim": 6, "Tkuma": 2}
def _partei_asc():
    """Ausgangswert je Partei: Liste plus ln(Anteil am Listenschlüssel), allein der Wert der Liste."""
    out = {}
    for L, ps in _START_LISTEN.items():
        tot = sum(SCHLUESSEL.get(p, 1) for p in ps)
        for p in ps: out[p] = ASC_START[L] + (_math.log(SCHLUESSEL.get(p, 1) / tot) if len(ps) > 1 else 0.0)
    return out
PARTEI_ASC = _partei_asc()
_MIL_KURZ = {"Zentrum": "Säkulares Zentrum", "Peripherie": "Säkulare Peripherie"}
_CHEFS = {}
for _p in json.load(open(os.path.join(_DATEN, "personen2015.json"), encoding="utf-8")):
    if "Chef" in _p[2] or "Oppositionsführer" in _p[2]:
        _CHEFS[{"Otzma Yehudit": "Otzma"}.get(_p[0], _p[0])] = (_p[1], _p[7], _p[8], _MIL_KURZ.get(_p[3].split(",")[0], _p[3].split(",")[0]))

ASC_VERSATZ = {}; ASC_ZIEL = {}; WIRK = {}; WAHLKAMPF = {}
def _rel_setzen():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten", "daten.json")))
    _mm.REL_MIL.update(d["REL"])
    # Ausgangswerte so nachziehen, dass die Wahl 2015 gleich bleibt (die Kandidatenwerte stecken in der Kalibrierung)
    global V
    ziel, _ = anteile_land(asc=ASC_START)
    P["bel_rel"] = 10.0   # v337 (56) Beliebtheit je Milieu, 10 je Stufe (S)
    V = vorb(P)
    for _ in range(8):
        jetzt, _ = anteile_land(asc=ASC_START)
        for L in LN: ASC_START[L] += 0.7 * _math.log(max(float(ziel[L]), 1e-9) / max(float(jetzt[L]), 1e-9))
    PARTEI_ASC.clear(); PARTEI_ASC.update(_partei_asc())
_rel_setzen()
def setze_listen(listen):
    """listen: Name -> Parteien. Jede Partei des Modells muss genau einmal vorkommen.
    Gibt die Ausgangswerte je Liste zurück (gemeinsame Liste ln der Summe der e hoch Parteiwert)."""
    global V, V2
    alle = sorted(p for ps in listen.values() for p in ps)
    assert alle == sorted(PARTEIEN), "jede Partei genau einmal"
    LISTEN.clear(); LISTEN.update({L: list(ps) for L, ps in listen.items()})
    LN[:] = list(listen)
    _mm.P_LISTE[:] = [LN.index(next(L for L in LN if p in LISTEN[L])) for p in PARTEIEN]; globals()["P_LISTE"] = _mm.P_LISTE
    kand = _mm.KANDIDATEN; _mm.CHEF_STATT.clear()
    for L, ps in listen.items():
        if L in _START_LISTEN and _START_LISTEN[L] == list(ps): continue
        kopf = max(ps, key=lambda p: (SCHLUESSEL.get(p, 0), PARTEI_ASC[p]))
        kand[L] = _CHEFS.get(kopf, ("?", 20, 50, ""))
        for p in ps:
            if p != kopf and p in _CHEFS: _mm.CHEF_STATT[p] = _CHEFS[p]
    V = vorb(P)
    V2 = vorb({k: v for k, v in P.items() if k not in ("rel_grenze", "klientel", "rel_grenze_anteil")}) if AUSN else None
    if V2 is not None and AUSN_FREI: V2["ok"] = np.ones_like(V2["ok"], dtype=bool)
    if V2 is not None and AUSN_FREI in ("patronage", "patronage2", "patronage3"): V2["issue"] = np.zeros_like(V2["issue"])
    globals()["cap"] = V["cap"]
    out = {L: (_math.log(sum(_math.exp(PARTEI_ASC[p]) for p in ps))) for L, ps in listen.items()}
    # v337 (55) Ausgangswert je Partei statt je Liste. Eine Gruppe bekommt den Wert der Partei, die sie auf der Liste wählt,
    # nicht den der stärksten Partei der Liste. Unveränderte Listen von 2015 bleiben wie kalibriert.
    ASC_VERSATZ.clear(); ASC_ZIEL.clear()
    for L, ps in listen.items():
        for p in ps:   # v337 (49) Partei aus einer Liste von 2015 tritt anders an, in ihren Zielgruppen behält sie den Wert der alten Liste
            L0 = next((x for x, qs in _START_LISTEN.items() if p in qs and len(qs) > 1), None)
            if L0 and not (L in _START_LISTEN and _START_LISTEN[L] == list(ps)): ASC_ZIEL[p] = ASC_START[L0] - out[L]
        if len(ps) > 1 and not (L in _START_LISTEN and _START_LISTEN[L] == list(ps)):
            for p in ps: ASC_VERSATZ[p] = PARTEI_ASC[p] - out[L]
    return out

# ---- neue Parteien (Dynamisches Parteiensystem, Parteiidentifikation neuer Parteien) ----
def neue_partei(name, position, zielmilieus, mutter=None, gruppen_milieus=(), bindung_anteil=0.5, asc=0.0, klientel=False):
    """Fügt eine Partei ins Wählermodell ein. Bei einer Abspaltung wandert in den Milieus des Flügels die Hälfte der Bindung
    an die Mutter zur neuen Partei (S). Haltung zu den Kerninteressen wie die Mutter, sonst 0. Danach setze_listen aufrufen."""
    global VG, PAARE
    assert name not in PARTEIEN
    PARTEIEN.append(name)
    M.D["positionen"][name] = {x: float(position[x]) for x in ACH}
    _mm.ZIELMILIEUS[name] = list(zielmilieus); _mm.KURZ[name] = name
    for k in M.D["kerninteressen"]:
        k["parteien"][name] = k["parteien"].get(_mm.KURZ.get(mutter, ""), 0) if mutter else 0
    if klientel: _mm.KLIENTEL.add(name)
    _mm.NEUE_PARTEIEN.add(name)
    neu_paare, neu_vg = [], []
    for m in gruppen_milieus:
        if mutter and (m, mutter) in PAARE:
            i = PAARE.index((m, mutter)); teil = VG[i] * bindung_anteil
            VG[i] -= teil; neu_paare.append((m, name)); neu_vg.append(teil)
    PAARE = list(PAARE) + neu_paare; VG = np.concatenate([VG, np.array(neu_vg, float)])
    globals()["PAARE"] = PAARE; globals()["VG"] = VG
    PARTEI_ASC[name] = asc
    _mm.P_LISTE = np.zeros(len(PARTEIEN), int); globals()["P_LISTE"] = _mm.P_LISTE

_alt_setze_listen = setze_listen
def setze_listen(listen):
    if len(P_LISTE) != len(PARTEIEN) or _mm.P_LISTE is not P_LISTE:
        _mm.P_LISTE = np.zeros(len(PARTEIEN), int); globals()["P_LISTE"] = _mm.P_LISTE
    global ASC_AKTUELL, ZUSATZ
    ASC_AKTUELL = _alt_setze_listen(listen)
    if ZUSATZ is not None and ZUSATZ.shape[1] != len(PARTEIEN): ZUSATZ = None
    return ASC_AKTUELL
