"""Ereignis Listen 16 Wochen vor jeder Knessetwahl und Stimmteilung 2 Wochen vorher (Ablauf vor jeder Wahl, Block 3). Konzept v336.
Die Verhandlung ist Block 3 mit Pokern, gerechnet auf die Parteien und die Umfrage im Spiel. Nach der Wahl gehen die Sitze
einer gemeinsamen Liste nach Stimmenanteil an ihre Parteien und von dort an die Fraktionen (Ü)."""
import math, sys
import numpy as np
from . import waehler as W, listen as LI, spieler as SP
from .regierung import _V, FRAKTION_DER_LISTE
from .politiker import FRAKTION_DER_PARTEI
A = sys.modules["abgeleitet"]; B = LI._B

def partei_anteile(s=None):
    """Stimmenanteil je Partei in Prozent, gefragt nach getrennten Listen (wie die Umfragen vor der Listenbildung 2015).
    Dafür rechnet das Wählermodell kurz mit jeder Partei allein und stellt danach die geltenden Listen wieder her."""
    alt = {L: list(ps) for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items()} if s is not None else dict(W._START_LISTEN)
    _MA[0] = None
    if s is not None: _SP[0] = s
    if _DZ and s is not None:
        try:
            from . import themen as _THd
            _MA[0] = (_THd.milieu_anteile(), {k: list(v) for k, v in alt.items()})
        except Exception: _MA[0] = None
    _rein = "teilung_rein" not in W._os_aus()   # 243, die Rechnung mit getrennten Listen lässt den Stand der letzten echten Rechnung stehen
    _R0, _TF0 = (getattr(W.M, "R", None), W.TEILUNG_F[0]) if _rein else (None, None)
    asc = W.setze_listen({p: [p] for p in W.PARTEIEN})
    with _beteiligung_wie({p: [p] for p in W.PARTEIEN}):
        a, _ = W.anteile_land(asc=asc)
    W.setze_listen(alt); _EPOCHE.clear()
    if _rein: W.M.R = _R0; W.TEILUNG_F[0] = _TF0
    _ALLEIN.clear(); _ALLEIN.update({p: float(v) for p, v in a.items()}); _SP[0] = s
    return {p: float(v) * 100 * (1 - W.ANDERE_ANTEIL) for p, v in a.items()}

_ALLEIN = {}; _SP = [None]
def _modell_faktor(L):
    """213. Stimmen der Liste L im Wählermodell (alle anderen Parteien allein) durch die Summe ihrer Partner getrennt. None, wenn
    eine Partei im Wählermodell fehlt. Stellt die geltenden Listen danach wieder her, wie partei_anteile."""
    s = _SP[0]
    if not _ALLEIN or any(p not in _ALLEIN or p not in W.PARTEIEN for p in L): return None
    getrennt = sum(_ALLEIN[p] for p in L)
    if getrennt <= 0: return None
    alt = {k: list(ps) for k, ps in (getattr(s, "listen", None) or W._START_LISTEN).items()} if s is not None else dict(W._START_LISTEN)
    # Laufzeit (9. Dezember 2026, gleiches Ergebnis). Der erste Aufruf nach einstellen oder partei_anteile setzt die Listen danach wie
    # bisher neu und merkt sich den Stand, jeder weitere Aufruf mit denselben Listen setzt diesen Stand zurück, statt das Wählermodell
    # für dieselben Listen neu vorzubereiten. Dazwischen ändert sich am Wählermodell nichts. Schalter KT_AUS=mf_schnell
    # 243 (Berichtigung, Bericht v30, Problemliste 35). Die Teilung ähnlicher Parteien rechnet mit den Anteilen der letzten Rechnung
    # des Modells (M.R, TEILUNG_F). Eine gedachte Liste überschrieb sie, die nächste echte Umfrage rechnete dann mit den Anteilen der
    # gedachten Liste (Probe Lauf 2, September 2016, bis 0,2 Punkte). Jetzt bleibt der Stand der letzten echten Rechnung erhalten.
    # Schalter KT_AUS=teilung_rein
    _rein = "teilung_rein" not in W._os_aus()
    _R0, _TF0 = (getattr(W.M, "R", None), W.TEILUNG_F[0]) if _rein else (None, None)
    try:
        neu = {p: [p] for p in W.PARTEIEN if p not in L}; name = "+".join(L); neu[name] = list(L)
        asc = W.setze_listen(neu)
        with _beteiligung_wie(neu):
            a, _ = W.anteile_land(asc=asc)
        return float(a[name]) / getrennt
    finally:
        if _rein: W.M.R = _R0; W.TEILUNG_F[0] = _TF0
        ep = _EPOCHE.get(0)
        if _MF_SCHNELL and ep is not None and ep[0] == alt: _zurueck(ep[1])
        else:
            W.setze_listen(alt)
            if _MF_SCHNELL: _EPOCHE[0] = (alt, _stand())
B.MODELL_FAKTOR = _modell_faktor
import os as _osmf
_MF_SCHNELL = "mf_schnell" not in (_osmf.environ.get("KT_AUS") or "").split(",")
_EPOCHE = {}   # (Listen, Stand) nach dem ersten frischen Zurücksetzen seit einstellen oder partei_anteile
# 226 (DZ, Entscheidung von Pascal im Folgeauftrag zu v25, IM STANDARD, Messschalter KT_AUS=dz_verdruss). Grundsatz von 213, die
# Parteien rechnen wie die Wähler, angewandt auf die Wahlbeteiligung. Beim Wert einer gemeinsamen Liste (Liste allein gegen alle
# Parteien getrennt) zählt der Verdruss, den die Aufstellung nach dem Doc auslöst (Zerfall einer Liste der letzten Wahl plus 30 mal
# ihr Anteil im Milieu, neue gemeinsame Liste minus 15 mal ihr Anteil), über die Beteiligung mit. Die Bilanz ist für jede Aufstellung
# gleich und zählt nicht. Die Anteile je Milieu werden einmal je Rechnung von partei_anteile festgehalten
_DZ = "dz_verdruss" not in (_osmf.environ.get("KT_AUS") or "").split(",")
_MA = [None]   # (Anteile je Milieu und Partei, Listen der letzten Wahl)
def _verdruss_delta(neu):
    ma, alte = _MA[0]
    idx = {p: i for i, p in enumerate(W.PARTEIEN)}
    alt = [tuple(sorted(ps)) for ps in alte.values() if len(ps) > 1]
    nl = [tuple(sorted(ps)) for ps in neu.values()]
    s = _SP[0]; aus_ = getattr(s, "verzicht", None) or ()
    out = {}
    for m in W.MIL:
        if m not in ma: continue
        v = 0.0
        for L in alt:
            if L in nl: continue
            teile_ = {x for x in nl for p in L if p in x and p not in aus_}
            if len(teile_) >= 2: v += 30 * sum(ma[m][idx[p]] for p in L if p in idx and idx[p] < len(ma[m]))
        for L in nl:
            if len(L) > 1 and L not in alt and not any(set(L) <= set(x) for x in alte.values()):
                from . import themen as _THv; v -= _THv.VEREINIGUNG * sum(ma[m][idx[p]] for p in L if p in idx and idx[p] < len(ma[m]))
        if v: out[m] = v
    return out
import contextlib as _ctx
@_ctx.contextmanager
def _beteiligung_wie(neu):
    """Beteiligung je Milieu so, wie sie mit dem Verdruss aus dieser Aufstellung wäre, danach zurück."""
    s = _SP[0]
    if not _DZ or _MA[0] is None or s is None or not hasattr(s, "verdruss"): yield; return
    d = _verdruss_delta(neu)
    if not d: yield; return
    from . import themen as _THd
    alt_v = dict(s.verdruss); alt_b = {m: dict(x) for m, x in W.M.D["beteiligung"].items()}
    try:
        for m, x in d.items(): s.verdruss[m] = max(0.0, min(100.0, s.verdruss[m] + x))
        _THd.beteiligung(s)
        yield
    finally:
        s.verdruss.clear(); s.verdruss.update(alt_v)
        for m, x in alt_b.items(): W.M.D["beteiligung"][m].clear(); W.M.D["beteiligung"][m].update(x)
def _stand():
    """Alles, was waehler.setze_listen setzt (Laufzeit, für _modell_faktor)."""
    mm = W._mm
    return dict(V=W.V, V2=W.V2, LISTEN={k: list(v) for k, v in W.LISTEN.items()}, LN=list(W.LN), PL=mm.P_LISTE.copy(), PLid=mm.P_LISTE,
                KAND=dict(mm.KANDIDATEN), CS=dict(mm.CHEF_STATT), LK=dict(mm.LISTEN_KOPF), cap=W.cap, AV=dict(W.ASC_VERSATZ),
                AZ=dict(W.ASC_ZIEL), AA=W.ASC_AKTUELL, Z=W.ZUSATZ, KS=dict(W.KAND_START))
def _zurueck(x):
    mm = W._mm
    W.V = x["V"]; W.V2 = x["V2"]
    W.LISTEN.clear(); W.LISTEN.update(x["LISTEN"]); W.LN[:] = x["LN"]
    if mm.P_LISTE is not x["PLid"]: mm.P_LISTE = x["PLid"]
    mm.P_LISTE[:] = x["PL"]; W.P_LISTE = mm.P_LISTE
    mm.KANDIDATEN.update(x["KAND"]); mm.CHEF_STATT.clear(); mm.CHEF_STATT.update(x["CS"]); mm.LISTEN_KOPF.update(x["LK"])
    W.cap = x["cap"]; W.ASC_VERSATZ.clear(); W.ASC_VERSATZ.update(x["AV"]); W.ASC_ZIEL.clear(); W.ASC_ZIEL.update(x["AZ"])
    W.ASC_AKTUELL = x["AA"]; W.ZUSATZ = x["Z"]
    if not x["KS"]: W.KAND_START.clear()

def _chef(s, p):
    from . import politiker as PO
    q = next((x for x in PO.aktive(s, p) if x.get("chef")), None)
    alt = A.D["CHEFS"].get(p, {"typ": "Loyalist", "anteil": "prinzipientreu", "nachtragend": "normal", "name": p})
    if q: return {"typ": q["typ"], "anteil": q["anteil"], "nachtragend": q["nachtragend"], "name": q["name"]}
    return dict(alt)

def einstellen(s, V):
    """Block 3 auf den Stand im Spiel setzen (Parteien, Umfrage, Chefs, Beziehungswerte, Lager)."""
    B.V.clear(); B.V.update(V); B.P[:] = list(V); B._MF.clear(); _EPOCHE.clear(); B._SITZE_SP.clear()
    try:   # 212, wer einen Rat hat und wer eine geistige Führung (Rat oder Rabbiner)
        from . import politiker as _POr, modell as _MMr
        B.RAT_STRENG.clear(); B.RAT_STRENG.update(_POr.rat(s)); B.RAT_FUEHRUNG.clear(); B.RAT_FUEHRUNG.update(_MMr.RAT)
    except Exception: pass
    for p in B.P:
        if p not in B.WZK or B.WZK[p] not in A.WZ:   # auch wenn die Mischung fehlt (Zuordnung aus einem früheren Spiel)
            B.WZK[p] = p if p in A.WZ else None
            if B.WZK[p] is None:
                A.WZ[p] = {m: (1.0 / len(A.ZIEL.get(p, [m])) if m in A.ZIEL.get(p, []) else 0.0) for m in A.MIL}; B.WZK[p] = p
        B.CH[p] = _chef(s, p)
    # Änderung 179 (CI, Entscheidung von Pascal vom 8. Dezember 2026, Schalter KT_AUS=lager_partei). Beim Ereignis Listen verhandeln Parteien. Lager, Ärger der
    # Wähler und Grundwert des Beziehungswerts folgen hier den Wählern der Partei selbst, nicht denen der Liste, auf der sie zuletzt
    # stand. Otzma galt über die Liste mit Yachad als zu 64 % ultraorthodox (Lagerwert zu Tkuma −0,01, kein Lager, kein Auslöser)
    import os as _osl
    if "lager_partei" not in (_osl.environ.get("KT_AUS") or "").split(","):
        wp = getattr(s, "wahl_milieu_partei", None) or {}
        for p in B.P:
            d = wp.get(p) or {}; t_ = sum(d.values())
            if t_ > 0: A.WZ["P:" + p] = {m: d.get(m, 0.0) / t_ for m in A.MIL}; B.WZK[p] = "P:" + p
    B.BW.clear(); B.BW.update({(p, q): B.bw(p, q) for p in B.P for q in B.P})
    # v338 (Lücke 274) Beziehungswert ist Grundwert plus Gedächtnis, auch beim Ereignis Listen (Gedächtnis der Fraktionen)
    from .politiker import FRAKTION_DER_PARTEI as _FPg
    gd = getattr(s, "gedaechtnis", {}) or {}
    for (p, q) in list(B.BW):
        fp, fq = _FPg.get(p), _FPg.get(q)
        if p != q and fp and fq and fp != fq and (fp, fq) in gd: B.BW[(p, q)] = max(-100.0, min(A.deckel(p, q), B.BW[(p, q)] + gd[(fp, fq)]))
    # 204 (DB, Entscheidung von Pascal vom 8. Dezember 2026, 19:56 Uhr). Beim Ereignis Listen ist das Lager politisch wie in 198
    # (B.pol_gleich), vorher nach der Wählermischung (Verhältnis der Wählerschaften mindestens 0). Die Wählermischung bleibt, wo es
    # um passende Wählerschaften geht (Beziehungswert, Wähler, die den Partner nicht mögen, Groll der Gruppen). KT_AUS=lager_listen
    B._BC.clear(); B.LAGER.clear()
    if B._LAGER_POL: B.LAGER.update({(p, q): B.pol_gleich(p, q) for p in B.P for q in B.P})
    else: B.LAGER.update({(p, q): B.lagerwert(p, q) >= 0 for p in B.P for q in B.P})
    B.BUND.clear(); B.BUND.update({p: {q for q in B.P if q != p and _FPg.get(q) == _FPg.get(p)} for p in B.P if _FPg.get(p)}); B.ALLEIN.clear()   # 505, 507
    h_ = getattr(s, "sitze_hist", None) or []; B.LETZTE.clear(); B.LETZTE.update(h_[-1] if h_ else {})
    from . import themen as _THr
    B.REGIERT.clear(); B.REGIERT.update(_THr._koal_parteien(s))
    B.STRESS.clear(); fz_ = getattr(s, "frak_zufrieden", None) or {}   # 274, je Paar der schlechtere Wert der beiden in ihrer gemeinsamen Fraktion
    for f_, ps_ in _V.MITGLIEDER.items():
        for a_ in ps_:
            for b_ in ps_:
                if a_ != b_: B.STRESS[(a_, b_)] = max(0.0, 60.0 - min(fz_.get((f_, a_), 60.0) if a_ != _V.HAUPT.get(f_) else 60.0, fz_.get((f_, b_), 60.0) if b_ != _V.HAUPT.get(f_) else 60.0)) / 60.0
    B.UEBERLAPP.clear(); x_ = W.M.R.get("share_PF") if isinstance(getattr(W.M, "R", None), dict) else None   # 272
    if x_ is not None and W._WN.AN and x_.shape[2] == len(W.PARTEIEN):
        import numpy as np
        g_ = W._WN.gewicht_land(); z_ = W._WN._zellgewicht()[0] * np.array([g_[m] for m, a in W.GRUPPEN])[:, None]; v_ = {}
        for p in B.P:
            if p in W.PARTEIEN: y = z_ * x_[:, :, W.PARTEIEN.index(p)]; v_[p] = y / y.sum() if y.sum() > 0 else y
        B.UEBERLAPP.update({(p, q): float(np.minimum(v_[p], v_[q]).sum()) for p in v_ for q in v_ if p != q})
    B.CAND[:] = sorted(B.P, key=lambda x: -V[x])[:2]; B._BC.clear(); B._PT.clear()
    try:   # Vorschlag FAM 3, führender Herausforderer, der Kandidat, dessen Partei nicht den Ministerpräsidenten stellt
        from . import regierung as _RGh; _kp = (s.regierung.get("koalition") or [None])[0]; _pm = _RGh._V.HAUPT.get(_kp) if _kp else None
        B.HERAUS[0] = next((c for c in B.CAND if c != _pm), None)
    except Exception: B.HERAUS[0] = None
    if B._LISTE_EIGEN:   # Frage DO
        from . import buendnis as _BU
        B.EIGEN.clear(); B.EIGEN.update({p: _BU.eigenstaendigkeit(s, p) for p in B.P})

def alte_listen_pruefen(s):
    """502. Zu Beginn des Wahlkampfs prüfen alle Parteien, ob sich die alte Liste lohnt. Danach steht sie, beim Ereignis Listen
    7 Wochen vor der Wahl kommen nur noch Partner dazu."""
    ereignis_listen(s, nur_alte=True)

ZWIST = 15
def getrennt(s, V, wahl=False):
    """211 (Pascal) Zwei Parteien mit demselben Hauptmilieu, die zusammen Platz 1 holen oder die Hürde sicher schaffen könnten und trotzdem getrennt
    antreten. Ihre Leute aus diesem Milieu nehmen es beiden übel, nach der Wahl noch einmal, wenn es schiefgegangen ist."""
    import itertools
    from . import politiker as PO
    if wahl:
        ss = getattr(s, "sitze_parteien", None) or {}; kopf = max((s.sitze_wahl or {}).items(), key=lambda x: x[1])[0]; erste = set((s.listen or {}).get(kopf, [kopf]))
        paare = [x for x in getattr(s, "getrennte", None) or [] if (x[3] == "Platz 1" and not {x[0], x[1]} & erste) or (x[3] == "Hürde" and not (ss.get(x[0]) and ss.get(x[1])))]; s.getrennte = []
    else:
        paare = []; auf = {p: n for n, ps in s.listen.items() for p in ps}
        for p, q in itertools.combinations(sorted(B.P), 2):
            m = B.haupt(p)
            if m is None or m != B.haupt(q) or auf.get(p) == auf.get(q) or B.konflikt([p, q]) or B.pol_lager(p) != B.pol_lager(q): continue
            if B.platz1(p, [q]): paare.append((p, q, m, "Platz 1"))
            elif len(s.listen.get(auf.get(p), [p])) == 1 and len(s.listen.get(auf.get(q), [q])) == 1 and any(0.2 < B.pfall(B.V[x], x) < 0.9 for x in (p, q)) and all(B.nah(a, b) for a, b in ((p, q), (q, p))): paare.append((p, q, m, "Hürde"))
        s.getrennte = paare
    for p, q, m, _ in paare:
        for x in (p, q):
            f = FRAKTION_DER_PARTEI.get(x)
            if f in _V.F:
                for a in ("prag", "prinz", "kompr"): PO.gruppen_groll_plus(s, f, m, a, ZWIST)
        s.melde(f"{p} und {q} {'hätten es zusammen geschafft' if wahl else 'treten getrennt an'}, Ärger bei ihren Mitgliedern aus dem Milieu {m}")

def _listen_namen(listen, Valle, vorher):
    neu = {}
    for L in listen:
        L = sorted(L, key=lambda x: -Valle.get(x, 0))
        sp_ = SPITZE.get(tuple(sorted(L)))
        if sp_ in L: L = [sp_] + [x for x in L if x != sp_]   # v338 (Lücke 270) die Spitze geht an den Partner
        name = next((n for n, ps in vorher.items() if sorted(ps) == sorted(L)), None) if len(L) > 1 else None
        name = name or next((n for n, ps in W._START_LISTEN.items() if sorted(ps) == sorted(L)), None) or "+".join(L)
        neu[name] = L
    return neu

def _nach_alter_pruefung(s, t, listen, form, Valle, V, vorher, sk_alt):
    """502. Was nicht gehalten hat, geht auseinander, sofort und mit denselben Folgen wie beim Ereignis Listen."""
    from . import themen as TH
    listen = listen + [[p] for p in Valle if p not in V]
    SPITZE.clear(); neu = _listen_namen(listen, Valle, vorher)
    sk = {}; gescheitert = []
    for ps in neu.values():
        if len(ps) < 2: continue
        k_ = tuple(sorted(ps)); v_ = B.SCHL_NEU.get(k_) or sk_alt.get("+".join(k_))
        if v_: sk["+".join(k_)] = dict(v_)
    for ps in vorher.values():
        if len(ps) > 1 and not any(sorted(ps) == sorted(x) for x in neu.values()):
            gescheitert.append(sorted(ps)); rest = [p for p in ps if not any(p in x and len(x) > 1 and set(x) <= set(ps) for x in neu.values())]
            s.melde(f"Die Liste {'+'.join(ps)} tritt so nicht wieder an" + (f", {', '.join(rest)} geht eigene Wege" if rest and len(rest) < len(ps) else ""))
    platz = dict(getattr(s, "listen_platz", {}) or {}); platz.update(B.PLATZ_EXTRA)
    s.listen_platz = {(k, x): n for (k, x), n in platz.items() if any(sorted(ps) == sorted(k) for ps in neu.values())}
    s.listen_schluessel = sk; s.listen_bilanz = list(B.ALT_BILANZ); s.listen_gescheitert = gescheitert; s.alte_geprueft = t
    if not gescheitert: return
    reg = [p for f in (s.regierung.get("koalition") or ()) for p in _V.MITGLIEDER.get(f, [_V.HAUPT[f]])]
    sitzp = [p for p, n in (getattr(s, "sitze_parteien", None) or {}).items() if n]
    TH.verdruss_listen(s, vorher, neu, getattr(s, "letzte_wahl", None), reg, sitzp, enttaeuschung=False)
    s.listen = neu; s.listen_form = {"+".join(sorted(L)): f for L, f in form.items()}; s.listen_neu = True
    W.setze_listen(s.listen)

def ereignis_listen(s, nur_alte=False):
    t = s.termine.get("knesset")
    fest = not nur_alte and getattr(s, "alte_geprueft", None) == t
    Valle = partei_anteile(s)
    # 294 (R5, KT_AN=chance_liste). Für die Umfrage mit getrennten Listen bekommt eine Partei außerhalb beider Lager, die mit anderen in
    # einer Fraktion sitzt, ihre Chance zu regieren allein (Probe aus der Sondierung, Sitze aus dieser Umfrage). Die pragmatischen Wähler
    # rechnen damit wie in 293, danach wird die Umfrage einmal neu gerechnet
    if B.CHANCE_LISTE and W.REG_AN:
        try:
            from . import regierung as _RGv, wahl as _WAv
            _t = sum(Valle.values()) or 1.0
            _st = _WAv.knessetwahl({p: v / _t for p, v in Valle.items()}, W.ANDERE_ANTEIL, [])
            _kand = list(_RGv._V.KANDIDAT)
            _neu = {}
            for p, f in list(FRAKTION_DER_PARTEI.items()):
                if p not in Valle or len(_RGv._V.MITGLIEDER.get(f, [])) < 2: continue
                if any(_RGv._V.LAGER.get((f, k)) for k in _kand): continue
                sf = {}
                for q, n in _st.items():
                    if q == p: sf[p] = sf.get(p, 0) + max(n, 4); continue   # Chance unter der Bedingung, dass sie die Hürde schafft (4 Sitze), die Hürde selbst zählt über die Wirksamkeit
                    fq = FRAKTION_DER_PARTEI.get(q)
                    if fq: sf[fq] = sf.get(fq, 0) + n
                _neu[p] = _RGv.chance_probe(sf, p, f).get(p, 0.0)
            if any(v > 0 for v in _neu.values()):
                _alt_rc = dict(W.REG_CHANCE); W.REG_CHANCE.update(_neu)
                try: Valle = partei_anteile(s)
                finally: W.REG_CHANCE.clear(); W.REG_CHANCE.update(_alt_rc)
            s.__dict__.setdefault("chance_allein_log", []).append((s.datum.isoformat(), {p: round(v, 2) for p, v in _neu.items()}))
        except Exception:
            if __import__("os").environ.get("KT_DBG_CHANCE"): import traceback; traceback.print_exc()
    from . import umfragen as _UM
    for p in Valle: _UM.vor_entscheidung(s, p)                   # v338 (Lücke 44) Rang 2 vor dem Ereignis Listen
    # v338 (Lücke 44) verhandelt wird mit der eigenen Umfrage, also mit Messfehler (Ü ein gemeinsamer Messwurf, 1.000 Befragte)
    Vm = {p: max(0.05, v + 100 * s.zufall.gauss(0, _UM.fehler(v / 100, 1000))) for p, v in Valle.items()}
    from .buendnis import RUHEND as _ruh
    V = {p: v for p, v in Vm.items() if p not in _ruh and (Valle[p] >= 0.3 or SP.ist(p))}         # Parteien ohne nennenswerte Wähler verhandeln nicht (Ü), Spieler immer
    einstellen(s, V)
    # 253. Chance zu regieren je Partei für den Wert der Spitze (wie 248 a)
    B.CHANCE_REG.clear()
    if B.SPITZE_AEMTER:
        from . import politiker as _POc
        for p in V: B.CHANCE_REG[p] = _POc._chance_reg(s, p)
    s.listen_staerke = dict(Vm)   # v338 (Abweichung 51) Stärke beim Abschluss für den Listenschlüssel
    alt = sys.argv; sys.argv = ["block3.py", "1"] + LI.REGELN
    vorher = getattr(s, "listen", None) or W._START_LISTEN
    # 507. Wer seine Partei für diese Wahl verlassen hat (Änderung 153, der Egoist rechnet seine neue Partei doppelt) und sich damit
    # über der Hürde sieht, entscheidet vor der Verhandlung, dass er allein antritt, nicht erst danach. Schalter KT_AUS=allein_nach_abgang
    import os as _osb
    from . import parteien as _PAb, sitze as _SZb
    geg = getattr(s, "gegangen_fuer_wahl", None) or {}
    if not nur_alte and geg and "allein_nach_abgang" not in _osb.environ.get("KT_AUS", ""):
        B.ALLEIN.update(p for p in geg if p in V and not SP.ist(p) and Vm.get(p, 0.0) * _PAb.UEBERSCHAETZUNG >= 100 * _SZb.HUERDE)
        for p in sorted(B.ALLEIN):
            if any(p in L and len(L) > 1 for L in vorher.values()): s.melde(f"{p} tritt allein an")
    # Schlüssel der letzten Wahl je Liste (Entscheidung vom 5. Dezember 2026). Zum Start der Schlüssel 2015 aus den Startdaten
    sk_alt = getattr(s, "listen_schluessel", None)
    if sk_alt is None:
        sk_alt = {}
        for ps in W._START_LISTEN.values():
            if len(ps) > 1 and all(p in W.SCHLUESSEL for p in ps):
                t_ = sum(W.SCHLUESSEL[p] for p in ps); sk_alt["+".join(sorted(ps))] = {p: W.SCHLUESSEL[p] / t_ for p in ps}
    B.ALT_KEY.clear(); B.ALT_KEY.update({tuple(k.split("+")): dict(v) for k, v in sk_alt.items()})
    B.ALT_LISTEN[:] = [list(ps) for ps in vorher.values() if len(ps) > 1]; B.ALT_FORM.clear(); B.ALT_FORM.update(getattr(s, "listen_form", None) or {})
    # Vorschlag EV (Bericht v31, Entscheidung offen, KT_AN=einheit). Eine gemeinsame Liste der vorletzten Wahl, die an der letzten Wahl
    # zerfallen ist, wird zuerst wieder angeboten, mit dem Schlüssel von damals. Vorbild Vereinte Liste, zerfallen im April 2019, wieder
    # vereint im September 2019 und 2020
    B.EINHEIT_LISTEN[:] = []
    if "einheit" in (__import__("os").environ.get("KT_AN") or "").split(","):
        vv_ = getattr(s, "listen_vorvorher", None) or {}
        jetzt_ = {tuple(sorted(ps)) for ps in vorher.values()}
        for ps in vv_.values():
            if len(ps) > 1 and tuple(sorted(ps)) not in jetzt_ and all(p in V for p in ps):
                B.EINHEIT_LISTEN.append(list(ps))
                k_ = "+".join(sorted(ps)); sv_ = (getattr(s, "listen_schluessel_vorher", None) or {}).get(k_)
                if sv_: B.ALT_KEY[tuple(sorted(ps))] = dict(sv_)
    # Bewegung je Partei (Vorschlag, Entscheidung offen, 5. Dezember 2026). Die Partei schätzt sie aus der Streuung ihrer öffentlichen
    # Umfragen der letzten 2 Jahre (Schnitt der 3 Institute je Termin), abzüglich deren Messfehler, plus den Zufall am Wahltag
    # (0,35 Punkte, S, gemessen an der ruhigsten Partei). Unter 8 Terminen oder auf einer gemeinsamen Liste gilt der allgemeine Wert
    B.BEWEG_P.clear()
    import math as _mb
    for p in V:
        r = [100 * x[p] for _, x in (getattr(s, "umfrage_termine", None) or []) if p in x]
        if len(r) < 8: continue
        m_ = sum(r) / len(r); var = sum((y - m_) ** 2 for y in r) / (len(r) - 1)
        a_ = min(0.99, max(0.0005, m_ / 100)); mess = 140 * _mb.sqrt(a_ * (1 - a_) / 500) / _mb.sqrt(3)
        B.BEWEG_P[p] = _mb.sqrt(max(0.0, var - mess ** 2) + 0.35 ** 2)
    s.listen_pfall = {p: round(B.pfall(V[p], p), 3) for p in V}   # nur Messung
    B.GRUND.clear()
    try:
        # 294 (R5, KT_AN=chance_liste). Chance zu regieren aus der Sondierung für die Prüfung der alten Listen, je Aufstellung einmal
        if B.CHANCE_LISTE or B.YAALON_CHANCE:
            from . import regierung as _RGl
            _cc = {}
            def _chance_fn(gruppe, allein):
                k_ = (tuple(sorted(gruppe)), allein)
                if k_ in _cc: return _cc[k_]
                cfg = [[y] for y in B.P if y not in gruppe and y != allein] + [list(gruppe)] + ([[allein]] if allein else [])
                st_, _ = B.sitze(cfg); sf = {}
                for T_, n_ in st_.items():
                    if allein and T_ == (allein,): sf[allein] = sf.get(allein, 0) + n_; continue
                    f_ = next((FRAKTION_DER_PARTEI.get(y) for y in T_ if FRAKTION_DER_PARTEI.get(y)), None)
                    if f_: sf[f_] = sf.get(f_, 0) + n_
                c_ = _RGl.chance_probe(sf, allein, FRAKTION_DER_PARTEI.get(allein)) if allein else _RGl.chance_regieren(None, sf)
                out_ = {y: c_.get(FRAKTION_DER_PARTEI.get(y), 0.0) for y in gruppe}
                if allein: out_[allein] = c_.get(allein, 0.0)
                _cc[k_] = out_; return out_
            B.CHANCE_FN[0] = _chance_fn; del B.CHANCE_LOG[:]
        _n0h = len(B.HUERDE_LOG); _n0v = len(B.VERZICHT_RUNDE_LOG)
        if B.VERZICHT_RUNDE:
            # 397, Zuwachs der übrigen Parteien, wenn die Partei fehlt (wie in buendnis.verzicht_oder_aufloesung), je Ereignis gemerkt
            _zc = {}
            def _zuw_fn(p_, _zc=_zc):
                if p_ not in _zc:
                    from . import buendnis as _bu
                    alt_ = W.PARTEI_ASC.get(p_, 0.0); W.PARTEI_ASC[p_] = _bu.AUS; _na_ = p_ not in W.AUS_PARTEIEN; W.AUS_PARTEIEN.add(p_)   # aus_ueberall, Folgeauftrag zu v60
                    try: V1_ = partei_anteile(s)
                    finally:
                        W.PARTEI_ASC[p_] = alt_
                        if _na_: W.AUS_PARTEIEN.discard(p_)
                    _zc[p_] = {x: V1_.get(x, 0.0) - Valle.get(x, 0.0) for x in Valle}
                return _zc[p_]
            B.ZUWACHS_FN[0] = _zuw_fn
        if SP.MENSCHEN:
            from .aktionen import listen as _AL; B.MENSCH[0] = _AL.Mensch(s)
        B.NUR_ALTE, B.ALTE_FEST = nur_alte, fest; B.GESCHEITERT[:] = (getattr(s, "listen_gescheitert", None) or []) if fest else []
        try: listen, form = B.ereignis(s.zufall.randrange(10 ** 9))
        finally: B.MENSCH[0] = None; B.NUR_ALTE = B.ALTE_FEST = False
        B.ZUWACHS_FN[0] = None
        s.__dict__.setdefault("verzicht_runde_log", []).extend([[str(s.datum)] + list(x) for x in B.VERZICHT_RUNDE_LOG[_n0v:]])   # 397, nur Messung
        s.__dict__.setdefault("huerde_liste_log", []).extend([[str(s.datum)] + list(x) for x in B.HUERDE_LOG[_n0h:]])   # 393, nur Messung
        if B.CHANCE_LISTE or B.YAALON_CHANCE: B.CHANCE_FN[0] = None; s.__dict__.setdefault("chance_log", []).append((s.datum.isoformat(), list(B.CHANCE_LOG)))
        # Änderung 153 (Entscheidung BB von Pascal, 7. Dezember 2026). Der Egoist, der seine Partei für diese Wahl verlassen hat, rechnet
        # seine neue Partei auch hier doppelt so stark (parteien.UEBERSCHAETZUNG, bisher nur beim Gehen). Sieht er sie damit über der
        # Hürde, tritt er allein an. Die übrigen Parteien der Liste bleiben zusammen (Ü, ohne neue Verhandlung). Vorbild April 2019,
        # die Neue Rechte trat allein an. Gilt nur für diese eine Wahl (September 2019 trat Bennett wieder mit dem Jüdischen Heim
        # an). Schalter KT_AUS=allein_nach_abgang
        if not nur_alte: s.gegangen_fuer_wahl = {}
        s.listen_hochrechnung = {"+".join(sorted(L)): v for L, v in B.sitze(listen)[1].items()}   # nur Messung
    finally: sys.argv = alt
    if nur_alte: return _nach_alter_pruefung(s, t, listen, form, Valle, V, vorher, sk_alt)
    # Schlüssel für die nächste Wahl. Alte Listen, die gehalten haben, behalten ihren Schlüssel samt Zugeständnissen, neue Listen
    # teilen nach der Stärke beim Abschluss
    sk_neu = {}
    for L in listen:
        if len(L) < 2: continue
        k_ = tuple(sorted(L))
        if k_ in B.SCHL_NEU: sk_neu["+".join(k_)] = dict(B.SCHL_NEU[k_])
        elif fest and "+".join(k_) in sk_alt: sk_neu["+".join(k_)] = dict(sk_alt["+".join(k_)])
        else:
            sk_neu["+".join(k_)] = B.anteil_fair(L)
    s.listen_schluessel_vorher = dict(sk_alt)   # Vorschlag EV, Schlüssel der vorletzten Wahl
    s.listen_schluessel = sk_neu; s.listen_bilanz = list(B.ALT_BILANZ)   # Bilanz nur Messung
    s.listen_grund = {"+".join(sorted(L)): dict(B.GRUND.get(tuple(sorted(L)), {})) for L in listen if len(L) > 1}   # nur Messung
    if getattr(B, "_SPUR_YA", False): s.spur_ya = list(B.SPUR_YA); B.SPUR_YA.clear(); s.spur_gy = list(B.SPUR_GY); B.SPUR_GY.clear()   # v47 2 c, v48 2, nur Messung
    neu = {}
    from . import buendnis   # v338 (Lücke 9) Verzicht gegen Zusage oder Auflösung, klar unter der Hürde und allein
    buendnis.verzicht_oder_aufloesung(s, Valle, listen); s.valle_wahl = dict(Valle)
    listen = listen + [[p] for p in Valle if p not in V]
    # v338 (Lücken 270, 271) Zugeständnisse aus den Gegenangeboten, Spitze, Rotationen, Zusage
    zug = dict(B.ZUGESTAENDNIS); SPITZE.clear()
    s.listen_rotation = [(k, geber, x, art) for (k, x), lst in zug.items() for art, geber in lst if art in ("rot_mp", "rot_spitze")]
    for k, geber, x, art in s.listen_rotation:   # 328 die Abrede ist öffentlich
        if art == "rot_mp" and any(tuple(sorted(L)) == tuple(sorted(k)) for L in listen): s.melde(f"{geber} und {x} vereinbaren den Wechsel im Amt, {geber} zuerst, {x} nach zwei Jahren")
    from . import politiker as _PO0
    for (k, x), lst in zug.items():
        for art, geber in lst:
            if art == "spitze": SPITZE[k] = x
            if art == "zusage":
                cx = _PO0.chef(s, x)
                if cx: s.zusagen = getattr(s, "zusagen", []) + [{"partei": x, "partner": geber, "person": cx["name"], "art": "Ministeramt", "seit": s.datum}]
    neu = _listen_namen(listen, Valle, {})
    from . import themen as TH
    alt = getattr(s, "listen", None) or {L: list(ps) for L, ps in W._START_LISTEN.items()}
    reg = [p for f in (s.regierung.get("koalition") or ()) for p in _V.MITGLIEDER.get(f, [_V.HAUPT[f]])]
    sitzp = [p for p, n in (getattr(s, "sitze_parteien", None) or {}).items() if n] or [p for L, n in s.sitze.items() if n for p in alt.get(L, [L])]
    TH.verdruss_listen(s, alt, neu, getattr(s, "letzte_wahl", None), reg, sitzp, geendet=getattr(s, "listen_geendet", None) or ())
    s.listen_geendet = []
    s.listen_vorvorher = {k: list(v) for k, v in alt.items()}   # Vorschlag EV, Listen der letzten Wahl vor dieser
    s.listen = neu; s.listen_form = {"+".join(sorted(L)): f for L, f in ((k, v) for k, v in form.items())}
    platz = {(k, x): n for (k, x), n in (getattr(s, "listen_platz", {}) or {}).items() if fest and any(sorted(ps) == sorted(k) for ps in neu.values())}
    platz.update(B.PLATZ_EXTRA); s.listen_platz = platz   # v338 (Lücke 51), die zu Wahlkampfbeginn zugesagten Plätze bleiben
    from . import politiker as _PO   # v338 (Lücke 59) Groll aus dem Pokern
    # v338 (Abweichung 59) Groll nur beim Pokern, +15 vom Verhandler gegen den Pokernden und +15 vom Verlierer gegen den
    # Verhandler. Verlierer ist, wer den Platz sonst bekommen hätte, der letzte Politiker des Kopfs auf seinen erwarteten Plätzen (Ü)
    for kopf, x in list(B.POKER_GROLL):
        ck, cx = _PO.chef(s, kopf), _PO.chef(s, x)
        if ck and cx: _PO.groll_person(ck, cx["name"], 15 * _PO.UEBERG[ck["typ"]] * _PO.ANTF[ck["anteil"]])
        n_k = max(1, round(120 * Valle.get(kopf, 0) / 100))
        leute = sorted([q for q in _PO.aktive(s, kopf) if not q.get("chef")], key=lambda q: -_PO.pw(q))
        if ck and len(leute) >= n_k - 1 and n_k >= 2:
            v_ = leute[n_k - 2]
            _PO.groll_person(v_, ck["name"], 15 * _PO.UEBERG[v_["typ"]] * _PO.ANTF[v_["anteil"]])
    # v338 (Lücke 245, Doc Gruppen) jede eigene Gruppe aus einem Milieu, das die Milieus des Partners nicht mag, bekommt Groll gegen die
    # eigene Partei, je Stufe der Abneigung +15. Abneigung wie in block3.summe, Milieus der Partner nach ihren Mitgliedern
    from .politiker import FRAKTION_DER_PARTEI as _FP0
    for ps in neu.values():
        if len(ps) < 2: continue
        for p in ps:
            f = _FP0.get(p); andere = [q for q in ps if q != p]
            if not f: continue
            tot = sum(Valle.get(q, 0.0) for q in andere) or 1.0
            for m, a, w in _PO.gruppen(f):
                r = 0.0
                for q in andere:
                    mix = _PO.mitglieder_milieu(_FP0.get(q)) if _FP0.get(q) else {}
                    r += Valle.get(q, 0.0) / tot * sum(x * A.REL.get(m, {}).get(n, 0.0) for n, x in mix.items())
                if r < 0: _PO.gruppen_groll_plus(s, f, m, a, 15 * (-r))
    from . import gedaechtnis as _GD   # v338 (Lücke 60) gemeinsame Liste +10 zwischen den Fraktionen der Parteien
    from .politiker import FRAKTION_DER_PARTEI as _FP
    for ps in neu.values():
        fs = list(dict.fromkeys(_FP.get(p) for p in ps if _FP.get(p)))
        for a in fs:
            for b in fs:
                if a != b: _GD.aendern(s, a, b, 10)
    W.setze_listen(s.listen)
    getrennt(s, V)
    s.melde("Ereignis Listen: " + ", ".join(n for n, ps in neu.items() if len(ps) > 1) + " (gemeinsame Listen)")
    s.abkommen = None
    ausschluss_7a(s)

P_HETZE = 0.25       # (S) Ü, das Höchstgericht schloss Ben-Ari (April 2019), Marzel und Gopstein (September 2019) aus, ließ aber Marzel 2003, 2015 und April 2019, Ben-Ari 2009 und 2013 und Ben-Gvir seit 2019 jedes Mal zu, etwa 3 von 13 Prüfungen
P_ABLEHNUNG = 0.05   # (S) Ü, Bishara und Tibi 2003, Zoabi 2013 und 2015, Cassif 2019, alle wieder zugelassen
MAESSIGUNG = 0.2   # (S)
P_MAESSIGT = {"Überzeugter": 0.0, "Volkstribun": 0.25, "Egoist": 0.5, "Loyalist": 0.75, "Karrierist": 0.9, "Strippenzieher": 0.9}   # 214, wie oft sich ein Typ mäßigt
TON = {True: (-2, 2), False: (4, -2)}   # 214, gemäßigt oder nicht, Wirkung auf die Beliebtheit im eigenen Milieu und in den fremden
def _fremde(p): return [m for m in W.MIL if m != p.get("milieu") and A.REL.get(p.get("milieu"), {}).get(m, 0) <= 0]
def _ton_wirkung(p, ja):
    """214 Je bekannter einer ist, desto mehr bewegt es."""
    from . import beliebtheit as _BL
    k = float(p.get("bek") or 0) / 100; eigen, fremd = TON[ja]
    if p.get("milieu") in W.MIL: _BL.stoss_milieu(p, p["milieu"], eigen * k)
    for m in _fremde(p): _BL.stoss_milieu(p, m, fremd * k)
def ausschluss_7a(s):
    """160 (BI, von Pascal entschieden). Paragraf 7A Grundgesetz, die Knesset. Vor jeder Knessetwahl, beim Ereignis Listen, wird der
    Ausschluss von Listen und Kandidaten beantragt, wenn ein Grund vorliegt (Hetze zum Rassismus, Ablehnung Israels als jüdischer und
    demokratischer Staat, Unterstützung bewaffneten Kampfs). Am Ende entscheidet das Höchstgericht. Listen lässt es immer wieder zu
    (Ü, seit Kach 1992 hat kein Ausschluss einer Liste gehalten, Balad 2003, 2009, 2019 und 2022). Kandidaten schließt es mit
    P_HETZE oder P_ABLEHNUNG aus. Der Grund kommt aus Position und Anteil, kompromisslos mit Nation und Sicherheit ab 95 (Hetze) oder
    Nation bis −80 (Ablehnung, S). Wer ausgeschlossen ist, tritt bei dieser Wahl nicht an, ein Chef gibt den Vorsitz ab.
    Gilt für alle. Schalter KT_AUS=ausschluss_7a"""
    import os, datetime
    if "ausschluss_7a" in os.environ.get("KT_AUS", ""): return
    from . import politiker as PO
    t = s.termine.get("knesset") or s.datum; rnd = s.zufall
    for L, ps in (getattr(s, "listen", None) or {}).items():
        if any(A.POS.get(x, {}).get("N", 0) <= -70 for x in ps):
            s.melde(f"Wahlausschuss schließt {L} aus, das Höchstgericht lässt die Liste wieder zu")
    for p in list(PO.aktive(s)):
        if not p.get("partei") or p.get("anteil") != "kompromisslos" or "pos" not in p or p.get("amt") in ("Bürgermeister", "Vize-Bürgermeister", "Vorsitz Regionalrat"): continue
        if p["pos"]["N"] >= 95 and p["pos"]["S"] >= 95: grund, q = "Hetze zum Rassismus", P_HETZE
        elif p["pos"]["N"] <= -80: grund, q = "Ablehnung Israels als jüdischer und demokratischer Staat", P_ABLEHNUNG
        else: continue
        # 214 (Pascal, 31. Dezember 2026) Mäßigung ist eine Wahl des Politikers. Mäßigt er sich, sinkt das Risiko auf ein Fünftel, die eigenen
        # Leute nehmen es übel und fremde Milieus sind milder, sonst umgekehrt. Computer nach dem Typ, der Spieler entscheidet für seine Leute.
        # Seine Position ändert sich dadurch nicht. Schalter KT_AUS=maessigung_7a
        if "maessigung_7a" not in os.environ.get("KT_AUS", ""):
            wuerfel = rnd.random(); platz, plaetze = PO.ministerplatz(s, p) if grund.startswith("Hetze") else (0, 0); aussicht = 0 < platz <= plaetze
            if SP.ist(p["partei"]):
                ja = SP.frage_jetzt(p["partei"], "maessigen", "Listen", {"person": p["name"], "risiko": round(100 * q), "risiko_mild": round(100 * q * MAESSIGUNG), "eigen": p.get("milieu"), "fremd": _fremde(p), "platz": platz if plaetze else None, "plaetze": plaetze}, ["maessigen", "nicht"])[0] == "maessigen"
            else:   # wer ein Ministerium in Aussicht hat, hat mehr zu verlieren, außer dem Überzeugten ist ihm das wichtig
                k = P_MAESSIGT.get(p.get("typ"), 0.5); ja = wuerfel < (k + (1 - k) / 2 if aussicht and k else k)
            if ja: q *= MAESSIGUNG
            s.melde(f"{p['name']} ({p['partei']}) " + ("mäßigt vor der Wahl seinen Auftritt" if ja else "bleibt vor der Wahl bei seinem scharfen Ton"))
            _ton_wirkung(p, ja)
        if rnd.random() < q:
            s.melde(f"Höchstgericht schließt {p['name']} ({p['partei']}) von der Wahl aus ({grund})")
            p["sperre_bis"] = (t + datetime.timedelta(days=1)).isoformat(); p["ausschluss_7a"] = p.get("ausschluss_7a", 0) + 1
            p["amt_sperre"] = getattr(s, "wahlen_gezaehlt", 0) + 1   # 214, kein Ministerium bis zur nächsten Wahl
            if p.get("chef"): p["chef"] = False; PO.nachfolge(s, p["partei"], rnd, alt=p)

def ereignis_stimmteilung(s):
    """2 Wochen vor der Wahl nach den letzten Umfragen. Nur zwischen Listen, die die Hürde sicher schaffen."""
    listen = getattr(s, "listen", None) or {L: list(ps) for L, ps in W._START_LISTEN.items()}   # v338 (Lücke 83) auch vor der Startwahl
    V = {p: v for p, v in partei_anteile(s).items() if v >= 0.3 or SP.ist(p)}; einstellen(s, V)
    # v338 (Abweichung 44) nach den letzten Umfragen. Die Parteien einer Liste werden mit dem Verhältnis aus Umfrage und echtem
    # Listenwert gestreckt (Ü, die Umfrage misst Listen, nicht Parteien)
    um = getattr(s, "umfrage_anteile", None) or {}
    for L, ps in listen.items():
        echt = sum(V.get(p, 0.0) for p in ps)
        if L in um and echt > 0:
            k = um[L] * 100 * (1 - W.ANDERE_ANTEIL) / echt
            for p in ps:
                if p in V: V[p] *= k
    if SP.MENSCHEN:
        from .aktionen import listen as _AL; paare = _AL.stimmteilung(s, B, [list(ps) for ps in listen.values() if all(p in V for p in ps)], listen)
    else: paare = B.stimmteilung([list(ps) for ps in listen.values() if all(p in V for p in ps)])
    name = {tuple(ps): n for n, ps in listen.items()}
    s.abkommen = [(name.get(tuple(A_)), name.get(tuple(B_))) for A_, B_ in paare if tuple(A_) in name and tuple(B_) in name]
    # Änderung 144 (Entscheidung AP von Pascal, 7. Dezember 2026): vor der Startwahl 2015 sind die echten Abkommen Startdaten wie die
    # Listen. Computerparteien schließen sie beim Ereignis so ab, eine Partei des Spielers kann abweichen (ihr Paar bleibt dann frei,
    # sie entscheidet selbst). Schalter KT_AUS=abkommen_start
    import os as _os
    if getattr(s, "wahlen_gezaehlt", 0) < 1 and "abkommen_start" not in _os.environ.get("KT_AUS", ""):
        eigen = [ab for ab in s.abkommen if any(SP.ist(p) for x in ab for p in listen[x])]; belegt = {x for ab in eigen for x in ab}
        fest = [(a, b) for a, b in W.ABKOMMEN if a in listen and b in listen and not any(SP.ist(p) for p in listen[a] + listen[b]) and a not in belegt and b not in belegt]
        s.abkommen = fest + eigen
    if s.abkommen: s.melde("Stimmteilungsabkommen: " + ", ".join(f"{a} und {b}" for a, b in s.abkommen))

SPITZE = {}   # v338 (Lücke 270) Liste (sortiert) -> Partei, die die Spitze bekommt

def _fraktion_fuer(ps, V):
    from . import regierung as _Rg
    with _Rg.mit_regeln(_Rg.BED_ZWEI): return __fraktion_fuer(ps, V)   # 242 c
def __fraktion_fuer(ps, V):
    """v337 (50) Fraktion zu einer Liste. Gleiche Mitglieder wie eine bestehende Fraktion, dann diese, sonst eine neue."""
    menge = set(ps)
    for p in ps:
        if p not in A.D["CHEFS"]: A.D["CHEFS"][p] = dict(B.CH.get(p) or {"typ": "Loyalist", "anteil": "prinzipientreu", "nachtragend": "normal", "name": p})
    for f in _V.F:
        if set(_V.MITGLIEDER.get(f, [_V.HAUPT[f]])) == menge:
            if f not in _V.RANG: _V.WR[f] = A.wunschressorts(_V.HAUPT[f]); _V.RANG[f] = sorted(A.RESSORTS, key=lambda r: -_V.WR[f][1][r])   # 343 Spielstände aus 1.2
            return f
    kopf = SPITZE.get(tuple(sorted(ps))) or max(ps, key=lambda p: V.get(p, 0))   # v338 (Lücke 270) Spitze aus dem Gegenangebot
    f = "+".join(sorted(ps, key=lambda p: -V.get(p, 0)))
    if f in _V.F: return f
    tot = sum(V.get(p, 0) for p in ps) or 1
    mix = {m: 0.0 for m in A.MIL}
    for p in ps:
        wz = A.WZ.get(B.WZK.get(p) or p) or {}
        for m, x in wz.items(): mix[m] += V.get(p, 0) / tot * x
    A.WZ[f] = mix
    A.FRAKTIONEN[f] = (kopf, 0, f); _V.FRAKTIONEN[f] = (kopf, 0, f)
    _V.F.append(f); _V.SITZE[f] = 0; _V.HAUPT[f] = kopf; _V.CH[f] = A.D["CHEFS"].get(kopf) or B.CH.get(kopf)
    _V.MITGLIEDER[f] = list(ps)
    for x in _V.F:
        _V.BW[(f, x)] = _V.bw(f, x); _V.BW[(x, f)] = _V.bw(x, f)
        _V.LAGER[(f, x)] = A.lagerwert(f, x) >= 0; _V.LAGER[(x, f)] = A.lagerwert(x, f) >= 0
    _V.lager_neu()   # 207
    A.wr_leeren(); _V.WR[f] = A.wunschressorts(kopf); _V.RANG[f] = sorted(A.RESSORTS, key=lambda r: -_V.WR[f][1][r])
    _V.PRIO[f] = A.prioritaeten(kopf); _V.BED[f] = _V.bedingung(f); _V.BEDS[f] = _V.bedingungen(f)
    return f

def sitze_in_liste(s, ps, n, V=None):
    """480 Sitze einer Liste auf ihre Parteien nach dem Listenschlüssel, für Wahl und Umfrage dieselbe Rechnung. Ohne Schlüssel nach der Stärke
    beim Abschluss, sonst nach V. None, wenn es keins davon gibt."""
    V_ab = getattr(s, "listen_staerke", None) or {}
    Vk = V_ab if all(p in V_ab for p in ps) and len(ps) > 1 else V
    sk_ = (getattr(s, "listen_schluessel", None) or {}).get("+".join(sorted(ps)))
    if sk_ and all(p in sk_ for p in ps): Vk = sk_   # alte Liste mit dem Schlüssel der letzten Wahl
    if Vk is None: return None
    tot = sum(Vk.get(p, 0) for p in ps) or 1
    roh = {p: n * Vk.get(p, 0) / tot for p in ps}
    fest = {p: int(x) for p, x in roh.items()}
    for p in sorted(roh, key=lambda p: -(roh[p] - fest[p]))[: n - sum(fest.values())]: fest[p] += 1
    if len(ps) > 1 and n >= 2 * len(ps):   # 200 (Pascal) wenigstens einen Platz bekommt jeder, sonst wäre er nur ein Bonus für die anderen
        for p in ps:
            if fest[p] < 1: k = max(fest, key=fest.get); fest[k] -= 1; fest[p] = 1
    # v338 (Lücke 51) Listenschlüssel, ein im Gegenangebot zugesagter Platz geht vom Kopf der Liste an den Partner
    kopf_l = max(ps, key=lambda p: (V or Vk).get(p, 0)) if ps else None
    for (k, x), extra in (getattr(s, "listen_platz", {}) or {}).items():
        if set(k) == set(ps) and x in fest and kopf_l and fest.get(kopf_l, 0) > extra: fest[x] += extra; fest[kopf_l] -= extra
    return fest

def sitze_an_fraktionen(s, sitze_listen):
    """v337 (50) Nach jeder Wahl bilden die neuen Listen die Fraktionen. Eine Liste ist eine Fraktion.
    Sitze je Partei nach Stimmenanteil innerhalb der Liste (größter Rest) für Abspaltungen und Politiker."""
    from .politiker import FRAKTION_DER_PARTEI
    V = partei_anteile(s)
    # v338 (Abweichung 51, Doc Listenschlüssel nach Stärke) Plätze nach der erwarteten Stärke beim Abschluss (eigene Umfrage beim
    # Ereignis Listen), ohne sie nach den Anteilen am Wahltag
    je_partei = {}; aus = {}
    for L, n in sitze_listen.items():
        ps = s.listen.get(L, [L])
        fest = sitze_in_liste(s, ps, n, V)
        je_partei.update(fest)
        if not n: continue
        form = (getattr(s, "listen_form", None) or {}).get("+".join(sorted(ps)), True)
        if len(ps) > 1 and form is False:
            # v338 (Lücke 29) Liste ohne Fraktion, gleich nach der Wahl getrennte Fraktionen wie vereinbart
            for p in ps:
                if not fest.get(p): continue
                fp = _fraktion_fuer([p], V); name = p if p not in s.listen else f"{p} (Fraktion)"
                FRAKTION_DER_LISTE[name] = fp; aus[name] = aus.get(name, 0) + fest[p]; FRAKTION_DER_PARTEI[p] = fp
            continue
        f = _fraktion_fuer(ps, V)
        name = next((x for x, g in FRAKTION_DER_LISTE.items() if g == f), None) or L
        if name != L: FRAKTION_DER_LISTE[L] = f
        FRAKTION_DER_LISTE[L] = f
        aus[L] = aus.get(L, 0) + n
        for p in ps: FRAKTION_DER_PARTEI[p] = f
    for L in list(FRAKTION_DER_LISTE):
        if L not in aus: aus[L] = 0
    for f in _V.F: _V.SITZE[f] = 0
    s.sitze_parteien = je_partei
    return aus


def trennung(s):
    """v338 (Lücke 29, Doc Trennung) Liste mit Fraktion. Eine Partei tritt aus, wenn ihr Chef ab Groll 60 gegen den Chef der
    Fraktion hegt. Ihre Sitze bilden eine eigene Fraktion, sie geht in die Opposition (Ü). Gedächtnis −20 bei beiden.
    v338 (Abweichung 29) dazu über die Fraktionszufriedenheit und für eine Koalition, die der Partner blockiert."""
    from . import politiker as PO, gedaechtnis
    from .politiker import FRAKTION_DER_PARTEI
    sp = getattr(s, "sitze_parteien", None) or {}
    for L, f in list(FRAKTION_DER_LISTE.items()):
        ps = _V.MITGLIEDER.get(f) or []
        if len(ps) < 2 or not s.sitze.get(L): continue
        kopf = _V.HAUPT[f]; ck = PO.chef(s, kopf)
        if not ck: continue
        for p in ps:
            if p == kopf or not sp.get(p) or SP.ist(p): continue   # der Spieler verlässt die Fraktion selbst (Aktion fraktion_verlassen)
            c = PO.chef(s, p)
            if not c: continue
            # v338 (Abweichung 29) oder über die Zufriedenheit mit der Fraktion, Stufe 4 ist der Austritt
            from .koalition import stufe as _stufe
            fz = getattr(s, "frak_zufrieden", {}).get((f, p), 60.0)
            # oder wenn das Mitglied in eine Koalition will, die der Partner blockiert (Koalitionssperre, Groll ab 60 gegen den Chef
            # des Regierungschefs), und ihm die Koalition mehr bringt als das Bündnis (Ü Amt +20 mal Ämtergewicht gegen sichere
            # Plätze +10 plus Beziehungswert durch 10), Vorbild Gantz 2020
            koal = s.regierung.get("koalition") or ()
            will = False
            if koal and f not in koal and not s.regierung.get("uebergang"):
                ckk = PO.chef(s, _V.HAUPT.get(koal[0]))
                from .kommunal import bw as _bw
                if ckk and ck["groll_person"].get(ckk["name"], 0.0) >= 60 and c["groll_person"].get(ckk["name"], 0.0) < 60 \
                        and _bw(p, _V.HAUPT[koal[0]]) >= 0 and 20 * PO.ag_amt(c["typ"]) > 10 + _bw(p, kopf) / 10:
                    will = True
            if c["groll_person"].get(ck["name"], 0.0) < 60 and _stufe(fz, c["typ"]) < 4 and not will: continue
            if fraktion_verlassen(s, p, L, f, sp, will): return

def liste_fest_zur_wahl(s):
    """501. Ab Beginn des Wahlkampfs, 14 Wochen vor der Wahl, verlässt niemand mehr eine gemeinsame Liste."""
    t = s.termine.get("knesset")
    return bool(t) and 0 <= (t - s.datum).days <= 98

def _auf_liste(s, p): return next((n for n, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if p in ps and len(ps) > 1), None)

def trennung_folgen(s, p, L):
    """517 Was ein Bruch der Liste L für p bringt, für die Warnung vor dem Klick. Verdruss je Milieu wie themen.verdruss_listen, die
    stärksten drei, dazu die Sitze allein nach der letzten Umfrage. Ohne Wirkung auf die Rechnung."""
    from . import themen as TH, wahl as WA
    ma = TH.milieu_anteile(); idx = {q: i for i, q in enumerate(W.PARTEIEN)}
    ms = sorted(((m, min(100.0 - s.verdruss[m], 30 * sum(float(ma[m][idx[q]]) for q in L if q in idx))) for m in W.MIL), key=lambda x: -x[1])
    an = dict(getattr(s, "umfrage_anteile", None) or {}); ups = getattr(s, "umfrage_partei_sitze", None) or {}; allein = None
    K = next((k for k in an if p in k.split("+")), None)
    if K:
        ps = K.split("+"); t = sum(ups.get(q, 0.0) for q in ps); x = an.pop(K)
        for q in ps: an[q] = x * (ups.get(q, 0.0) / t if t else 1 / len(ps))
        try: allein = int(round(WA.knessetwahl({k: float(v) for k, v in an.items()}, W.ANDERE_ANTEIL, []).get(p, 0)))
        except Exception: allein = None
    return {"milieus": [[m, int(round(v))] for m, v in ms[:3] if round(v) > 0], "allein": allein}
def von_der_liste(s, raus):
    """501. Wer die Fraktion verlässt, ist auch von der gemeinsamen Liste. Die Wähler nehmen den Bruch übel wie beim Ereignis Listen."""
    alt = {n: list(ps) for n, ps in (getattr(s, "listen", None) or W._START_LISTEN).items()}
    neu = {}; form = dict(getattr(s, "listen_form", None) or {}); sk = dict(getattr(s, "listen_schluessel", None) or {}); platz = dict(getattr(s, "listen_platz", {}) or {})
    for n, ps in alt.items():
        weg = [p for p in ps if p in raus]
        if not weg or len(ps) < 2: neu[n] = ps; continue
        rest = [p for p in ps if p not in raus]; k = "+".join(sorted(ps)); fo = form.pop(k, True); v = sk.pop(k, None)
        for key in [key for key in platz if sorted(key[0]) == sorted(ps)]: del platz[key]
        if len(rest) > 1:
            neu["+".join(rest) if "+" in n else n] = rest; k2 = "+".join(sorted(rest)); form[k2] = fo
            if v and all(x in v for x in rest): t = sum(v[x] for x in rest) or 1.0; sk[k2] = {x: v[x] / t for x in rest}
        elif rest: neu[rest[0]] = rest
        for p in weg: neu[p] = [p]
    if neu == alt: return
    from . import themen as TH
    TH.verdruss_listen(s, alt, neu, None, [], [], enttaeuschung=False)
    s.listen = neu; s.listen_form = form; s.listen_schluessel = sk; s.listen_platz = platz; s.listen_neu = True
    W.setze_listen(s.listen)
    from . import wahlkampf as WK
    if getattr(s, "wk", None): WK.listen_abgleichen(s, s.listen)

def fraktion_aufloesen(s, f):
    """504. Wer die Fraktion führt, löst sie samt gemeinsamer Liste auf."""
    L = next((L for L, g in FRAKTION_DER_LISTE.items() if g == f and s.sitze.get(L)), None)
    kopf = _V.HAUPT[f]; andere = [q for q in (_V.MITGLIEDER.get(f) or []) if q != kopf]
    s.melde(f"{kopf} löst die gemeinsame Fraktion {f} auf")
    for q in andere:
        sp = getattr(s, "sitze_parteien", None) or {}
        if not (L and sp.get(q) and fraktion_verlassen(s, q, L, f, sp, aufloesen=True)): _V.MITGLIEDER[f] = [x for x in _V.MITGLIEDER[f] if x != q]
    von_der_liste(s, andere)

def fraktion_verlassen(s, p, L, f, sp, will=False, opposition=False, aufloesen=False):
    """Eine Partei verlässt die gemeinsame Fraktion f der Liste L und bildet eine eigene, für Computer und Spieler."""
    from . import politiker as PO, gedaechtnis
    if _auf_liste(s, p) and liste_fest_zur_wahl(s): return False   # 501
    ps = _V.MITGLIEDER.get(f) or []; ck = PO.chef(s, _V.HAUPT[f]); c = PO.chef(s, p)
    n = min(int(round(sp[p])), s.sitze[L] - 1)
    if n <= 0: return False
    V = partei_anteile(s); fp = _fraktion_fuer([p], V); name = p if p not in (s.listen or {}) else f"{p} (Fraktion)"
    s.sitze[L] -= n; s.sitze[name] = s.sitze.get(name, 0) + n; FRAKTION_DER_LISTE[name] = fp; FRAKTION_DER_PARTEI[p] = fp
    _V.MITGLIEDER[f] = [x for x in ps if x != p]
    for q in PO.aktive(s, p): q["fraktion"] = fp
    gedaechtnis.aendern(s, fp, f, -20); gedaechtnis.aendern(s, f, fp, -20)
    if aufloesen: pass
    elif opposition: s.melde(f"{p} kündigt die gemeinsame Fraktion {f} und geht in die Opposition")   # 472
    else: s.melde(f"{p} verlässt die Fraktion {f} (Groll {(c['groll_person'].get(ck['name'], 0) if c and ck else 0):.0f})")
    if will: s.nachverhandeln = True; s.melde(f"{p} will in die Regierung, Nachverhandlung")
    from .regierung import setze_sitze
    setze_sitze(s.sitze)
    if not aufloesen: von_der_liste(s, [p])   # 501
    return True
