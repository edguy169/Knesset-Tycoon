"""Beliebtheit mit Ruhewert und Rückkehr (Doc v338, Bekanntheit und Beliebtheit). Ein Viertel jedes Stoßes geht dauerhaft in
den Ruhewert (20 bis 80), alle 4 Wochen schließen sich 5 % des Abstands, mit Propaganda Center unter dem Ruhewert 7,5 oder 10 %.
Grenzen 1 bis 99 und höchstens 40 vom Ruhewert. Alle Werte (S) wie im Doc."""
import sys
from . import waehler as W

import os as _os_r
# 155 (Folgeauftrag zu v21, Punkt 2 b, Wert S, gebaut und markiert). Lapids Beliebtheit 45 vom Januar 2015 ist der Tiefpunkt nach
# 21 Monaten als Finanzminister, sein Ruhewert liegt höher (60). In der Opposition erholt er sich wie echt 2016 und 2017. Vorher
# blieb er bei 45, sein Ansehen lag unter 50 und Yesh Atid in den Umfragen 2016 bis 2018 bei 12 bis 14 Sitzen (echt 21 bis 23)
RUHE_START = {"Avigdor Lieberman": 65.0, "Yair Lapid": float(_os_r.environ.get("KT_LAPID", "60"))}   # v338 (Lücke 98) eigener Ruhewert neben dem Startwert (Doc)

def neu(s):
    for p in s.politiker:
        p.setdefault("ruhe", float(RUHE_START.get(p["name"], p["bel"]))); p.setdefault("abnutzung", 0.0)
    s.chef_vorher = {}; s.laune_vorher = None

def stoss(p, d):
    p.setdefault("ruhe", float(p["bel"]))
    p["bel"] = p["bel"] + d
    p["ruhe"] = max(20.0, min(80.0, p["ruhe"] + d / 4))
    p["bel"] = max(1.0, min(99.0, max(p["ruhe"] - 40, min(p["ruhe"] + 40, p["bel"]))))

def _laune_schnitt(s):
    from . import milieus
    L = milieus.laune(s); tot = 0.0; n = 0.0
    for m in W.MIL:
        g = sum(R["wb"] * R["anteile"][m] for R in W.M.D["regionen"].values())
        an = W.M.D["anteile"][m]
        lm = sum(an.get(a, 0) * L.get((m, a), 0.0) for a in ("prag", "prinz", "kompr")) / (sum(an.get(a, 0) for a in ("prag", "prinz", "kompr")) or 1)
        tot += g * lm; n += g
    return tot / n if n else 0.0

def woche(s):
    from .politiker import aktive, chef
    # neuer Chef +5
    for partei in {p["partei"] for p in aktive(s) if p.get("partei")}:
        ch = chef(s, partei)
        if ch and s.chef_vorher.get(partei) not in (None, ch["name"]): stoss(ch, 5)
        if ch: s.chef_vorher[partei] = ch["name"]
    # Rückkehr zum Ruhewert, v338 (Lücke 124) je Woche umgerechnet
    for p in aktive(s):
        r = p.setdefault("ruhe", float(p["bel"]))
        q = 0.05
        if p["bel"] < r and getattr(s, "fin", None) and p.get("partei") in s.fin:
            q = {0: 0.05, 1: 0.075, 2: 0.10}[s.fin[p["partei"]]["center"]]
        p["bel"] += (r - p["bel"]) * (1 - (1 - q) ** 0.25)
        if p.get("stoss_recht"): p["stoss_recht"] *= (1 - q) ** 0.25   # 194, der Rest der Stöße aus Verfahren klingt mit ab
    if s.datum.toordinal() % 28 >= 7: return   # die Regierungsbilanz vergleicht Monat mit Monat
    # Regierungsbilanz für den Ministerpräsidenten
    mp = next((p for p in aktive(s) if p.get("amt") == "Ministerpräsident"), None)
    l = _laune_schnitt(s)
    if mp and s.laune_vorher is not None:
        if l - s.laune_vorher >= 2: stoss(mp, 1)
        elif l - s.laune_vorher <= -2: stoss(mp, -1)
    s.laune_vorher = l
    ministerbilanz(s)
    # Abnutzung, je volles Jahr im Amt −1 im Ruhewert, höchstens 10, ohne Amt +1 im Jahr zurück
    for p in aktive(s):
        if p.get("amt") == "Ministerpräsident":
            p.setdefault("abnutzung", 0.0); p.setdefault("ruhe", float(p["bel"]))   # v338 auch für später entstandene Politiker
            if p["abnutzung"] < 10: p["abnutzung"] += 1 / 13; p["ruhe"] = max(20.0, p["ruhe"] - 1 / 13)
        elif p.get("abnutzung", 0) > 0:
            d = min(p["abnutzung"], 1 / 13); p["abnutzung"] -= d; p["ruhe"] = min(80.0, p["ruhe"] + d)

def wahl(s, alt, neu):
    """Spitzenkandidat, +1 je Sitz über der Erwartung, −1 je Sitz darunter, höchstens 10. v338 (Entscheidung vom 4. Dezember 2026)
    Erwartung ist der Schnitt der letzten 3 öffentlichen Umfragen, ein erwarteter Verlust ist schon in der Beliebtheit (Lapid 2015).
    Bei gemeinsamen Listen nach dem Anteil der Partei an den Sitzen der Liste. Ohne Umfrage zu ihrer Liste gelten die alten Sitze."""
    from .politiker import chef
    um = (getattr(s, "umfragen", None) or [])[-3:]
    listen = getattr(s, "listen", None) or W._START_LISTEN
    erw = {}
    for p in set(alt) | set(neu):
        L = next((L for L, ps in listen.items() if p in ps), p); ps = listen.get(L, [p])
        werte = [u[1][L] for u in um if L in u[1]]
        if not werte: erw[p] = alt.get(p, 0); continue
        tl = sum(neu.get(q, 0) for q in ps)
        erw[p] = sum(werte) / len(werte) * (neu.get(p, 0) / tl if tl > 0 else 1 / len(ps))
    for partei in set(alt) | set(neu):
        ch = chef(s, partei)
        if ch: stoss(ch, max(-10, min(10, round(neu.get(partei, 0) - erw.get(partei, 0)))))

def gesetz(s, g, reize_vorher):
    """Minister des Ressorts +2, wenn das Gesetz die Zufriedenheit im Schnitt hebt, −2, wenn es sie senkt."""
    A = sys.modules["abgeleitet"]
    r = A.G.get(g, {}).get("ressort")
    neu_r = s.reize[reize_vorher:]
    if not r or not neu_r: return
    w = sum(x[1] * sum(R["wb"] * R["anteile"][x[0]] for R in W.M.D["regionen"].values()) for x in neu_r if x[2] == "regierung")
    minister = next((p for p in s.politiker if p.get("amt") == r and p.get("status") == "aktiv"), None)
    if minister and abs(w) > 0: stoss(minister, 2 if w > 0 else -2)

def koalition_verhasst(s):
    """Koalition mit einer Partei, die für eigene Zielmilieus verhasst ist, Chef −10."""
    A = sys.modules["abgeleitet"]
    from .regierung import _V
    from .politiker import chef
    koal = tuple(s.regierung.get("koalition") or ()) + tuple(s.regierung.get("tolerierer") or ())   # v338 (Lücke 162) auch Tolerierer
    for f in koal:
        p = _V.HAUPT[f]; ch = chef(s, p)
        if not ch: continue
        for q in koal:
            if q == f: continue
            if any(A.REL[m].get(z, 0) <= -2 for m in A.ZIEL.get(p, []) for z in A.ZIEL.get(_V.HAUPT[q], [])):
                stoss(ch, -10); break

MINISTER_STOSS = 20.0   # (S) Punkte Ansehen je voller Stufe Druck einer Kennzahl seines Ressorts
def ministerbilanz(s):
    """Entscheidung von Pascal vom 6. Dezember 2026 (zu Bericht v8, Entscheidung 9). Das Ansehen eines Ministers reagiert auf die
    Kennzahlen seines Ressorts, gezählt wird nur die Veränderung seit seinem Amtsantritt, Monat für Monat. Verschlechtert sich der Druck
    (Mittel über die Milieus nach Größe, mit dem Gewicht der Kennzahl im Milieu), bekommt er einen Stoß von minus 20 Punkten je voller
    Stufe (S), verbessert er sich, die Hälfte davon nach oben (Freude halb wie bei der Laune), aber nie über den Stand beim Amtsantritt
    hinaus. Gilt für alle Minister, über den Kandidaten wirkt es auf die Partei, wenn der Minister ihr Chef ist."""
    if "ministerbilanz" in W._os_aus(): return
    from . import milieus as MI
    from .politiker import aktive
    A = sys.modules["abgeleitet"]
    gm = {m: sum(R["wb"] * R["anteile"][m] for R in W.M.D["regionen"].values()) for m in W.MIL}; tot = sum(gm.values()) or 1.0
    dr = {}
    for (r, m, k), x in MI.ressort_druck(s).items(): dr[r] = dr.get(r, 0.0) + gm[m] / tot * x
    for p in aktive(s):
        r = p.get("amt")
        if r not in A.RESSORTS: p.pop("amt_druck", None); continue
        x = dr.get(r, 0.0); st = p.get("amt_druck")
        if not st or st[0] != r: p["amt_druck"] = [r, x, x]; continue   # Ressort, Stand beim Amtsantritt, letzter Stand
        alt = max(st[2], st[1]); neu = max(x, st[1])                    # nur der Teil über dem Stand beim Amtsantritt
        d = neu - alt
        if abs(d) > 1e-9: stoss(p, -MINISTER_STOSS * d if d > 0 else -0.5 * MINISTER_STOSS * d)
        st[2] = x

UMFRAGE_STOSS = 0.5; UMFRAGE_STOSS_MAX = 3.0   # (S) je Sitz Änderung des Umfrageschnitts, höchstens je Termin
def umfrage(s):
    """Folgeauftrag zu v9, Punkt 5. Die Beliebtheit des Chefs folgt den Umfragen. An jedem Umfragetermin bekommt der Chef jeder Partei
    einen Stoß nach der Änderung des Umfrageschnitts seiner Liste (Mittel der letzten 3 Termine) seit dem letzten Termin, 0,5 je Sitz,
    höchstens 3 je Termin (S). Bei gemeinsamen Listen nach dem Anteil der Partei an den Knessetsitzen der Liste wie in wahl. Gilt für
    alle Chefs, auch den Ministerpräsidenten. Am Wahltag belohnt wahl nur die Überraschung gegen die letzten Umfragen, der Schnitt
    wird dort neu angesetzt, damit nichts doppelt zählt."""
    if "umfrage_stoss" in W._os_aus(): return
    from .politiker import chef
    um = getattr(s, "umfragen_schnitt", None) or []
    if not um: return
    listen = getattr(s, "listen", None) or W._START_LISTEN
    jetzt = {L: sum(u.get(L, 0.0) for u in um) / len(um) for L in listen}
    alt = getattr(s, "umfrage_stoss_stand", None) or {}
    sp = getattr(s, "sitze_parteien", None) or {}
    for L, ps in listen.items():
        if L not in alt or alt[L][1] != tuple(ps): continue   # neue oder umgebaute Liste, erst ab dem nächsten Termin
        d = jetzt[L] - alt[L][0]
        if abs(d) < 1e-9: continue
        tl = sum(sp.get(q, 0) for q in ps)
        for q in ps:
            ch = chef(s, q)
            if not ch: continue
            ant = (sp.get(q, 0) / tl) if tl > 0 else 1.0 / len(ps)
            x = max(-UMFRAGE_STOSS_MAX, min(UMFRAGE_STOSS_MAX, UMFRAGE_STOSS * d * ant))
            # Entscheidung H (Folgeauftrag zu v11). Der Stand der Umfragen drückt oder hebt die Beliebtheit dauerhaft. Der Stoß geht
            # deshalb ganz in den Ruhewert statt zu einem Viertel, die Summe der Stöße seit der Wahl ist der Stand gegen das Ergebnis.
            # Kein zweiter Stoß daneben, also nichts doppelt. Schalter umfrage_ruhe stellt das Viertel wieder her
            if "umfrage_ruhe" in W._os_aus(): stoss(ch, x)
            else:
                ch.setdefault("ruhe", float(ch["bel"])); ch["ruhe"] = max(20.0, min(80.0, ch["ruhe"] + x))
                ch["bel"] = max(1.0, min(99.0, max(ch["ruhe"] - 40, min(ch["ruhe"] + 40, ch["bel"] + x))))
    s.umfrage_stoss_stand = {L: (jetzt[L], tuple(ps)) for L, ps in listen.items()}

def umfrage_verlust(s, partei):
    """Folgeauftrag zu v10, Punkt 1. Sitze, die die Partei nach dem Umfrageschnitt gegen ihr letztes Wahlergebnis verloren hat, nur
    wenn ihr Chef nach den Umfragen schwach ist (umfrage_schwach). Bei gemeinsamen Listen nach dem Anteil der Partei an den Sitzen
    der Liste. Spiegelbild der Wahlbilanz in der Abstimmung über den Vorsitz."""
    if not umfrage_schwach(s, partei): return 0.0
    um = s.umfragen_schnitt; sp = s.sitze_parteien
    listen = getattr(s, "listen", None) or W._START_LISTEN
    L = next((L for L, ps in listen.items() if partei in ps), None)
    wahl_ = sum(sp.get(q, 0) for q in listen[L])
    return max(0.0, wahl_ - sum(u.get(L, 0.0) for u in um) / len(um)) * sp.get(partei, 0) / wahl_

def umfrage_schwach(s, partei):
    """Folgeauftrag zu v9, Punkt 6. Ein Chef gilt auch als schwach, wenn der Umfrageschnitt seiner Liste mindestens ein Viertel unter
    ihrem letzten Wahlergebnis liegt (S). Gerechnet für die Liste, auf der die Partei heute steht, gegen die Sitze ihrer Parteien."""
    if "umfrage_schwach" in W._os_aus(): return False
    um = getattr(s, "umfragen_schnitt", None) or []
    sp = getattr(s, "sitze_parteien", None) or {}
    if len(um) < 3 or not sp: return False
    listen = getattr(s, "listen", None) or W._START_LISTEN
    L = next((L for L, ps in listen.items() if partei in ps), None)
    if L is None: return False
    wahl_ = sum(sp.get(q, 0) for q in listen[L])
    if wahl_ < 3: return False
    return sum(u.get(L, 0.0) for u in um) / len(um) <= 0.75 * wahl_
