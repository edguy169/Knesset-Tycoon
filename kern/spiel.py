"""Spielschleife (Konzept v322). Das Spiel läuft in Wochen, Wahlen sind der letzte Schritt der Woche."""
import math
import datetime, os
AN = set(filter(None, os.environ.get("KT_AN", "").split(",")))   # Vergleichsschalter, z. B. KT_AN=wahltag_wurf (alte Würfe am Wahltag)
AUS = set(filter(None, os.environ.get("KT_AUS", "").split(",")))   # Testschalter, z. B. KT_AUS=personen,wahlkampf
from .zustand import Spielstand
from . import spieler as SP, waehler, wahl, regierung, koalition, milieus, politiker, land, ereignisse, bevoelkerung, kommunal, rotelinien, listenereignis, themen

# v338 (Befund 105, Entscheidung vom 4. Dezember 2026) das Wählermodell liest die Haltung der Parteien zu den Kerninteressen der Milieus
# aus der aktuellen Haltung im Spiel statt aus der Starttabelle, so kommen Haltungswechsel, Abspaltungen und Gründungen bei den Wählern an
MODELL_KI = {"Richterwahl durch die Mehrheit, Überstimmung von Urteilen": "Richterwahl und Gerichte",
             "Baubudget für Gemeinden im Westjordanland": "Baubudget für Gemeinden in Judäa und Samaria",
             "Konversion nur über das Oberrabbinat": "Konversion"}
# 254 (Folgeauftrag zu v31, Punkt C, von Pascal entschieden, Dauer S). Wer für ein Gesetz stimmt, das ein Kerninteresse eines Milieus
# berührt, hat danach in den Augen dieses Milieus die Haltung „dafür“, wer dagegen stimmt, „dagegen“, für alle Parteien und alle
# Kerninteressen. Das Abstimmungsverhalten zählt anfangs ganz und klingt wie das Gedächtnis zwischen den Parteien mit einer
# Halbwertszeit von 2 Jahren zur Haltung aus der Position zurück (kern/gedaechtnis.py, Doc Gedächtnis). Vorbild Kulanu und das
# Nationalstaatsgesetz 2018, bei den Drusen von 18,8 auf 7,8 %. Gesetzt in kern/koalition.py beim Beschluss. Schalter KT_AUS=ki_stimme
KI_STIMME = "ki_stimme" not in AUS   # 254 im Standard ab v325, Schalter KT_AUS=ki_stimme
KI_STIMMEN = {}   # (Gesetz, Partei) -> (Stimme −1 oder +1, Datum)
_S_AKT = [None]
def _ki_haltung(name, p):
    import sys as _s
    A_ = _s.modules["abgeleitet"]
    g = MODELL_KI.get(name, name)
    if g not in A_.KI_MIL or p not in A_.POS: return None
    h = float(A_.haltung(p, g))
    st_ = KI_STIMMEN.get((g, p)) if KI_STIMME else None
    if st_ is not None and _S_AKT[0] is not None:
        w_ = 0.5 ** (max(0, (_S_AKT[0].datum - st_[1]).days) / 730.0)
        h = w_ * st_[0] + (1 - w_) * h
    return float(h * A_.KI_MIL[g][1])
# 459 schon beim Laden des Programms, nicht erst im neuen Spiel. Sonst rechnete ein geladener Spielstand mit den Haltungen vom Start, neue Parteien mit 0
import kern.modell as _MMk0; _MMk0.KI_HALTUNG = _ki_haltung

def neues_spiel(startwert=0):
    """Szenario 2015, Start Anfang Januar, Knessetwahl am 17. März (Szenario 2015)."""
    import kern.modell as _MMk; _MMk.KI_HALTUNG = _ki_haltung
    KI_STIMMEN.clear()
    from . import spieler as _SPn; _SPn.MENSCHEN.clear(); _SPn.lauf_aus()   # Spieler setzt erst api.Partie
    from . import reset; reset.zuruecksetzen()
    s = Spielstand(datum=datetime.date(2015, 1, 5), startwert=startwert); _S_AKT[0] = s
    s.termine["knesset"] = datetime.date(2015, 3, 17)
    s.regierung = {"kopf": "Likud", "koalition": ("Likud", "YB", "JH"), "uebergang": True}; s.wahlmodell = 2   # 1.2
    s.erledigt = {"Berufsarmee": -1}; milieus.neu(s); from . import verhaeltnisse; verhaeltnisse.neu(s); s.umfragen = []; politiker.neu(s); land.neu(s); land._bev_faktor(s); bevoelkerung.neu(s); kommunal.neu(s); rotelinien.neu(s); themen.neu(s)
    from . import profil, mobil, finanzen; profil.neu(s); mobil.politiker(s); finanzen.neu(s); s.sitze_vor_wahl = dict(finanzen.STICHTAG_2015); mobil.sichtbarkeit(s)
    from . import umfragen; umfragen.neu(s)
    from . import personen; personen.neu(s)
    from . import gedaechtnis; gedaechtnis.neu(s)
    from . import wichtigkeit; wichtigkeit.neu(s)
    from . import beliebtheit; beliebtheit.neu(s); waehler.chefs_setzen(s, start=True); s.sitze_vor_wahl = dict(finanzen.STICHTAG_2015)
    waehler.AMT_AKTIV[0] = True   # v338 (Befund 117) die Startwahl 2015 liegt im Wahlkampf
    waehler.AMT_BETA = waehler.AMT_BETA_START   # 374, jedes Spiel beginnt mit dem Wert des Starts
    from . import wahlkampf; wahlkampf.kalibrieren(s); finanzen.start_mitglieder(s)
    waehler.AMT_KAND[:] = list(waehler.AMT_START); waehler.AMT_KNAPP[0] = waehler.AMT_KNAPP_START[0]   # v338 (Befund 106) Bewerber zum Start wie bei der Eichung
    waehler.REG_CHANCE.clear(); waehler.REG_CHANCE.update(waehler.REG_START)   # 293 (R3)
    # v338 (Lücke 271, Doc 4806) 2015 bekam Livni in der Zionistischen Union die Rotation im Amt des Ministerpräsidenten mit Herzog
    s.listen_rotation = [(("Awoda", "Hatnua"), "Awoda", "Hatnua", "rot_mp")]
    politiker.sitz_binden(s, start=True)
    politiker.chefs_fortschreiben(s, start=True); politiker.stationen(s, start=True)
    return s

def _lager_neu(s):
    """v338 (Lücke 267, Doc Lager und Unvereinbarkeiten) Lager, Ärger der Wähler und Grundwert des Beziehungswerts folgen den Milieus,
    aus denen die Wähler einer Liste heute kommen. Nach jeder öffentlichen Umfrage wird die Wählermischung der Listen neu gesetzt
    und die Lager der Verhandlung neu gerechnet (der Beziehungswert folgt mit seinem jährlichen Grundwert)."""
    import sys as _sy
    A = _sy.modules["abgeleitet"]
    for L, d in (getattr(s, "wahl_milieu", None) or {}).items():
        t = sum(d.values())
        if t > 0 and L in A.WZ: A.WZ[L] = {m: d.get(m, 0.0) / t for m in A.MIL}
    # 297 (FAE b) Wählermischung jeder Partei selbst, für den Ärger über eine gemeinsame Liste (das Mitglied mit dem meisten Ärger zählt)
    for p, d in (getattr(s, "wahl_milieu_partei", None) or {}).items():
        t = sum(d.values())
        if t > 0: A.WZ["M:" + p] = {m: d.get(m, 0.0) / t for m in A.MIL}
    V = regierung._V
    V.lager_neu()   # 207, Lager politisch (vorher Verhältnis der Wählerschaften mindestens 0)

INSTITUTE = 3
# 340 (Pascal, 1. Januar 2027, kein Institut setzt eine Partei von einer Woche auf die andere 8 Sitze niedriger). Der Bonus für das Amt
# fiel am Tag nach der Wahl von voll auf null, der Likud verlor in der ersten Umfrage nach jeder Wahl im Schnitt 7 Sitze. Wer gerade
# so gewählt hat, antwortet zuerst noch genauso, der Bonus klingt mit Halbwertszeit ab (S, Wochen). Der gemeinsame Fehler der
# Institute wächst nach der Wahl wieder an (S, Wochen), sie haben gerade ein echtes Ergebnis. Und jedes Institut behält seine eigene
# Abweichung von Umfrage zu Umfrage zum größten Teil (S), die Größe des Messfehlers bleibt dieselbe. Messschalter KT_AUS=umfrage_ruhig
UM_RUHIG = "umfrage_ruhig" not in AUS
AMT_NACH_HW = float(os.environ.get("KT_AMT_NACH_HW") or 26); UM_FEHLER_WACHS = 26.0; UM_TREUE = float(os.environ.get("KT_UM_TREUE") or 0.8)
def _seit_wahl(s):
    """Wochen seit der letzten Knessetwahl im Spiel, None vor der ersten."""
    lw = getattr(s, "letzte_wahl", None) if getattr(s, "wahlen_gezaehlt", 0) else None
    return None if lw is None else max(0.0, (s.datum - lw).days / 7.0)

AMT_BETA_NACH = float(os.environ["KT_AMT_BETA_NACH"]) if os.environ.get("KT_AMT_BETA_NACH") else None   # 374
AMT_START_FEST = "amt_start_fest" in (os.environ.get("KT_AN") or "").split(",")   # 373
NEU_DECKEL = float(os.environ.get("KT_NEU_DECKEL") or 0.20) if "neu_deckel" in (os.environ.get("KT_AN") or "").split(",") else None   # 380
def umfrage(s, befragte=500):
    """Öffentliche Umfrage alle 4 Wochen (Umfragen), Messfehler 1,4 mal Stichprobenfehler."""
    listen = getattr(s, "listen", None)
    if listen: anteile, bet = waehler.anteile_land(asc=waehler.setze_listen(listen))   # v337 Umfrage mit den aktuellen Listen
    else: anteile, bet = waehler.anteile_land()
    from . import listenereignis as _LEu
    _snap_u = _LEu._stand() if (listen and _LEu._MF_SCHNELL) else None   # Laufzeit, Stand nach setze_listen(listen), gleiches Ergebnis
    s.umfrage_echt = dict(anteile)
    # Gemeinsamer Fehler aller Institute je Wahlperiode (Entscheidung E). Die Institute messen die Lage der Milieus auf der Achse
    # Sicherheit um d Punkte verschoben und die Beteiligung je Milieu um einen Faktor daneben, Größe wie die früheren Würfe am
    # Wahltag (5 Punkte, 5 %, S). Gezogen nach jeder Wahl neu. Die Wähler und Parteien sehen nur diese Messung
    if "umfrage_gemeinsam" not in AUS and "wahltag_wurf" not in AN:
        gf = getattr(s, "umfrage_fehler", None)
        if gf is None:
            gf = s.umfrage_fehler = {"sich": s.zufall.gauss(0, WT_SICH), "bet": {m: max(0.5, 1 + s.zufall.gauss(0, WT_BET)) for m in waehler.MIL}}
        if UM_RUHIG and _seit_wahl(s) is not None:
            _an = min(1.0, _seit_wahl(s) / UM_FEHLER_WACHS); gf = {"sich": gf["sich"] * _an, "bet": {m: 1 + (x - 1) * _an for m, x in gf["bet"].items()}}
        sp_alt = {m: list(waehler.M.D["spannen"][m]["S"]) for m in waehler.M.D["spannen"]}
        bt_alt = {m: dict(d) for m, d in waehler.M.D["beteiligung"].items()}
        try:
            for m, v in sp_alt.items(): waehler.M.D["spannen"][m]["S"] = [max(-100.0, min(100.0, v[0] + gf["sich"])), max(-100.0, min(100.0, v[1] + gf["sich"]))] + v[2:]
            for m in bt_alt:
                for a_ in bt_alt[m]: waehler.M.D["beteiligung"][m][a_] = min(1.0, bt_alt[m][a_] * gf["bet"].get(m, 1.0))
            anteile, _ = waehler.anteile_land(asc=waehler.setze_listen(listen)) if listen else waehler.anteile_land()
        finally:
            for m, d in bt_alt.items(): waehler.M.D["beteiligung"][m].update(d)
            for m, v in sp_alt.items(): waehler.M.D["spannen"][m]["S"] = v
            if listen and _snap_u is not None: _LEu._zurueck(_snap_u)
            elif listen: waehler.setze_listen(listen)
    s.umfrage_gemessen = dict(anteile)
    from . import umfragen as _u   # v337 Anhänger je Milieu für Mitglieder und Gebäude
    mil = _u._anteile_milieu(); s.wahl_milieu = {}
    for m, (wa, bet) in mil.items():
        n = sum(R["wb"] * R["anteile"][m] for R in waehler.M.D["regionen"].values())
        for L, a in wa.items(): s.wahl_milieu.setdefault(L, {})[m] = a * n * bet
    # Änderung 179 (CI, Entscheidung von Pascal vom 8. Dezember 2026). Wählermischung je Partei, für das Ereignis Listen. Dort
    # verhandeln Parteien, bisher galt für jeden Partner einer gemeinsamen Liste die Mischung der ganzen Liste
    s.wahl_milieu_partei = {}
    try:
        sp_ = waehler.M.R.get("share_P"); D_ = waehler.M.D
        if sp_ is not None and sp_.shape[1] == len(waehler.PARTEIEN):
            for g, (m, a_) in enumerate(waehler._mm.GRUPPEN):
                x_ = D_["anteile"][m].get(a_, 0.0) * D_["beteiligung"][m].get(a_, 1.0) * sum(R["wb"] * R["anteile"][m] for R in D_["regionen"].values())
                for j, q in enumerate(waehler.PARTEIEN):
                    v_ = x_ * float(sp_[g, j])
                    if v_ > 0: s.wahl_milieu_partei.setdefault(q, {})[m] = s.wahl_milieu_partei.get(q, {}).get(m, 0.0) + v_
    except Exception: s.wahl_milieu_partei = {}
    _lager_neu(s)   # v338 (Lücke 267)
    # Zu jedem Termin erscheinen Umfragen von 3 Instituten mit je 500 Befragten, jede mit eigenem Fehler (S, Entscheidung vom
    # 5. Dezember 2026). Die Wähler richten sich nach dem Schnitt der letzten 3 Termine, also aus 9 Umfragen. Ein einzelner
    # Messfehler wurde sonst über Hürde und Bonus für das Amt zu echter Bewegung. Angezeigt und für alles andere gilt das erste Institut
    inst = []
    eigen = getattr(s, "umfrage_eigen", None) or [{} for _ in range(INSTITUTE)]   # Abweichung je Institut und Liste in Standardfehlern
    for _i in range(INSTITUTE):
        if UM_RUHIG:
            z_ = {}
            for L in anteile:
                g_ = s.zufall.gauss(0, 1); a_ = eigen[_i].get(L); z_[L] = g_ if a_ is None else UM_TREUE * a_ + math.sqrt(1 - UM_TREUE ** 2) * g_
            eigen[_i] = z_
        r_ = {L: max(0.0, a + z_[L] * _u.fehler_land(a, befragte)) for L, a in anteile.items()} if UM_RUHIG and "umfrage_messfehler" not in AUS else {L: max(0.0, a + s.zufall.gauss(0, _u.fehler_land(a, befragte)) * (0.0 if "umfrage_messfehler" in AUS else 1.0)) for L, a in anteile.items()}   # Schalter nur zur Messung
        t = sum(r_.values()); inst.append({L: a / t for L, a in r_.items()})
    if UM_RUHIG: s.umfrage_eigen = eigen
    roh = inst[0]
    sitze = wahl.knessetwahl(roh, waehler.ANDERE_ANTEIL, waehler.ABKOMMEN)
    s.umfragen.append((s.datum.isoformat(), sitze)); s.umfrage_anteile = roh
    roh_m = {L: sum(r[L] for r in inst) / len(inst) for L in roh}
    sitze_m = {}; s.umfragen_institute = []   # Sitze je Institut (A, B, C) der letzten Umfrage, nur zum Anzeigen (36)
    for r in inst:
        x_ = wahl.knessetwahl(r, waehler.ANDERE_ANTEIL, waehler.ABKOMMEN) if r is not roh else sitze; s.umfragen_institute.append(dict(x_))
        for L, n in x_.items(): sitze_m[L] = sitze_m.get(L, 0.0) + n / len(inst)
    s.umfragen_schnitt = (getattr(s, "umfragen_schnitt", []) + [sitze_m])[-3:]
    from . import beliebtheit as _BLu; _BLu.umfrage(s)   # Beliebtheit des Chefs folgt den Umfragen (Folgeauftrag zu v9, Punkt 5)
    s.umfrage_termine = (getattr(s, "umfrage_termine", []) + [(s.datum, roh_m)])[-26:]   # 2 Jahre, für die Bewegung je Partei
    # v338 (Befund 117, Entscheidung 4.12.) Chance aus dem Schnitt der letzten 3 Umfragen, für die Listen von heute
    um3 = s.umfragen_schnitt; ls_ = listen or waehler._START_LISTEN
    schnitt = {L: sum(u.get(L, 0) for u in um3) / len(um3) for L in ls_}
    # 170 (BX, von Pascal entschieden am 7. Dezember 2026). Die Wähler schätzen die Chance auf das Amt aus der Wahlabsicht ohne den
    # Bonus, nicht aus den Umfragen, die ihn im Wahlkampf schon enthalten (das schaukelte sich auf). Die Umfragen, die der Spieler
    # sieht, bleiben unverändert. Schalter KT_AUS=amt_aufrichtig
    _nw = waehler._WN.NACHWAHL
    if "amt_aufrichtig" not in AUS and (waehler.AMT_AKTIV[0] or _nw.get("staerke", 0.0) >= 0.01):
        _nws = _nw.get("staerke"); _nw.update({"staerke": 0.0} if _nw else {})
        _akt = waehler.AMT_AKTIV[0]; _R_alt = waehler.M.R; _TF_alt = waehler.TEILUNG_F[0]; waehler.AMT_AKTIV[0] = 0
        # Laufzeit: die letzte Rechnung mit Bonus wird zurückgelegt statt neu gerechnet (wie in tests/verlauf/lauf.py)
        # 250. Auch die Teilung ähnlicher Parteien aus der letzten Rechnung mit Bonus wird zurückgelegt, Schalter KT_AUS=teilung_rein2
        try: _a0, _ = waehler.anteile_land()
        finally:
            waehler.AMT_AKTIV[0] = _akt; waehler.M.R = _R_alt
            if _nw: _nw["staerke"] = _nws
            if "teilung_rein2" not in AUS: waehler.TEILUNG_F[0] = _TF_alt
        _s0 = wahl.knessetwahl(_a0, waehler.ANDERE_ANTEIL, waehler.ABKOMMEN)
        s.umfragen_aufrichtig = (getattr(s, "umfragen_aufrichtig", []) + [_s0])[-3:]
        schnitt = {L: sum(u.get(L, 0) for u in s.umfragen_aufrichtig) / len(s.umfragen_aufrichtig) for L in ls_}
    waehler.AMT_KOAL[:] = koalition.amt_koalition(s)   # 203, wer mit einem der beiden Führenden regiert
    # 373 (Vorschlag, Frage FCS, Folgeauftrag zu v52, Schalter KT_AN=amt_start_fest). Bis zur Startwahl gelten die Bewerber, Lager und
    # die Knappheit zum Start (aus dem echten Ergebnis 2015, wie bei der Eichung), wie die Chance zu regieren (293). Ab Bonus 2 überholt
    # Kulanu in der Wahlabsicht ohne Bonus sonst die Zionistische Union und führt im Wahlkampf 2015 das zweite Lager (Kulanu 20 %)
    if AMT_START_FEST and getattr(s, "wahlen_gezaehlt", 0) < 1: pass
    else: waehler.amt_setzen(schnitt, ls_)
    # 293 (R3). Chance zu regieren aus der Sondierung mit den Sitzen der Umfrage. Für die Rechenzeit nicht bei jeder Umfrage, im
    # Wahlkampf alle 4 Wochen und zur letzten Umfrage vor der Wahl. FAJ (Folgeauftrag zu v35, Entscheidung 6) außerhalb des Wahlkampfs
    # gar nicht mehr, die Chance wirkt nur im Wahlkampf (waehler.setze, AMT_AKTIV), vorher alle 26 Wochen ohne Wirkung
    if waehler.REG_AN and getattr(s, "wahlen_gezaehlt", 0) >= 1:   # vor der Startwahl gilt die Chance zum Start, mit der geeicht ist
        _wk = getattr(s, "wk", None); _tk = s.termine.get("knesset")
        _letzte = bool(_wk and _tk and 0 <= (_tk - s.datum).days < 7)
        _faellig = bool(_wk) and (s.datum.toordinal() % int(os.environ.get("KT_REG_TAKT") or 28) < 7 or getattr(s, "_reg_wk", None) != id(_wk))   # Messgröße KT_REG_TAKT in Tagen (FAM 5)
        if _wk: s._reg_wk = id(_wk)
        if _faellig or _letzte:
            from . import regierung as _RGr
            _c = _RGr.chance_parteien(schnitt)
            if _c: waehler.REG_CHANCE.clear(); waehler.REG_CHANCE.update(_c)
    # v338 (neue Lücke 107) Sitze je Partei in der letzten Umfrage, für Kreditrahmen neuer Listen und Kosten gemeinsamer Listen.
    # Listensitze nach den Knessetsitzen der Partner geteilt, plus ein halber je Partner (Ü)
    from . import finanzen as _FI
    ks = _FI.partei_sitze(s); ups = {}
    from . import listenereignis as _LEu
    for L, n in sitze.items():
        ps = (listen or {}).get(L, [L]); x = _LEu.sitze_in_liste(s, ps, int(round(n))) if len(ps) > 1 else None   # 480 wie am Wahltag
        if x is not None: ups.update({p: float(k) for p, k in x.items()}); continue
        g = {p: ks.get(p, 0) + 0.5 for p in ps}; t = sum(g.values())
        for p in ps: ups[p] = n * g[p] / t
    s.umfrage_partei_sitze = ups
    from . import mobil
    if "wirk" not in AUS:
        # v338 (Entscheidung vom 4. Dezember 2026) Schnitt der letzten 3 öffentlichen Umfragen wie beim Regierungschef, eine einzelne
        # verrauschte Umfrage kippt sonst Wähler einer Partei knapp über der Hürde (Shas 2017 zwischen 16 und 27 % der Haredim)
        s.roh3 = (getattr(s, "roh3", []) + [dict(roh_m)])[-4:]   # letzte 4 Termine, zwischen den Wahlen 4 Monate, im Wahlkampf 4 Wochen (S)
        mobil.wirksamkeit(s, {k: sum(r.get(k, 0) for r in s.roh3 if k in r) / sum(1 for r in s.roh3 if k in r) for k in roh})

WT_LISTE = float(os.environ.get("KT_WT_LISTE", "0.08")); WT_BET = float(os.environ.get("KT_WT_BET", "0.05")); WT_SICH = float(os.environ.get("KT_WT_SICH", "5"))   # Würfe am Wahltag (Doc Zufall am Wahltag)

def _wahltag(s, listen):
    """v338 (Lücke 15, Doc Zufall am Wahltag) drei Würfe. Je Liste 0,1 auf den Nutzen, je Milieu 5 % auf die Beteiligung,
    ein gemeinsamer Wurf von 5 Punkten auf die Lage aller Milieus auf der Achse Sicherheit."""
    from . import modell as MM
    waehler.FUEHR_WAHL[:] = list(waehler.AMT_FUEHR)   # 345, Führende der Lager am Tag dieser Knessetwahl
    tf = MM.WBET.setdefault("tfak", {}); tf_alt = dict(tf)
    sp_alt = {m: list(waehler.M.D["spannen"][m]["S"]) for m in waehler.M.D["spannen"]}
    z = s.zufall
    bt_alt = {m: dict(d) for m, d in waehler.M.D["beteiligung"].items()}
    try:
        # Entscheidung E (Folgeauftrag zu v11). Keine Wahl hat einen Wurf am Wahltag, das Ergebnis ist der Stand des Modells. Die
        # Überraschung entsteht, weil die Umfragen ihn falsch messen (gemeinsamer Fehler aller Institute, siehe umfrage)
        if "wahltag_wurf" in AN and "wahltag" not in AUS:
            if "wt_bet" not in AUS:
                # Der Wurf auf die Beteiligung lief seit v338 (Lücke 229) ins Leere, der Faktor tfak wird nicht mehr gelesen. Jetzt
                # direkt auf die Beteiligung des Milieus, nach der Zählung wieder zurück
                for m in waehler.MIL:
                    if m in bt_alt:
                        fz = max(0.5, 1 + z.gauss(0, WT_BET))
                        for a_ in bt_alt[m]: waehler.M.D["beteiligung"][m][a_] = min(1.0, bt_alt[m][a_] * fz)
            if "wt_sich" not in AUS:
                d = z.gauss(0, WT_SICH)
                for m, v in sp_alt.items(): waehler.M.D["spannen"][m]["S"] = [max(-100.0, min(100.0, v[0] + d)), max(-100.0, min(100.0, v[1] + d))] + v[2:]
        asc = waehler.setze_listen(listen)
        if "wahltag_wurf" in AN and "wahltag" not in AUS and "wt_liste" not in AUS: asc = {L: a + z.gauss(0, WT_LISTE) for L, a in asc.items()}
        return waehler.anteile_land(asc=asc)
    finally:
        tf.clear(); tf.update(tf_alt)
        for m, d in bt_alt.items(): waehler.M.D["beteiligung"][m].update(d)
        for m, v in sp_alt.items(): waehler.M.D["spannen"][m]["S"] = v
        waehler.setze_listen(listen)

def knessetwahl(s):
    """Zählung und Regierungsbildung. In woche laufen beide als eigene Schritte, damit das Wahlergebnis steht, bevor ein Spieler verhandelt."""
    wahl_zaehlen(s); return _regierung_bilden(s)

def _listen_nach_wahl(s):
    """94 (1.1.2) Nur eine Liste mit Sitzen und gemeinsamer Fraktion bleibt nach der Wahl zusammen."""
    listen = getattr(s, "listen", None)
    if not listen: return
    neu = {}; weg = []
    for L, ps in listen.items():
        form = (getattr(s, "listen_form", None) or {}).get("+".join(sorted(ps)), True)
        if len(ps) > 1 and (form is False or not s.sitze_wahl.get(L)):
            weg.append(L)
            for p in ps: neu[p] = [p]
        else: neu[L] = list(ps)
    if not weg: return
    s.listen = neu; waehler.setze_listen(neu)
    for L in weg: s.melde(f"Die gemeinsame Liste {L} löst sich nach der Wahl auf")

def _ohne_fraktion_endet(s):
    """501. Eine gemeinsame Liste ohne Fraktion endet mit der Wahl, danach plant jede Partei selbst. Das Ende war vereinbart, es gilt nicht
    als Zerfall und kostet nichts."""
    form = getattr(s, "listen_form", None) or {}
    ende = [ps for ps in (getattr(s, "listen", None) or {}).values() if len(ps) > 1 and form.get("+".join(sorted(ps)), True) is False]
    s.listen_geendet = [sorted(ps) for ps in ende]
    if not ende: return
    for ps in ende:
        k = "+".join(sorted(ps)); form.pop(k, None); (getattr(s, "listen_schluessel", None) or {}).pop(k, None)
        for key in [key for key in (getattr(s, "listen_platz", {}) or {}) if sorted(key[0]) == sorted(ps)]: del s.listen_platz[key]
    neu = {}
    for n, ps in s.listen.items():
        if ps in ende: neu.update({p: [p] for p in ps})
        else: neu[n] = ps
    s.listen = neu; s.listen_neu = True; waehler.setze_listen(s.listen)

def _lager_am_wahltag(s, anteile, listen):
    """348 Der Wahlabend zeigt die Lager vom Wahltag, auch wenn man ihn nach der Regierungsbildung noch einmal ansieht"""
    from . import bloecke
    return bloecke.lager(s, anteile, listen)[0]
def wahl_zaehlen(s):
    s.empf_gebucht = set()
    s.erst_seit_wahl = {}   # v338 (Abweichung 71) Beweglichkeit der Erstwähler gilt bis zur nächsten Wahl
    listen = getattr(s, "listen", None)
    if any("+" in L for L in listen or ()): s.listen_neu = True   # 458 auch in Spielständen aus v10
    if listen:
        anteile, bet = _wahltag(s, listen)
        s.wahl_anteile = dict(anteile)   # nur Messung, gezähltes Ergebnis je Liste
        abk = getattr(s, "abkommen", None)
        if abk is None: abk = [(a, b) for a, b in waehler.ABKOMMEN if a in listen and b in listen]
        roh = wahl.knessetwahl(anteile, waehler.ANDERE_ANTEIL, abk)
        s.melde("Knessetwahl " + ", ".join(f"{L} {n}" for L, n in roh.items() if n)); s.sitze_wahl = dict(roh); s.listen_wahl = {L: list(ps) for L, ps in listen.items()}; s.lager_wahl = _lager_am_wahltag(s, anteile, listen)   # 472 das Ergebnis der Wahl bleibt, auch wenn danach eine Partei die Fraktion verlässt
        if any(n and L not in regierung.FRAKTION_DER_LISTE for L, n in roh.items()): s.listen_neu = True   # 493 eine Liste ohne Fraktion zum Start (Yachad mit Otzma 2015) bekommt eine, sonst fehlen ihre Sitze
        s.sitze = listenereignis.sitze_an_fraktionen(s, roh) if getattr(s, "listen_neu", False) else roh
        _nach_wahl(s, anteile)
        regierung.setze_sitze(s.sitze)
        listenereignis.getrennt(s, None, wahl=True); _listen_nach_wahl(s); _ohne_fraktion_endet(s); return
    anteile, bet = _wahltag(s, {L: list(ps) for L, ps in waehler._START_LISTEN.items()})
    s.wahl_anteile = dict(anteile)
    abk = getattr(s, "abkommen", None)   # v338 (Lücke 83) Abkommen aus dem Ereignis 2 Wochen vor der Wahl
    s.sitze = wahl.knessetwahl(anteile, waehler.ANDERE_ANTEIL, abk if abk is not None else waehler.ABKOMMEN)
    s.melde("Knessetwahl " + ", ".join(f"{L} {n}" for L, n in s.sitze.items() if n)); s.sitze_wahl = dict(s.sitze); s.listen_wahl = {L: list(ps) for L, ps in waehler._START_LISTEN.items()}; s.lager_wahl = _lager_am_wahltag(s, anteile, waehler._START_LISTEN)
    if any(n and L not in regierung.FRAKTION_DER_LISTE for L, n in s.sitze.items()):   # 493 wie oben, die erste Wahl zählt mit den Listen vom Start
        s.listen = {L: list(ps) for L, ps in waehler._START_LISTEN.items()}; s.listen_neu = True; s.sitze = listenereignis.sitze_an_fraktionen(s, s.sitze)
    _nach_wahl(s, anteile)
    regierung.setze_sitze(s.sitze)
    _listen_nach_wahl(s); _ohne_fraktion_endet(s)

def _nach_wahl(s, anteile):
    """v337 (D, E) Wahlkampfgeld und Vorschuss verrechnen, Gebäude prüfen, Wahlkampf beenden."""
    from . import wahlkampf, finanzen, boykott
    _sog = (waehler.M.R or {}).get("sog") if UM_RUHIG else None; _sog_p = list(waehler.PARTEIEN); waehler._WN.NACHWAHL.clear()   # 340
    if "boykott" not in AUS: boykott.wahl(s)   # v338 (Lücke 19) vor dem Ende des Wahlkampfs
    if not getattr(s, "sitze_parteien", None) or not getattr(s, "listen_neu", False):
        d = {}
        from . import listenereignis as _LE
        Vp = _LE.partei_anteile(s)   # v338 nach Stimmen der Parteien statt gleich geteilt
        for L, n in s.sitze.items():
            ps = waehler._START_LISTEN.get(L, [L]); tot = sum(Vp.get(p, 0) for p in ps) or 1
            for p in ps: d[p] = d.get(p, 0) + n * Vp.get(p, 0) / tot
        s.sitze_parteien = d
    finanzen.nach_wahl(s, s.sitze, anteile); finanzen.fluegel_merken(s, finanzen.waehler_gruppen())
    wahlkampf.ende(s)
    # v337 Lücken 1, 2, 4: Bindung rückt nach, Ausgangswert halbiert sich nach jeder Wahl außer der Startwahl, Spitzenkandidaten
    from . import beliebtheit
    beliebtheit.wahl(s, getattr(s, "sitze_vor_wahl", {}) or {}, s.sitze_parteien); s.sitze_vor_wahl = dict(s.sitze_parteien)
    s.umfrage_stoss_stand = {}   # nach der Wahl beginnt der Vergleich der Umfragen neu
    s.umfrage_fehler = None       # neuer gemeinsamer Fehler der Institute für die neue Wahlperiode
    _ls = getattr(s, "listen", None) if getattr(s, "listen_neu", False) else waehler._START_LISTEN
    # Wer eine Liste wählt, die an der Hürde scheitert, baut keine Bindung auf (Vorschlag, Entscheidung offen, 5. Dezember 2026)
    # 175 (von Pascal entschieden am 8. Dezember 2026). Die Bindung wächst aus der Wahlabsicht ohne den Bonus für das Amt. Taktische
    # Stimmen schaffen keine Parteiidentifikation. Vorher schrieb die Bindung fest, was die Union 2015 nur über das strategische
    # Wählen bekam (Arbeitspartei in der Liberalen Mitte 0,52 auf 0,64, Yesh Atid blieb bei 0,25). Schalter KT_AUS=bindung_aufrichtig
    _akt_b = waehler.AMT_AKTIV[0]; _R_b = waehler.M.R
    if "bindung_aufrichtig" not in AUS and _akt_b:
        waehler.AMT_AKTIV[0] = 0
        try: waehler.anteile_land()
        except Exception: waehler.M.R = _R_b
        finally: waehler.AMT_AKTIV[0] = _akt_b
    _vor_b = {(m, p): [list(x) for x in waehler.fl_werte(m, p)] for m, p in waehler.PAARE} if "bindung_verteilt" not in AUS else None
    waehler.bindung_nach_wahl(_ls, ohne_sitz={p for L, ps in _ls.items() for p in ps if not (s.sitze_parteien or {}).get(p)} if "bindung_huerde" not in AUS else ())
    if _vor_b is not None: waehler.bindung_verteilen(s, _vor_b)   # 342
    waehler.M.R = _R_b
    # Mit dem Schalter asc_zeit (aus) gilt wieder die alte Regel, Halbierung je Wahl. Sonst klingt der Ausgangswert in woche mit der Zeit ab
    if getattr(s, "wahlen_gezaehlt", 0) >= 1 and "asc_halb" not in AUS and "asc_zeit" in AUS: waehler.ausgangswert_halbieren()   # Testschalter asc_halb
    if getattr(s, "wahlen_gezaehlt", 0) >= 1 and waehler.REST_WAHL and "asc_zeit" not in AUS:   # Frage DJ (Variante, aus), diese Werte halbieren sich mit der Wahl statt mit der Zeit
        for _d in (waehler.PARTEI_ASC, waehler.ASC_START, waehler.START_VERSATZ):
            for _k in _d:
                if _k in waehler.REST_WAHL: _d[_k] *= 0.5
    # v338 (Lücke 9) Sitze je Partei für den Bedeutungsverlust, gescheitert ist, wer allein mit mindestens 1,5 % antrat (S)
    from . import buendnis
    s.sitze_hist = getattr(s, "sitze_hist", []) + [dict(s.sitze_parteien)]   # (S) Bezug sind nur Wahlen im Spiel, 2013 zählt nicht
    s.sitze_hist_datum = getattr(s, "sitze_hist_datum", []) + [s.datum]   # 347, Datum je Eintrag in sitze_hist
    va = getattr(s, "valle_wahl", {}) or {}
    s.gescheitert = {p for p, v in va.items() if v >= 1.5 and not s.sitze_parteien.get(p) and p not in buendnis.RUHEND
                     and p not in getattr(s, "verzicht", set())}
    buendnis.nach_wahl(s)
    politiker.buergermeister_in_knesset(s)   # 154 (BJ)
    politiker.perioden_zaehlen(s)   # 154 (BJ) vor dem neuen Datum der letzten Wahl
    politiker.chef_nach_wahl(s, s.zufall)   # v338 (Lücke 41)
    s.wahlen_gezaehlt = getattr(s, "wahlen_gezaehlt", 0) + 1
    if waehler.AMT_REF: s.__dict__.setdefault("amt_ref_wahl", []).append([s.datum.isoformat(), dict(waehler.AMT_REF_STAND)])   # 375, nur Messung
    politiker.sitz_binden(s)   # Entscheidung R (Folgeauftrag zu v13), wer mit seiner Partei Sitze gewonnen hat, ist bis zur nächsten Wahl gebunden
    if _sog is not None and _sog.shape[2] == len(_sog_p): waehler._WN.NACHWAHL.update({"staerke": 1.0, "parteien": _sog_p, "f": _sog.round(4)})
    if s.wahlen_gezaehlt == 1: _zehut(s)   # v338 (Lücke 82) Zehut besteht ab Start und kann ab der nächsten Wahl antreten
    # 374 (Vorschlag, Frage FCT, Folgeauftrag zu v52, Messgröße KT_AMT_BETA_NACH, nicht im Standard). Der Bonus für das Amt bekommt ab der
    # Startwahl denselben Maßstab wie die Bindung (2,67, S). Bis zur Startwahl bleibt er beim Wert, mit dem Start und feste Tests geeicht
    # sind (AMT_BETA, 1,0), sonst kippt die Startwahl (Kulanu führt das zweite Lager) und Meretz fällt in test_richtung unter die Hürde
    if s.wahlen_gezaehlt == 1 and AMT_BETA_NACH is not None: waehler.AMT_BETA = AMT_BETA_NACH

ZEHUT_ABSP_LOG = []   # 400, nur Messung, Milieu und Bindung von Zehut im Flügel Nationalliberale je Anteil
def _zehut(s):
    """v338 (Lücke 82) Zehut ist zum Start schon gegründet, tritt 2015 nicht an und kommt danach ins Wählermodell (Bindung 0, Ü)."""
    import sys as _sy
    A = _sy.modules["abgeleitet"]
    if "Zehut" in waehler.PARTEIEN or "Zehut" not in A.POS: return
    waehler.neue_partei("Zehut", A.POS["Zehut"], A.ZIEL.get("Zehut") or ["Nationalreligiöse"])
    # Frage DX (Folgeauftrag 2 zu v24, Punkt 4, Vorschlag, Standard aus, an mit KT_AN=zehut_fans, Wert S über KT_ZEHUT_FANS). Fans
    # des Chefs, die Wähler im Flügel Nationalliberale (223) sind an Zehut gebunden (Bindung je Milieu und Flügel wie 215). Feiglin
    # holte in der Vorwahl um den Vorsitz des Likud 2012 etwa ein Viertel, sein Ansehen im Mittel (35) zeigt diese Fans nicht
    import os as _osz
    if "zehut_fans" in (_osz.environ.get("KT_AN") or "").split(",") and getattr(waehler, "ZEHUT_FL", False):
        _x = float(_osz.environ.get("KT_ZEHUT_FANS", "0.5"))
        for _m in waehler.ZEHUT_FL_ANTEIL:
            _nf = len(waehler.M.D["fluegel"][_m]); _w = [[0.0] * (_nf - 1) + [_x] for _ in waehler.ANT]
            waehler.fl_setzen(_m, "Zehut", _w)
    # 400 (Entscheidung Pascal, Folgeauftrag zu v60, Punkt 2, Anwendung der Regel Parteiidentifikation neuer Parteien, Abspaltung,
    # Schalter KT_AN=zehut_abspaltung, nur mit 223). Zehut gilt zum Start als Abspaltung vom Likud für den Flügel Nationalliberale. In den
    # Gruppen dieses Flügels wandert die Hälfte der Bindung an den Likud zu Zehut, der Likud behält die andere Hälfte. 2015 tritt Zehut
    # nicht an, der Flügel wählt Likud, ab der Startwahl hängt er halb an Zehut. In allen übrigen Gruppen bleibt Zehut bei 0. Vorbild
    # Feiglin, bis Januar 2015 mit seiner Gruppe Manhigut Yehudit im Likud, danach Gründer von Zehut
    if "zehut_abspaltung" in (_osz.environ.get("KT_AN") or "").split(",") and getattr(waehler, "ZEHUT_FL", False):
        import numpy as _npz
        for _m in waehler.ZEHUT_FL_ANTEIL:
            _fl = waehler.M.D["fluegel"][_m]; _i = next((k for k, f in enumerate(_fl) if f.get("name") == "Nationalliberale"), None)
            if _i is None or (_m, "Likud") not in waehler.PAARE: continue
            _wl = _npz.array(waehler.fl_werte(_m, "Likud"), float)
            if not _wl[:, _i].any(): continue
            _wz = _npz.zeros_like(_wl); _wz[:, _i] = 0.5 * _wl[:, _i]; _wl[:, _i] = 0.5 * _wl[:, _i]
            waehler.fl_setzen(_m, "Likud", _wl); waehler.fl_setzen(_m, "Zehut", _wz)
            ZEHUT_ABSP_LOG.append((_m, [round(float(x), 3) for x in _wz[:, _i]]))
    q = politiker.chef(s, "Zehut")
    import kern.modell as _MM
    if q: _MM.KANDIDATEN["Zehut"] = (q["name"], q["bek"], q["bel"], q["milieu"])
    else: _MM.KANDIDATEN["Zehut"] = ("Zehut", 30, 40, "Nationalreligiöse")
    if "Zehut" not in regierung._V.F:
        ch = A.D["CHEFS"].get("Zehut") or {"name": q["name"] if q else "Zehut", "typ": "Überzeugter", "anteil": "kompromisslos", "nachtragend": "normal"}
        regierung.neue_fraktion("Zehut", "Zehut", "Zehut", A.POS["Zehut"], A.D["ST"].get("Zehut", {a: 2 for a in "SNRWF"}), A.TYP.get("Zehut", "Personen"),
                                A.ZIEL.get("Zehut") or ["Nationalreligiöse"], ch, {m: (1.0 if m in (A.ZIEL.get("Zehut") or []) else 0.0) for m in A.MIL})
    else: regierung.FRAKTION_DER_LISTE["Zehut"] = "Zehut"
    politiker.FRAKTION_DER_PARTEI["Zehut"] = "Zehut"
    s.listen = getattr(s, "listen", None) or {L: list(ps) for L, ps in waehler._START_LISTEN.items()}; s.listen["Zehut"] = ["Zehut"]
    waehler.setze_listen(s.listen)

BILDUNG_VERSUCHE = 6   # drei, zwei und ein Versuch (Doc Ablauf der Regierungsbildung)
def _regierung_bilden(s):
    """461 mit Spielern über Wochen. In der Wahlwoche Sondierung, Empfehlungen und Auftrag, danach alle 2 Wochen ein Versuch. s.koalsuche hält
    den Stand dazwischen. Ohne Spieler laufen alle Versuche in einem Zug, die Termine sind dieselben."""
    from . import spieler as _SP
    V = regierung._V; W = getattr(s, "koalsuche", None)
    if not _SP.MENSCHEN and W is None: return _bildung_einzeln(s, None)
    if W is None:
        from . import kalender as _KA
        W = s.koalsuche = {"tag": s.datum, "nr": 0, "hoechstens": BILDUNG_VERSUCHE, "auftrag": None, "stufen": {}, "log": [], "verdeckt": {}, "nicht": set(), "versuche": [], "seeds": {}, "gesprengt": 0, "zurueck": [], "gemeldet": 0}; s.bildung_log = []
        s.letzte_wahl = s.datum; s.termine["knesset"] = _KA.regulaerer_termin(s.datum); politiker.gruppen_sitze(s)
        if s.regierung.get("koalition") and not s.regierung.get("uebergang"): s.regierung = dict(s.regierung, geschaeftsfuehrend=True)   # die alte Regierung führt die Geschäfte weiter
    V.WOCHEN[0] = W; V.GEGANGEN[0] = None
    try: _bildung_einzeln(s, W)
    except V.BildungPause:
        if W["nr"] == 0:
            W["empfohlen"] = {f: k for f, k in (V.WER[0] or {}).items() if V.SITZE.get(f)}   # 48 wer wen empfohlen hat, für die Anzeige
            k, z = W["auftrag"]; s.melde(f"Auftrag zur Regierungsbildung an {k}, {z.get(k, 0)} Empfehlungen")
            for k_ in V.KANDIDAT:   # 48
                fuer = sorted([f for f, x in W["empfohlen"].items() if x == k_ and f != k_], key=lambda f: -V.SITZE.get(f, 0))
                if fuer: s.melde(f"Empfehlungen für {k_} von {', '.join(fuer)}")
        else: _versuche_melden(s, W); W["gleich"] = True
        W["verdeckt"] = dict(V.VERDECKT_NEU); W["nicht"] = set(V.NICHT); W["versuche"] = list(V.VERSUCHE)
        W["nr"] += 1; W["weiter"] = s.datum + datetime.timedelta(weeks=2); s.bildung_offen = True
        if W.pop("gleich", None) and _naechster(W): s.melde(f"Nächster Versuch am {W['weiter'].isoformat()}")   # 128 ohne Namen, wer dann noch eine Möglichkeit hat, zeigt sich erst
    else: s.koalsuche = None
    finally: V.WOCHEN[0] = None; V.NICHT.clear(); V.ROTATION.clear(); V._MARKS = None; V._ANG.clear(); V._MIN.clear()

def _naechster(W):
    war = {}
    for k, *_ in W["log"]: war[k] = war.get(k, 0) + 1
    st = next(reversed(list(W["stufen"].values())), None)
    return next((k for k, n in st["versuche"] if war.get(k, 0) < n and k not in W["zurueck"]), None) if st else None
def _ohne_dich(s, kopf, c):
    """5 Wer in der Sondierung ja gesagt hat und nicht dabei ist, erfährt, mit wem verhandelt wird und warum ohne ihn."""
    m = getattr(s, "bildung_antworten", None)
    if not m: return
    drin = {x.lstrip("~") for x in c}; fertig = set()
    for p in sorted(SP.alle(), key=SP.nummer):
        f = SP.fraktion(p)
        if f in drin or f == kopf or f in fertig: continue
        ja = [d for (q, d), v in m["marken"].items() if q == p and v and d[0] == kopf and (p, d) not in m.get("abgeleitet", ())]
        if not ja: continue
        fertig.add(f); namen = "+".join(x for x in c if not x.startswith("~"))
        nein = [{k.lstrip("~") for k, x in m["gesehen"].get((p, d), ()) if not x} - {f} for d in ja]
        if all(nein): s.melde(f"{kopf} verhandelt über {namen} ohne {f}, Nein zur Variante mit {f} von {', '.join(sorted(min(nein, key=len)))}")
        else: s.melde(f"{kopf} verhandelt über {namen} ohne {f}, {kopf} zieht diese Koalition vor")

def _versuche_melden(s, W):
    """Die Versuche dieser Woche in die Nachrichten, mit der Koalition und wer nein gesagt hat."""
    n, W["gemeldet"] = W["gemeldet"], len(W["log"])
    W.setdefault("woche", []).extend([W["nr"]] * (len(W["log"]) - n))   # 170 gezählt wird je Woche ein Versuch, weitere Gespräche sind Runden desselben Versuchs
    zahl = {w: j for j, w in enumerate(dict.fromkeys(W["woche"]), 1)}
    vorige = zahl.get(W["woche"][n - 1]) if n else None; viele = []
    for i, (kopf, c, antw, weg) in zip([zahl[w] for w in W["woche"][n:]], W["log"][n:]):
        if i == vorige:   # 170 weitere Runden desselben Versuchs, nur gezählt
            viele.append(i); continue
        vorige = i
        if not c: s.melde(f"Versuch {i} von {kopf} entfällt"); continue
        _ohne_dich(s, kopf, c)
        namen = "+".join(x for x in c if not x.startswith("~")); tl_ = "+".join(x[1:] for x in c if x.startswith("~")); namen += f" toleriert von {tl_}" if tl_ else ""; st = lambda *w: [f.lstrip("~") for f, a in antw.items() if a in w]
        if weg: s.melde(f"Versuch {i} von {kopf} gescheitert, {namen}, Nein von {', '.join(weg)}")
        elif st("nein"): s.melde(f"Versuch {i} von {kopf} gescheitert, {namen}, Nein von {', '.join(st('nein'))}")
        elif st("gegen"): s.melde(f"Versuch {i} von {kopf} gescheitert, {namen}, keine Einigung mit {', '.join(st('gegen'))}")
        elif st("ent"): s.melde(f"Versuch {i} von {kopf} gescheitert, {namen}, Enthaltung von {', '.join(st('ent'))}")
        else: s.melde(f"Versuch {i} von {kopf} abgebrochen, {namen}")
    if viele: s.melde(f"Letzte Gespräche in Versuch {viele[-1]}, {len(viele)} weitere Koalitionen geprüft")

def _bildung_einzeln(s, W):
    """144 jede Partei einer gemeinsamen Fraktion verhandelt selbst (kern/einzeln.py), geteilt nur beim Verhandeln"""
    from . import einzeln
    def wieder_ganz(erg):
        r, je, weg = einzeln.zusammen(s, erg)
        if getattr(s, "rotation", None):   # eine Rotation mit einer Partei der Fraktion gilt der Fraktion, solange sie zusammenbleibt
            um = {m["fp"]: m["f"] for m in einzeln.AKTIV[0] if not any(p == m["p"] for _, p, _ in weg)}
            for k in ("erster", "zweiter"): s.rotation[k] = um.get(s.rotation[k], s.rotation[k])
        return dict(r, je=je, weg_e=weg) if r.get("combo") else r
    V = regierung._V; ende = []; V.TEILEN[0] = (lambda: einzeln.verhandlung(s), wieder_ganz, lambda: einzeln.AKTIV[0] if einzeln.AKTIV else [])
    try: _bildung_rechnen(s, W, ende)
    finally: V.TEILEN[0] = None
    if ende: ende[0]()

def _bildung_rechnen(s, W, ende):
    from . import treue as _TR
    if W is None or not W["nr"]: _TR.nach_wahl(s)   # Nachtrag 1 zu v43, Punkt 2 (Schalter KT_AN=chef_treue)
    if W is None: s.bildung_log = []
    def _seed(k):
        if W is None: return s.zufall.randrange(10**9)
        if k not in W["seeds"]: W["seeds"][k] = s.zufall.randrange(10**9)
        return W["seeds"][k]
    tag = W["tag"] if W else s.datum
    politiker.groll_in_verhandlungen(s)
    s.regierung_vorher = (s.regierung.get("koalition") or (None,))[0] if not s.regierung.get("uebergang") else "Likud"   # v338 (Lücke 35)
    regierung._V._MARKS = None; regierung._V._ANG.clear()
    s.rotation = None
    regierung._V.VERDECKT_NEU.clear()
    regierung._V.NICHT.clear(); regierung._V.VERSUCHE.clear()   # 326, alle Versuche einer Bildung
    if W: regierung._V._MIN.clear(); regierung._V.VERDECKT_NEU.update(W["verdeckt"]); regierung._V.NICHT.update(W["nicht"]); regierung._V.VERSUCHE.extend(W["versuche"])
    gesagt = (W if W is not None else {}).setdefault("gesagt", set())
    def haelt(kopf, P, T, halter, melden=False):   # 191 dieselbe Rechnung, die vorher erst nach der Zusage kam
        if "eintritt_anreiz" in AUS: return []
        r_ = {"kopf": kopf, "combo": P, "tolerierer": T, "halter": {x: h for x, h in halter.items() if not str(x).startswith("_")}}
        wer = koalition.wuerde_sprengen(s, r_)
        if wer and melden and (P[0], frozenset(wer)) not in gesagt:
            gesagt.add((P[0], frozenset(wer))); _sprengt_melden(s, P, T, wer, log=False)
        return wer
    from . import neuwahlschuld as NS; regierung._V.NEIN_PREIS[0] = NS.PREIS_NEIN * NS.stufe(s)   # 243
    regierung._V.HAELT[0] = haelt
    def ende_haelt(): regierung._V.HAELT[0] = None; regierung._V.NEIN_PREIS[0] = 0.0
    try: return _bildung_rechnen2(s, W, ende, _seed, tag)
    finally: ende_haelt()

def _sprengt_melden(s, P, T, wer, log=True):
    if log: s.bildung_log.append(("+".join(tuple(P) + tuple("~" + t for t in T)), tuple(wer)))
    s.melde("Keine Regierung " + "+".join(P) + (" toleriert von " + "+".join(T) if T else "") + ", " + ", ".join(wer) + (" will" if len(wer) == 1 else " wollen") + " lieber Neuwahlen")
def _bildung_rechnen2(s, W, ende, _seed, tag):
    r = regierung.bilden(_seed(("lauf", W["gesprengt"] if W else 0)), s)
    # Entscheidung B (Folgeauftrag zu v10). Niemand tritt in eine Regierung ein, die er nach derselben Rechnung gleich wieder sprengen
    # würde. Die Kombination fällt weg, und die Bildung läuft ohne sie weiter, höchstens 6 mal (Ü, Rechenzeit)
    if "eintritt_anreiz" not in AUS:
        for _ in range(6 - (W["gesprengt"] if W else 0)):
            if not r["combo"]: break
            wer = koalition.wuerde_sprengen(s, r)
            if not wer: break
            voll = tuple(r["combo"]) + tuple("~" + t for t in (r.get("tolerierer") or ()))
            _sprengt_melden(s, r["combo"], r.get("tolerierer") or (), wer)
            if r.get("tolerierer"): regierung._V.NICHT.update(("min", f, r["kopf"]) for f in wer)   # ohne Mehrheit verliert er in keiner Zusammensetzung etwas
            else: regierung._V.NICHT.add(frozenset(voll))
            regierung._V._MARKS = None; regierung._V._ANG.clear(); regierung._V._MIN.clear()
            if W:
                W["gesprengt"] += 1; W["stufen"].clear()   # die übrigen Koalitionen dürfen von vorn, wie ohne Spieler
                if W["nr"] < W["hoechstens"]: raise regierung._V.BildungPause()
            r = regierung.bilden(_seed(("lauf", W["gesprengt"] if W else 0)), s)
        else:
            if r["combo"] and koalition.wuerde_sprengen(s, r): r = dict(r, combo=None, halter=None)
    if not r["combo"] and not s.bildung_log:
        # v337 (H) Rotation unter Zwang, wenn ein Egoist ohne die Mehrheit fehlt, bietet der Größere den ersten Teil an
        ego = {f for f in regierung._V.F if regierung._V.SITZE.get(f) and regierung._V.CH[f]["typ"] in ("Egoist", "Strippenzieher", "Karrierist") and f in regierung._V.KANDIDAT}   # v338 (Lücke 56) auch andere machtbewusste Chefs
        if ego:
            regierung._V.ROTATION.clear(); regierung._V.ROTATION.update(ego); regierung._V._MARKS = None; regierung._V._ANG.clear()
            r = regierung.bilden(_seed("rotation"), s)
            regierung._V.ROTATION.clear(); regierung._V._MARKS = None; regierung._V._ANG.clear()
            rot = [f for f in (r["combo"] or ()) if f in ego and f != r["kopf"]]
            if rot:
                erster = rot[0]
                r = dict(r, kopf=erster, combo=(erster,) + tuple(x for x in r["combo"] if x != erster))
                s.rotation = dict(erster=erster, zweiter=r["combo"][1] if r["combo"][1] != erster else r["combo"][0],
                                  wechsel=s.datum + datetime.timedelta(days=2 * 365))
                s.melde(f"Rotation vereinbart, {erster} zuerst, Wechsel am {s.rotation['wechsel'].isoformat()}")
    if W and not r["combo"] and W["nr"] < W["hoechstens"]:
        # 461 der Beauftragte findet niemanden mehr und gibt den Auftrag zurück, der nächste Kandidat bekommt ihn und hat seine 2 Wochen
        folge = []
        for st in W["stufen"].values(): folge += [k for k, _ in st["versuche"] if k not in folge]
        war = {k for k, *_ in W["log"]} | set(W["zurueck"]); jetzt = next((k for k in folge if k not in W["zurueck"]), None)
        rest = [k for k in folge if k not in war and k != jetzt]
        if jetzt and rest:
            _versuche_melden(s, W); W["zurueck"].append(jetzt)
            s.melde(f"{jetzt} gibt den Auftrag zur Regierungsbildung zurück, er geht an {rest[0]}"); raise regierung._V.BildungPause()
    # v338 (Abweichung 56) Rotation aus der Verhandlung in Block 1, wer zuerst geht, wird Ministerpräsident, Wechsel zur Halbzeit
    regierung._V.NICHT.clear()
    from . import verhindern as _VH; _VH.bildung(s, r)   # 316
    # Nachtrag 1 zu v42, Punkt 2 (nur Aufzeichnung für die Auswertung). Lage bei der Bildung, Unmut je Partei, Empörung je Milieu, Antwort
    # der Tolerierer im erfolgreichen Versuch
    try:
        _tant = {}
        for k_, c_, a, a2 in reversed(regierung._V.VERSUCHE):
            if a == "ok" and r.get("combo") and set(r["combo"]) <= {str(x).lstrip("~") for x in c_}:
                _tant = {x.lstrip("~"): v for x, v in a2.items() if x.startswith("~")}; break
        s.__dict__.setdefault("bildung_lage", []).append((s.datum.isoformat(), tuple(r.get("combo") or ()), tuple(r.get("tolerierer") or ()),
            {f_: round(v_, 1) for f_, v_ in regierung._V.UNMUT.items() if v_}, {m_: round(v_, 1) for m_, v_ in (getattr(s, "empoerung", {}) or {}).items()},
            _tant, tuple(r.get("stimmen") or ()), regierung._V.ALTER_KOPF[0]))
    except Exception: pass
    rv = r.get("rot") if r.get("combo") else None
    if rv and rv[0] in r["combo"] and rv[1] in r["combo"] and not getattr(s, "rotation", None):
        erster, zweiter = rv
        r = dict(r, kopf=erster, combo=(erster,) + tuple(x for x in r["combo"] if x != erster))
        s.rotation = dict(erster=erster, zweiter=zweiter, wechsel=s.datum + datetime.timedelta(days=2 * 365))
        s.melde(f"Rotation vereinbart, {erster} zuerst, {zweiter} ab {s.rotation['wechsel'].isoformat()}")
    # v338 (Lücke 271) Rotationen aus dem Ereignis Listen einlösen. Im Amt des Ministerpräsidenten, wenn die Liste des Gebers die
    # Regierung bildet, bei getrennten Fraktionen als Rotation der Regierung, in einer gemeinsamen Fraktion als Wechsel an der Spitze
    # der Fraktion zur Halbzeit (Ü). Die Rotation an der Spitze der Liste immer als Wechsel an der Spitze der Fraktion zur Halbzeit
    s.fraktion_rotation = []
    halb = s.datum + datetime.timedelta(days=2 * 365)
    for k, geber, x, art in getattr(s, "listen_rotation", []) or []:
        fg, fx = politiker.FRAKTION_DER_PARTEI.get(geber), politiker.FRAKTION_DER_PARTEI.get(x)
        if not fg or not fx: continue
        if art == "rot_mp" and r["combo"] and r["kopf"] == fg and not getattr(s, "rotation", None):
            if fx != fg and fx in r["combo"]:
                s.rotation = dict(erster=fg, zweiter=fx, wechsel=halb); s.melde(f"Rotation aus der gemeinsamen Liste, {fx} übernimmt am {halb.isoformat()}")
            elif fx == fg: s.fraktion_rotation.append((fg, x, halb))
        elif art == "rot_spitze" and fx == fg: s.fraktion_rotation.append((fg, x, halb))
    # 156 (BF, von Pascal entschieden) regulärer Termin nach dem Grundgesetz, die Knesset (Paragrafen 9 und 36), im Cheschwan nach vier
    # Jahren. Vorher 4 Jahre nach der Wahl, für 2015 also März 2019 statt echt 5. November 2019. Schalter KT_AUS=termin_cheschwan
    from . import kalender as _KA
    s.termine["knesset"] = (tag + datetime.timedelta(days=4 * 365)) if "termin_cheschwan" in AUS else _KA.regulaerer_termin(tag)
    if W: _versuche_melden(s, W); r = dict(r, versuch=W["nr"])
    je, weg = r.get("je") or {}, r.get("weg_e") or []
    ende.append(lambda: _bildung_abschluss(s, W, r, tag, je, weg))

def _bildung_abschluss(s, W, r, tag, je, weg):
    """144 das Ergebnis, wieder mit den bestehenden Fraktionen"""
    from . import einzeln, treue as _TR
    alt_reg = s.regierung
    s.regierung = {"kopf": r["kopf"], "koalition": r["combo"], "ressorts": r.get("halter"), "ohne_gb": tuple(r.get("og") or ()), "versuch": r["versuch"],
                   "ab": s.datum if W else s.datum + datetime.timedelta(weeks=2 * max(1, r.get("versuch") or 1))}   # v338 (Lücke 14) alle 2 Wochen ein Versuch
    if not r["combo"] and alt_reg and alt_reg.get("koalition"):
        # v338 (neue Lücke 176) scheitert die Bildung, regiert die alte Regierung bis zur neuen Wahl weiter (Wege zur vorgezogenen Neuwahl)
        s.regierung = dict(alt_reg, geschaeftsfuehrend=True)
    if r["combo"]:
        if je: s.regierung["ressort_partei"] = dict(je)   # 144 jede Partei behält, was sie selbst ausgehandelt hat
        einzeln.trennen(s, weg)
    wer_ = "+".join(r["combo"] or ()) + (" toleriert von " + "+".join(r["tolerierer"]) if r.get("tolerierer") else "")
    if r["combo"]: _ohne_dich(s, r["combo"][0], tuple(r["combo"]) + tuple("~" + t for t in (r.get("tolerierer") or ())))
    s.melde("Regierung " + (wer_ if r["combo"] else "keine, Neuwahl") + (f" (Versuch {r['versuch']}, im Amt ab {s.regierung['ab'].isoformat()})" if r["combo"] else ""))
    if r["combo"]:   # 472 Parteien einer gemeinsamen Fraktion, die ihren Preis bekommen haben oder gehen
        for f_, p_, art_ in r.get("bezahlt") or ():
            s.melde(f"{p_} lässt sich den Eintritt in die Regierung bezahlen, " + " und ".join(("Gesetz " if a_ == "gesetz" else "Ressort ") + w_ for a_, w_ in art_)); s.__dict__.setdefault("preis_log", []).append((s.datum.isoformat(), f_, p_, [list(x) for x in art_]))
        koalition.ressorts_merken(s, r.get("bezahlt") or ())   # 49
        for f_, p_ in r.get("gekuendigt") or ():
            L_ = next((L for L, g in listenereignis.FRAKTION_DER_LISTE.items() if g == f_ and s.sitze.get(L)), None)
            if L_ and listenereignis.fraktion_verlassen(s, p_, L_, f_, s.sitze_parteien, opposition=True): s.__dict__.setdefault("kuendigung_log", []).append((s.datum.isoformat(), f_, p_))
    if r["combo"]: from . import buendnis; buendnis.zusagen_pruefen(s)   # v338 Zusagen aus Anschluss und Verzicht
    if r["combo"]: s.verdeckt_regierung = (s.datum, dict(regierung._V.VERDECKT_NEU))   # v338 (Lücke 172)
    if getattr(s, "chroniken", None) is not None and r["combo"]: s.chroniken["Regierungen"].append((s.datum.isoformat(), r["kopf"], tuple(r["combo"])))
    if r["combo"]: s.__dict__.setdefault("ressort_log", []).append((s.datum.isoformat(), "Bildung", tuple(r["combo"]), (), dict(r.get("halter") or {})))   # nur Messung
    if r["combo"]: s.empf_gebucht = set()   # 513 die nächste Bildung zählt neu
    s.letzte_wahl = tag
    politiker.gruppen_sitze(s)   # v338 (Abweichung 92)
    if r["combo"]:
        koalition.start(s, r); politiker.aemter(s, neu=True); themen.empoerung_regierung(s); s.regierung_seit = s.datum
        _TR.nach_bildung(s, themen._koal_parteien(s))
        from . import beliebtheit; beliebtheit.koalition_verhasst(s)
    else:
        from . import neuwahlschuld; neuwahlschuld.gescheitert(s)   # 243
        neuwahl(s, nach_versuchen=True, ab=tag)

def neuwahl(s, nach_versuchen=False, ab=None):
    """Vorgezogene Wahl 18 Wochen später (Wege zur vorgezogenen Neuwahl). Bis dahin regiert die alte Regierung weiter."""
    vor = datetime.timedelta(weeks=12 if nach_versuchen else 0)   # v338 (Lücke 14) drei Phasen mit 6 Versuchen, 12 Wochen
    if s.termine.get("knesset") and s.termine["knesset"] <= s.datum + vor + datetime.timedelta(weeks=18) and not nach_versuchen: return
    s.termine["knesset"] = (ab or s.datum) + vor + datetime.timedelta(weeks=18)
    s.neuwahl_ab = (s.datum, s.termine["knesset"])   # für das Fenster der Gründungen bis zum Ereignis Listen
    s.__dict__.setdefault("neuwahlen_log", []).append(s.datum)   # 243
    s.melde("Neuwahl am " + s.termine["knesset"].isoformat())

def _boykott_aufruf(s):
    if "boykott" not in AUS: from . import boykott; boykott.aufruf(s, s.zufall)   # v338 (Lücke 19)

def woche(s):
    """Eine Spielwoche, ihre Schritte nacheinander. Mit Spielern ruft kern/api.py die Schritte einzeln auf und kann einen Schritt vor einer
    offenen Frage zurückstellen."""
    for schritt, faellig in SCHRITTE:
        if faellig is None or faellig(s): schritt(s)

def _w_anfang(s):
    politiker.milieu_vertreten(s)   # 460
    if SP.MENSCHEN: from . import parteien as _PAs; _PAs.haltungen_woche(s)
    from . import parteien as _PAc; _PAc.chef_und_partei(s)   # 235
    ende = s.datum + datetime.timedelta(days=6)
    ereignisse.woche(s, s.zufall)                    # 1 Ereignisse
    rotelinien.woche(s)
    if s.datum.month == 9 and 24 <= s.datum.day <= 30: rotelinien.un_rede(s)   # v338 (Lücke 78)
    land.woche(s, s.zufall)                          # 2 Land rechnet
    from . import kommunal as _KMk; _KMk.krieg_verschieben(s)   # 288 (FY)
    from . import verhaeltnisse as _VH; _VH.woche(s)   # v338 (Lücke 28) Verschiebungen klingen ab
    milieus.bezug_woche(s)                           # v338 (Lücke 23) Bezugswerte der Beträge
    if getattr(s, "wahlen_gezaehlt", 0) >= 1 and "asc_halb" not in AUS and "asc_zeit" not in AUS: waehler.ausgangswert_zeit()   # Ausgangswert klingt mit der Zeit ab
    # 380 (Frage FCW, Vorschlag, Schalter KT_AN=neu_deckel, Grenze S KT_NEU_DECKEL 0,20). Der Neuheitsbonus einer neuen Partei, die allein
    # auf ihrer Liste steht, endet, sobald sie in der Umfrage über dem oberen Rand des Ankers liegt (10 bis 20 % aus dem Stand, Doc
    # Neuheitsbonus). Vorher wuchsen erfundene neue Parteien mit vollem Bonus auf 22 bis 28 Sitze und Gantz allein auf etwa 29
    if NEU_DECKEL is not None and waehler.NEU_REST:
        _ue = getattr(s, "umfrage_echt", None) or {}; _li = getattr(s, "listen", None) or {}
        for _k in list(waehler.NEU_REST):
            _L = next((L for L, ps in _li.items() if list(ps) == [_k]), None if _li else _k)
            if _L is not None and _ue.get(_L, 0.0) > NEU_DECKEL:
                waehler.PARTEI_ASC[_k] = waehler.PARTEI_ASC.get(_k, 0.0) - waehler.NEU_REST.pop(_k)
                s.__dict__.setdefault("neu_deckel_log", []).append([str(s.datum), _k, round(_ue[_L], 3)])
    for fr_ in list(getattr(s, "fraktion_rotation", []) or []):   # v338 (Lücke 271) Wechsel an der Spitze der Fraktion zur Halbzeit
        f_, x_, tag_ = fr_
        if s.datum >= tag_ and f_ in regierung._V.HAUPT:
            s.fraktion_rotation.remove(fr_); alt_ = regierung._V.HAUPT[f_]
            regierung._V.HAUPT[f_] = x_; regierung._V.CH[f_] = dict(regierung._V.CH.get(f_) or {}, **(listenereignis._chef(s, x_)))
            s.melde(f"Rotation an der Spitze, {x_} führt jetzt die Fraktion {f_} statt {alt_}")
    from . import finanzen as _FI; _FI.werbung_zugang(s); _FI.monatspruefung(s)   # v338 (Lücken 43, 84)
    from . import umfragen as _UMF; _UMF.region_wahlkampf(s)   # v338 (Lücke 44) Rang 3
    if s.datum.month == 12 and s.datum.day > 24:
        bevoelkerung.jahr(s)
        from . import profil; profil.jahr(s)   # v337 (C)
        if "boykott" not in AUS: from . import boykott; boykott.jahr(s)   # v338 (Lücke 19)
        from . import verhaeltnisse as _VH; _VH.jahr(s)   # v338 (Lücke 28)
        politiker.rat_ablegen(s, s.zufall)                 # v338 (Lücke 41)
        from . import gedaechtnis as _GDN; _GDN.grundwert_neu(s)   # v338 (Lücke 61)
        milieus.ruhelage_jahr(s)                            # v338 (Lücke 71)
        from . import parteien as _PA; _PA.protest_ziele(s)   # v338 (Lücke 42)
    themen.woche(s, s.zufall)
    koalition.woche(s, neuwahl)
    milieus.woche(s)
    from . import mobil
    if "mobil" not in AUS: mobil.politiker(s)   # v337 (C)
    mobil.sichtbarkeit(s)
    # v338 (Lücke 253) erst Fusion und Auflösung, dann Abspaltung und Neugründung
    # v338 (Doc Anschluss und Fusion) geprüft alle 4 Wochen, nicht jede Woche
    if s.datum.year > 2015 and "buendnis" not in AUS and not s.regierung.get("uebergang") and s.datum.toordinal() % 28 < 7:
        from . import buendnis; buendnis.pruefen(s)   # v338 (Lücke 9) Anschluss und Fusion
    politiker.woche(s, s.zufall)
    politiker.vakanz(s, s.zufall)   # 192
    politiker.streit_woche(s)   # Frage FH, nur mit KT_AN=streit
    # Öffentliche Umfrage alle 4 Wochen, in der Wahlkampffrist jede Woche (v337 F)
    waehler.AMT_AKTIV[0] = 1.0 if getattr(s, "wk", None) else waehler.AMT_ZWISCHEN   # v338 (Befund 117) Bonus für das Amt nur im Wahlkampf
    if getattr(s, "wk", None) and "bonus_rampe" not in AUS and getattr(s, "wahlen_gezaehlt", 0) >= 1:   # 468 er steigt über die 14 Wochen vom Wert zwischen den Wahlen bis zum vollen am Wahltag, der Wahlkampf 2015 bleibt voll wie bei der Eichung
        waehler.AMT_AKTIV[0] = 1.0 - (1.0 - waehler.AMT_ZWISCHEN) * min(14, max(0, (s.wk["wahltag"] - s.datum).days // 7)) / 14
    if "bindung_verteilt" not in AUS: waehler.bindung_schritt(s)   # 342
    if waehler._WN.NACHWAHL: waehler._WN.NACHWAHL["staerke"] = 0.5 ** (_seit_wahl(s) / AMT_NACH_HW) if _seit_wahl(s) is not None else 0.0   # 340
    if (s.datum.toordinal() % 28 < 7 or getattr(s, "wk", None)): umfrage(s)   # v338 (Lücke 239) auch vor der Wahl 2015
    if True:   # v338 (Lücke 124) wöchentlich statt alle 4 Wochen
        land.haltung_wirkung(s)   # v338 Haltung aus Wirkung und Eigennutz
        if s.datum > datetime.date(2015, 4, 1) and "haltung" not in AUS:
            from . import parteien as _PA; _PA.haltung_aendern(s)   # v338 (Lücke 16)
        if getattr(s, "listen_neu", False) and not s.regierung.get("uebergang"): listenereignis.trennung(s)   # v338 (Lücke 29)
    politiker.groll_in_verhandlungen(s)   # v338 (Lücke 177) Chefs und Groll aus dem laufenden Spiel jede Woche für Verhandlungen, Farben und Stufen
    from . import umfragen; umfragen.woche(s)
    if "personen" not in AUS:
        from . import personen; personen.woche(s, s.zufall)   # v337 (G, I)

def _listen_faellig(s):
    t = s.termine.get("knesset"); ende = s.datum + datetime.timedelta(days=6)
    return bool(t) and s.datum <= t - datetime.timedelta(weeks=politiker.LISTEN_WOCHEN) <= ende and (politiker._LISTEN_ALT or getattr(s, "wahlen_gezaehlt", 0) >= 1)   # 240 nicht vor der Startwahl
def _w_listen(s):
            from . import parteien; parteien.programmwechsel(s); _lv = {L: list(ps) for L, ps in (getattr(s, "listen", None) or waehler._START_LISTEN).items()}; listenereignis.ereignis_listen(s); s.listen_neu = True; from . import ansehen; ansehen.listen_stehen(s, _lv, getattr(s, "listen", None) or {}); _boykott_aufruf(s); politiker.listenaufstellung(s); politiker.milieu_kandidaten(s); waehler.setze_listen(s.listen)

def _alte_listen_faellig(s):
    """502. In der ersten Woche des Wahlkampfs, einmal je Wahltermin."""
    t = s.termine.get("knesset")
    return bool(t) and s.datum < t and t - s.datum <= datetime.timedelta(weeks=14) and getattr(s, "alte_geprueft", None) != t \
        and not politiker.listen_fest(s) and any(len(ps) > 1 for ps in (getattr(s, "listen", None) or {}).values()) and "wahlkampf" not in AUS
def _w_alte(s):
    listenereignis.alte_listen_pruefen(s)

def _w_ende(s):
    ende = s.datum + datetime.timedelta(days=6)
    t = s.termine.get("knesset")
    if t and s.datum <= t - datetime.timedelta(weeks=2) <= ende: listenereignis.ereignis_stimmteilung(s)
    # v337 (D, E) Wahlkampf in der Frist vom Stichtag 14 Wochen vor der Wahl, Finanzen jede Woche
    from . import wahlkampf, finanzen
    t = s.termine.get("knesset")
    if t and t - s.datum <= datetime.timedelta(weeks=14) and "wahlkampf" not in AUS:
        if not getattr(s, "wk", None) or s.wk["wahltag"] != t:
            # 240 der Stichtag liegt vor dem Ereignis Listen, der Wahlkampf beginnt mit den Listen, die gerade gelten (der letzten Wahl
            # mit allen Gründungen seither), vorher mit den Listen vom Ereignis Listen
            _ls0 = (getattr(s, "listen", None) if (getattr(s, "listen_neu", False) or not politiker._LISTEN_ALT) else None) or waehler._START_LISTEN
            wahlkampf.start(s, _ls0, t)
        if not politiker._LISTEN_ALT: wahlkampf.listen_abgleichen(s, getattr(s, "listen", None) or waehler._START_LISTEN)   # 240
        wahlkampf.woche(s)
    finanzen.woche(s)
    from . import gedaechtnis; gedaechtnis.woche(s)
    from . import wichtigkeit; wichtigkeit.woche(s)
    from . import beliebtheit; beliebtheit.woche(s); waehler.chefs_setzen(s)
    if "wahlkampf" not in AUS: from . import wahlkampf_kommunal as _WKK; _WKK.woche(s)   # v338 (Lücke 53 Rest)
    kommunal.woche(s, s.zufall)                      # Kommunalwahlen, Wahlen als letzter Schritt

def _wahl_faellig(s):
    t = s.termine.get("knesset"); return bool(t) and s.datum <= t <= s.datum + datetime.timedelta(days=6)
def _w_wahl(s): wahl_zaehlen(s); s.bildung_offen = True      # letzter Schritt der Woche
def _w_bildung(s): s.bildung_offen = False; _regierung_bilden(s)
def _w_datum(s):
    from . import statistik as _ST; _ST.woche(s)       # Bau 2, schreibt Verläufe und Anzeigenamen mit, ohne Wirkung auf die Rechnung
    politiker.chefs_fortschreiben(s); politiker.stationen(s)
    s.datum += datetime.timedelta(days=7)

def _bildung_faellig(s): return getattr(s, "bildung_offen", False) and s.datum >= ((getattr(s, "koalsuche", None) or {}).get("weiter") or s.datum)   # benannt, damit sich alles sichern lässt
SCHRITTE = ((_w_anfang, None), (_w_listen, _listen_faellig), (_w_alte, _alte_listen_faellig), (_w_ende, None), (_w_wahl, _wahl_faellig),
            (_w_bildung, _bildung_faellig), (_w_datum, None))
