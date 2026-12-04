"""v337 (C) Mobilisierung durch die Politiker einer Partei und Wirksamkeit der Stimme (Wahlbeteiligung und Mobilisierung, Doc v336)."""
import math
from . import waehler as W, modell as MM

def _listen(s):
    return getattr(s, "listen", None) or W._START_LISTEN

def politiker(s):
    """Jeder aktive Politiker hebt die Beteiligung der Anhänger seiner Liste in seinem Milieu um 0,015 mal Zugkraft vom Abstand
    zur Obergrenze, in seiner Heimatregion mal 1,2. Mehrere je Gruppe wie Aktionen in derselben Woche, der stärkste voll,
    jeder weitere halb so viel wie der vorige, zusammen höchstens das Doppelte des stärksten."""
    liste = {p: L for L, ps in _listen(s).items() for p in ps}
    regionen = set(W.M.D["regionen"])
    zug = {}   # (m, L) -> [(wert, heimat)]
    for q in s.politiker:
        if q.get("status") != "aktiv": continue
        L = liste.get(q.get("partei"))
        if not L or L not in MM.LN: continue
        mf = 1.75 if q.get("typ") == "Volkstribun" else 1.5
        zug.setdefault((q["milieu"], L), []).append((q.get("bek", 0) / 100 * q.get("bel", 50) / 50 * mf, q.get("heimat")))
    def summe(werte):
        werte = sorted(werte, reverse=True)
        if not werte: return 0.0
        t = sum(w * 0.5 ** i for i, w in enumerate(werte))
        return min(t, 2 * werte[0])
    MM.MOB.clear()
    # v338 (Lücke 42) Protestparteien mobilisieren in ihren Zielmilieus anderthalbfach, solange sie nicht regieren
    import sys
    A = sys.modules["abgeleitet"]; from .regierung import _V
    koal_p = {p for f in (s.regierung.get("koalition") or ()) for p in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)])}
    protest = {L for L, ps in _listen(s).items() for p in ps if A.TYP.get(p) == "Protest" and p not in koal_p}
    from . import politiker as _PO
    tribun = {L for L, ps in _listen(s).items() for p in ps if (_PO.chef(s, p) or {}).get("typ") == "Volkstribun"}
    def pf(m, L):
        z = any(m in (A.ZIEL.get(p) or []) for p in _listen(s)[L])
        return (1.5 if L in protest and z else 1.0) * (1.1 if L in tribun and z else 1.0)   # v338 (Lücke 67) Volkstribun +10 %
    for (m, L), lst in zug.items():
        MM.MOB.setdefault((m, None), {})[L] = 0.015 * summe([w for w, h in lst]) * pf(m, L)
        for r in {h for w, h in lst if h in regionen}:
            MM.MOB.setdefault((m, r), dict(MM.MOB.get((m, None), {})))
    for (m, r), d in list(MM.MOB.items()):
        if r is None: continue
        for L in list(d):
            lst = zug.get((m, L), [])
            d[L] = 0.015 * summe([w * (1.2 if h == r else 1.0) for w, h in lst]) * pf(m, L)
    # Regionaleinträge müssen alle Listen des Milieus enthalten
    for (m, r), d in MM.MOB.items():
        if r is None: continue
        for L, v in MM.MOB[(m, None)].items(): d.setdefault(L, v)

def wirksamkeit(s, anteile):
    """Nutzen sinkt bei allen Wählern um 0,4 mal die Chance, an der Hürde zu scheitern, nach der letzten öffentlichen Umfrage
    und einem Messfehler von 1 Punkt (S)."""
    W.WIRK.clear()
    for L, ps in _listen(s).items():
        a = 100 * anteile.get(L, 0.0)
        from . import sitze as _SZ
        pf = 0.5 * (1 + math.erf((_SZ.HUERDE * 100 - a) / (1.0 * math.sqrt(2))))
        for p in ps: W.WIRK[p] = -0.4 * pf

UMFRAGE_JAN_2015 = {"Kulanu": 8}   # v338 Sitze in den Umfragen vom Januar 2015 für Parteien ohne Sitz (Globes 28.1.2015, Yachad 0)

def sichtbarkeit(s):
    """v337 (Lücke 5) Eine Partei ohne Sitz in der Knesset zählt nur zum Anteil v, Bekanntheit ihres bekanntesten Politikers
    durch 85 mal (0,5 plus 0,5 mal W durch W plus 50), höchstens 1. W ist ihr Wahlkampfwert im Feld, gemittelt über ihre
    Zielmilieus (Ü). Sitze sind die der laufenden Knesset.
    v338 (Entscheidung vom 4. Dezember 2026) sichtbar ist auch, wer in der letzten öffentlichen Umfrage über der Hürde liegt,
    über solche Parteien berichten die Medien. Beim Start gelten die Umfragen vom Januar 2015 (Kulanu 8 bis 9 Sitze, Globes)."""
    import math
    sitze = getattr(s, "sitze_vor_wahl", None) or {}
    wk = getattr(s, "wk", None)
    W.SICHT.clear()
    um = s.umfragen[-1][1] if getattr(s, "umfragen", None) else None
    listen = getattr(s, "listen", None) or W._START_LISTEN
    for p in W.PARTEIEN:
        if sitze.get(p, 0) > 0: continue
        if um is None:
            if UMFRAGE_JAN_2015.get(p, 0) > 0: continue
        elif um.get(next((L for L, ps in listen.items() if p in ps), p), 0) > 0: continue
        bek = max([q.get("bek", 0) for q in s.politiker if q.get("partei") == p and q.get("status") == "aktiv"] or [0])
        w = 0.0
        if wk:
            L = next((L for L, d in wk["listen"].items() if p in d["ps"]), None)
            if L:
                from . import wahlkampf as WK
                Wd = wk["w"][L]; ziele = wk["listen"][L]["ziele"] or W.MIL
                rs = list(W.M.D["regionen"])
                w = sum(WK._wert_feld(Wd, r, m) for m in ziele for r in rs) / (len(ziele) * len(rs))
        v = min(1.0, bek / 85 * (0.5 + 0.5 * w / (w + 50)))
        W.SICHT[p] = math.log(max(v, 0.01)) if v < 1 else 0.0
