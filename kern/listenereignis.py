"""Ereignis Listen 16 Wochen vor jeder Knessetwahl und Stimmteilung 2 Wochen vorher (Ablauf vor jeder Wahl, Block 3). Konzept v336.
Die Verhandlung ist Block 3 mit Pokern, gerechnet auf die Parteien und die Umfrage im Spiel. Nach der Wahl gehen die Sitze
einer gemeinsamen Liste nach Stimmenanteil an ihre Parteien und von dort an die Fraktionen (Ü)."""
import math, sys
import numpy as np
from . import waehler as W, listen as LI
from .regierung import _V, FRAKTION_DER_LISTE
from .politiker import FRAKTION_DER_PARTEI
A = sys.modules["abgeleitet"]; B = LI._B

def partei_anteile(s=None):
    """Stimmenanteil je Partei in Prozent, gefragt nach getrennten Listen (wie die Umfragen vor der Listenbildung 2015).
    Dafür rechnet das Wählermodell kurz mit jeder Partei allein und stellt danach die geltenden Listen wieder her."""
    alt = {L: list(ps) for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items()} if s is not None else dict(W._START_LISTEN)
    asc = W.setze_listen({p: [p] for p in W.PARTEIEN})
    a, _ = W.anteile_land(asc=asc)
    W.setze_listen(alt)
    return {p: float(v) * 100 * (1 - W.ANDERE_ANTEIL) for p, v in a.items()}

def _chef(s, p):
    from . import politiker as PO
    q = next((x for x in PO.aktive(s, p) if x.get("chef")), None)
    alt = A.D["CHEFS"].get(p, {"typ": "Loyalist", "anteil": "prinzipientreu", "nachtragend": "normal", "name": p})
    if q: return {"typ": q["typ"], "anteil": q["anteil"], "nachtragend": q["nachtragend"], "name": q["name"]}
    return dict(alt)

def einstellen(s, V):
    """Block 3 auf den Stand im Spiel setzen (Parteien, Umfrage, Chefs, Beziehungswerte, Lager)."""
    B.V.clear(); B.V.update(V); B.P[:] = list(V)
    for p in B.P:
        if p not in B.WZK:
            B.WZK[p] = p if p in A.WZ else None
            if B.WZK[p] is None:
                A.WZ[p] = {m: (1.0 / len(A.ZIEL.get(p, [m])) if m in A.ZIEL.get(p, []) else 0.0) for m in A.MIL}; B.WZK[p] = p
        B.CH[p] = _chef(s, p)
    B.BW.clear(); B.BW.update({(p, q): B.bw(p, q) for p in B.P for q in B.P})
    B.LAGER.clear(); B.LAGER.update({(p, q): B.lagerwert(p, q) >= 0 for p in B.P for q in B.P})
    B.CAND[:] = sorted(B.P, key=lambda x: -V[x])[:2]; B._BC.clear()

def ereignis_listen(s):
    Valle = partei_anteile(s)
    V = {p: v for p, v in Valle.items() if v >= 0.3}            # Parteien ohne nennenswerte Wähler verhandeln nicht (Ü)
    einstellen(s, V)
    alt = sys.argv; sys.argv = ["block3.py", "1"] + LI.REGELN
    try: listen, form = B.ereignis(s.zufall.randrange(10 ** 9))
    finally: sys.argv = alt
    neu = {}
    listen = listen + [[p] for p in Valle if p not in V]
    for L in listen:
        L = sorted(L, key=lambda x: -Valle.get(x, 0))
        name = next((n for n, ps in W._START_LISTEN.items() if sorted(ps) == sorted(L)), None) or "+".join(L)
        neu[name] = L
    from . import themen as TH
    alt = getattr(s, "listen", None) or {L: list(ps) for L, ps in W._START_LISTEN.items()}
    reg = [p for f in (s.regierung.get("koalition") or ()) for p in _V.MITGLIEDER.get(f, [_V.HAUPT[f]])]
    sitzp = [p for p, n in (getattr(s, "sitze_parteien", None) or {}).items() if n] or [p for L, n in s.sitze.items() if n for p in alt.get(L, [L])]
    TH.verdruss_listen(s, alt, neu, getattr(s, "letzte_wahl", None), reg, sitzp)
    s.listen = neu; s.listen_form = {"+".join(sorted(L)): f for L, f in ((k, v) for k, v in form.items())}
    W.setze_listen(s.listen)
    s.melde("Ereignis Listen: " + ", ".join(n for n, ps in neu.items() if len(ps) > 1) + " (gemeinsame Listen)")
    s.abkommen = None

def ereignis_stimmteilung(s):
    """2 Wochen vor der Wahl nach den letzten Umfragen. Nur zwischen Listen, die die Hürde sicher schaffen."""
    if not getattr(s, "listen", None): return
    V = {p: v for p, v in partei_anteile(s).items() if v >= 0.3}; einstellen(s, V)
    paare = B.stimmteilung([list(ps) for ps in s.listen.values() if all(p in V for p in ps)])
    name = {tuple(ps): n for n, ps in s.listen.items()}
    s.abkommen = [(name.get(tuple(A_)), name.get(tuple(B_))) for A_, B_ in paare if tuple(A_) in name and tuple(B_) in name]
    if s.abkommen: s.melde("Stimmteilungsabkommen: " + ", ".join(f"{a} und {b}" for a, b in s.abkommen))

def sitze_an_fraktionen(s, sitze_listen):
    """Sitze je Liste nach Stimmenanteil an die Parteien (größter Rest), dann an ihre Fraktionen,
    ausgegeben unter dem Listennamen der Fraktion, damit der übrige Kern unverändert rechnen kann (Ü)."""
    V = partei_anteile(s)
    je_partei = {}
    for L, n in sitze_listen.items():
        ps = s.listen.get(L, [L])
        tot = sum(V.get(p, 0) for p in ps) or 1
        roh = {p: n * V.get(p, 0) / tot for p in ps}
        fest = {p: int(x) for p, x in roh.items()}
        for p in sorted(roh, key=lambda p: -(roh[p] - fest[p]))[: n - sum(fest.values())]: fest[p] += 1
        je_partei.update(fest)
    fr = {}
    for p, n in je_partei.items():
        f = FRAKTION_DER_PARTEI.get(p) or next((x for L, x in FRAKTION_DER_LISTE.items() if p in W._START_LISTEN.get(L, [])), None) or p
        fr[f] = fr.get(f, 0) + n
    aus = {}
    for f, n in fr.items():
        L = next((L for L, x in FRAKTION_DER_LISTE.items() if x == f), f)
        aus[L] = aus.get(L, 0) + n
    s.sitze_parteien = je_partei
    return aus
