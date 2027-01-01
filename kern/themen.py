"""Aktuelle Themen, Empörung, Verdruss und Wahlbeteiligung (Wählermodell). Konzept v336.
Übergänge (Ü) stehen in der Befundliste."""
import datetime
import numpy as np
from . import waehler as W
from .regierung import _V
import sys
A = sys.modules["abgeleitet"]

ANTF = {"prag": 1.0, "prinz": 0.5, "kompr": 0.25}
UNTERGRENZE = {"Säkulares Zentrum": 60, "Säkulare Peripherie": 50, "Traditionelle": 55, "Nationalreligiöse": 65,
               "Ultraorthodoxe": 65, "Russischsprachige": 45, "Arabische Bürger": 40, "Drusen": 45}

def neu(s):
    s.themen = []            # je Thema: [gesetz, quelle, geschützt bis]
    s.empoerung = {m: 0.0 for m in W.MIL}; s.verdruss = {m: 0.0 for m in W.MIL}
    s.bet0 = {m: dict(W.M.D["beteiligung"][m]) for m in W.MIL}
    s.letzte_wahl_listen = None
    s.reg_parteien = _koal_parteien(s)   # Parteien der Regierung zum Start, sie kommen nicht neu in die Regierung

def _koal_parteien(s):
    return {p for f in (s.regierung.get("koalition") or ()) for p in (_V.MITGLIEDER.get(f) or [_V.HAUPT.get(f)]) if p}

# ---- Haltungen ----
def _stand(g):
    a, e = next(iter(A.G[g]["achsen"].items())); return a, e
def haltung_milieu(m, g):
    """v338 (Lücke 72) Spürt eine Lebenslage das Gesetz direkt, zählt sie mit ihrem Anteil a, (1 minus a) mal Achse plus a mal Lebenslage."""
    h = _haltung_achse(m, g)
    from . import land as LD
    lage = [(k, r) for k, gs in LD.LL_GESETZE.items() for g2, r in gs if g2 == g]
    if not lage: return h
    a = sum(LD.PROFIL[m][k] for k, r in lage) / 100 / len(lage)
    rl = sum(r for k, r in lage) / len(lage)
    x = (1 - a) * h + a * rl
    return 0 if abs(x) < 0.25 else (1 if x > 0 else -1)

def _haltung_achse(m, g):
    """+1, wenn das Milieu das Gesetz in Richtung +1 (höhere Stufe, mehr Betrag) bewegt sehen will, −1 umgekehrt, 0 nahe am Stand."""
    if g not in A.G or not A.G[g]["achsen"]:
        if g in A.KI_MIL and m in A.KI_MIL[g][0]: return A.KI_MIL[g][1]
        return 0
    # v338 (Befund 105, Fehlerprüfung Richtungen v1, Doc Wunschstufe) ein Kerninteresse des Milieus zählt immer mit seiner Richtung,
    # auch wenn das Gesetz schon auf der gewollten Option steht, das Milieu verteidigt es
    if g in A.KI_MIL and m in A.KI_MIL[g][0]: return A.KI_MIL[g][1]
    ax = A.G[g]["achsen"]; gew = W.M.D["gewichte"][m]
    mitte = {a: sum(W.M.D["spannen"][m][a][:2]) / 2 for a in ax}
    if any(e["betrag"] for e in ax.values()):
        # v338 (Befund 105) alle Achsen des Betrags nach Gewicht des Milieus, gleichgültig innerhalb von 10 Punkten (S wie bei Parteien)
        bt = [a for a, e in ax.items() if e["betrag"]]
        den = sum(gew.get(a, 1) for a in bt) or 1
        d = sum(gew.get(a, 1) * (mitte[a] - ax[a]["start"]) * A.betrag_vz(g, a) for a in bt) / den
        return 0 if abs(d) < 10 else (1 if d > 0 else -1)
    # Stufen, Wunschstufe über alle Achsen nach Gewicht des Milieus, bei Gleichstand bleibt der Stand
    e0 = next(iter(ax.values())); n = len(e0["opts"]); s0 = e0["start"]
    def kost(i): return sum(gew.get(a, 1) * (ax[a]["opts"][i][1] - mitte[a]) ** 2 for a in ax)
    best = min(range(n), key=lambda i: (round(kost(i), 6), abs(i - s0)))
    return 0 if best == s0 else (1 if best > s0 else -1)

def gewicht_milieu(m, g):
    if g in A.KI_MIL and m in A.KI_MIL[g][0]: return 0.1
    if g not in A.G or not A.G[g]["achsen"]: return 0.0
    a, _ = _stand(g); w = W.M.D["gewichte"][m].get(a, 0)
    return 0.1 if w >= 30 else (0.05 if w >= 20 else 0.02)

# 322 (Pascal, 1. Januar 2027) Nach einem Anschlag verlangen die Wähler nicht immer dasselbe Gesetz. Die Antwort kommt aus allen Gesetzen, die der
# Sicherheit dienen, gewichtet danach, wie viele Milieus einen Schritt zu mehr Härte noch wollen. Was erfüllt ist, wird nicht mehr verlangt,
# was zuletzt Thema war, kommt seltener dran. Vorher setzte jeder Anschlag die Todesstrafe, sie war fast jedes Jahr 45 Wochen Thema
NACH_ANSCHLAG = ("Todesstrafe", "Verteidigungsbudget", "Budget der Nachrichtendienste", "Zahl der Berufssoldaten", "Wehrdienstdauer",
                 "Befugnisse von Polizei und Sicherheitsdienst", "Gelder der Autonomiebehörde", "Familienzusammenführung und Staatsbürgerschaft", "Abriegelung von Gaza",
                 "Ausreise der Palästinenser", "Strafmaß")
def nach_anschlag(s, rnd, ziel, wochen):
    alt = s.__dict__.setdefault("anschlag_themen", []); w = {}
    for g in NACH_ANSCHLAG:
        if g not in A.G or (g == "Abriegelung von Gaza" and ziel != "Hamas"): continue
        x = sum(W.M.D["gewichte"][m].get("S", 0) for m in W.MIL if haltung_milieu(m, g) == 1)
        if x > 0: w[g] = x * (0.25 if g in alt[-3:] else 1.0)
    if not w: return
    g = rnd.choices(list(w), weights=list(w.values()))[0]; alt.append(g); del alt[:-6]
    setze_thema(s, g, "Anschlag", wochen)

# ---- Themen setzen ----
def setze_thema(s, g, quelle, wochen):
    if g not in A.G or any(t[0] == g for t in s.themen):
        for t in s.themen:
            if t[0] == g: t[2] = max(t[2], s.datum + datetime.timedelta(weeks=wochen))
        return
    neu_t = [g, quelle, s.datum + datetime.timedelta(weeks=wochen)]
    seit = s.__dict__.setdefault("themen_seit", {}); seit[g] = s.datum
    if len(s.themen) < 3: s.themen.append(neu_t)
    else:
        zufall = [t for t in s.themen if t[1] == "zufall"]
        # v338 (Lücke 164) erst ein Zufallsthema, sonst das älteste aus Ereignis, Protest oder Einbringen
        weg = zufall[0] if zufall else min(s.themen, key=lambda t: seit.get(t[0], datetime.date(2000, 1, 1)))
        s.themen.remove(weg); s.themen.append(neu_t)
    s.melde(f"Aktuelles Thema: {g} ({quelle})")

# 172 (BW, von Pascal entschieden). Thema der Partei. Eine Partei kann ein Thema haben, mit dem sie antritt. Im Wahlkampf setzt sie es
# einmal als aktuelles Thema, für 8 Wochen (S), wenn sie selbst zur Wahl steht. (Ü) Zehut trat 2019 mit der Freigabe von Cannabis an
# (Bloomberg, Jerusalem Post). Schalter KT_AUS=partei_thema
PARTEI_THEMA = {"Zehut": "Cannabis"}
# CL (Entscheidung von Pascal vom 8. Dezember 2026, Wert S). Themenpartei. Solange ihr Thema im Wahlkampf aktuell ist, wählt ein Teil jeder
# Gruppe, deren Milieu die Haltung der Partei zum Thema teilt, sie wegen des Themas, ohne Rücksicht auf Lage und Vorauswahl.
# Pragmatische 20 % (S), Prinzipientreue halb so viel, Kompromisslose ein Viertel (Anteilsfaktor wie bei jedem Thema). Vorbilder Gil 2006
# (5,9 % und 7 Sitze, 1996 und 2009 ohne Welle 0,5 %) und Ale Yarok (1,0 bis 1,3 %, 1999 bis 2006). Gegenprobe Zehut April 2019,
# 2,74 % und unter der Hürde. Das Thema setzt die Partei in den letzten 8 Wochen vor der Wahl (vorher zu Beginn des Wahlkampfs, es
# lief dann vier Wochen vor der Wahl aus), und sie setzt es wieder, wenn ein anderes Thema es verdrängt. Schalter KT_AUS=thema_waehler, Messgröße KT_THEMA_ANTEIL
import os as _os
THEMA_ANTEIL = float(_os.environ.get("KT_THEMA_ANTEIL", "0.10"))   # 229 (DY, Entscheidung von Pascal im Folgeauftrag zu v25), vorher 0,20
def partei_themen(s):
    """Partei -> Thema, die Startdaten und was Spieler für ihre Partei festgelegt haben (None nimmt es zurück)."""
    eigen = getattr(s, "partei_thema", None)
    return PARTEI_THEMA if not eigen else {p: g for p, g in {**PARTEI_THEMA, **eigen}.items() if g}
def partei_thema(s):
    import os
    from . import modell as _MM
    wk = getattr(s, "wk", None)
    if _MM.THEMA_WAEHLER: _MM.THEMA_WAEHLER.clear()
    if not wk or "partei_thema" in os.environ.get("KT_AUS", ""): return
    dran = {p for ps in (getattr(s, "listen", None) or {}).values() for p in ps}
    # Folgeauftrag zu v60, Punkt 3 (Schalter KT_AN=aus_ueberall). Eine aufgelöste Partei oder eine, die auf die Wahl verzichtet, macht keinen
    # Wahlkampf und hat keine Themenwähler. Bisher holte Zehut nach der Auflösung über das Thema 0,7 % (Lauf 0, G8)
    if W.AUS_UEBERALL: dran -= W.AUS_PARTEIEN
    t_ = s.termine.get("knesset"); neu_regel = "thema_waehler" not in os.environ.get("KT_AUS", "")
    th_ = partei_themen(s)
    from . import wahlkampf as _WKt
    for ps in (getattr(s, "listen", None) or {}).values():   # 112 auf einer gemeinsamen Liste gibt die stärkste Partei mit einem Thema es vor
        mit = [p for p in ps if p in th_]
        if len(mit) > 1:
            a_ = _WKt.anteile_zahler(s, ps); dran -= set(mit) - {max(mit, key=lambda p: a_[p])}
    for p, g in th_.items():
        if p not in dran or g not in A.G: continue
        if neu_regel:
            # in den letzten 8 Wochen vor der Wahl, verdrängt ein anderes Thema ihres, setzt die Partei es wieder (sie hat nur dieses)
            if t_ is None or (t_ - s.datum).days > 8 * 7: continue
            if not any(t[0] == g for t in s.themen):
                erst = not wk.get("partei_thema_" + p); wk["partei_thema_" + p] = True; setze_thema(s, g, "Partei", 8)
                if erst:
                    from . import ansehen; ansehen.wahlkampfthema(s, p, g)   # 69
                    s.melde(f"{p} macht {g} zum Thema des Wahlkampfs")
        elif not wk.get("partei_thema_" + p):
            wk["partei_thema_" + p] = True; setze_thema(s, g, "Partei", 8); s.melde(f"{p} macht {g} zum Thema des Wahlkampfs")
        if neu_regel and any(t[0] == g for t in s.themen) and p in A.POS:
            hp = A.haltung(p, g)
            if hp:
                # nur Milieus, für deren Pragmatische die Partei in Frage kommt (Verhältnis mindestens 0, wie beim Bonus für das Amt).
                # Das Thema überbrückt die Lage, nicht das Verhältnis der Milieus. Ohne diese Grenze holte Zehut 4,8 % bei den
                # arabischen Bürgern (gemessen Lauf 0)
                _mok = {m for m in W.MIL if haltung_milieu(m, g) == hp and _MM.verhaeltnis(m, "prag", p, W.P.get("rel_anpassen", True)) >= 0}
                _MM.THEMA_WAEHLER[p] = {(m, a): THEMA_ANTEIL * ANTF[a] for (m, a) in W.GRUPPEN if m in _mok}

THEMEN_LAGE = "themen_lage" not in (_os.environ.get("KT_AUS") or "").split(",")   # 310, Messschalter
def lage_gewicht(s):
    """310 (Eichrunde 1.2, Ziel 11 und 106) Wie sehr jedes Gesetz gerade dran ist. Wichtigkeit seiner Achse im Quadrat (nach Anschlägen steigt die
    Sicherheit), dazu bis zum Fünffachen, wenn es eine schlechte Kennzahl verbessert (S). Vorher wurde jedes Gesetz gleich oft Thema, nach
    einem großen Anschlag stand die Kaufsteuer auf Autos oben."""
    from . import land as LD
    dr = LD.druck(s) if hasattr(s, "land") else {}; hilft = {}
    for k, gs in LD.VERBESSERT.items():
        for g, _ in gs: hilft[g] = max(hilft.get(g, 0.0), dr.get(k, 0.0))
    from . import wichtigkeit as WI; im = {a: WI.BASIS[a] * WI.dran(s, a) ** 2 for a in WI.BASIS}   # 321
    return {g: max(im.get(a, 1.0) for a in (A.G[g]["achsen"] or {"W": 0})) * (1.0 + 4.0 * hilft.get(g, 0.0)) for g in A.G}
def _ziehen(s, rnd):
    if not THEMEN_LAGE: return rnd.choice(list(A.G))
    w = {g: x for g, x in lage_gewicht(s).items() if not any(t[0] == g for t in s.themen)}; return rnd.choices(list(w), weights=list(w.values()))[0]

def woche(s, rnd):
    partei_thema(s)
    # eingebrachte Gesetze auf einer Kernachse oder mit Kerninteresse sind Thema bis zur Abstimmung
    lauf = getattr(s, "laufend", None)
    if lauf:
        g = lauf[1]
        if any(gewicht_milieu(m, g) >= 0.1 for m in W.MIL): setze_thema(s, g, "eingebracht", 4)
    # Proteste setzen ihr Gesetz
    for key in getattr(s, "proteste", {}):
        if key[0] == "gesetz":
            gd = getattr(s, "letzter_aerger", {}).get(key[1])
            if gd: setze_thema(s, gd[0], "Protest", 1)
    # Zufall wie im Original, wöchentlicher Tausch mit 1 zu 8, nur ungeschützte Themen
    while len(s.themen) < 3:
        g = _ziehen(s, rnd)
        if not any(t[0] == g for t in s.themen): s.themen.append([g, "zufall", s.datum])
    if rnd.random() < 1 / 8:
        frei = [t for t in s.themen if t[2] <= s.datum]
        if frei:
            t = rnd.choice(frei); s.themen.remove(t)
            g = _ziehen(s, rnd); s.themen.append([g, "zufall", s.datum])
    for t in s.themen:
        if t[1] != "zufall" and t[2] <= s.datum: t[1] = "zufall"
    drohung(s)
    abbau(s)
    verhasst_boden(s)   # v338 (Lücke 25)
    beteiligung(s)

def nutzen(s):
    """Bonus je Gruppe und Partei aus den aktuellen Themen, Haltung Milieu mal Haltung Partei mal Gewicht mal Anteilsfaktor."""
    Z = np.zeros((len(W.GRUPPEN), len(W.PARTEIEN)))
    for g, q, _ in getattr(s, "themen", []):
        if g not in A.G: continue
        hp = np.array([A.haltung(p, g) if p in A.POS else 0 for p in W.PARTEIEN], dtype=float)
        for i, (m, a) in enumerate(W.GRUPPEN):
            hm = haltung_milieu(m, g)
            if hm: Z[i] += gewicht_milieu(m, g) * hm * hp * ANTF[a]
    Z += druck_nutzen(s)   # v338 (Lücke 26)
    # CJ b (Entscheidung von Pascal vom 8. Dezember 2026). Der Verdruss über den Zerfall einer gemeinsamen Liste senkt den Nutzen ihrer
    # Parteien bei ihren bisherigen Wählern, nicht nur die Beteiligung
    za = getattr(s, "zerfall_nutzen", None)
    if za:
        for p_, dm_ in za.items():
            if p_ not in W.PARTEIEN: continue
            j_ = W.PARTEIEN.index(p_)
            for i, (m, a) in enumerate(W.GRUPPEN):
                x_ = dm_.get(m)
                if x_: Z[i, j_] -= x_ * ANTF[a]
    return Z

def druck_nutzen(s):
    """v338 (Lücke 26, Doc Druck durch schlechte Kennzahlen Zeile Wähler). Die Gesetze zu einer schlechten Kennzahl wirken für die
    getroffenen Milieus wie ein Thema auf einer Kernachse, 0,1 mal Druck im Nutzen, nach Anteil. Haltung der Partei je Kennzahl ist
    der Saldo ihrer Haltungen zu den Gesetzen, die sie verbessern, geteilt durch deren Zahl."""
    from . import land as LD
    Z = np.zeros((len(W.GRUPPEN), len(W.PARTEIEN)))
    if not hasattr(s, "land"): return Z
    land_d = LD.druck(s)
    hp_cache = {}
    def hp(k):
        if k not in hp_cache:
            gs = [(g, r) for g, r in LD.VERBESSERT.get(k, []) if g in A.G]
            hp_cache[k] = np.array([sum((1 if A.haltung(p, g) == r else (-1 if A.haltung(p, g) == -r else 0)) for g, r in gs) / len(gs)
                                    if gs and p in A.POS else 0.0 for p in W.PARTEIEN])
        return hp_cache[k]
    dm = {m: LD.druck_milieu(s, m) for m in W.MIL}
    for i, (m, a) in enumerate(W.GRUPPEN):
        for k in LD.VERBESSERT:
            d = dm[m].get(k, land_d.get(k, 0.0)) if k in dm[m] else land_d.get(k, 0.0)
            if d > 0.05: Z[i] += 0.1 * d * ANTF[a] * hp(k)
    return Z

# ---- Empörung ----
EMP_RICHTUNG = "empoerung_richtung" not in (_os.environ.get("KT_AUS") or "").split(",")   # 300, Standard seit Bericht v37 (FAM 4), KT_AUS=empoerung_richtung für den alten Stand
def empoerung_beschluss(s, g, d, vorher=None):
    import os
    if "empoerung" in os.environ.get("KT_AUS", ""): return
    """Verhasstes Gesetz beschlossen: verletzt ein Kerninteresse 3, auf einer Kernachse jenseits der Schmerzgrenze 2, Nebenachse 1.
    v337 (63a, c) Steuern und Budgets (Gesetze mit Betrag) empören nur, wenn sie ein Kerninteresse verletzen.
    v337 (63b) Ein erneuter Beschluss desselben Gesetzes ersetzt die alte Empörung darüber, er zählt weder doppelt noch weniger."""
    alt = getattr(s, "empoert_gesetz", None)
    if alt is None: alt = s.empoert_gesetz = {}
    for m in W.MIL:
        st = 0
        if g in A.KI_MIL and m in A.KI_MIL[g][0] and d == -A.KI_MIL[g][1]: st = 3
        elif g in A.G and A.G[g]["achsen"]:
            a, e = _stand(g)
            if e["betrag"]: continue
            w = W.M.D["gewichte"][m].get(a, 0); wert = e["opts"][e["start"]][1]
            # v338 (Lücke 178) jenseits der Schmerzgrenze der Prinzipientreuen, von ihrer Position Kernachse 60, Nebenachse 70
            from . import politiker as _PO
            ab = abs(wert - _PO._gruppen_pos(m, "prinz", a))
            # 300 (Schritt 7, Folgeauftrag zu v35, Berichtigung nach dem Doc, Standard seit Bericht v37, Schalter KT_AUS=empoerung_richtung). Verhasst ist ein Gesetz,
            # das den Stand vom Milieu weg bewegt (Beispiel im Doc, Öffnung der Abriegelung von Gaza für die rechten Milieus). Bewegt es den
            # Stand auf das Milieu zu, empört es nicht, auch wenn der neue Stand noch jenseits der Schmerzgrenze liegt. Vorher empörte
            # Gelder der Autonomiebehörde (von überweisen auf Abzug der Zahlungen an Häftlinge, 101 dafür) vier jüdische Milieus mit je 15
            if EMP_RICHTUNG and vorher and a in vorher and abs(vorher[a] - _PO._gruppen_pos(m, "prinz", a)) >= ab: continue
            if w >= 30 and ab > 60: st = 2
            elif 20 <= w < 30 and ab > 70: st = 1
        if not st: continue
        neu = {1: 5, 2: 15, 3: 30}[st]
        if (m, g) in alt:
            menge, tag = alt[(m, g)]
            rest = menge * 0.5 ** ((s.datum - tag).days / 7 / 104)
            s.empoerung[m] = max(0.0, s.empoerung[m] - rest)
        _q_ = s.__dict__.setdefault("emp_quelle", {}); _k_ = f"{m}|beschluss|{g}"; _q_[_k_] = _q_.get(_k_, 0.0) + min(neu, 100.0 - s.empoerung[m])   # Auswertung
        s.empoerung[m] = min(100.0, s.empoerung[m] + neu); alt[(m, g)] = (neu, s.datum)

def verhasst_dauer(m, p):
    """0 bis 1, wie sehr die Partei ein Milieu dauernd aufbringt, solange sie regiert. Ab 120 Punkten außerhalb steigend, bei 150 ganz, im Quadrat (S).
    Für die arabischen Bürger sind Otzma 1, Tkuma 0,44 und das Jüdische Heim 0,11. Bis April 2019 regierten die beiden mit, und die Empörung lag bei 35."""
    teil_ = verhasst_teil(m, p) if W.M.D["positionen"].get(p) else 0.0
    return teil_ * min(1.0, max(0.0, (_ausserhalb(m, p) - 120.0) / 30.0)) ** 2 if teil_ else 0.0
def _ausserhalb(m, p):
    pos = W.M.D["positionen"][p]; sp = W.M.D["spannen"][m]
    return max([0.0] + [max(sp[a][0] - pos[a], pos[a] - sp[a][1]) for a, g in W.M.D["gewichte"][m].items() if g >= 20])
def verhasst_staerke(m, p):
    """0 bis 30, wie verhasst die Partei dem Milieu in der Regierung ist, nach dem Abstand außerhalb seiner Spanne auf den wichtigen Achsen."""
    teil_ = verhasst_teil(m, p) if W.M.D["positionen"].get(p) else 0.0
    return teil_ * 30 * min(1.0, max(0.0, (_ausserhalb(m, p) - VERHASST_AB) / (VERHASST_VOLL - VERHASST_AB))) if teil_ else 0.0
# 334 (Pascal, 1. Januar 2027, „warum sind die auf eine rechtsextreme Regierung nicht sauer?“) Der Eintritt zählte einmal, danach fiel die Empörung auf 20,
# obwohl die Partei weiter regierte. Jetzt wächst sie weiter, solange sie regiert (verhasst_dauer), bei voller Stärke auf DAUER_EMP zu (S, arabische Bürger 2026 mit Otzma
# in der Regierung 70). Gilt für jedes Milieu und jede verhasste Partei
DAUER_EMP = float(_os.environ.get("KT_DAUER_EMP") or 70.0)
def empoerung_regierung(s):
    import os
    if "empoerung" in os.environ.get("KT_AUS", ""): return
    """v337 (59a) Verhasste Partei kommt in die Regierung. Es zählt nur die am meisten verhasste Partei. Stärke nach dem Abstand
    ihrer Position außerhalb der Spanne des Milieus auf dessen wichtigen Achsen (Gewicht ab 20): ab 100 Punkten draußen steigend,
    bei 140 und mehr 30 (S). Bennett ist so nicht Ben Gvir."""
    # Gegenreaktion, Zeile „verhasste Partei kommt in die Regierung“. Es zählt nur, wer neu dazukommt. Eine Partei, die schon in der
    # Regierung davor saß (auch in der Regierung zum Start 2015), löst nichts aus, ebenso keine Nachverhandlung mit denselben Partnern.
    # Vorher kam die Empörung bei jeder Regierungsbildung und jeder Nachverhandlung neu dazu, die arabische Beteiligung stieg so
    # gleich nach der Wahl 2015 von 58 auf 68 und bis Ende 2015 auf 78 %
    jetzt = _koal_parteien(s); neu_p = jetzt - (getattr(s, "reg_parteien", None) or set()); s.reg_parteien = jetzt
    for m in W.MIL:
        best = 0.0
        for f in (s.regierung.get("koalition") or ()):
            for p in _V.MITGLIEDER.get(f, [_V.HAUPT[f]]):
                if p not in neu_p: continue
                best = max(best, verhasst_staerke(m, p))
        if DAUER_EMP: best = min(best, max(0.0, DAUER_EMP * best / 30 - s.empoerung[m]))   # 334 wer schon so wütend ist, wird es durch den nächsten Eintritt nicht noch mehr
        if best:
            _q_ = s.__dict__.setdefault("emp_quelle", {}); _k_ = f"{m}|regierung|"; _q_[_k_] = _q_.get(_k_, 0.0) + min(best, 100.0 - s.empoerung[m])   # Auswertung
            s.empoerung[m] = min(100.0, s.empoerung[m] + best)
            # v338 (Lücke 25) Ärger 7,5 gegen die Regierung (halbe Empörungspunkte der Stärke 2), Empörung nicht unter 20, solange sie regiert
            s.reize.append([m, -7.5, "regierung", 0.0])
            s.verhasst_regiert = getattr(s, "verhasst_regiert", set()) | {m}

# Folgeauftrag zu v33, Punkt A b. Das Doc nennt als Beispiel Ra'am 2021 für die rechten Milieus, nach der Formel (ab 100 Punkten außerhalb
# der Spanne steigend bis 30 bei 140, S) lösen sie bei Traditionellen und Säkularer Peripherie nichts aus (90 außerhalb). Werte zum
# Eichen über KT_VERHASST_AB und KT_VERHASST_VOLL, Standard wie im Doc
VERHASST_AB = float(_os.environ.get("KT_VERHASST_AB") or 100.0); VERHASST_VOLL = float(_os.environ.get("KT_VERHASST_VOLL") or 140.0)
VERHASST_PRINZ = "verhasst_prinz" not in (_os.environ.get("KT_AUS") or "").split(",")   # 332 Standard (Berichtigung), Messschalter KT_AUS=verhasst_prinz
def _verhasst(m, p):
    """Doc Gegenreaktion, „Verhasst ist eine Partei, die für die Prinzipientreuen gar nicht in Frage kommt. Beides steht schon in den Daten“.
    Bisher nahm der Code nur Parteien mit einem Zielmilieu, das das Milieu mit −2 sieht (die Grenze der Pragmatischen). 332 (v44,
    Punkt 4, Standard, Messschalter KT_AUS=verhasst_prinz) nimmt die Vorauswahl der Prinzipientreuen aus den Daten (Verhältnis zur Partei, Mittel über
    ihre Zielmilieus, unter der Grenze rel_grenze_anteil prinz, −0,01). Die Stärke nach dem Abstand zur Spanne bleibt"""
    if VERHASST_PRINZ:
        from . import modell as _MM
        zs = A.ZIEL.get(p) or []
        if not zs or m in zs: return False
        return sum(_MM.VERHAELTNIS.get((m, z), 0) for z in zs) / len(zs) < -0.01
    return any(A.REL[m].get(z, 0) <= -2 for z in A.ZIEL.get(p, []))
# Folgeauftrag zu v65, Punkt 1 a (Nummer 414). Das Doc benutzt „verhasst“ an drei Stellen (Gegenreaktion, Beliebtheit des Chefs −10,
# Groll +30) mit derselben Erklärung, „eine Partei, die für die Prinzipientreuen gar nicht in Frage kommt“. Beliebtheit und Groll nahmen
# weiter ein Zielmilieu mit −2 (Grenze der Pragmatischen), die Gegenreaktion seit 332 nur das Verhältnis. „Gar nicht in Frage kommt“
# heißt im Doc jenseits der Schmerzgrenze (Zeile Schmerzgrenze) oder nicht in der Vorauswahl. Die Wähler eines Milieus sind die
# Mischung seiner Flügel (65), deshalb zählt der Teil der Prinzipientreuen, in deren Flügel niemand die Partei wählen könnte.
# KT_AN=verhasst_grenze Schmerzgrenze und Verhältnis an allen Stellen, KT_AN=verhasst_lager nur das Verhältnis (332) auch bei
# Beliebtheit und Groll
_AN_V = (_os.environ.get("KT_AN") or "").split(",")
VERHASST_GRENZE = "verhasst_grenze" in _AN_V; VERHASST_LAGER = "verhasst_lager" in _AN_V
def verhasst_teil(m, p):
    """Teil der Prinzipientreuen des Milieus (0 bis 1), für die die Partei gar nicht in Frage kommt."""
    if not VERHASST_GRENZE: return 1.0 if _verhasst(m, p) else 0.0
    from . import modell as MM
    if m in (A.ZIEL.get(p) or []): return 0.0
    D = W.M.D; pos = D["positionen"].get(p)
    if not pos or m not in D["spannen"]: return 0.0
    thr = (W.P.get("rel_grenze_anteil") or {}).get("prinz", -0.01); tot = aus = 0.0
    for f, fl in enumerate(D["fluegel"][m]):
        tot += fl["anteil"]
        weg = MM.verhaeltnis(MM._verwandt(D, m, f) or m, "prinz", p, W.P.get("rel_anpassen", True)) <= thr
        for x in MM.ACH:
            if weg: break
            st = W.M.stufe(m, x)
            if st == "rand": continue
            lo0, hi0 = D["spannen"][m][x][:2]; t0, t1 = fl.get("teil", {}).get(x, (0.0, 1.0))
            lo, hi = lo0 + (hi0 - lo0) * t0, lo0 + (hi0 - lo0) * t1
            if x in fl.get("bereich", {}): lo, hi = fl["bereich"][x]
            r = fl["richtung"][x]; mod, out = (lo, hi) if r > 0 else (hi, lo)
            c = (lo + hi) / 2 if r == 0 else mod + (out - mod) * MM.LAGE["prinz"]
            weg = all(abs(max(-100.0, min(100.0, c + (hi - lo) * W.P["sd_kern"] * g)) - pos[x]) > MM.SCHMERZ[st]["prinz"] for g in MM.GH_X)
        if weg: aus += fl["anteil"]
    return aus / tot if tot else 0.0

def verhasst_boden(s):
    """Solange eine verhasste Partei mitregiert, fällt die Empörung des Milieus nicht unter 20 (S)."""
    mils = getattr(s, "verhasst_regiert", set())
    if not mils: return
    koal = s.regierung.get("koalition") or ()
    bleibt = set()
    for m in sorted(mils):   # feste Reihenfolge, sonst weicht ein geladener Spielstand ab
        ps_ = [p for f in koal for p in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)]) if p]
        if DAUER_EMP:   # 334 je Woche so viel, wie bei diesem Stand in einer Woche abklingt
            zu = DAUER_EMP * max([verhasst_dauer(m, p) for p in ps_] or [0.0]) * (1 - 0.5 ** (1 / 104))
            if zu:
                _q_ = s.__dict__.setdefault("emp_quelle", {}); _k_ = f"{m}|regiert|"; _q_[_k_] = _q_.get(_k_, 0.0) + min(zu, 100.0 - s.empoerung[m]); s.empoerung[m] = min(100.0, s.empoerung[m] + zu)
        if any(verhasst_teil(m, p) for p in ps_):
            s.empoerung[m] = max(20.0, s.empoerung[m]); bleibt.add(m)
    s.verhasst_regiert = bleibt

def _schaerfe(p, g, hm):
    """0 bis 1, wie weit die Haltung der Partei das Gesetz vom heutigen Stand weg vom Wunsch des Milieus bewegen würde, in Stufen."""
    h = A.haltung(p, g)
    if h != -hm: return 0.0
    ax = A.G[g]["achsen"]
    if not ax or any(e["betrag"] for e in ax.values()): return 1.0
    a0, e0 = next(iter(ax.items())); n = len(e0["opts"])
    ideal = min(range(n), key=lambda i: sum(A.w(p, a) * (ax[a]["opts"][i][1] - A.POS[p][a]) ** 2 for a in ax))
    return min(1.0, abs(ideal - e0["start"]) / max(1, n - 1)) if (ideal - e0["start"]) * hm < 0 else 0.0

def _macht(s, f):
    """Chance zu regieren, bei Parteien der Regierung 1. Ü: Kandidat für das Amt 0,5, Partei mit Sitzen im Lager eines Kandidaten 0,3 (S)."""
    if f in (s.regierung.get("koalition") or ()): return 1.0
    if not _V.SITZE.get(f): return 0.0
    if f in _V.KANDIDAT: return 0.5
    return 0.3 if any(_V.LAGER.get((f, k)) for k in _V.KANDIDAT) else 0.0

def drohung(s):
    """v338 (Lücke 24, Doc Gegenreaktion Zeile Drohung) Je Monat, in dem ein Gesetz gegen ein Kerninteresse Thema ist, Empörung plus
    5 mal Drohung und Ärger 0,5 mal Drohung für die Anteile. Drohung ist der höchste Wert aus Schärfe mal Macht über alle Parteien."""
    for g, q, _ in s.themen:   # v338 (Lücke 124) wöchentlich ein Viertel
        if g not in A.KI_MIL or g not in A.G: continue
        mils, hm = A.KI_MIL[g]
        dr = max([_schaerfe(_V.HAUPT[f], g, hm) * _macht(s, f) for f in _V.F if _V.HAUPT.get(f) in A.POS] or [0.0])
        if dr <= 0: continue
        for m in mils:
            _q_ = s.__dict__.setdefault("emp_quelle", {}); _k_ = f"{m}|drohung|{g}"; _q_[_k_] = _q_.get(_k_, 0.0) + min(1.25 * dr, 100.0 - s.empoerung[m])   # Auswertung
            s.empoerung[m] = min(100.0, s.empoerung[m] + 1.25 * dr)
            s.reize.append([m, -0.125 * dr, "anteile", 0.0])

def abbau(s):
    f = 0.5 ** (1 / (2 * 52))
    for m in W.MIL:
        s.empoerung[m] *= f; s.verdruss[m] *= f
    for dm_ in (getattr(s, "zerfall_nutzen", None) or {}).values():   # CJ b, klingt ab wie der Verdruss
        for m in dm_: dm_[m] *= f

# ---- Verdruss beim Ereignis Listen ----
def milieu_anteile():
    """Stimmenanteil je Milieu und Partei aus dem Wählermodell."""
    R = W.M.R; out = {m: np.zeros(len(W.PARTEIEN)) for m in W.MIL}
    for g, (m, a) in enumerate(W.GRUPPEN):
        sp = np.asarray(R["share_P"][g], dtype=float)
        if len(sp) < len(W.PARTEIEN): sp = np.concatenate([sp, np.zeros(len(W.PARTEIEN) - len(sp))])   # neue Partei vor dem nächsten Modelllauf
        out[m] += W.M.D["anteile"][m][a] * W.M.D["beteiligung"][m][a] * sp
    return {m: v / v.sum() if v.sum() else v for m, v in out.items()}

ZERFALL_NUTZEN = float(_os.environ.get("KT_ZERFALL_NUTZEN", "4.0"))   # (S) CJ b
VEREINIGUNG = float(_os.environ.get("KT_VEREINIGUNG", "15"))   # Doc Verdruss, Zeile Vereinigung (S), Messwert KT_VEREINIGUNG (Bericht v31, Schritt C)
def verdruss_listen(s, alte_listen, neue_listen, letzte_wahl, regierung_parteien, sitz_parteien, enttaeuschung=True, geendet=()):
    ma = milieu_anteile(); idx = {p: i for i, p in enumerate(W.PARTEIEN)}
    # CJ b. Wer sich neu zu einer gemeinsamen Liste zusammentut, ist den Abzug aus dem Zerfall los
    alt0_ = {tuple(sorted(ps)) for ps in alte_listen.values()}
    for ps_ in neue_listen.values():
        if len(ps_) > 1 and tuple(sorted(ps_)) not in alt0_:
            for p_ in ps_: (getattr(s, "zerfall_nutzen", None) or {}).pop(p_, None)
    for m in W.MIL:
        v = 0.0
        if enttaeuschung and letzte_wahl and (s.datum - letzte_wahl).days >= 182:
            # Enttäuschte Hoffnung nur, soweit die Partei keine Aussicht aufs Regieren hat (S). Mal 1 minus Chance zu regieren (Summe
            # beim Beitritt, Kandidat oder sein Lager 0,5, sonst 0,2). Vorher sammelte das Säkulare Zentrum mit der Arbeitspartei in
            # der Opposition bei jeder Wahl 29 Punkte, der Verdruss stand 2021 bei 76 und die Beteiligung fiel von 75 auf 64 %
            from . import politiker as _POv
            # 334 Aus starker Empörung wird keine Resignation, sie treibt an die Urne. Bis 35 zählt die Enttäuschung voll (April 2019), ab 70 nicht
            # mehr (2026), dazwischen gleichmäßig weniger
            wut_ = 1.0 - max(0.0, min(1.0, (s.empoerung[m] - 35.0) / 35.0)) if DAUER_EMP else 1.0
            v += wut_ * 30 * sum(ma[m][idx[p]] * (1.0 - _POv._chance_reg(s, p)) for p in sitz_parteien if p in idx and p not in regierung_parteien)
        alt = [tuple(sorted(ps)) for ps in alte_listen.values() if len(ps) > 1]
        neu = [tuple(sorted(ps)) for ps in neue_listen.values()]
        for L in alt:
            if L in neu: continue
            # Entscheidung K (Folgeauftrag zu v12). Verdruss nur, wenn nach dem Zerfall mindestens zwei Teile der alten Liste antreten
            aus_ = getattr(s, "verzicht", None) or ()
            teile_ = {x for x in neu for p in L if p in x and p not in aus_}
            if len(teile_) >= 2 or "verdruss_bruch" in W._os_aus():
                v += 30 * sum(ma[m][idx[p]] for p in L if p in idx)
                # CJ b. Derselbe Maßstab wie beim Verdruss, Anteil der alten Liste im Milieu, mal ZERFALL_NUTZEN (S). Trifft jede
                # Partei der alten Liste, die antritt. Schalter KT_AUS=zerfall_nutzen, Messgröße KT_ZERFALL_NUTZEN
                if "zerfall_nutzen" not in W._os_aus():
                    zn_ = s.__dict__.setdefault("zerfall_nutzen", {})
                    ant_ = sum(ma[m][idx[p]] for p in L if p in idx)
                    for p in L:
                        if p in idx and p not in aus_ and ant_ > 0.02: zn_.setdefault(p, {})[m] = ZERFALL_NUTZEN * ant_
        for L in neu:
            if len(L) > 1 and L not in alt and all(any(p in x for x in alte_listen.values() if len(x) == 1) or True for p in L):
                if not any(set(L) <= set(x) for x in list(alte_listen.values()) + list(geendet)): v -= VEREINIGUNG * sum(ma[m][idx[p]] for p in L if p in idx)
        s.verdruss[m] = max(0.0, min(100.0, s.verdruss[m] + v))

# ---- Beteiligung ----
VERDRUSS_WEICH = "verdruss_hart" not in (_os.environ.get("KT_AUS") or "").split(",")   # 301, Messschalter
def beteiligung(s):
    """Grundwert minus (Grundwert minus Untergrenze) mal Verdruss, danach Empörung: Abstand zur Obergrenze 95 mal Empörung durch 100."""
    for m in W.MIL:
        for a, b0 in s.bet0[m].items():
            if a == "boykott": continue
            b = b0 - max(0.0, b0 - UNTERGRENZE[m] / 100) * s.verdruss[m] / 100
            # v337 (C) Lebenslage, nur die Veränderung seit dem Start, 0,15 je Prozentpunkt Rentner, −0,15 je Punkt Studierende
            if hasattr(s, "profil0"):
                from . import land as LD
                b += (0.15 * (LD.PROFIL[m]["re"] - s.profil0[m]["re"]) - 0.15 * (LD.PROFIL[m]["st"] - s.profil0[m]["st"])) / 100
            # Verdruss dämpft die Empörung. Wer empört ist und zugleich glaubt, dass seine Stimme nichts bringt, bleibt trotzdem zu
            # Hause, die Empörung wirkt mit (1 minus Verdruss durch 100). Vorher überdeckte sie den Verdruss ganz. Probe mit den
            # arabischen Bürgern, April 2019 nach Nationalstaatsgesetz und Spaltung der Liste echt 49 %, mit der alten Regel
            # (Empörung 40, Verdruss 55) 64 %, mit der neuen 54 %. 2026 (Empörung 70, Verdruss 14) alt 80 %, neu 76 %, echt etwa 80 %
            # Verdruss löscht die Empörung, ab 50 ganz (S). Geeicht an den arabischen Bürgern im April 2019. Neun Monate nach dem
            # Nationalstaatsgesetz (Empörung rund 35) und mit Verdruss rund 51 aus Bilanz und Zerfall der Liste wählten 49,2 %,
            # die Rechnung des Docs ohne Empörung gibt 52,4 %
            # 301 (Eichrunde 1.2, Ziel 7b) Das gilt für Empörung bis 50. Darüber verliert der Verdruss an Gewicht, bei voller Empörung hält er
            # niemanden mehr zu Hause (Vorbild arabische Bürger 2026 mit Otzma in der Regierung, rund 80 %). April 2019 (Empörung 35) bleibt
            e_ = min(1.0, s.empoerung[m] / 100)
            emp_w = e_ * max(0.0, 1.0 - s.verdruss[m] / 50.0 * (min(1.0, 2.0 * (1.0 - e_)) if VERDRUSS_WEICH else 1.0))
            b += max(0.0, 0.95 - b) * emp_w
            # v337 (C) Boykott, die Hälfte des Boykottanteils mal Empörung wählt mit, verteilt auf die Gruppen des Milieus (Ü)
            boy = W.M.D["anteile"][m].get("boykott", 0.0)
            if boy < 1: b += 0.5 * boy * emp_w / (1 - boy)
            W.M.D["beteiligung"][m][a] = min(0.95, b)
