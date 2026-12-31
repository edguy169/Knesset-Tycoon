"""Beliebtheit mit Ruhewert und Rückkehr (Doc v338, Bekanntheit und Beliebtheit). Ein Viertel jedes Stoßes geht dauerhaft in
den Ruhewert (20 bis 80), alle 4 Wochen schließen sich 5 % des Abstands, mit Propaganda Center unter dem Ruhewert 7,5 oder 10 %.
Grenzen 1 bis 99 und höchstens 40 vom Ruhewert. Alle Werte (S) wie im Doc."""
import sys
from . import waehler as W

import os as _os_r
# 155 (Folgeauftrag zu v21, Punkt 2 b, Wert S, gebaut und markiert). Lapids Beliebtheit 45 vom Januar 2015 ist der Tiefpunkt nach
# 21 Monaten als Finanzminister, sein Ruhewert liegt höher (60). In der Opposition erholt er sich wie echt 2016 und 2017. Vorher
# blieb er bei 45, sein Ansehen lag unter 50 und Yesh Atid in den Umfragen 2016 bis 2018 bei 12 bis 14 Sitzen (echt 21 bis 23)
# Sammelentscheidung vom 10. Dezember 2026 (Folgeauftrag 2 zu v29, Punkt 2). Der Ruhewert steht jetzt in den Startdaten (Feld ruhe in
# daten/politiker_2015.json, Lieberman 65, Lapid 60), hier nur noch der Messwert KT_LAPID
RUHE_START = {"Yair Lapid": float(_os_r.environ["KT_LAPID"])} if _os_r.environ.get("KT_LAPID") else {}   # v338 (Lücke 98) eigener Ruhewert neben dem Startwert (Doc)

def neu(s):
    for p in s.politiker:
        if p["name"] in RUHE_START: p["ruhe"] = RUHE_START[p["name"]]
        p.setdefault("ruhe", float(p["bel"])); p["ruhe"] = float(p["ruhe"]); p.setdefault("abnutzung", 0.0)
    s.chef_vorher = {}; s.laune_vorher = None

def stoss(p, d):
    if W._WN.AN:   # 69, überall gleich, mal Bekanntheit
        k = max(0.0, min(100.0, float(p.get("bek") or 0))) / 100
        for m in W.MIL: stoss_milieu(p, m, d * k)
        return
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

# 230 (Folgeauftrag 2 zu v25, Punkt 2, Entscheidung von Pascal, Werte S). Regieren polarisiert. Regierungsbilanz und Abnutzung
# verschieben die Beliebtheit des Ministerpräsidenten in jedem Milieu nach dessen eigener Laune mit der Regierung, nicht mehr den
# Landeswert. Je Milieu ein Versatz zur Beliebtheit (bel_m) mit eigenem Ruhewert (ruhe_m), dieselben Regeln wie beim Landeswert
# (ein Viertel des Stoßes in den Ruhewert, Rückkehr 5 % je 4 Wochen, Abnutzung 1 je Jahr, höchstens 10). Abnutzung nur in Milieus, gegen
# die regiert wird (Laune unter 0), ohne Amt kehrt sie zurück. Das Wählermodell liest den Versatz je Milieu (kern/modell.py, BEL_OFF).
# Schalter KT_AUS=beliebtheit_milieu
BEL_MILIEU_AN = "beliebtheit_milieu" not in (_os_r.environ.get("KT_AUS") or "").split(",")
VERHASST_MILIEU = "verhasst_milieu" not in (_os_r.environ.get("KT_AUS") or "").split(",")   # EB, Entscheidung von Pascal im Folgeauftrag zu v26, IM STANDARD
def _laune_milieu(s):
    from . import milieus
    L = milieus.laune(s); out = {}
    for m in W.MIL:
        an = W.M.D["anteile"][m]
        out[m] = sum(an.get(a, 0) * L.get((m, a), 0.0) for a in ("prag", "prinz", "kompr")) / (sum(an.get(a, 0) for a in ("prag", "prinz", "kompr")) or 1)
    return out
def stoss_milieu(p, m, d):
    bm = p.setdefault("bel_m", {}); rm = p.setdefault("ruhe_m", {})
    rm[m] = max(-30.0, min(30.0, rm.get(m, 0.0) + d / 4))
    bm[m] = max(rm[m] - 40, min(rm[m] + 40, bm.get(m, 0.0) + d))
    if W._WN.AN: W._WN.schnitt_setzen(p)
def _bk(p): return max(0.0, min(100.0, float(p.get("bek") or 0))) / 100 if W._WN.AN else 1.0
def _bel_off_setzen(s):
    import kern.modell as _MMo
    from .politiker import aktive
    _MMo.BEL_OFF.clear()
    if not BEL_MILIEU_AN: return
    for p in aktive(s):
        bm = p.get("bel_m")
        if bm and any(abs(v) > 1e-9 for v in bm.values()): _MMo.BEL_OFF[p["name"]] = dict(bm)

VERBLASSEN = 0.5 ** (1 / (3 * 52))   # 285
def woche(s):
    from .politiker import aktive, chef
    from .themen import _koal_parteien; _koal = _koal_parteien(s)
    # neuer Chef +5
    for partei in sorted({p["partei"] for p in aktive(s) if p.get("partei")}):
        ch = chef(s, partei)
        if ch and s.chef_vorher.get(partei) not in (None, ch["name"]): stoss(ch, 5)
        if ch: s.chef_vorher[partei] = ch["name"]
    # Rückkehr zum Ruhewert, v338 (Lücke 124) je Woche umgerechnet
    for p in aktive(s):
        r = p.setdefault("ruhe", float(p["bel"]))
        q = 0.05
        if p["bel"] < r and getattr(s, "fin", None) and p.get("partei") in s.fin:
            q = {0: 0.05, 1: 0.075, 2: 0.10}[s.fin[p["partei"]]["center"]]
        if not W._WN.AN: p["bel"] += (r - p["bel"]) * (1 - (1 - q) ** 0.25)
        if p.get("stoss_recht"): p["stoss_recht"] *= (1 - q) ** 0.25   # 194, der Rest der Stöße aus Verfahren klingt mit ab
        if W._WN.AN and p.get("chef") and p.get("milieu") in W.MIL: p.setdefault("bel_m", {}).setdefault(p["milieu"], 0.0)   # 285
        if BEL_MILIEU_AN and p.get("bel_m"):   # 230, der Versatz je Milieu kehrt genauso zu seinem Ruhewert zurück
            rm = p.setdefault("ruhe_m", {})
            if W._WN.AN:
                # 285 (31. Dezember 2026, Herzog, Lapid, Gantz, Eisenkot) Was jemand geleistet hat, verblasst, zur Hälfte in 3 Jahren (S). Und wer
                # Jahr für Jahr als Chef in der Opposition sitzt, nutzt sich bei den eigenen Leuten ab, 3 Punkte im Jahr, höchstens 15 (S).
                # Vorher blieb jeder Gewinn liegen, Lapid stand 2019 im Zentrum bei 89 bis 99, Gantz als Hoffnungsträger bei 75
                for m in rm: rm[m] *= VERBLASSEN
                if p.get("chef") and p.get("partei") and p["partei"] not in _koal and p.get("milieu") in W.MIL and rm.get(p["milieu"], 0.0) > -15.0: rm[p["milieu"]] = rm.get(p["milieu"], 0.0) - 3.0 / 52
            for m in p["bel_m"]: p["bel_m"][m] += (rm.get(m, 0.0) - p["bel_m"][m]) * (1 - (1 - q) ** 0.25)
            if W._WN.AN: W._WN.schnitt_setzen(p)
    if s.datum.toordinal() % 28 >= 7: _bel_off_setzen(s); return   # die Regierungsbilanz vergleicht Monat mit Monat
    # Regierungsbilanz für den Ministerpräsidenten
    mp = next((p for p in aktive(s) if p.get("amt") == "Ministerpräsident"), None)
    if BEL_MILIEU_AN:
        lm = _laune_milieu(s); alt_m = getattr(s, "laune_vorher_m", None)
        if mp and alt_m is not None:
            for m in W.MIL:
                if lm[m] - alt_m.get(m, 0.0) >= 2: stoss_milieu(mp, m, _bk(mp))
                elif lm[m] - alt_m.get(m, 0.0) <= -2: stoss_milieu(mp, m, -_bk(mp))
        s.laune_vorher_m = lm
    else:
        l = _laune_schnitt(s)
        if mp and s.laune_vorher is not None:
            if l - s.laune_vorher >= 2: stoss(mp, 1)
            elif l - s.laune_vorher <= -2: stoss(mp, -1)
        s.laune_vorher = l
    ministerbilanz(s)
    # Abnutzung, je volles Jahr im Amt −1 im Ruhewert, höchstens 10, ohne Amt +1 im Jahr zurück
    for p in aktive(s):
        if BEL_MILIEU_AN:
            # 230, je Milieu, nur wo gegen das Milieu regiert wird (Laune unter 0), ohne Amt zurück
            ab = p.setdefault("abnutzung_m", {}); rm = p.setdefault("ruhe_m", {})
            if p.get("amt") == "Ministerpräsident":
                for m in W.MIL:
                    if lm[m] < 0 and ab.get(m, 0.0) < 10: ab[m] = ab.get(m, 0.0) + 1 / 13; rm[m] = rm.get(m, 0.0) - 1 / 13; p.setdefault("bel_m", {}).setdefault(m, 0.0)
            else:
                for m in list(ab):
                    if ab[m] > 0: d = min(ab[m], 1 / 13); ab[m] -= d; rm[m] = rm.get(m, 0.0) + d
            continue
        if p.get("amt") == "Ministerpräsident":
            p.setdefault("abnutzung", 0.0); p.setdefault("ruhe", float(p["bel"]))   # v338 auch für später entstandene Politiker
            if p["abnutzung"] < 10: p["abnutzung"] += 1 / 13; p["ruhe"] = max(20.0, p["ruhe"] - 1 / 13)
        elif p.get("abnutzung", 0) > 0:
            d = min(p["abnutzung"], 1 / 13); p["abnutzung"] -= d; p["ruhe"] = min(80.0, p["ruhe"] + d)
    _bel_off_setzen(s)
    W._WN.bindung_woche(s)   # Wahlmodell 1.2

def wahl(s, alt, neu):
    """Spitzenkandidat, +1 je Sitz über der Erwartung, −1 je Sitz darunter, höchstens 10. v338 (Entscheidung vom 4. Dezember 2026)
    Erwartung ist der Schnitt der letzten 3 öffentlichen Umfragen, ein erwarteter Verlust ist schon in der Beliebtheit (Lapid 2015).
    Bei gemeinsamen Listen nach dem Anteil der Partei an den Sitzen der Liste. Ohne Umfrage zu ihrer Liste gelten die alten Sitze."""
    from .politiker import chef
    um = (getattr(s, "umfragen", None) or [])[-3:]
    listen = getattr(s, "listen", None) or W._START_LISTEN
    erw = {}
    for p in sorted(set(alt) | set(neu)):
        L = next((L for L, ps in listen.items() if p in ps), p); ps = listen.get(L, [p])
        werte = [u[1][L] for u in um if L in u[1]]
        if not werte: erw[p] = alt.get(p, 0); continue
        tl = sum(neu.get(q, 0) for q in ps)
        erw[p] = sum(werte) / len(werte) * (neu.get(p, 0) / tl if tl > 0 else 1 / len(ps))
    for partei in sorted(set(alt) | set(neu)):
        ch = chef(s, partei)
        if ch: stoss(ch, max(-10, min(10, round(neu.get(partei, 0) - erw.get(partei, 0)))))

def gesetz(s, g, reize_vorher):
    """Minister des Ressorts +2, wenn das Gesetz die Zufriedenheit im Schnitt hebt, −2, wenn es sie senkt."""
    if W._WN.AN: return   # 69, kern/ansehen.abstimmung
    A = sys.modules["abgeleitet"]
    r = A.G.get(g, {}).get("ressort")
    neu_r = s.reize[reize_vorher:]
    if not r or not neu_r: return
    w = sum(x[1] * sum(R["wb"] * R["anteile"][x[0]] for R in W.M.D["regionen"].values()) for x in neu_r if x[2] == "regierung")
    minister = next((p for p in s.politiker if p.get("amt") == r and p.get("status") == "aktiv"), None)
    if minister and abs(w) > 0: stoss(minister, 2 if w > 0 else -2)

def koalition_verhasst(s):
    if W._WN.AN:
        from . import ansehen; ansehen.partner(s, tuple(s.regierung.get("koalition") or ()) + tuple(s.regierung.get("tolerierer") or ())); return
    """Koalition mit einer Partei, die für eigene Zielmilieus verhasst ist, Chef −10."""
    A = sys.modules["abgeleitet"]
    from .regierung import _V
    from .politiker import chef
    koal = tuple(s.regierung.get("koalition") or ()) + tuple(s.regierung.get("tolerierer") or ())   # v338 (Lücke 162) auch Tolerierer
    for f in koal:
        p = _V.HAUPT[f]; ch = chef(s, p)
        if not ch: continue
        from . import themen as _TH
        if _TH.VERHASST_GRENZE or _TH.VERHASST_LAGER:
            # 414, Auslöser und Milieus nach „für die Prinzipientreuen gar nicht in Frage“ statt nach einem Zielmilieu mit −2. Jede Partei der
            # anderen Fraktionen zählt, je Milieu die am meisten verhasste, der Abzug bleibt einmal 10 je Milieu (233)
            ps = [x for q in koal if q != f for x in _V.MITGLIEDER.get(q, [_V.HAUPT[q]]) if x]
            tl = {m: max([_TH.verhasst_teil(m, x) for x in ps] or [0.0]) for m in W.MIL}
            if any(tl.get(m, 0.0) > 0 for m in A.ZIEL.get(p, [])):
                for m, t in tl.items():
                    if t > 0: stoss_milieu(ch, m, -10 * t)
            continue
        for q in koal:
            if q == f: continue
            if any(A.REL[m].get(z, 0) <= -2 for m in A.ZIEL.get(p, []) for z in A.ZIEL.get(_V.HAUPT[q], [])):
                if VERHASST_MILIEU and BEL_MILIEU_AN:
                    # Frage EB (Folgeauftrag 2 zu v25, Punkt 2, Vorschlag, Standard aus, an mit KT_AN=verhasst_milieu). Derselbe Grundsatz
                    # wie 230, der Abzug von 10 gilt nur in den Milieus, die ein Zielmilieu des Partners mit −2 sehen, über den Versatz
                    for m in W.MIL:
                        if any(A.REL.get(m, {}).get(z, 0) <= -2 for z in A.ZIEL.get(_V.HAUPT[q], [])): stoss_milieu(ch, m, -10)
                else: stoss(ch, -10)
                break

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
    dr = {}; je = {}
    for (r, m, k), x in MI.ressort_druck(s).items():
        dr[r] = dr.get(r, 0.0) + gm[m] / tot * x
        if x: je.setdefault(r, set()).add(m)
    for p in aktive(s):
        r = p.get("amt")
        if r not in A.RESSORTS: p.pop("amt_druck", None); continue
        x = dr.get(r, 0.0); st = p.get("amt_druck")
        if not st or st[0] != r: p["amt_druck"] = [r, x, x]; continue   # Ressort, Stand beim Amtsantritt, letzter Stand
        alt = max(st[2], st[1]); neu = max(x, st[1])                    # nur der Teil über dem Stand beim Amtsantritt
        d = neu - alt
        if abs(d) > 1e-9 and W._WN.AN:   # 69, voll in den Milieus, die das Ressort betrifft, sonst ein Viertel (Erholung ein Fünftel)
            for m in W.MIL: stoss_milieu(p, m, _bk(p) * (-d * (20.0 if m in je.get(r, ()) else 5.0) if d > 0 else -d * (10.0 if m in je.get(r, ()) else 2.0)))
        elif abs(d) > 1e-9: stoss(p, -MINISTER_STOSS * d if d > 0 else -0.5 * MINISTER_STOSS * d)
        st[2] = x

UMFRAGE_STOSS = 0.5; UMFRAGE_STOSS_MAX = 3.0   # (S) je Sitz Änderung des Umfrageschnitts, höchstens je Termin
def umfrage(s):
    """Folgeauftrag zu v9, Punkt 5. Die Beliebtheit des Chefs folgt den Umfragen. An jedem Umfragetermin bekommt der Chef jeder Partei
    einen Stoß nach der Änderung des Umfrageschnitts seiner Liste (Mittel der letzten 3 Termine) seit dem letzten Termin, 0,5 je Sitz,
    höchstens 3 je Termin (S). Bei gemeinsamen Listen nach dem Anteil der Partei an den Knessetsitzen der Liste wie in wahl. Gilt für
    alle Chefs, auch den Ministerpräsidenten. Am Wahltag belohnt wahl nur die Überraschung gegen die letzten Umfragen, der Schnitt
    wird dort neu angesetzt, damit nichts doppelt zählt."""
    if "umfrage_stoss" in W._os_aus() or W._WN.AN: return   # 69, sonst treibt die Umfrage die Beliebtheit und die Beliebtheit die Umfrage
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
