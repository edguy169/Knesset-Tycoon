"""69 Beliebtheit je Milieu, die Wirkung jeder Handlung (Tabelle „Beliebtheit je Milieu v3“, von Pascal am 31. Dezember 2026 angenommen).
Die Wirkung bekommt nur, wer gehandelt hat, mal seiner Bekanntheit. Ein Viertel bleibt, der Rest klingt ab (kern/beliebtheit.py).
Gesetze stehen in daten/beliebtheit_gesetze.json. Reihenfolge der Milieus überall wie waehler.MIL."""
import json, os, sys
from . import waehler as W, beliebtheit as BE
AN = W._WN.AN
_G = json.load(open(os.path.join(W._DATEN, "beliebtheit_gesetze.json"), encoding="utf-8"))["gesetze"]
SICHERHEIT = {("leicht", "Zurückhaltung"): (1, 0, -1, -2, 0, -1, 2, 0), ("leicht", "begrenzt"): (0, 2, 2, 2, 0, 2, -3, 1), ("leicht", "groß"): (-4, -1, 0, 2, -1, 1, -10, -2),
              ("schwer", "Zurückhaltung"): (-2, -5, -5, -6, -2, -6, 2, -2), ("schwer", "begrenzt"): (1, 0, 0, -2, 0, -1, -2, 1), ("schwer", "groß"): (2, 5, 5, 5, 2, 5, -8, 2),
              "Kontrolle": (-4, 1, 2, 5, -1, 3, -12, -3), "verdeckt": (3, 3, 3, 3, 1, 3, -2, 2), "aufgeflogen": (-3, -1, -1, 0, 0, -1, -4, -1),
              "vereitelt": (2, 2, 2, 2, 1, 2, 0, 2), "versagen": (-4, -5, -5, -5, -2, -5, -1, -4)}
TEMPELBERG = {True: (0, 1, 3, 4, 1, 1, -8, -2), False: (1, -1, -3, -5, 0, -2, 3, 1)}
UN = {"scharf": (-1, 1, 2, 3, 0, 3, -4, 0), "gemaessigt": (2, 0, -1, -3, 0, -2, 2, 1), "nicht": (-1, -1, -1, -1, 0, -1, 0, 0)}
EINHEIT = {True: (4, 4, 4, 2, 1, 3, -2, 3), False: (-3, -3, -2, 0, 0, -2, 1, -2)}
PARTNER = {2: 2, 1: 1, 0: 0, -1: -3, -2: -10}   # Regierung mit einer Partei, nach dem Verhältnis des Milieus zu ihrem Hauptmilieu
LISTE = {2: 1, 1: 0, 0: 0, -1: -1, -2: -5}      # gemeinsame Liste oder Fusion

def _A(): return sys.modules["abgeleitet"]
def _V():
    from .regierung import _V as V; return V
def wirkung(q, werte, f=1.0):
    """werte ist eine Zahl für alle, eine Reihe je Milieu oder ein Verzeichnis."""
    if not AN or not q: return
    if not hasattr(werte, "__len__"): werte = {m: werte for m in W.MIL}
    elif not isinstance(werte, dict): werte = dict(zip(W.MIL, werte))
    k = f * max(0.0, min(100.0, float(q.get("bek") or 0))) / 100
    for m, x in werte.items():
        if x and m in W.MIL: BE.stoss_milieu(q, m, x * k)
def chef(s, p):
    from .politiker import chef as c; return c(s, p) if p else None
def chef_f(s, f): return chef(s, _V().HAUPT.get(f))
def amt(s, a): return next((q for q in s.politiker if q.get("amt") == a and q.get("status") == "aktiv"), None)
def mp(s): return amt(s, "Ministerpräsident") or chef_f(s, (s.regierung.get("koalition") or (None,))[0])
def ziele(p): return W._mm.ZIELMILIEUS.get(p) or []

# ---- Partei ----
def ziel_wechsel(s, p, neu, weg):
    q = chef(s, p)
    wirkung(q, {m: 2 for m in neu if m}); wirkung(q, {m: -6 for m in weg if m})
def entlassen(s, p, q):
    m = q.get("milieu")
    if m in W.MIL and W._WN.beliebtheit(q, m) >= 60 and q.get("bek", 0) >= 40: wirkung(chef(s, p), {m: -3})
def wechselt_partei(q): wirkung(q, -3)
def position(s, p, alt, neu):
    """Der Chef hat die Position geändert. +1 je 5 Punkte in Milieus, denen die Partei näher rückt, sonst −1, höchstens 6."""
    D = W.M.D["spannen"]; out = {}
    for m in W.MIL:
        x = sum(abs(alt[a] - sum(D[m][a][:2]) / 2) - abs(neu[a] - sum(D[m][a][:2]) / 2) for a in W.ACH if a in alt and a in neu)
        out[m] = max(-6.0, min(6.0, x / 5.0))
    wirkung(chef(s, p), out)
def haltung(s, p, g, neu, opt):
    """Neue Haltung zu einem Gesetz, der halbe Wert der neuen Richtung und überall −2."""
    q = chef(s, p); wirkung(q, -2)
    if neu: wirkung(q, gesetz_werte(g, neu, opt), 0.5)

# ---- Gesetze ----
def _stand(g, i): return next(iter(_A().G[g]["achsen"].values()))["opts"][i][0]
def gesetz_werte(g, d, opt=None):
    """Werte je Milieu für einen Schritt d vom heutigen Stand oder zur Stufe opt. Der Stand 2015 zählt 0."""
    A = _A(); null = (0,) * len(W.MIL)
    if g not in A.G or not d: return null
    t = _G.get(g) or {}; ax = A.G[g]["achsen"]
    if not ax or next(iter(ax.values()))["betrag"]:
        for w, vz in (("erhöhen", 1), ("senken", -1), ("beschließen", 1)):
            if w in t and (d > 0) == (vz > 0): return tuple(t[w])
        return tuple(-x for x in t["beschließen"]) if "beschließen" in t else null
    e = next(iter(ax.values())); n = len(e["opts"]); i = max(0, min(n - 1, e["start"] + d if opt is None else opt))
    a, b = t.get(_stand(g, i), null), t.get(_stand(g, e["start"]), null)
    return tuple(x - y for x, y in zip(a, b))
def abstimmung(s, f, g, werte, durch, dafuer, dagegen):
    """Einbringer ganz (gescheitert halb), der Minister des Ressorts halb, die übrigen Chefs nach ihrer Stimme halb."""
    V = _V(); schon = set()
    def einmal(q, w, k):
        if q and q["name"] not in schon: schon.add(q["name"]); wirkung(q, w, k)
    einmal(chef_f(s, f), werte, 1.0 if durch else 0.5)
    r = (_A().G.get(g) or {}).get("ressort")
    if durch and r: einmal(amt(s, r), werte, 0.5)
    for liste, k in ((dafuer, 0.5), (dagegen, -0.5)):
        for x in liste:
            for p in V.MITGLIEDER.get(x, [V.HAUPT.get(x)]): einmal(chef(s, p), werte, k)
def verhindert(s, f, g, d): wirkung(chef_f(s, f), gesetz_werte(g, d), -1.0)
def wahlkampfthema(s, p, g):
    h = _A().haltung(p, g) if p in _A().POS else 0
    if h: wirkung(chef(s, p), gesetz_werte(g, h), 0.25)

# ---- Koalition ----
def partner(s, koal):
    """Regieren mit einer anderen Partei. Jede neue Verbindung zählt einmal, je Milieu die am meisten verhasste, sonst die beliebteste."""
    V = _V(); alt = getattr(s, "partner_seit", None) or {}; neu = {}
    for f in koal:
        ps = [p for p in V.MITGLIEDER.get(f, [V.HAUPT.get(f)]) if p]
        andere = {p: W._WN.hauptmilieu(p) for x in koal if x != f for p in V.MITGLIEDER.get(x, [V.HAUPT.get(x)]) if p}
        for p in ps:
            neu[p] = sorted(andere); frisch = [m for q, m in andere.items() if m and q not in alt.get(p, ())]
            if not frisch: continue
            rel = W._mm.REL_MIL; out = {}
            for m in W.MIL:
                w = [2 if m == h else PARTNER[max(-2, min(2, int(rel.get(m, {}).get(h, 0))))] for h in frisch]
                out[m] = min(w) if min(w) < 0 else max(w)
            wirkung(chef(s, p), out)
    s.partner_seit = neu
def liste(s, ps):
    rel = W._mm.REL_MIL
    for p in ps:
        hs = [W._WN.hauptmilieu(q) for q in ps if q != p]; hs = [h for h in hs if h]
        if not hs: continue
        out = {}
        for m in W.MIL:
            w = [1 if m == h else LISTE[max(-2, min(2, int(rel.get(m, {}).get(h, 0))))] for h in hs]; out[m] = min(w) if min(w) < 0 else max(w)
        wirkung(chef(s, p), out)
def listen_stehen(s, vorher, nachher):
    alt = {frozenset((p, q)) for ps in (vorher or {}).values() for p in ps for q in ps if p != q}
    for ps in nachher.values():
        if len(ps) > 1 and any(frozenset((p, q)) not in alt for p in ps for q in ps if p != q): liste(s, list(ps))
def verlaesst(s, f, grund):
    q = chef_f(s, f)
    if grund: wirkung(q, {m: 2 for m in ziele(_V().HAUPT.get(f))})
    else: wirkung(q, -3)
def rauswurf(s, wer, kopf): wirkung(chef_f(s, kopf), {m: -6 for m in ziele(_V().HAUPT.get(wer))})
def koalitionsgesetz_bruch(s, wer, betrogen):
    z = ziele(_V().HAUPT.get(betrogen)); wirkung(chef_f(s, wer), {m: -5 if m in z else -1 for m in W.MIL})
def aufgeloest(s, f): wirkung(chef_f(s, f), -2)
def misstrauen(s, f, gewonnen): wirkung(chef_f(s, f), 2 if gewonnen else -3)
def einheit(s, f, ja): wirkung(chef_f(s, f), EINHEIT[ja])

# ---- Sicherheit und Auftritte ----
def sicherheit(s, art):
    a, b = mp(s), amt(s, "Verteidigung"); wirkung(a, SICHERHEIT[art])
    if b is not a: wirkung(b, SICHERHEIT[art])
def einsatz(s, anlass, wahl):
    sicherheit(s, "Kontrolle" if wahl == "Kontrolle" else ("schwer" if anlass > 45 else "leicht", wahl))
def tempelberg(s, halten): wirkung(mp(s), TEMPELBERG[bool(halten)])
def un(s, art): wirkung(mp(s), UN[art])
