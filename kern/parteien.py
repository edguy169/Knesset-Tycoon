"""Block J, Haltung neuer Parteien, Position aus den Haltungen und Programmwechsel über die Zielmilieus (Doc v336,
Haltung neuer Parteien, Gründung und Position einer Partei, Parteitypen Zeile Wachsen).
Ü: das Streitgesetz einer Abspaltung ist das Kerninteresse mit dem größten Unterschied zwischen Flügel und Mutter."""
import sys
from . import waehler as W, modell as MM

def _A(): return sys.modules["abgeleitet"]

def haltung_neu(p, mutter=None, streit=None):
    """Für jedes Kerninteresse der erste passende Schritt, eigene Kernachse, Zielmilieus, Position."""
    A = _A()
    for g in A.KI:
        ax = A.G.get(g, {}).get("achsen", {})
        st = A.D["ST"].get(p, {})
        kern = any(st.get(a, 0) == 3 for a in ax)
        A.KI[g].pop(p, None)
        if kern: h = A.wunsch(p, g)[0]
        else:
            zm = [m for m in A.ZIEL.get(p, []) if g in A.KI_MIL and m in A.KI_MIL[g][0]]
            if zm: h = A.KI_MIL[g][1]
            elif ax and all(st.get(a, 0) == 1 for a in ax): h = 0   # Randachse
            else: h = A.wunsch(p, g)[0]
        if streit == g and mutter: h = -A.KI[g].get(mutter, 0) or h
        A.KI[g][p] = h

def fusion_haltung(neu, a, b):
    """Bei Widerspruch gewinnt der Partner, für dessen Zielmilieus das Gesetz Kerninteresse ist, sonst der größere (a)."""
    A = _A()
    for g in A.KI:
        ha, hb = A.KI[g].get(a, 0), A.KI[g].get(b, 0)
        A.KI[g][neu] = hb if (ha != hb and A.ki_eigen(b, g) and not A.ki_eigen(a, g)) else ha

def position_aus_haltung(p, g, neue_option):
    """Legt eine Partei eine abweichende Haltung fest, verschiebt sich ihre Position um die Änderung des nach der Spanne
    gewichteten Mittels ihrer Haltungen auf dieser Achse."""
    A = _A()
    for a, e in A.G[g]["achsen"].items():
        if e["betrag"]: continue
        werte = [o[1] for o in e["opts"]]; spanne = max(werte) - min(werte)
        alt = min(werte, key=lambda v: abs(v - A.POS[p][a]))
        neu = e["opts"][neue_option][1]
        gesamt = sum(max(o[1] for o in x["achsen"][a]["opts"]) - min(o[1] for o in x["achsen"][a]["opts"])
                     for x in A.G.values() if a in x["achsen"] and not x["achsen"][a]["betrag"]) or spanne
        A.POS[p][a] = max(-100.0, min(100.0, A.POS[p][a] + (neu - alt) * spanne / gesamt))
    A.wr_leeren()

PLATZ = {"Klientel": 2, "Programm": 2, "Protest": 4, "Personen": 4, "Brücke": 4}

def programmwechsel(s):
    """Druck der Mitglieder auf die Zielmilieus, vor jeder Knessetwahl (beim Ereignis Listen). Ein Milieu, das kein
    Zielmilieu ist und mehr Mitglieder hat als das schwächste, kommt dazu, wenn Platz ist und es zu keinem Zielmilieu
    bei −1 oder −2 steht. Sonst ersetzt es das schwächste, außer der Chef ist ein Überzeugter. Wer verliert, +15 Groll."""
    A = _A()
    from .politiker import chef
    from .regierung import _V
    from .politiker import FRAKTION_DER_PARTEI
    for p, f in getattr(s, "fin", {}).items():
        mit = f.get("mitglieder") or {}
        ziel = list(MM.ZIELMILIEUS.get(p) or [])
        if not ziel or not mit: continue
        schwach = min(ziel, key=lambda m: mit.get(m, 0.0))
        kand = [m for m in mit if m not in ziel and mit[m] > mit.get(schwach, 0.0)
                and all(A.REL[m].get(z, 0) > -1 for z in ziel)]
        if not kand: continue
        m = max(kand, key=lambda x: mit[x])
        ch = chef(s, p); typ = A.TYP.get(p, "Programm")
        fr = FRAKTION_DER_PARTEI.get(p)
        if len(ziel) < PLATZ.get(typ, 2): ziel.append(m)
        elif ch and ch["typ"] == "Überzeugter": continue
        else:
            ziel[ziel.index(schwach)] = m
            if fr:
                for a in ("prag", "prinz", "kompr"):
                    s.gruppen_groll[(fr, schwach, a)] = min(100.0, s.gruppen_groll.get((fr, schwach, a), 0.0) + 15)
        if fr:
            for a in ("prag", "prinz", "kompr"):
                if m not in ziel: s.gruppen_groll[(fr, m, a)] = min(100.0, s.gruppen_groll.get((fr, m, a), 0.0) + 15)
        MM.ZIELMILIEUS[p] = ziel; A.D["ZIEL"][p] = list(ziel)
        s.melde(f"{p} nimmt {m} als Zielmilieu auf" + (f" und gibt {schwach} auf" if schwach not in ziel else ""))
