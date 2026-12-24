"""Treue zum Chef (Nachtrag 1 und 2 zu Folgeauftrag zu v43, Vorschlag und Entscheidungen Pascal, Schalter KT_AN=chef_treue, Werte S).

Treue ist die Ausnahme. Ein Wert je Partei von 0 bis 100. Personenpartei immer 100 (die Mitglieder sind nur wegen des Chefs da, sie
gehen, wenn er nervt). Sonst Normalfall 30, hoch wird die Treue nur durch Erfolg, gemessen gegen den Stand bei Amtsantritt des Chefs.
Laufende Bilanz wie die Bindung der Wähler, nach jeder Knessetwahl rückt der Wert ein Viertel des Abstands auf ein Ziel zu.
Ziel = 30 + 2,5 je Sitz über dem Stand bei Amtsantritt (Mittel aus Sitzen der letzten Wahl und Umfrageschnitt, höchstens +45, darunter
−2,5 je Sitz bis −20) + 15, wenn er heute den Ministerpräsidenten stellt und bei Amtsantritt nicht, + 5, wenn die Partei heute regiert
und bei Amtsantritt nicht. Wer bei Amtsantritt schon oben war und nur hält, bleibt im Normalfall. Neuer Chef 30.
Startwerte 2015. Likud 85 (Netanyahu Chef seit 2005, von 12 Sitzen 2006 zurück an die Spitze, Ministerpräsident seit 2009), Bezug bei
Amtsantritt 12 Sitze ohne Amt. Alle übrigen Programmparteien 30 mit dem Stand vom Januar 2015 als Bezug.
Wirkung. Im Streit um die Richtung setzt sich der Chef durch, wenn der Anteil der Mitglieder hinter ihm mal Treue durch 100 über der
Hälfte liegt (kern/parteien.py). Bei Herausforderung, Aussicht und Wahl des Vorsitzes mit Amtsinhaber (Treue − 30) durch 3,5 Punkte
Zustimmung für den Chef bei allen Gruppen (Normalfall 0, bei 100 gut +20). Parteien mit Rat haben keine Herausforderung (Doc), dort
wirkt sie nicht. Auf Wechsel einzelner Politiker (331) wirkt sie nicht."""
import os

AN = "chef_treue" not in (os.environ.get("KT_AUS") or "").split(",")   # 335 Standard seit Folgeauftrag zu v44 (FBL), Messschalter KT_AUS=chef_treue
NORMAL = 30.0
START = {"Likud": 85.0}
START_BEZUG = {"Likud": (12.0, False, False)}   # Sitze, Ministerpräsident, Regierung bei Amtsantritt
JE_SITZ = 2.5; PLUS_MAX = 45.0; MINUS_MAX = 20.0; MP = 15.0; REG = 5.0; RATE = 0.25; FAKTOR = 3.5


def _sitze_jetzt(s, partei):
    """Mittel aus Sitzen der Partei bei der letzten Wahl und Umfrageschnitt ihres Teils der Liste."""
    from . import waehler as W
    sp = getattr(s, "sitze_parteien", None) or {}
    wahl = float(sp.get(partei, 0))
    um = getattr(s, "umfragen_schnitt", None) or []
    listen = getattr(s, "listen", None) or W._START_LISTEN
    L = next((L for L, ps in listen.items() if partei in ps), None)
    if not um or L is None: return wahl
    tot = sum(sp.get(q, 0) for q in listen[L])
    teil = (sp.get(partei, 0) / tot) if tot else 1.0 / len(listen[L])
    umf = sum(u.get(L, 0.0) for u in um) / len(um) * teil
    return (wahl + umf) / 2


def _lage(s, partei):
    from . import politiker as PO, themen as TH
    mp = any(q.get("amt") == "Ministerpräsident" and q.get("partei") == partei for q in PO.aktive(s))
    reg = partei in TH._koal_parteien(s)
    return mp, reg


def _eintrag(s, partei):
    from . import politiker as PO
    ch = PO.chef(s, partei); name = ch["name"] if ch else None
    if "treue" not in s.__dict__:   # beim ersten Aufruf die Startwerte für alle Chefs von 2015
        s.treue = {}
        from . import finanzen as FI
        for x in sorted({q["partei"] for q in PO.aktive(s) if q.get("partei")}):
            c_ = PO.chef(s, x)
            if not c_: continue
            b_ = START_BEZUG.get(x, (float(FI.STICHTAG_2015.get(x, 0)),) + _lage(s, x))
            s.treue[x] = {"chef": c_["name"], "wert": START.get(x, NORMAL), "bezug": b_}
    d = s.treue
    if partei not in d or d[partei]["chef"] != name:
        # 337 (Folgeauftrag zu v44, 1 e). Ein Chef, der zurückkehrt, behält seine alte Bilanz (Wert und Bezug bei Amtsantritt),
        # er fängt nicht neu bei 30 an. Messschalter KT_AUS=treue_rueckkehr
        alt = s.__dict__.setdefault("treue_alt", {})
        if partei in d and d[partei]["chef"]:
            vl = s.__dict__.setdefault("treue_verloren", set())
            if (partei, d[partei]["chef"]) in vl and PERSON: vl.discard((partei, d[partei]["chef"]))   # 354, abgewählt, die Treue ist weg
            else: alt[(partei, d[partei]["chef"])] = d[partei]
        if (partei, name) in alt and "treue_rueckkehr" not in (os.environ.get("KT_AUS") or "").split(","):
            d[partei] = alt.pop((partei, name))
        else:
            d[partei] = {"chef": name, "wert": NORMAL, "bezug": (_sitze_jetzt(s, partei),) + _lage(s, partei)}
    return d[partei]


# 354 (FCA, Nachtrag 2 zu Folgeauftrag zu v46, Entscheidung Pascal vom 17. Dezember 2026, Werte S). Die Treue gehört der Person.
# Verliert ein Chef den Vorsitz, ohne dass die Partei gegen ihn entschieden hat (Sperre nach Urteil, Rücktritt, Krankheit), nimmt er
# seine Treue mit. Solange er nicht Chef ist, rückt sie nach jeder Knessetwahl ein Viertel auf 30 zu. Fordert er den Nachfolger heraus
# oder kandidiert er bei der Wahl des Vorsitzes, bekommt er den Bonus aus seiner Treue wie als Chef. Verliert er, hat die Partei gegen
# ihn entschieden, die Treue ist weg. Gewinnt er, gilt 337. Der Nachfolger fängt bei 30 an. Messschalter KT_AUS=treue_person
PERSON = "treue_person" not in (os.environ.get("KT_AUS") or "").split(",")

def z_person(s, partei, p):
    """354. Zuschlag für einen früheren Chef, der nicht Chef ist, aus seiner mitgenommenen Treue, sonst 0."""
    if not AN or not PERSON or partei is None or p is None or p.get("chef"): return 0.0
    e = s.__dict__.get("treue_alt", {}).get((partei, p["name"]))
    return (e["wert"] - NORMAL) / FAKTOR if e else 0.0

def verloren(s, partei, name):
    """354. Die Partei hat gegen ihn entschieden (Herausforderung oder Wahl des Vorsitzes verloren), seine Treue ist weg."""
    if not AN or not PERSON: return
    s.__dict__.setdefault("treue_alt", {}).pop((partei, name), None)
    if (s.__dict__.get("treue") or {}).get(partei, {}).get("chef") == name:   # der amtierende Chef verliert, sein Eintrag wird beim Wechsel nicht aufbewahrt
        s.__dict__.setdefault("treue_verloren", set()).add((partei, name))

def wert(s, partei):
    from .vt import abgeleitet as A
    if A.TYP.get(partei) == "Personen": return 100.0
    return _eintrag(s, partei)["wert"]


def anteil(s, partei):
    """Faktor für die Mehrheit im Streit um die Richtung, 1 ohne Schalter."""
    return wert(s, partei) / 100.0 if AN else 1.0


def z(s, partei):
    """Zuschlag zur Zustimmung für den Chef bei Herausforderung und Wahl des Vorsitzes."""
    if not AN or partei is None: return 0.0
    return (wert(s, partei) - NORMAL) / FAKTOR


def nach_wahl(s):
    """Am Anfang der Bildung nach einer Knessetwahl (Sitze neu, Regierung und Ministerpräsident noch vor der Bildung)."""
    if not AN: return
    from . import politiker as PO
    from .vt import abgeleitet as A
    log = {}
    for partei in sorted({q["partei"] for q in PO.aktive(s) if q.get("partei")}):
        if A.TYP.get(partei) == "Personen" or not PO.chef(s, partei): continue
        e = _eintrag(s, partei)
        b_sitze, b_mp, b_reg = e["bezug"]
        mp, reg = _lage(s, partei)
        d_ = _sitze_jetzt(s, partei) - b_sitze
        ziel = NORMAL + (min(PLUS_MAX, JE_SITZ * d_) if d_ >= 0 else -min(MINUS_MAX, -JE_SITZ * d_))
        ziel += (MP if mp and not b_mp else 0.0) + (REG if reg and not b_reg else 0.0)
        e["wert"] = max(0.0, min(100.0, e["wert"] + RATE * (ziel - e["wert"]))); log[partei] = round(e["wert"], 1)
    if PERSON:   # 354, die mitgenommene Treue früherer Chefs rückt ein Viertel auf 30 zu
        for k, e in s.__dict__.get("treue_alt", {}).items():
            e["wert"] = e["wert"] + RATE * (NORMAL - e["wert"]); log["früher " + k[1]] = round(e["wert"], 1)
    s.__dict__.setdefault("treue_log", []).append((s.datum.isoformat(), log))


def nach_bildung(s, neu_parteien):
    """Nachtrag 2 misst gegen den Stand bei Amtsantritt, ein eigener Abzug für den Verlust der Regierung entfällt."""
    return
