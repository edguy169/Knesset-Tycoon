"""Verlaufstest, ein Lauf bis Ende 2026. Schreibt die Sitze nach Umfrage an den echten Wahltagen und Ereignisse als JSON."""
import sys, os, json, datetime
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, waehler as W, wahl
D = datetime.date
TAGE = {"2015": D(2015, 3, 17), "2019a": D(2019, 12, 31), "2019b": D(2019, 9, 17), "2020": D(2020, 3, 2), "2021": D(2021, 3, 23),
        "2022": D(2022, 11, 1), "2026": D(2026, 10, 27)}
RECHTS = {"Likud", "Shas", "UTJ", "Jüdisches Heim", "Tkuma", "Otzma"}
ARAB = {"Hadash", "Ra'am", "Balad", "Ta'al"}
HAREDI = {"Shas", "UTJ"}

def lager(p, A):
    m = A.D.get("MUTTER", {})
    seen = set()
    while p not in RECHTS and p not in ARAB and m.get(p) and p not in seen: seen.add(p); p = m[p]
    if p in ARAB: return "arabisch"
    if p in RECHTS: return "rechts"
    pos = A.POS.get(p)
    if pos and "Arabische Bürger" in (A.ZIEL.get(p) or []): return "arabisch"
    if pos and pos["S"] >= 60 and pos["R"] >= 0 and p not in ("Yisrael Beiteinu", "Kulanu"): return "rechts"
    return "mitte"

def stand(s):
    A = sys.modules["abgeleitet"]
    # Ohne Eingriff ins Spiel. Früher rechnete die Messung das Wählermodell mit eigenen Listen neu und veränderte so den Lauf
    # (Startlisten statt der Listen im Spiel). Jetzt gilt die letzte Umfrage ohne Messfehler mit den Listen des Spiels
    listen = getattr(s, "listen", None) or W._START_LISTEN
    a = dict(getattr(s, "umfrage_echt", None) or {})
    if not a: a, _ = W.anteile_land()
    out = _zaehlen(a, listen, A)
    out["mp"] = (s.regierung.get("koalition") or ("keine",))[0]
    # Verzicht gegen Zusage mit sicheren Plätzen zählt wie eine gemeinsame Liste (Entscheidung vom 6. Dezember 2026)
    out["verzicht"] = sorted(getattr(s, "verzicht", None) or [])
    out["lage"] = round(sum(s.lage.values()) / max(1, len(s.lage)), 1) if getattr(s, "lage", None) else None
    # Wahlabsicht, als wäre heute Wahl. Zwischen den Wahlen zeigt die Umfrage die aufrichtige Wahl ohne den Bonus für das Amt des
    # Regierungschefs (Doc, Wahl des Regierungschefs), die echten Vergleichswerte sind aber Wahlergebnisse. Deshalb wird zusätzlich
    # einmal mit dem Bonus gerechnet. Der Zustand des Modells (letzte Rechnung, Schalter) wird danach zurückgesetzt, der Lauf
    # bleibt gleich
    if getattr(s, "umfrage_echt", None):
        R_alt, akt, TF_alt = W.M.R, W.AMT_AKTIV[0], W.TEILUNG_F[0]
        try:
            W.AMT_AKTIV[0] = True; aw, _ = W.anteile_land()
            out["wahl"] = _zaehlen(dict(aw), listen, A)
            # Folgeauftrag zu v21, Punkt 2 a. Knappheit, Chance der Bewerber, Lager und die Wahlabsicht ganz ohne den Bonus für das Amt
            out["amt"] = {"knapp": round(float(W.AMT_KNAPP[0]), 3), "kand": [(p, round(float(c), 3)) for p, c in W.AMT_KAND[:5]],
                          "lager": {"+".join(listen.get(L, [L])): x for L, x in W.AMT_LAGER.items()}}
            beta = W.AMT_BETA
            try:
                W.AMT_BETA = 0.0; a0, _ = W.anteile_land()
                out["amt"]["ohne"] = _zaehlen(dict(a0), listen, A)
            finally: W.AMT_BETA = beta
        finally:
            W.AMT_AKTIV[0] = akt; W.M.R = R_alt
            if "teilung_rein2" not in W._os_aus(): W.TEILUNG_F[0] = TF_alt   # 250, die Messung lässt auch die Teilung stehen
    else: out["wahl"] = {k: v for k, v in out.items() if k != "mp"}
    return out

def _zaehlen(a, listen, A):
    sitze = wahl.knessetwahl(a, W.ANDERE_ANTEIL, [])
    out = {"rechts": 0, "mitte": 0, "arabisch": 0, "likud": 0, "haredim": 0, "mitte_max": 0}
    for L, n in sitze.items():
        ps = listen.get(L, [L])
        lg = lager(ps[0], A)
        out[lg] += n
        if "Likud" in ps: out["likud"] += n * (1 if len(ps) == 1 else 0.7)
        if set(ps) & HAREDI: out["haredim"] += n
        if lg == "mitte": out["mitte_max"] = max(out["mitte_max"], n)
    out["listen"] = {"+".join(listen.get(L, [L])): n for L, n in sitze.items() if n}
    # Stimmenanteile je Lager in % aller Stimmen und der Teil davon unter der Hürde (für die Zerlegung Haredim und rechtes Lager 2022)
    ant = {"rechts": 0.0, "mitte": 0.0, "arabisch": 0.0, "haredim": 0.0}; unt = {"rechts": 0.0, "mitte": 0.0, "arabisch": 0.0, "haredim": 0.0, "andere": 100 * W.ANDERE_ANTEIL}
    for L, v in a.items():
        ps = listen.get(L, [L]); pr = 100 * v * (1 - W.ANDERE_ANTEIL); lg = lager(ps[0], A)
        ant[lg] += pr
        if set(ps) & HAREDI: ant["haredim"] += pr
        if not sitze.get(L):
            unt[lg] += pr
            if set(ps) & HAREDI: unt["haredim"] += pr
    out["anteil"] = {k: round(v, 2) for k, v in ant.items()}; out["unter"] = {k: round(v, 2) for k, v in unt.items()}
    return out

def main(sw):
    s = spiel.neues_spiel(sw + int(os.environ.get("KT_SAAT_VERSATZ") or 0)); res = {}   # KT_SAAT_VERSATZ nur zum Messen des Rauschens mit anderen Startwerten
    # Messung zu 192 (CS), nur lesen. Stärke der Parteien beim Ereignis Listen und die gemeinsamen Listen danach
    from kern import listenereignis as _LEm
    _Bm = _LEm.B; _alt_er = _Bm.ereignis; listen_st = []
    def _er_mess(*a_, **k_):
        r_ = _alt_er(*a_, **k_)
        try: listen_st.append([s.datum.isoformat(), {p_: round(_Bm.V[p_], 1) for p_ in _Bm.P if _Bm.V[p_] >= 3.0}, ["+".join(L_) for L_ in r_[0] if len(L_) > 1]])
        except Exception: pass
        return r_
    _Bm.ereignis = _er_mess
    # Folgeauftrag zu v38, Punkt 4 a, nur lesen. Je Anschluss und Fusion Datum, kleinere, größere Partei, Art, Lager nach Wählermischung
    # (Lagerwert ab 0) und politisch (198) zwischen beiden, Umfrage der kleineren, Abstand auf den Achsen
    from kern import buendnis as _BUm
    _alt_zl = _BUm.zusammenlegen; buendnis_log = []
    def _zl_mess(s_, klein_, gross_, art_):
        try:
            _e = [s_.datum.isoformat(), klein_, gross_, art_, round(float(_Bm.lagerwert(klein_, gross_)), 3),
                  bool(_Bm.pol_gleich(klein_, gross_)) if hasattr(_Bm, "pol_gleich") else None, round(float(_Bm.V.get(klein_, 0.0)), 2),
                  {a_: round(float(_Bm.POS[klein_][a_] - _Bm.POS[gross_][a_])) for a_ in "WRSFN"} if klein_ in _Bm.POS and gross_ in _Bm.POS else None]
        except Exception as _e_: _e = [s_.datum.isoformat(), klein_, gross_, art_, "fehler", repr(_e_)[:80]]
        buendnis_log.append(_e)
        return _alt_zl(s_, klein_, gross_, art_)
    _BUm.zusammenlegen = _zl_mess
    gescheitert = []; wtag = []; unter = []; bilanz = []; listen_zug = []; spur_ya = []; lager_wahl = []; groll_wahl = []; spur_gy = []; gruende = []; paare = []; staerke = []; staerke_voll = []; nw = 0; milieu_wahl = []; milieu_stimmen = []; anteile_wahl = []; kennzahlen_wahl = []; _wander = [None]
    reg_bw = []; _reg_alt = [None]
    bel = []; bel_milieu = []; bel_chefs2 = []; laune_hj = []; bel_mp = []; kultur_hj = []; wirtschaft_hj = []; bengvir_hj = []
    # Herkunft neuer Chefs und Minderheitsregierungen (Folgeauftrag zu v11, Punkte 0 und F)
    from kern import politiker as _POh
    herkunft0 = {p_["name"]: p_["partei"] for p_ in s.politiker}; chefs_alt = {p_["partei"]: p_["name"] for p_ in s.politiker if p_.get("chef") and p_["partei"]}
    chef_gesperrt = []; _chef_gesp_da = set(); gem_staat = []; ziele_neu = []; _ziele_da = set()
    neue_chefs = []; mind = {}; letzte_partei = {p_["name"]: p_["partei"] for p_ in s.politiker if p_["partei"]}; wechsel = []; likud_weg = []; likud_vor = {}
    messA = []; reiheA = []
    # nur für Messungen, VERLAUF_BIS=2019-04-16 beendet den Lauf früher (die Auswertung des ganzen Verlaufs gilt dann nicht)
    ende_ = D(*map(int, os.environ["VERLAUF_BIS"].split("-"))) if os.environ.get("VERLAUF_BIS") else D(2026, 12, 28)
    while s.datum < ende_:
        for p_ in s.politiker:   # Bericht v33, Punkt B, nur Messung. Jeder Abgang aus dem Likud mit Anlass und Quellen des Grolls
            if likud_vor.get(id(p_)) == "Likud" and p_.get("partei") != "Likud":   # je Person, Namen von Quereinsteigern sind nicht eindeutig
                _ch = next((q_["name"] for q_ in s.politiker if q_.get("partei") == "Likud" and q_.get("chef") and q_["status"] == "aktiv"), None)
                likud_weg.append([s.datum.isoformat(), p_["name"], p_["typ"], p_["anteil"], round(p_["bek"]), p_.get("partei"), p_["status"],
                                  [x[1][:120] for x in s.chronik[-60:] if p_["name"] in x[1] and str(x[0]) >= str(s.datum - datetime.timedelta(days=7))][:3],
                                  round(p_["groll_partei"].get("Likud", 0), 1), round(p_["groll_person"].get(_ch, 0), 1) if _ch else 0.0,
                                  {k: round(v, 1) for k, v in (p_.get("groll_q") or {}).items() if k.split("|")[1] in ("Likud", _ch)}])
            likud_vor[id(p_)] = p_.get("partei") if p_["status"] == "aktiv" else None
        for p_ in s.politiker:
            if p_["partei"] and p_["status"] == "aktiv":   # Parteiwechsel (Folgeauftrag zu v12, M), auch über eine Zeit ohne Partei
                v_ = letzte_partei.get(p_["name"])
                if v_ and v_ != p_["partei"]: wechsel.append([s.datum.isoformat(), p_["name"], v_, p_["partei"]])
                letzte_partei[p_["name"]] = p_["partei"]
            if p_.get("chef") and p_["partei"] and p_["status"] == "aktiv" and chefs_alt.get(p_["partei"]) != p_["name"]:
                chefs_alt[p_["partei"]] = p_["name"]; neue_chefs.append([s.datum.isoformat(), p_["partei"], p_["name"], herkunft0.get(p_["name"])])
            # Folgeauftrag zu v63, Punkt 1 a, nur Messung. Gesperrter Politiker als Chef (Doc Sperre), je Person und Partei einmal
            if p_.get("chef") and p_["partei"] and p_["status"] == "aktiv" and p_.get("sperre_bis") and (s.datum + datetime.timedelta(days=365)).isoformat() < p_["sperre_bis"] \
                    and (p_["name"], p_["partei"]) not in _chef_gesp_da:
                _chef_gesp_da.add((p_["name"], p_["partei"])); chef_gesperrt.append([s.datum.isoformat(), p_["partei"], p_["name"], p_["sperre_bis"]])
        if getattr(s, "gemeinsamer_staat_da", False) and not gem_staat: gem_staat.append(s.datum.isoformat())   # Folgeauftrag zu v63, 1 b, nur Messung
        import kern.modell as _MMz   # Folgeauftrag zu v63, 3 b, nur Messung. Zielmilieus jeder neuen Partei beim ersten Auftreten
        for _pz, _zz in list(_MMz.ZIELMILIEUS.items()):
            if _pz not in _ziele_da: _ziele_da.add(_pz); ziele_neu.append([s.datum.isoformat(), _pz, list(_zz or [])])
        if s.regierung.get("koalition") and s.regierung.get("tolerierer") and not s.regierung.get("geschaeftsfuehrend"):
            k_ = str(s.regierung.get("ab")) + " " + "+".join(s.regierung["koalition"]) + " ~" + "+".join(s.regierung["tolerierer"]); mind[k_] = mind.get(k_, 0) + 1
        if D(2015, 4, 1) <= s.datum <= D(2026, 12, 31) and (s.datum - D(2015, 1, 5)).days % 91 < 7:   # Beliebtheit der Chefs je Vierteljahr (Doc-Änderung 91 messbar), seit v26 bis 2026
            from kern import politiker as _POb
            bel.append([s.datum.isoformat()] + [(lambda c: [c["name"], round(c["bel"], 1)] if c else None)(_POb.chef(s, p_)) for p_ in ("Awoda", "Yesh Atid", "Likud")])
            # Folgeauftrag 2 zu v25, Punkt 1 c. Beliebtheit des Likud-Chefs je Milieu (Beliebtheit plus 10 mal Verhältnis zum Milieu des
            # Chefs, wie im Wählermodell) und weiterer Chefs, nur lesen
            try:
                import kern.modell as _MMb
                _cl = _POb.chef(s, "Likud")
                if _cl:
                    _km = _cl.get("milieu")
                    bel_milieu.append([s.datum.isoformat(), _cl["name"], {m_: round(_cl["bel"] + 10.0 * (_MMb._rel_kand(m_, _km) if _km in _MMb.REL_MIL.get(m_, {}) else 0.0) + (_MMb.BEL_OFF.get(_cl["name"]) or {}).get(m_, 0.0), 1) for m_ in W.MIL}])
                bel_chefs2.append([s.datum.isoformat()] + [(lambda c: [p_, c["name"], round(c["bel"], 1)] if c else None)(_POb.chef(s, p_)) for p_ in ("Kulanu", "Jüdisches Heim", "Yisrael Beiteinu", "Shas")])
                _mp = next((q for q in _POb.aktive(s) if q.get("amt") == "Ministerpräsident"), None)
                if _mp: bel_mp.append([s.datum.isoformat(), _mp["name"], _mp.get("partei"), round(_mp["bel"], 1), {m_: round(v_, 1) for m_, v_ in (_mp.get("bel_m") or {}).items()}])
            except Exception as _e: bel_milieu.append([s.datum.isoformat(), "fehler", repr(_e)[:100]])
        if (s.datum - D(2015, 1, 5)).days % 182 < 7 and s.datum >= D(2015, 4, 1):   # Laune je Milieu mit der Regierung je Halbjahr, nur lesen
            try:
                from kern import milieus as _MIl
                _L = _MIl.laune(s); _an = W.M.D["anteile"]
                laune_hj.append(["emp", s.datum.isoformat(), {m_: round(v_, 1) for m_, v_ in (getattr(s, "empoerung", {}) or {}).items()}])   # v44 Punkt 4, Empörung je Halbjahr
                laune_hj.append([s.datum.isoformat(), "+".join(s.regierung.get("koalition") or ()), {m_: round(sum(_an[m_].get(a_, 0) * _L.get((m_, a_), 0.0) for a_ in ("prag", "prinz", "kompr")) / (sum(_an[m_].get(a_, 0) for a_ in ("prag", "prinz", "kompr")) or 1), 2) for m_ in W.MIL}])
            except Exception as _e: laune_hj.append([s.datum.isoformat(), "fehler", repr(_e)[:100]])
            try:   # Stufe der Kulturförderung, Partei des Kulturressorts und Budget der Kultur je Halbjahr, nur lesen (Paket kleine Ministerien)
                from kern import land as _LDk
                if hasattr(_LDk, "kultur_stufe") and getattr(_LDk.A, "KULTUR_VERTEILUNG", None):
                    kultur_hj.append([s.datum.isoformat(), "+".join(s.regierung.get("koalition") or ()), _LDk.kultur_stufe(s), (s.regierung.get("ressorts") or {}).get("Kultur und Sport"), round(_LDk.verhaeltnis(s, "Kultur- und Sportbudget"), 2)])
            except Exception as _e: kultur_hj.append([s.datum.isoformat(), "fehler", repr(_e)[:100]])
            try:   # Folgeauftrag zu v33, Punkt A, nur lesen. Ben-Gvir je Halbjahr (Bekanntheit, Ansehen, Chef, Liste), Lage und Unruhen
                _bg = next((q_ for q_ in s.politiker if q_["name"] == "Itamar Ben-Gvir"), None)
                _lg = getattr(s, "lage", None) or {}
                if _bg: bengvir_hj.append([s.datum.isoformat(), round(_bg["bek"]), round(_bg["bel"]), bool(_bg.get("chef")), _bg.get("partei"), _bg["status"],
                                           next((L_ for L_, ps_ in (s.listen or {}).items() if "Otzma" in ps_), None),
                                           round(sum(_lg.values()) / len(_lg), 1) if _lg else None, sorted(getattr(s, "unruhen", {}) or {})])
            except Exception as _e: bengvir_hj.append([s.datum.isoformat(), "fehler", repr(_e)[:100]])
            try:   # Haushalt, Rating und Wachstum je Halbjahr, nur lesen (Gegenprobe Paket kleine Ministerien)
                _Lw = s.land; wirtschaft_hj.append([s.datum.isoformat(), round(_Lw.get("wachstum", 0.0), 2), round(_Lw.get("defizit", 0.0), 2), round(_Lw.get("schuld", 0.0), 1), _Lw.get("rating"), round(_Lw.get("inflation", 0.0), 2)])
            except Exception as _e: wirtschaft_hj.append([s.datum.isoformat(), "fehler", repr(_e)[:100]])
        _v0 = s.status.get("okt7_versuche", 0); _k0 = bool(s.status.get("okt7"))
        spiel.woche(s)
        try:   # Folgeauftrag zu v34, R1 b, nur lesen. Jede neue Regierung mit Tolerierern und Paaren mit Beziehungswert unter −60
            _ko = (tuple(s.regierung.get("koalition") or ()), tuple(s.regierung.get("tolerierer") or ()))
            if _ko[0] and _ko != _reg_alt[0]:
                _reg_alt[0] = _ko; from kern.regierung import _V as _Vr
                _alle = _ko[0] + _ko[1]
                reg_bw.append([s.datum.isoformat(), list(_ko[0]), list(_ko[1]), [[a_, b_, round(_Vr.BW.get((a_, b_), 0.0))] for a_ in _alle for b_ in _alle if a_ != b_ and _Vr.BW.get((a_, b_), 0.0) < -60]])
        except Exception as _e: reg_bw.append([s.datum.isoformat(), "fehler", repr(_e)[:100]])
        # Folgeauftrag zu v19, Punkte A und D messen. Jeder Versuch des Überfalls mit den Werten der Bedingung, Verlauf je Vierteljahr
        try:
            from kern import land as _LDm, waehler as _Wm
            _bud = lambda: (round(_LDm.stufen(s, "Budget der Nachrichtendienste"), 1) if "Budget der Nachrichtendienste" in _LDm.A.G else None)   # Schritte von 10 % seit dem Start
            if s.status.get("okt7_versuche", 0) != _v0 or bool(s.status.get("okt7")) != _k0 or (s.status.get("okt7_vereitelt") and not any(v_.get("aufgedeckt") for v_ in messA)):
                _ab = (s.datum - datetime.timedelta(days=365)).isoformat()
                _z = lambda *w: sum(1 for x in s.chronik if str(x[0])[:10] >= _ab and all(y in x[1] for y in w))
                messA.append(dict(datum=s.datum.isoformat(), kam=bool(s.status.get("okt7")) and not _k0, aufgedeckt=bool(s.status.get("okt7_vereitelt")), bedrohung=round(_LDm.bedrohung(s, "Hamas"), 1), basis=round(s.bedrohung["Hamas"]["basis"], 1),
                                  aufklaerung=round(s.land["aufklaerung"], 1), chance=s.status.get("okt7_p"), budget=_bud(), wellen=_z("Anschlagswelle Hamas"), runden=_z("Raketenrunde Hamas"), gross=_z("Großer Anschlag (Hamas)"),
                                  vereitelt=_z("Großer Anschlag vereitelt (Hamas)"), einsatz=_z("Einsatz gegen Hamas"), mp=(s.regierung.get("koalition") or ["-"])[0]))
            if s.datum.year >= 2019 and (s.datum - D(2015, 1, 5)).days % 91 < 7:
                _bg = next((q_ for q_ in s.politiker if q_["name"] == "Itamar Ben-Gvir"), None)
                _kh = next((f_.get("anteil") for f_ in _Wm.M.D["fluegel"].get("Nationalreligiöse", []) if "Kahan" in str(f_.get("name"))), None)
                reiheA.append([s.datum.isoformat(), round(_LDm.bedrohung(s, "Hamas"), 1), round(s.bedrohung["Hamas"]["basis"], 1), round(s.land["aufklaerung"], 1), _bud(),
                               _bg and round(_bg["bek"]), _bg and _bg.get("partei"), _kh and round(_kh, 3),
                               (getattr(s, "sitze_parteien", None) or {}).get("Otzma", 0), bool(_bg and _bg.get("chef")),
                               next((q_["name"] for q_ in s.politiker if q_.get("partei") == "Ra'am" and q_.get("chef")), None),
                               next(("+".join(ps_) for ps_ in (getattr(s, "listen", None) or {}).values() if "Otzma" in ps_), None)])
        except Exception as _e: messA.append(dict(fehler=repr(_e)[:200]))
        # Listen, die bei einer Wahl mit 1,5 bis 3,25 % an der Hürde scheitern, mit Umfrage beim Ereignis Listen
        wz = sum(1 for x in s.chronik if x[1].startswith("Knessetwahl"))
        if wz > nw:
            gruende.append([str(s.datum), dict(getattr(s, 'listen_grund', None) or {})])
            bilanz.append([str(s.datum), list(getattr(s, 'listen_bilanz', None) or [])])
            if getattr(s, "spur_ya", None): spur_ya.append([str(s.datum), s.spur_ya]); s.spur_ya = []
            if getattr(s, "spur_gy", None): spur_gy.append([str(s.datum), s.spur_gy]); s.spur_gy = []   # Folgeauftrag zu v48, 2, nur Messung   # Folgeauftrag zu v47, 2 c, nur Messung
            lager_wahl.append([str(s.datum), list(W.AMT_FUEHR), dict(W.AMT_LAGER)])   # Folgeauftrag zu v47, 2 d, Lager an jeder Wahl, nur Messung
            # Folgeauftrag zu v48, 1 c, nur Messung. Groll der Chefs gegeneinander ab 30 mit Quellen, Chefs je Partei
            _ch_ = {p_: W.CHEF_AKTUELL[p_][0] for p_ in W.CHEF_AKTUELL if p_ in W.CHEF_DA}; _pp_ = {x_["name"]: x_ for x_ in s.politiker}; _gr_ = {}
            for _n in set(_ch_.values()):
                _x = _pp_.get(_n)
                if not _x: continue
                for _m in set(_ch_.values()):
                    _v = _x["groll_person"].get(_m, 0.0)
                    if _v >= 30: _gr_[f"{_n}|{_m}"] = [round(_v, 1), {k_: round(w_, 1) for k_, w_ in (_x.get("groll_q") or {}).items() if k_.split("|")[1] == _m}]
            groll_wahl.append([str(s.datum), _ch_, _gr_])
            listen_zug.append([str(s.datum), [["+".join(k), g, x, a_] for k, g, x, a_ in (getattr(s, 'listen_rotation', None) or [])], list((getattr(s, 'listen', None) or {}).keys())])   # Bericht v32, Punkt A, nur Messung
            staerke.append([str(s.datum), sorted(((k, round(v, 1)) for k, v in (getattr(s, 'listen_staerke', None) or {}).items()), key=lambda z: -z[1])[:4]])
            staerke_voll.append([str(s.datum), {k: round(v, 1) for k, v in (getattr(s, 'listen_staerke', None) or {}).items()}])   # Bericht v29, Schritt 2
            _wm0 = getattr(s, "wahl_milieu", None) or {}; _t0 = sum(sum(d.values()) for d in _wm0.values()) or 1.0
            for L_, d_ in _wm0.items():
                if L_ in (getattr(s, "wahl_anteile", None) or {}): wtag.append([str(s.datum), L_, round(100 * sum(d_.values()) / _t0 * (1 - W.ANDERE_ANTEIL), 2), round(100 * s.wahl_anteile[L_] * (1 - W.ANDERE_ANTEIL), 2)])
            # Bericht v24 (Gegenproben 214 und 215), Anteile der Listen je Milieu an jeder Wahl, nur lesen
            _mw = {}
            for _m in ("Russischsprachige", "Traditionelle", "Säkulare Peripherie", "Säkulares Zentrum", "Drusen"):
                _tm = sum(d_.get(_m, 0.0) for d_ in _wm0.values()) or 1.0
                _mw[_m] = {L_: round(100 * d_.get(_m, 0.0) / _tm, 1) for L_, d_ in _wm0.items() if d_.get(_m, 0.0) / _tm >= 0.01}
            milieu_wahl.append([str(s.datum), _mw])
            # Folgeauftrag zu v40, Punkt 3 d, nur lesen. Stimmen je Milieu (alle Listen), damit sich die Stimmen von YB nach Milieus zerlegen lassen
            milieu_stimmen.append([str(s.datum), {_m: round(sum(d_.get(_m, 0.0) for d_ in _wm0.values())) for _m in W.MIL}])
            # Folgeauftrag zu v24, Punkt 0 (nur Kennzahlen). Anteile je Liste (für den Pedersen-Index), Wahlbeteiligung jüdisch und
            # arabisch und als Untergrenze für Wechsel einzelner Wähler der Anteil, der sich je Stützstelle mindestens verschoben hat
            try:
                _MMk = sys.modules["kern.modell"]; _D = W.M.D
                anteile_wahl.append([str(s.datum), {L_: round(100 * x_, 3) for L_, x_ in (getattr(s, "wahl_anteile", None) or {}).items()}])
                _nat = {m_: sum(r_["wb"] * r_["anteile"][m_] for r_ in _D["regionen"].values()) for m_ in W.MIL}
                # 245 (Berichtigung, Bericht v30, Problemliste 39). Die Rechnung für die Kennzahlen überschrieb den Stand der letzten echten
                # Rechnung des Wählermodells (M.R, TEILUNG_F, wie bei 243). Die nächste Umfrage im Spiel rechnete damit weiter, der Lauf im
                # Test war ein anderer als im Spiel ohne Test (Lauf 6 ab 4. Mai 2015). Jetzt bleibt der Stand erhalten, Lauf 6 ist bis
                # August 2019 gleich dem Spiel ohne Messung. Schalter KT_AUS=mess_rein
                _R0m, _TF0m = getattr(W.M, 'R', None), W.TEILUNG_F[0]
                _MMk._FANG[0] = {}; W.anteile_land(); _cap = _MMk._FANG[0]; _MMk._FANG[0] = None
                if 'mess_rein' not in W._os_aus(): W.M.R = _R0m; W.TEILUNG_F[0] = _TF0m
                _bj = W.M.region({m_: x_ for m_, x_ in _nat.items() if m_ not in ("Arabische Bürger", "Drusen")})[1]
                _ba = W.M.region({"Arabische Bürger": _nat["Arabische Bürger"]})[1]
                _gw = {tuple(g_): _nat[g_[0]] * _D["anteile"][g_[0]].get(g_[1], 0.0) * _D["beteiligung"][g_[0]].get(g_[1], 1.0) for g_ in _cap}
                _vert = {}
                for g_, (pw_, wts_, ps_) in _cap.items():
                    tot_ = pw_.sum(0); _vert[g_] = (dict(zip(ps_, pw_ / np.where(tot_ > 0, tot_, 1.0))), wts_)
                _ub = None
                if _wander[0] is not None:
                    num_ = den_ = 0.0
                    for g_, (d1_, w1_) in _vert.items():
                        if g_ not in _wander[0]: continue
                        d0_, w0_ = _wander[0][g_]
                        if len(w0_) != len(w1_): continue
                        z_ = np.zeros(len(w1_))
                        for p_ in set(d0_) | set(d1_): z_ += np.abs(d1_.get(p_, 0.0) - d0_.get(p_, 0.0))
                        wg_ = _gw.get(g_, 0.0) * w1_ / max(w1_.sum(), 1e-12)
                        num_ += float((0.5 * z_ * wg_).sum()); den_ += float(wg_.sum())
                    _ub = round(100 * num_ / den_, 2) if den_ else None
                _wander[0] = _vert
                kennzahlen_wahl.append([str(s.datum), dict(beteiligung_juedisch=round(100 * _bj, 1), beteiligung_arabisch=round(100 * _ba, 1), untergrenze_wechsel=_ub)])
            except Exception as _e: kennzahlen_wahl.append([str(s.datum), dict(fehler=repr(_e)[:200])])
            nw = wz; wm = getattr(s, "wahl_anteile", None) or {}   # gezähltes Ergebnis mit dem Zufall am Wahltag
            # 249 (Folgeauftrag zu v30, Punkt B, Berichtigung der Messung). Die Startwahl wird am gezählten Ergebnis gemessen, wie April
            # 2019. Vorher galt die Wahlabsicht eine Woche nach der Wahl, neu gerechnet mit dem Bonus für das Amt im Zustand nach der Wahl
            # (Likud Mitte 27, gezählt 30). Die Wahlabsicht bleibt als wahlabsicht im Ergebnis. Schalter KT_AUS=wahl2015_gezaehlt
            if nw == 1 and wm and "wahl2015_gezaehlt" not in W._os_aus():
                try: res["_2015_gezaehlt"] = _zaehlen(dict(wm), getattr(s, "listen", None) or W._START_LISTEN, sys.modules["abgeleitet"])
                except Exception as _e: res["_2015_fehler"] = repr(_e)[:200]
            # Folgeauftrag zu v22 (BL, von Pascal entschieden). Der Stichtag April 2019 wird an der ersten Knessetwahl 2019 gemessen, mit
            # dem gezählten Ergebnis. Seit dem Wahltermin nach Gesetz (156) läuft im April 2019 meist kein Wahlkampf. Gibt es 2019
            # keine Wahl, gilt die Wahlabsicht am Jahresende 2019
            if "2019a" not in res and s.datum.year == 2019 and wm:
                try:
                    _A = sys.modules["abgeleitet"]; _o = _zaehlen(dict(wm), getattr(s, "listen", None) or W._START_LISTEN, _A)
                    _o["wahl"] = dict(_o); _o["mp"] = (s.regierung.get("koalition") or ("keine",))[0]; _o["wahltag"] = str(s.datum)
                    _o["verzicht"] = sorted(getattr(s, "verzicht", None) or [])
                    _o["lage"] = round(sum(s.lage.values()) / max(1, len(s.lage)), 1) if getattr(s, "lage", None) else None
                    res["2019a"] = _o
                except Exception as _e: res["2019a_fehler"] = repr(_e)[:200]
            unter.append([str(s.datum), round(100 * (W.ANDERE_ANTEIL + sum(v * (1 - W.ANDERE_ANTEIL) for v in wm.values() if 100 * v * (1 - W.ANDERE_ANTEIL) < 3.25)), 2)])
            for L, d in wm.items():
                a_ = 100 * d * (1 - W.ANDERE_ANTEIL)
                if len((getattr(s, 'listen', None) or {}).get(L, [L])) == 1 and L in (getattr(s, 'valle_wahl', None) or {}): paare.append([str(s.datum), L, round(s.valle_wahl[L], 2), round(a_, 2), round((getattr(s, 'listen_staerke', None) or {}).get(L, 0), 2), round((getattr(s, 'listen_hochrechnung', None) or {}).get(L, 0), 2), (getattr(s, 'listen_pfall', None) or {}).get(L)])
                if 1.5 <= a_ < 3.25:
                    ps = (getattr(s, "listen", None) or {}).get(L, [L])
                    gescheitert.append([str(s.datum), "+".join(ps), round(a_, 2), round(sum((getattr(s, "valle_wahl", None) or {}).get(q, 0.0) for q in ps), 2)])
        for k, t in TAGE.items():
            if k not in res and s.datum > t: res[k] = stand(s)
    wahlen = [x[0] for x in s.chronik if x[1].startswith("Knessetwahl")]
    if "_2015_gezaehlt" in res and "2015" in res:
        res["2015"]["wahlabsicht"] = res["2015"].get("wahl"); res["2015"]["wahl"] = res.pop("_2015_gezaehlt")
    res["wahlen_2019_2022"] = sum(1 for d in wahlen if "2019-01-01" <= d <= "2022-12-31")
    res["wahlen"] = wahlen
    # Entscheidung AQ: rechter Block der Startwahl (Likud, Jüdisches Heim, Shas, UTJ, Kulanu, echt 61) und die erste Regierung danach
    _kw = next((x[1] for x in s.chronik if x[1].startswith("Knessetwahl ")), "")
    _sz = {}
    for teil in _kw[len("Knessetwahl "):].split(", "):
        if " " in teil: _sz[teil.rsplit(" ", 1)[0]] = int(teil.rsplit(" ", 1)[1])
    res["block_2015"] = sum(_sz.get(L, 0) for L in ("Likud", "Jüdisches Heim", "Shas", "UTJ", "Kulanu"))
    res["sitze_2015"] = _sz
    _i0 = next((i for i, x in enumerate(s.chronik) if x[1].startswith("Knessetwahl ")), 0)
    res["regierung_2015"] = next((x[1][:160] for x in s.chronik[_i0:] if x[1].startswith("Regierung ") and not x[1].startswith("Regierung keine")), "")
    res["gescheitert"] = gescheitert
    res["listen_grund"] = gruende
    res["wahltag"] = [[x[0], x[1], x[2], x[3]] for x in wtag]
    _neu = [x[1].split(" gründet ")[1].strip() for x in s.chronik if " gründet " in x[1]] + [x[1].split(" spaltet sich ab")[0] for x in s.chronik if " spaltet sich ab" in x[1]]
    res["neue_parteien_weg"] = {n: [x[0] + " " + x[1][:110] for x in s.chronik if n in x[1] and any(k in x[1] for k in ("verzichtet", "löst sich auf", "schließt sich", "fusioniert", "tritt", "Ereignis Listen"))][:4] for n in _neu}
    res["verfahren"] = [x[0] + " " + x[1][:80] for x in s.chronik if "Anklage gegen" in x[1] or "Ermittlung" in x[1] or "Urteil" in x[1] or "Vergleich" in x[1]]
    res["regierung_scheitert"] = [x[0] + " " + x[1][:120] for x in s.chronik if "verlässt die Koalition" in x[1] or "Misstrauen" in x[1] or "Haushalt" in x[1] and "scheitert" in x[1] or "löst sich auf" in x[1] and "Knesset" in x[1] or "Neuwahl" in x[1]]
    res["unter_huerde"] = unter
    _lu = [u[1].get("Likud") for u in s.umfragen if "2016-01" <= u[0] < "2018-07" and u[1].get("Likud") is not None]
    res["likud_umfrage_1618"] = round(sum(_lu) / len(_lu), 1) if _lu else None
    _er = [max(u[1], key=u[1].get) == "Likud" for u in s.umfragen if "2016-01" <= u[0] < "2018-07" and u[1]]
    res["likud_erster_1618"] = round(sum(_er) / len(_er), 2) if _er else None
    res["listen_bilanz"] = bilanz
    res["listen_zug"] = listen_zug; res["spur_ya"] = spur_ya; res["lager_wahl"] = lager_wahl; res["groll_wahl"] = groll_wahl; res["spur_gy"] = spur_gy
    res["ki_beschluesse"] = list(getattr(s, "ki_beschluesse", []))
    res["austritt_log"] = list(getattr(s, "austritt_log", []))
    res["likud_weg"] = likud_weg
    res["erledigt_ende"] = {g_: v_ for g_, v_ in (getattr(s, "erledigt", {}) or {}).items()}   # Folgeauftrag zu v33, Punkt C, nur Messung
    res["verschoben"] = [[str(x[0]), x[1]] for x in s.chronik if "verschoben" in x[1]]
    # Nachtrag 1 zu v33, nur Messung. Wechsel und Abwerben mit Bekanntheit, für die Eichung der Kosten der Aufgabe des Sitzes (115)
    _bk = {q_["name"]: round(q_["bek"]) for q_ in s.politiker}
    res["wechsel_meldungen"] = [[str(x[0]), x[1], max([b_ for n_, b_ in _bk.items() if n_ in x[1]] or [0])] for x in s.chronik
                                if " wirbt " in x[1] or "wechselt von" in x[1] or (" tritt " in x[1] and " bei" in x[1])]
    res["umfrage_ergebnis"] = paare
    res["staerke_ereignis"] = staerke
    res["staerke_voll"] = staerke_voll
    res["wahlen_2016_2018"] = sum(1 for d in wahlen if "2016-01-01" <= d <= "2018-12-31")
    res["wahl_ergebnisse"] = [x[0] + " " + x[1] for x in s.chronik if x[1].startswith("Knessetwahl")]
    res["regierungen"] = [x[0] + " " + x[1][:120] for x in s.chronik if x[1].startswith("Regierung ")]
    res["regierung_bw"] = reg_bw
    res["rat_bw60"] = getattr(s, "rat_bw60", [])   # FAD
    res["rotation"] = any("Rotation vereinbart" in x[1] for x in s.chronik)
    res["rotationen"] = [x[0] + " " + x[1][:90] for x in s.chronik if "Rotation vereinbart" in x[1]]
    # Messung zur Kette 2015 bis 2019 (Folgeauftrag zu v9, Punkt 9, Diagnose)
    res["erweiterung"] = [x[0] + " " + x[1][:110] for x in s.chronik if x[1].startswith("Erweiterung")]
    res["erweiterung_versuche"] = [list(x) for x in getattr(s, "erw_log", [])]
    res["gespraeche"] = [list(x) for x in getattr(s, "gespraech_log", [])]
    res["chefwechsel"] = [x[0] + " " + x[1][:110] for x in s.chronik if " wird Chef von " in x[1] or (" stürzt " in x[1] and " als Chef von " in x[1]) or "tritt nach der Niederlage" in x[1]]
    def _reihe(partei):
        out = []
        for d, sitze in s.umfragen:
            if "2015-04-01" <= d <= "2019-04-09":
                L = [k for k in sitze if partei in k.split("+") or (partei == "Awoda" and k == "Zionistische Union")]
                out.append([d, sitze[L[0]] if L else 0, L[0] if L else ""])
        return out[::3]   # jeder dritte Termin, etwa vierteljährlich
    res["beliebtheit_mp"] = bel_mp; res["beliebtheit_likud_milieu"] = bel_milieu; res["beliebtheit_chefs2"] = bel_chefs2; res["laune_halbjahr"] = laune_hj; res["kultur_halbjahr"] = kultur_hj; res["wirtschaft_halbjahr"] = wirtschaft_hj; res["bengvir_halbjahr"] = bengvir_hj
    res["beliebtheit_chefs"] = bel; res["herausforderungen"] = [list(x) for x in getattr(s, "herausf_log", [])]; res["yaalon"] = [x[0] + " " + x[1][:120] for x in s.chronik if "Ya'alon" in x[1]][:14]
    res["aufloesung"] = [x[0] + " " + x[1][:110] for x in s.chronik if "Auflösungsgesetz" in x[1] or "löst die Knesset auf" in x[1] or "um Neuwahlen zu erzwingen" in x[1] or "verliert die Bestätigung" in x[1] or "Bestätigung" in x[1] and "scheitert" in x[1]]
    res["chef_gesperrt"] = chef_gesperrt; res["gemeinsamer_staat"] = gem_staat; res["ziele_neu"] = [z for z in ziele_neu if z[0] > "2015-01-12"]
    res["neue_chefs"] = neue_chefs; res["parteiwechsel"] = wechsel; res["minderheit_wochen"] = mind
    # Umfragen aller Listen je Halbjahr 2016 bis 2018 (Folgeauftrag zu v10, A), Mittel der Termine, gemeinsame Listen unter ihrem Namen
    hj = {}
    for d, sitze in s.umfragen:
        if "2016-01-01" <= d < "2019-01-01":
            h = d[:4] + (" H1" if d[5:7] < "07" else " H2")
            for L, n in sitze.items(): hj.setdefault(h, {}).setdefault(L, []).append(n)
            hj[h].setdefault("_n", []).append(1)
    # Folgeauftrag zu v25, Diagnose Likud. Umfrage der Listen mit Likud und mit Kulanu je Halbjahr 2019 bis 2026 (Mittel der Termine, Sitze)
    hj2 = {}
    for d, sitze in s.umfragen:
        if d >= "2019-01-01":
            h = d[:4] + (" H1" if d[5:7] < "07" else " H2"); x_ = hj2.setdefault(h, [[], []])
            x_[0].append(sum(n for L, n in sitze.items() if "Likud" in L.split("+"))); x_[1].append(sum(n for L, n in sitze.items() if "Kulanu" in L.split("+")))
    res["umfrage_likud_kulanu_hj"] = {h: [round(sum(a_) / len(a_), 1), round(sum(b_) / len(b_), 1)] for h, (a_, b_) in hj2.items()}
    res["umfrage_halbjahr"] = {h: {L: round(sum(v) / len(x["_n"]), 2) for L, v in x.items() if L != "_n"} for h, x in hj.items()}
    res["bildung"] = [x[0] + " " + x[1][:160] for x in s.chronik if x[1].startswith("Keine Regierung ")]
    res["umfrage_awoda"] = _reihe("Awoda"); res["umfrage_ya"] = _reihe("Yesh Atid"); res["umfrage_likud"] = _reihe("Likud")
    res["bruch"] = [list(x) for x in getattr(s, "bruch_log", [])]   # Bindung mit Bedingung (Punkt 3): Datum, Partei, Milieu, Stärke, Grund
    res["partner_weg"] = [x[0] + " " + x[1][:90] for x in s.chronik if "verlässt die Koalition" in x[1] or (" wirft " in x[1] and "aus der Regierung" in x[1])]
    _pk = [x[1].split(" wegen ")[1].split(" (")[0] for x in s.chronik if x[1].startswith("Protest ") and "(Druck" in x[1]]
    res["proteste_kennzahl"] = {k: _pk.count(k) for k in set(_pk)}
    res["proteste_beschluss"] = sum(1 for x in s.chronik if x[1].startswith("Protest ") and "(Ärger" in x[1])
    res["ohne_likud"] = any(x[1].startswith("Regierung ") and "Likud" not in x[1] and "keine" not in x[1] for x in s.chronik)
    unr = [x[1].split(" (")[0][8:] for x in s.chronik if x[1].startswith("Unruhen ") and not x[1].endswith("enden")]
    res["unruhen"] = len(unr); res["unruhen_milieu"] = {m: unr.count(m) for m in set(unr)}
    res["abspaltungen"] = sum(1 for x in s.chronik if "spaltet sich ab" in x[1])
    res["likud_pos"] = {k: round(v) for k, v in (sys.modules["abgeleitet"].POS.get("Likud") or {}).items()}
    res["haltungen"] = sum(1 for x in s.chronik if "ändert die Haltung" in x[1])
    # Ursache jeder vorgezogenen Wahl, der letzte Eintrag vor "Neuwahl am" in derselben Woche
    ursachen = []
    for i, x in enumerate(s.chronik):
        if x[1].startswith("Neuwahl am"):
            vor = [y[1] for y in s.chronik[max(0, i - 8):i] if y[0] == x[0]]
            ursachen.append(next((y for y in reversed(vor) if any(k in y for k in ("löst", "Auflösung", "Misstrauen", "Bestätigung", "Regierung keine", "platzen", "verlässt die Koalition", "Haushalt"))), vor[-1] if vor else "?")[:80])
    res["neuwahl_ursachen"] = ursachen
    res["wechsel"] = sum(1 for x in s.chronik if " wechselt von " in x[1])
    res["stuerze"] = [x[0] + " " + x[1][:90] for x in s.chronik if " stürzt " in x[1] and " als Chef von " in x[1]]
    res["tode_chef"] = [x[0] + " " + x[1][:60] for x in s.chronik if " stirbt mit " in x[1] and any(k in x[1] for k in ("Netanyahu", "Lapid", "Kahlon", "Lieberman", "Herzog", "Bennett", "Deri"))]
    res["haltung_likud"] = sum(1 for x in s.chronik if x[1].startswith("Likud ändert die Haltung"))
    res["ziel_tausch"] = [x[0] + " " + x[1] for x in s.chronik if "als Zielmilieu auf" in x[1]]
    # Ende von Parteien, Anschluss, Fusion, Verzicht gegen Zusage, Auflösung
    res["buendnis_log"] = buendnis_log
    if os.environ.get("VERLAUF_CHRONIK"):   # nur Spur (Nachtrag 2 zu v40), ganze Chronik in eine Datei
        with open(os.environ["VERLAUF_CHRONIK"], "w", encoding="utf-8") as _fc:
            for _d, _x in s.chronik: _fc.write(f"{_d} {_x}\n")
    res["schicksal"] = [x[0] + " " + x[1] for x in s.chronik if "schließt sich" in x[1] or "fusioniert mit" in x[1] or "verzichtet auf die Wahl" in x[1] or "löst sich auf" in x[1]]
    res["okt7"] = messA; res["okt7_reihe"] = reiheA
    # Folgeauftrag zu v21, Punkte 3 und 5. Ärger über zu weiche Antworten, Ausschlüsse nach Paragraf 7A, Meldungen zu Einsätzen und Überfall
    res["einsatz_groll"] = [list(x) for x in getattr(s, "einsatz_groll_log", [])]
    res["ressort_log"] = [[d, art, list(c), list(n), h] for d, art, c, n, h in getattr(s, "ressort_log", [])]
    res["meldungen_v22"] = [(d, x[:140]) for d, x in s.chronik if any(k in x for k in ("Höchstgericht schließt", "Einsatz gegen Hamas", "en Einsatz gegen Hamas", "Überfall der", "Yisrael Beiteinu verlässt", "YB verlässt", "Ermittlung gegen Benjamin", "Anklage gegen Benjamin", "Ermittlung gegen Aryeh", "Anklage gegen Aryeh", "Bürgermeisteramt", "Satzung"))]
    res["ermittlungen"] = [x[0] + " " + x[1][:80] for x in s.chronik if x[1].startswith("Ermittlung gegen Benjamin Netanyahu")]
    res["allein"] = [x[0] + " " + x[1][:80] for x in s.chronik if x[1].endswith("tritt allein an")]
    res["anklagen"] = [x[0] + " " + x[1] for x in s.chronik if x[1].startswith("Anklage gegen")]
    res["listen_staerke"] = listen_st
    res["ankuendigungen"] = [x[0] + " " + x[1] for x in s.chronik if x[1].startswith("Ankündigung der Anklage")]
    res["urteile"] = [x[0] + " " + x[1][:80] for x in s.chronik if x[1].startswith("Freispruch für") or "Jahre gesperrt" in x[1]]
    res["wahl_ergebnisse"] = [x[0] + " " + x[1][:400] for x in s.chronik if x[1].startswith("Knessetwahl ")]
    res["spaltungen"] = [x[0] + " " + x[1] for x in s.chronik if "spaltet sich ab" in x[1] or "gründet" in x[1] or "Streit um die Richtung" in x[1]]
    if os.environ.get("KT_CHRONIK"): res["chronik"] = [[str(x[0]), x[1]] for x in s.chronik]   # nur für Einzelläufe zur Nachrechnung (Bericht v29)
    res["likud_struktur"] = [x[0] + " " + x[1][:90] for x in s.chronik if "Likud" in x[1] and any(k in x[1] for k in ("schließt sich", "fusioniert", "verzichtet", "löst sich auf", "stürzt", "Richtung"))]
    res["bildung_lage"] = getattr(s, "bildung_lage", []); res["nein_groll_log"] = getattr(s, "nein_groll_log", []); res["emp_quelle"] = {k_: round(v_, 1) for k_, v_ in (getattr(s, "emp_quelle", {}) or {}).items()}   # FBG, v44 Punkt 4
    res["treue_log"] = getattr(s, "treue_log", []); res["richtung_mehrheit_log"] = getattr(s, "richtung_mehrheit_log", []); res["herausf_log"] = getattr(s, "herausf_log", [])   # Nachtrag 1 zu v43   # Nachtrag 1 zu v42, Punkt 2
    res["verhindern_log"] = getattr(s, "verhindern_log", []); res["verhindern_blockaden"] = getattr(s, "verhindern_blockaden", [])   # 316
    res["ziel_chef"] = [(str(d), x) for d, x in s.chronik if "(Entscheidung des Chefs)" in x]   # 315
    res["neu_sog_log"] = list(getattr(W, "NEU_SOG_LOG", []))
    res["amt_ref_wahl"] = getattr(s, "amt_ref_wahl", [])   # 375, nur Messung   # Nachtrag 1 zu v45, 350, nur Messung
    res["neu_deckel_log"] = getattr(s, "neu_deckel_log", [])   # 380, nur Messung
    try:
        from kern import listenereignis as _LEv; res["verzicht_alt_log"] = [list(x) for x in getattr(_LEv.B, "VERZICHT_LOG", [])]   # FDL, nur Messung
        res["huerde_liste_log"] = getattr(s, "huerde_liste_log", [])   # 393, nur Messung
        res["verzicht_runde_log"] = getattr(s, "verzicht_runde_log", [])   # 397, nur Messung
    except Exception as _e: res["verzicht_alt_log"] = repr(_e)[:100]
    res["zehut_absp"] = list(getattr(spiel, "ZEHUT_ABSP_LOG", []))   # 400, nur Messung
    res["vorsitz_spur"] = getattr(s, "vorsitz_spur", [])   # FBU, nur mit KT_SPUR_VORSITZ
    _np = {}
    for d_, sz in s.umfragen:
        for L_, k_ in sz.items():
            for p_ in L_.split("+"):
                if p_.startswith("Partei "): _np.setdefault(p_, []).append([str(d_)[:10], k_, L_])
    res["neu_umfragen"] = {p_: v[:40] for p_, v in _np.items()}   # nur Messung, Sitze der Listen mit neuen Parteien in den Umfragen
    res["milieu_stimmen"] = milieu_stimmen; res["milieu_wahl"] = milieu_wahl; res["anteile_wahl"] = anteile_wahl; res["kennzahlen_wahl"] = kennzahlen_wahl
    res["milieu_listen"] = {m: sorted(((L, round(d.get(m, 0) / 1000)) for L, d in (getattr(s, "wahl_milieu", {}) or {}).items()), key=lambda z: -z[1])[:4]
                            for m in ("Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Nationalreligiöse", "Ultraorthodoxe", "Russischsprachige", "Arabische Bürger")}
    import time as _t; res["rechenzeit"] = round(_t.process_time(), 1)   # Rechenzeit des Laufs ohne Wartezeit, trennt den Code von der Last der Maschine
    json.dump(res, open(os.path.join(os.environ.get("VERLAUF_ORDNER", "/tmp/verlauf"), f"{sw}.json"), "w"), ensure_ascii=False)

if __name__ == "__main__":
    os.makedirs(os.environ.get("VERLAUF_ORDNER", "/tmp/verlauf"), exist_ok=True); main(int(sys.argv[1]))   # VERLAUF_ORDNER nur für Einzelläufe neben einem Verlaufstest
