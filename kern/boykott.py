"""v338 (Lücke 19, Doc Laune und Tempo Zeile Boykott) Wege in den Boykott und heraus. Schätzwerte (S) wie im Doc."""
import math, sys
from . import waehler as W, modell as MM

def _verschieben(s, m, von, nach, x):
    an = W.M.D["anteile"][m]; x = min(x, an.get(von, 0.0))
    if x <= 0: return 0.0
    an[von] -= x; an[nach] = an.get(nach, 0.0) + x
    rl = getattr(s, "ruhelage", {}).get(m)
    if rl is not None: rl[von] = max(0.0, rl.get(von, 0.0) - x); rl[nach] = rl.get(nach, 0.0) + x
    return x

def _neu_rechnen(s): W.setze_listen(getattr(s, "listen", None) or W._START_LISTEN)

def wahl(s):
    """Je Knessetwahl gehen 10 % der Boykotteure mal s mal (1 minus Chance der Liste, an der Hürde zu scheitern) zu den
    Kompromisslosen. s ist W durch (W plus 50) der stärksten Liste mit dem Milieu als Zielmilieu, gemittelt über die Regionen."""
    from . import sitze as SZ
    wk = getattr(s, "wk", None)
    if not wk: return
    listen = wk["listen"]; um = getattr(s, "umfrage_anteile", {}) or {}
    reg = list(W.M.D["regionen"]); bewegt = False
    for m in W.MIL:
        b = W.M.D["anteile"][m].get("boykott", 0.0)
        if b <= 0: continue
        tot = sum(W.M.D["regionen"][r]["wb"] * W.M.D["regionen"][r]["anteile"][m] for r in reg) or 1.0
        best = 0.0
        for L, d in listen.items():
            if not any(m in (MM.ZIELMILIEUS.get(p) or []) for p in d["ps"]): continue
            Wd = wk["w"][L]; x = 0.0
            for r in reg:
                w = (Wd["feld"].get(("*", m), 0.0) + Wd["feld"].get((r, m), 0.0) + Wd["feld_rest"].get(("*", m), 0.0)
                     + Wd["feld_rest"].get((r, m), 0.0) + Wd["netz"].get(m, 0.0) + Wd["netz_rest"].get(m, 0.0))
                x += W.M.D["regionen"][r]["wb"] * W.M.D["regionen"][r]["anteile"][m] / tot * w / (w + 50)
            a = 100 * float(um.get(L, 0.0)); pf = 0.5 * (1 + math.erf((SZ.HUERDE * 100 - a) / (0.8 * math.sqrt(2))))
            # v338 (Lücken 42, 166) der Bonus der Protestpartei gilt nur, solange sie nicht regiert
            from .regierung import _V as _VV
            koal_p = {x for f_ in (s.regierung.get("koalition") or ()) for x in _VV.MITGLIEDER.get(f_, [_VV.HAUPT.get(f_)])}
            prot = 1.5 if any(sys.modules["abgeleitet"].TYP.get(p) == "Protest" and p not in koal_p for p in d["ps"]) else 1.0
            best = max(best, x * (1 - pf) * prot)
        if best > 0 and _verschieben(s, m, "boykott", "kompr", 0.10 * b * best) > 0: bewegt = True
    if bewegt: _neu_rechnen(s)

def jahr(s):
    """Je Jahr 5 % der Kompromisslosen mal Verdruss durch 100 in den Boykott, nur wo es Boykott gibt (Ü)."""
    bewegt = False
    for m in W.MIL:
        an = W.M.D["anteile"][m]
        if "boykott" not in an: continue
        v = getattr(s, "verdruss", {}).get(m, 0.0)
        from . import milieus as MI
        st = MI.strategisch(s, m); v *= 1.0 - st   # 278 wer die Regierung loswerden will und kann, geht wählen
        if _verschieben(s, m, "boykott", "kompr", 0.10 * st * an.get("boykott", 0.0)) > 0: bewegt = True
        if v > 0 and _verschieben(s, m, "kompr", "boykott", 0.05 * an.get("kompr", 0.0) * v / 100) > 0: bewegt = True
    if bewegt: _neu_rechnen(s)

def aufruf(s, rnd):
    """Ereignis Listen. Bei Ultraorthodoxen (Rat) und arabischen Bürgern mit Chance Verdruss durch 100 ein Boykottaufruf,
    ein Zehntel der Kompromisslosen geht in den Boykott."""
    bewegt = False
    for m in ("Ultraorthodoxe", "Arabische Bürger"):
        v = getattr(s, "verdruss", {}).get(m, 0.0)
        if rnd.random() < v / 100:
            if _verschieben(s, m, "kompr", "boykott", 0.1 * W.M.D["anteile"][m].get("kompr", 0.0)) > 0:
                bewegt = True; s.melde(f"Boykottaufruf im Milieu {m}")
    if bewegt: _neu_rechnen(s)
