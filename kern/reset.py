"""Startzustand aller Module merken und für jedes neue Spiel wiederherstellen. Die übernommenen Rechnungen halten Zustand
in Modulvariablen, ohne das liefen mehrere Spiele in einem Prozess ineinander."""
import copy, sys
import numpy as np
_SNAP = None

def _ziele():
    from . import waehler as W, modell as MM, regierung as R, politiker as P
    A = sys.modules["abgeleitet"]; V = R._V
    d = {("W", k): getattr(W, k) for k in ("PARTEIEN", "LISTEN", "LN", "PARTEI_ASC")}
    d.update({("W", "M.D"): W.M.D, ("MM", "WBET"): MM.WBET})
    d.update({("MM", k): getattr(MM, k) for k in ("KANDIDATEN", "ZIELMILIEUS", "HAUPTZIEL", "KURZ", "NEUE_PARTEIEN", "KLIENTEL", "LISTEN_MILIEU")})
    d.update({("A", k): getattr(A, k) for k in ("G", "WZ", "FRAKTIONEN")})
    d.update({("A", "D"): A.D})
    d.update({("V", k): getattr(V, k) for k in ("F", "FRAKTIONEN", "SITZE", "HAUPT", "CH", "BW", "LAGER", "WR", "RANG", "PRIO", "BED", "BEDS")})
    d.update({("R", "FRAKTION_DER_LISTE"): R.FRAKTION_DER_LISTE, ("P", "FRAKTION_DER_PARTEI"): P.FRAKTION_DER_PARTEI})
    from . import land as LD
    d.update({("W", "ASC_VERSATZ"): W.ASC_VERSATZ, ("W", "ASC_ZIEL"): W.ASC_ZIEL, ("W", "WIRK"): W.WIRK, ("W", "ASC_START"): W.ASC_START, ("W", "START_VERSATZ"): W.START_VERSATZ, ("W", "CHEF_AKTUELL"): W.CHEF_AKTUELL, ("W", "CHEF_BEIM_START"): W.CHEF_BEIM_START, ("W", "SICHT"): W.SICHT, ("W", "WAHLKAMPF"): W.WAHLKAMPF, ("MM", "MOB_WK"): MM.MOB_WK, ("MM", "CHEF_STATT"): MM.CHEF_STATT,
              ("V", "KANDIDAT"): V.KANDIDAT, ("LD", "PROFIL"): LD.PROFIL, ("MM", "MOB"): MM.MOB})   # v337
    return d

def _setze(ziel, quelle):
    if isinstance(ziel, dict):
        # verschachtelte Tabellen an Ort und Stelle ersetzen, weil andere Module Verweise darauf halten (etwa ST = D["ST"])
        for k in list(ziel):
            if k not in quelle: del ziel[k]
        for k, v in quelle.items():
            if k in ziel and isinstance(ziel[k], dict) and isinstance(v, dict): _setze(ziel[k], v)
            elif k in ziel and isinstance(ziel[k], list) and isinstance(v, list): ziel[k][:] = copy.deepcopy(v)
            else: ziel[k] = copy.deepcopy(v)
    elif isinstance(ziel, list): ziel[:] = copy.deepcopy(quelle)
    elif isinstance(ziel, set): ziel.clear(); ziel.update(quelle)

def merken():
    global _SNAP
    from . import waehler as W, modell as MM
    _SNAP = ({k: copy.deepcopy(v) for k, v in _ziele().items()},
             dict(VG=W.VG.copy(), PAARE=list(W.PAARE), P_LISTE=MM.P_LISTE.copy(), FL={k: v.copy() for k, v in MM.BIND_FL.items()},
                  WZK=dict(sys.modules["block3"].WZK) if "block3" in sys.modules else None))

def zuruecksetzen():
    sys.modules["abgeleitet"].wr_leeren()
    if _SNAP is None: merken(); return
    from . import waehler as W, modell as MM, regierung as R
    for k, v in _ziele().items(): _setze(v, _SNAP[0][k])
    W.VG = _SNAP[1]["VG"].copy(); W.PAARE = list(_SNAP[1]["PAARE"])
    MM.BIND_FL.clear(); MM.BIND_FL.update({k: v.copy() for k, v in _SNAP[1]["FL"].items()})
    MM.P_LISTE = _SNAP[1]["P_LISTE"].copy(); W.P_LISTE = MM.P_LISTE
    W.ASC_AKTUELL = None; W.ZUSATZ = None; W.ZUSATZ_ALT = None
    for a in "WRFN": W.P.pop("imp_" + a, None)
    W.P["imp_S"] = 2.0   # v337 Startwert der Wichtigkeit
    W.setze_listen({L: list(ps) for L, ps in W._START_LISTEN.items()}); W.ASC_AKTUELL = None
    R._V._MARKS = None; R._V._ANG.clear(); R._V._MIN.clear(); R._V.TAUSCH.clear()
    from . import sitze as SZ; SZ.HUERDE = 0.0325                     # v338 Sperrklausel
    from . import buendnis; buendnis.RUHEND.clear(); W.AUS_PARTEIEN.clear()   # Folgeauftrag zu v60, Punkt 3
    W.NEU_REST.clear(); W.NEU_DRANG.clear(); W.NEU_START_GESETZT[0] = False; MM.THEMA_WAEHLER.clear(); MM.BEL_OFF.clear()   # Neuheitsbonus und Themenwähler (8. Dezember 2026)
    W._WN.NACHWAHL.clear(); W._WN.LEUTE.clear(); W._WN.SITZE.clear()
    W.BINDUNG_SCHNELL.clear(); W._ZIEL0.clear(); W._ZIEL0_FERTIG[0] = False; MM.RAT.clear(); MM.RAT.update({"Shas", "UTJ", "Yachad"} | ({"Ra'am"} if MM.RAAM_RAT else set()))
    if "block3" in sys.modules:
        sys.modules["block3"].HUERDE = 3.25
        # Berichtigung (8. Dezember 2026). Die Zuordnung Partei zu Wählermischung blieb über das Spielende hinaus stehen, die
        # Mischungen selbst werden zurückgesetzt. Im zweiten Spiel eines Prozesses stürzte das Ereignis Listen ab, sobald eine
        # neue Partei gleichen Namens vor ihrer ersten Wahl verhandelte (tests/test_groll_quelle.py, Partei Barak)
        if _SNAP[1].get("WZK") is not None: sys.modules["block3"].WZK.clear(); sys.modules["block3"].WZK.update(_SNAP[1]["WZK"])
    sys.modules["abgeleitet"].HALTUNG_DYN.clear(); sys.modules["abgeleitet"].SPIELER_ZIEL.clear(); sys.modules["abgeleitet"].DECKEL.clear(); sys.modules["abgeleitet"].SPERR_ROT = set()
