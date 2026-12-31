"""Block J, Haltung neuer Parteien, Position aus den Haltungen und Programmwechsel über die Zielmilieus (Doc v336,
Haltung neuer Parteien, Gründung und Position einer Partei, Parteitypen Zeile Wachsen).
Ü: das Streitgesetz einer Abspaltung ist das Kerninteresse mit dem größten Unterschied zwischen Flügel und Mutter."""
import sys, os
from . import waehler as W, modell as MM, spieler as SP
from .reihenfolge import gemischt

def _A(): return sys.modules["abgeleitet"]
class _POL:
    def __getattr__(self, k):
        from . import politiker as _p; return getattr(_p, k)
_PO_ = _POL()

# 367 (FCM, von Pascal entschieden, Standard, Messschalter KT_AUS=ki_konsens, Anteil S). Ein Kerninteresse, zu dem mindestens drei Viertel aller übrigen
# Parteien dieselbe Haltung haben (Doc, Wohnungsbau und Zuweisungen, „fast alle sind dafür“), übernimmt eine neue Partei, bevor die
# Randachse sie auf o setzt. Sonst lag jede neue Partei bei den Kerninteressen der Peripherie und der Traditionellen hinter allen alten
KI_KONSENS = "ki_konsens" not in (os.environ.get("KT_AUS") or "").split(",")   # FCM, Pascal 18. Dezember 2026, Standard
KONSENS_ANTEIL = float(os.environ.get("KT_KONSENS_ANTEIL") or 0.75)
def _konsens(A, g, p):
    w = [v for q, v in A.KI[g].items() if q != p and q != "__probe__"]
    for h in (1, -1):
        if w and sum(1 for v in w if v == h) >= KONSENS_ANTEIL * len(w): return h
    return None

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
            elif KI_KONSENS and _konsens(A, g, p) is not None: h = _konsens(A, g, p)   # 367 (Vorschlag FCM)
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

def position_aus_haltung(p, g, neue_option, alte_option=None):
    """Legt eine Partei eine abweichende Haltung fest, verschiebt sich ihre Position um die Änderung des nach der Spanne
    gewichteten Mittels ihrer Haltungen auf dieser Achse."""
    A = _A()
    for a, e in A.G[g]["achsen"].items():
        if e["betrag"]: continue
        werte = [o[1] for o in e["opts"]]; spanne = max(werte) - min(werte)
        alt = min(werte, key=lambda v: abs(v - A.POS[p][a])) if alte_option is None else e["opts"][alte_option][1]
        neu = e["opts"][neue_option][1]
        gesamt = sum(max(o[1] for o in x["achsen"][a]["opts"]) - min(o[1] for o in x["achsen"][a]["opts"])
                     for x in A.G.values() if a in x["achsen"] and not x["achsen"][a]["betrag"]) or spanne
        A.POS[p][a] = max(-100.0, min(100.0, A.POS[p][a] + (neu - alt) * spanne / gesamt))
    A.wr_leeren()

import os as _os_dbg
PLATZ = {"Klientel": 2, "Programm": 2, "Protest": 4, "Personen": 4, "Brücke": 4}

def programmwechsel(s, nur=None, nach_chefwechsel=False):
    """Druck der Mitglieder auf die Zielmilieus, vor jeder Knessetwahl (beim Ereignis Listen). Ein Milieu, das kein
    Zielmilieu ist und mehr Mitglieder hat als das schwächste, kommt dazu, wenn Platz ist und es zu keinem Zielmilieu
    bei −1 oder −2 steht. Sonst ersetzt es das schwächste, außer der Chef ist ein Überzeugter. Wer verliert, +15 Groll."""
    A = _A()
    from .politiker import chef
    from .regierung import _V
    from .politiker import FRAKTION_DER_PARTEI
    # v338 (Befund 113, Entscheidung vom 4. Dezember 2026) der regelmäßige Druck der Mitglieder läuft über das Konto in richtung().
    # Hier bleiben nur Fusion und Chefwechsel, der schnelle Tausch nach einem Chefwechsel nur bei jungen Parteien und Personenparteien
    if nur is None: return
    for p, f in getattr(s, "fin", {}).items():
        if nur is not None and p != nur: continue   # v338 (Lücke 147) auch gleich nach einer Fusion und nach jedem Chefwechsel
        if nach_chefwechsel and not (_jung(s, p) or _A().TYP.get(p) == "Personen"): continue
        if PERSONEN_CHEF and _A().TYP.get(p) == "Personen": continue   # 315, in der Personenpartei entscheidet der Chef (richtung)
        mit = f.get("mitglieder") or {}
        ziel = list(MM.ZIELMILIEUS.get(p) or [])
        if not ziel or not mit: continue
        # v338 (Befund 108, Entscheidung vom 4. Dezember 2026) ein Zielmilieu, in dem die Partei die stärkste Liste ist, wird nie aufgegeben,
        # ein neues kommt dort nur dazu, wenn im Typ Platz ist
        Lp = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if p in ps), p)
        wmil = getattr(s, "wahl_milieu", None) or {}
        def _stark(m): return bool(wmil) and wmil.get(Lp, {}).get(m, 0.0) > 0 and wmil.get(Lp, {}).get(m, 0.0) >= max(d.get(m, 0.0) for d in wmil.values())
        tauschbar = [m for m in ziel if not _stark(m) and not _gesperrt(s, p, m) and m != _kern(p, ziel, mit)]
        schwach = min(tauschbar or ziel, key=lambda m: mit.get(m, 0.0))
        kand = [m for m in mit if m not in ziel and mit[m] > mit.get(schwach, 0.0) and not _gesperrt(s, p, m)
                and all(A.REL[m].get(z, 0) > -1 for z in ziel)]
        ch0 = chef(s, p)
        if nach_chefwechsel and ch0 and ch0["typ"] in ("Egoist", "Volkstribun", "Karrierist"):
            # gleich nach einem Chefwechsel tauschen diese Typen schon, wenn das Milieu mehr Wähler der Partei hat als das schwächste
            L = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if p in ps), p)
            wm = (getattr(s, "wahl_milieu", None) or {}).get(L, {})
            kand += [m for m in wm if m not in ziel and m not in kand and wm[m] > wm.get(schwach, 0.0) and all(A.REL[m].get(z, 0) > -1 for z in ziel)]
        if NUR_MEHR_MITGLIEDER and len(ziel) >= PLATZ.get(A.TYP.get(p, "Programm"), 2): kand = [x for x in kand if mit.get(x, 0.0) > mit.get(schwach, 0.0)]   # 519
        if not kand: continue
        m = max(kand, key=lambda x: mit.get(x, 0.0))
        ch = chef(s, p); typ = A.TYP.get(p, "Programm")
        fr = FRAKTION_DER_PARTEI.get(p)
        if SP.ist(p): _ziel_frage(s, p, m, None if len(ziel) < PLATZ.get(typ, 2) else (schwach if tauschbar else None), "Chefwechsel" if nach_chefwechsel else "Fusion"); continue
        if len(ziel) < PLATZ.get(typ, 2): ziel.append(m)
        elif ch and ch["typ"] == "Überzeugter": continue
        elif not tauschbar: continue
        else:
            ziel[ziel.index(schwach)] = m
            if fr:
                for a in ("prag", "prinz", "kompr"):
                    _PO_.gruppen_groll_plus(s, fr, schwach, a, 15)   # v338 (Lücke 249)
        if fr:
            for a in ("prag", "prinz", "kompr"):
                if m not in ziel: _PO_.gruppen_groll_plus(s, fr, m, a, 15)   # v338 (Lücke 249)
        MM.ZIELMILIEUS[p] = ziel; A.D["ZIEL"][p] = list(ziel)
        _sperren(s, p, m, schwach if schwach not in ziel else None); _ANS().ziel_wechsel(s, p, [m], [schwach] if schwach not in ziel else [])
        s.melde(f"{p} nimmt {m} als Zielmilieu auf" + (f" und gibt {schwach} auf" if schwach not in ziel else ""))


def _ziel_frage(s, p, neu_m, weg, anlass):
    """Der Spieler bekommt den Druck der Mitglieder als Entscheidung mit denselben Folgen (Doc Parteitypen, Zeile Wachsen)."""
    SP.frage_spaeter(s, p, "zielmilieu", "Parteizentrale", {"neu": neu_m, "weg": weg, "anlass": anlass}, ["aufnehmen", "ablehnen"], standard="ablehnen",
                     wochen=4, schluessel="zielmilieu", intern={"neu": neu_m, "weg": weg})

def ziel_wechseln(s, p, m, weg):
    """Ein neues Zielmilieu aufnehmen und, wo kein Platz ist, eines aufgeben. Die Gruppen des aufgegebenen bekommen Groll."""
    A = _A(); from . import politiker as PO
    ziel = list(MM.ZIELMILIEUS.get(p) or []); neu = [x if x != weg else m for x in ziel] if weg else ziel + [m]
    fr = PO.FRAKTION_DER_PARTEI.get(p)
    if fr and weg:
        for a in ("prag", "prinz", "kompr"): PO.gruppen_groll_plus(s, fr, weg, a, 15)
    MM.ZIELMILIEUS[p] = neu; A.D["ZIEL"][p] = list(neu); _sperren(s, p, m, weg); _ANS().ziel_wechsel(s, p, [m], [weg])
    for x in list(getattr(s, "ziel_konto", {})):
        if x[0] == p: s.ziel_konto[x] = 0.0

def ziele_grund(p, ziel, neu=None, chef_m=None):
    """451 Warum der Spieler diese Zielmilieus nicht wählen kann, sonst None. Obergrenze nach dem Typ, verfeindete gehen nicht zusammen, bei der
    Personenpartei gehört das Milieu des Chefs dazu. neu nennt die dazukommenden, sonst werden alle Paare geprüft."""
    A = _A(); typ = p if p in PLATZ else A.TYP.get(p, "Programm")
    if any(m not in W.MIL for m in ziel) or len(set(ziel)) != len(ziel): return "ziele_ungueltig"
    if not 1 <= len(ziel) <= PLATZ.get(typ, 2): return "ziele_anzahl"
    if typ == "Personen" and chef_m in W.MIL and chef_m not in ziel: return "ziele_chef"
    if any((A.REL[a].get(b, 0) or 0) < 0 for a in (ziel if neu is None else neu) for b in ziel if a != b): return "ziele_verfeindet"
    if typ == "Brücke": return bruecke(ziel, lambda a, b: A.REL[a].get(b, 0))
def ziele_setzen(s, p, ziel):
    """451 Der Spieler legt seine Zielmilieus selbst fest, Folgen wie beim Druck der Mitglieder."""
    A = _A(); from . import politiker as PO
    alt = list(MM.ZIELMILIEUS.get(p) or []); neu = [m for m in ziel if m not in alt]; weg = [m for m in alt if m not in ziel]; fr = PO.FRAKTION_DER_PARTEI.get(p)
    for m in weg:
        if fr:
            for a in ("prag", "prinz", "kompr"): PO.gruppen_groll_plus(s, fr, m, a, 15)
    z = [m for m in alt if m in ziel] + neu; MM.ZIELMILIEUS[p] = z; A.D["ZIEL"][p] = list(z)
    for m in neu + weg: _sperren(s, p, m, None)
    for x in list(getattr(s, "ziel_konto", {})):
        if x[0] == p: s.ziel_konto[x] = 0.0
    _ANS().ziel_wechsel(s, p, neu, weg)   # 69
    ziele_melden(s, p, neu, weg)
HAUPT_GROLL = 15
def haupt_setzen(s, p, m, alt=None):
    """Hauptmilieu wechseln, dieselben Folgen wie bei jedem Zielmilieu. Groll im bisherigen, danach 8 Jahre gesperrt."""
    from . import politiker as PO
    fr = PO.FRAKTION_DER_PARTEI.get(p); MM.HAUPTZIEL[p] = m
    if fr and alt and alt != m:
        for a in ("prag", "prinz", "kompr"): PO.gruppen_groll_plus(s, fr, alt, a, HAUPT_GROLL)
    _sperren(s, p, "haupt", None)
def ziele_melden(s, p, neu, weg):
    neu, weg = list(neu), list(weg)
    while neu or weg:
        a, b = (neu.pop(0) if neu else None), (weg.pop(0) if weg else None)
        s.melde(f"{p} nimmt {a} als Zielmilieu auf" + (f" und gibt {b} auf" if b else "") if a else f"{p} gibt {b} als Zielmilieu auf")

RICHTUNG_ZUSTIMMUNG = "richtung_zustimmung" not in (os.environ.get("KT_AUS") or "").split(",")   # 334 Standard seit Folgeauftrag zu v44 (FBL), Messschalter KT_AUS=richtung_zustimmung
def _chef_mehrheit(s, p, f, ch, m, pol, wunsch, ziel):
    """Nachtrag 1 zu v43, Punkt 1. Mehrheit der Mitglieder für den Chef gegen den stärksten Politiker der Gegenseite, ohne Zufall."""
    from . import beliebtheit as _BLr, politiker as PO
    gegner = [r for r in pol if r is not ch and ((wunsch.get(r["name"]) not in (None, m)) or (r["name"] not in wunsch and r["milieu"] in ziel))]
    if not gegner: return PO._TR.anteil(s, p) > 0.5
    grs = PO.gruppen(f)
    if not grs: return PO._TR.anteil(s, p) > 0.5
    bil = max(0.0, min(15.0, PO._sitz_bilanz(s, p)))
    if "umfrage_bilanz" not in (os.environ.get("KT_AUS") or ""): bil -= min(15.0, _BLr.umfrage_verlust(s, p))
    mp = PO.MP_BONUS if ch.get("amt") == "Ministerpräsident" else 0.0
    ja = ges = 0.0
    for mm, an, w in grs:
        zc = PO.zustimmung(ch, mm, an, s.gruppen_groll.get((f, mm, an), 0.0), partei=p) + bil + mp + PO._TR.z(s, p)
        zo = max(PO.zustimmung(r, mm, an, 0, r["typ"] == "Strippenzieher", partei=p) for r in gegner)
        ges += w; ja += w if zc > zo else 0.0
    # Nachtrag 2 zu v43, Punkt 1 (Entscheidung Pascal). Die Treue gewichtet die Mehrheit, Anteil hinter dem Chef mal Treue durch 100
    # über der Hälfte. Ohne den Schalter chef_treue zählt der Anteil allein
    return (ja / ges if ges else 1.0) * PO._TR.anteil(s, p) > 0.5

# ---- v338 (Befund 113, Entscheidung vom 4. Dezember 2026) Druck und Gegendruck beim Zielmilieu ----
POL_GEWICHT = 0.2      # (S) Zug eines Politikers, mal Bekanntheit durch 100
SPERRE_JAHRE = 8       # (S) ein aufgegebenes Milieu kommt so lange nicht zurück, ein neues geht so lange nicht
BLOCK_GROLL = 2.0      # (S) Groll je 4 Wochen mal (Gegendruck durch Druck), höchstens mal 3
FUEHRUNG_BEK = 60      # (S) nur bekannte Köpfe ziehen eine Partei in eine Richtung und gehen deswegen
POT_SITZE = 2.0        # (S) ein Milieu lohnt als Ziel erst, wenn es erreichbar mindestens so viele Sitze bringt
CHEF_MAX_SITZE = 20    # (S) der Chef einer Partei ab so vielen Sitzen geht nicht, er hat zu viel zu verlieren
JUNG_JAHRE = 8         # (Ü) zwei Legislaturen
NEU_ANTEIL = 0.25      # (S) Anteil der erreichbaren neuen Wähler, den eine Abspaltung erwarten kann
UEBERSCHAETZUNG = 2.0  # (S) ein Egoist rechnet seine neue Partei doppelt so stark (Bennett erwartete 2018 etwa das Doppelte)
MIN_SITZE = 4          # (S) erwartete Sitze, ab denen einer mit seinem Flügel geht, sonst tritt er nach den üblichen Regeln aus

def _jung(s, p):
    seit = getattr(s, "partei_seit", {}).get(p)
    return seit is not None and (s.datum - seit).days < JUNG_JAHRE * 365

def _gesperrt(s, p, m): return (getattr(s, "ziel_sperre", {}) or {}).get((p, m), s.datum) > s.datum
# 356 (Frage FCE, Pascal 17. Dezember 2026 ja, Standard, aus mit KT_AUS=kern_mitglieder, Werte S). Das Zielmilieu mit den meisten Mitgliedern der Partei ist ihr Kern
# und wird wie ein Milieu, in dem sie die stärkste Liste ist, nie aufgegeben. Vorbild wie im Doc, der Likud gab unter keinem Chef seine
# Kernwähler auf. Vorher konnte eine Partei ihr größtes Milieu tauschen, sobald sie dort an einer Wahl nicht mehr vorn lag (v630 Lauf 27)
KERN_MITGLIEDER = "kern_mitglieder" not in (os.environ.get("KT_AUS") or "").split(",")
def _kern(p, ziel, mit):
    if not KERN_MITGLIEDER or not ziel: return None
    return max(ziel, key=lambda m: mit.get(m, 0.0))

def _ANS():
    from . import ansehen; return ansehen   # 69
def _sperren(s, p, neu_m, weg_m):
    import datetime
    sp = s.__dict__.setdefault("ziel_sperre", {}); bis = s.datum + datetime.timedelta(days=SPERRE_JAHRE * 365)
    if neu_m: sp[(p, neu_m)] = bis
    if weg_m: sp[(p, weg_m)] = bis

def _potenzial(s, p, L, m):
    """Wähler des Milieus, für die die Partei in Frage kommt (Vorauswahl), minus die, die sie schon wählen."""
    V = W.V
    if p not in W.PARTEIEN: return 0.0
    j = W.PARTEIEN.index(p); pot = 0.0
    for g, (mm, a) in enumerate(W.GRUPPEN):
        if mm != m or not V["ok"][g, j].any(): continue
        pot += sum(R["wb"] * R["anteile"].get(m, 0) for R in W.M.D["regionen"].values()) * W.M.D["anteile"][m][a]
    return pot - ((getattr(s, "wahl_milieu", {}) or {}).get(L, {}).get(m, 0.0))

def _potenzial_person(s, q, L, m):
    """Wähler der Gruppen des Milieus, für die eine Partei an der Position des Politikers in den Schmerzgrenzen der Vorauswahl läge
    (Kernachse 80, 60, 40, Nebenachse 90, 70, 50 um die Mitte der Spanne, Ü), minus die, die die Partei schon wählen."""
    wb = sum(R["wb"] * R["anteile"].get(m, 0) for R in W.M.D["regionen"].values()); pot = 0.0
    for a, an in (("prag", "prag"), ("prinz", "prinz"), ("kompr", "kompr")):
        ok = True
        for ax in "SNRWF":
            gw = W.M.D["gewichte"][m].get(ax, 0); st = "kern" if gw >= 30 else ("neben" if gw >= 20 else None)
            if not st: continue
            lo, hi = W.M.D["spannen"][m][ax][:2]
            if abs(q["pos"][ax] - (lo + hi) / 2) > MM.SCHMERZ[st][an]: ok = False; break
        if ok: pot += wb * W.M.D["anteile"][m].get(a, 0.0)
    return pot - ((getattr(s, "wahl_milieu", {}) or {}).get(L, {}).get(m, 0.0))

MILIEU_TOL = {"pragmatisch": 30, "prinzipientreu": 10}
def _passt(q, m):
    """v338 (Entscheidung vom 4. Dezember 2026, O3) wer zieht, zieht nur zu Milieus, in deren Spannen er selbst liegt, auf den Kern- und
    Nebenachsen des Milieus (Gewicht ab 20) wie bei „einer von uns“. Marzel (Religion +60) zog Otzma sonst zu den Traditionellen (bis +40)"""
    sp = W.M.D["spannen"].get(m); gw = W.M.D["gewichte"].get(m)
    if not sp or not gw or not q.get("pos"): return True
    # 223 (Pascal, 31. Dezember 2026) ein Pragmatischer spricht auch Milieus an, neben deren Spannen er etwas liegt (Bennett und die Säkulare Peripherie)
    tol = MILIEU_TOL.get(q.get("anteil"), 0)
    if all(sp[ax][0] - tol <= q["pos"][ax] <= sp[ax][1] + tol for ax in "WRSFN" if gw.get(ax, 0) >= 20): return True
    # 314, er liegt auch dort, wenn er im Bereich eines Flügels des Milieus liegt (Achsen mit Bereich), auf den übrigen in der Spanne
    if W.SEK_ANTIKLERIKAL:
        for fl in W.M.D.get("fluegel", {}).get(m, []):
            # nur der antiklerikale Flügel (314), die Gegenflügel jenseits der Lagergrenze (173, 269) öffnen kein Milieu
            if fl.get("name") != "Antiklerikale Rechte": continue
            b = fl.get("bereich") or {}
            if b and all((b[ax][0] <= q["pos"][ax] <= b[ax][1]) if ax in b else (sp[ax][0] <= q["pos"][ax] <= sp[ax][1]) for ax in "WRSFN" if gw.get(ax, 0) >= 20 or ax in b): return True
    return False

# 315 mit FBC (Pascal 15. Dezember 2026, 323), Standard. Messschalter KT_AUS=personen_chef
PERSONEN_CHEF = "personen_chef" not in (os.environ.get("KT_AUS") or "").split(",")

# 519 (Entscheidung vom 26. Dezember 2026). Ein Zielmilieu wird nur getauscht, wenn das neue mehr Mitglieder der Partei hat als das,
# das dafür wegfällt, auch wenn der Chef es will. Messschalter KT_AUS=ziel_mitglieder
NUR_MEHR_MITGLIEDER = "ziel_mitglieder" not in (os.environ.get("KT_AUS") or "").split(",")

def richtung(s, rnd):
    """Alle 4 Wochen. Druck auf ein neues Zielmilieu kommt von den Mitgliedern aus dem Milieu und von Politikern. Ein Egoist oder
    Volkstribun ab Bekanntheit 40 zieht zu dem Milieu, das der Partei die meisten Wähler bringt, die anderen zu ihrem eigenen.
    Gegendruck kommt von den Zielmilieus, die zum neuen bei −1 oder schlechter stehen, und vom Milieu, das wegfallen würde,
    Überzeugte zählen doppelt. Druck minus Gegendruck läuft je Jahr auf ein Konto, bei 1 wechselt das Milieu, bei klarer Mehrheit
    doppelt so schnell. Wer als Egoist oder Volkstribun am Gegendruck hängen bleibt, bekommt Groll gegen die Partei und geht ab
    seiner Austrittsschwelle mit seinem Flügel, als neue Partei mit genau den Zielmilieus, die er wollte."""
    if s.datum.toordinal() % 28 >= 7 or W.V is None: return
    from .regierung import _V
    from . import politiker as PO, buendnis as BU
    A = _A()
    s.__dict__.setdefault("partei_seit", {}); s.__dict__.setdefault("ziel_konto", {})
    for p in list(A.POS):
        if p not in s.partei_seit: s.partei_seit[p] = (s.datum.replace(year=1990) if s.datum.year < 2016 else s.datum)
    for f in list(_V.F):
        p = _V.HAUPT.get(f)
        if not p or p in BU.RUHEND or p not in A.POS or p not in getattr(s, "fin", {}): continue
        ziel = list(MM.ZIELMILIEUS.get(p) or [])
        mit = s.fin[p].get("mitglieder") or {}; tot = sum(mit.values())
        if not ziel or not tot: continue
        anteil = {m: n / tot for m, n in mit.items()}
        L = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if p in ps), p)
        wmil = getattr(s, "wahl_milieu", None) or {}
        stark = lambda m: bool(wmil) and wmil.get(L, {}).get(m, 0.0) > 0 and wmil.get(L, {}).get(m, 0.0) >= max(d.get(m, 0.0) for d in wmil.values())
        platz = len(ziel) < PLATZ.get(A.TYP.get(p, "Programm"), 2)
        tauschbar = [m for m in ziel if not stark(m) and not _gesperrt(s, p, m) and m != _kern(p, ziel, mit)]
        weg = None if platz else (min(tauschbar, key=lambda m: anteil.get(m, 0.0)) if tauschbar else None)
        pol = [q for q in PO.aktive(s, p)]
        wunsch = {}
        for q in pol:
            if q["typ"] in ("Egoist", "Volkstribun") and q["bek"] >= FUEHRUNG_BEK:
                if not platz and weg is None: continue   # kein Wechsel möglich, also auch kein Ziel
                # er zieht dorthin, wo jemand mit seiner Position die meisten Wähler fände (Spannen des Milieus), nicht die alte Partei
                kand = [(_potenzial_person(s, q, L, m), m) for m in W.MIL if m not in ziel and not _gesperrt(s, p, m)]
                wb_all = sum(R["wb"] for R in W.M.D["regionen"].values()) or 1
                # Änderung 148 (Entscheidung AV von Pascal, 7. Dezember 2026). Er passt auch, wenn ein bekannter Mitstreiter aus diesem
                # Milieu in der Partei ist, der selbst in dessen Spannen liegt (Bekanntheit ab FUEHRUNG_BEK) und der selbst mitgeht (nach
                # den Regeln der Abspaltung für seinen Typ). Ein Name, der in der alten Partei bleibt, öffnet nichts. Vorbild Bennett mit
                # Shaked Ende 2018. Gegenprobe Marzel, Otzma hat keinen bekannten Traditionellen. Schalter KT_AUS=richtung_mitstreiter
                def _passt2(m_):
                    if _passt(q, m_): return True
                    if "richtung_mitstreiter" in os.environ.get("KT_AUS", ""): return False
                    # mit der Toleranz der Gründung durch Parteilose (10 Punkte), die Spannen der Milieus wandern, Shaked (Religion −10)
                    # lag ab 2016 um 2 bis 3 Punkte außerhalb der Säkularen Peripherie (bis −12,9)
                    sp_ = W.M.D["spannen"].get(m_); gw_ = W.M.D["gewichte"].get(m_) or {}
                    drin = lambda r: bool(sp_) and all(sp_[ax][0] - PO.SPANNE_TOL <= r["pos"][ax] <= sp_[ax][1] + PO.SPANNE_TOL for ax in "WRSFN" if gw_.get(ax, 0) >= 20)
                    return any(r is not q and r["milieu"] == m_ and r["bek"] >= FUEHRUNG_BEK and r.get("pos") and drin(r) and PO.geht_mit(r, q, p) for r in pol)
                if _os_dbg.environ.get("KT_DBG_RICHTUNG") == q["name"]:   # nur Ausgabe (Folgeauftrag zu v40, Punkt 3)
                    print("DBG-RICHTUNG", s.datum, q["name"], [(m_, round(NEU_ANTEIL * 120 * x_ / wb_all, 2), _passt(q, m_), _passt2(m_)) for x_, m_ in kand], flush=True)
                # 327 (FBE, Pascal 15. Dezember 2026). Beim Chef einer Personenpartei gilt die Tabelle „Anteil des Chefs“ (Doc Parteitypen),
                # pragmatisch ab Verhältnis 0, prinzipientreu nur +1 und +2, kompromisslos nur +2. Vorher galt für alle ab 0 (Abweichung)
                _rel_ab = 0
                if PERSONEN_CHEF and A.TYP.get(p) == "Personen" and q.get("chef") and "fbe_327" not in os.environ.get("KT_AUS", ""): _rel_ab = {"prinzipientreu": 1, "kompromisslos": 2}.get(q.get("anteil"), 0)
                kand = [x for x in kand if NEU_ANTEIL * 120 * x[0] / wb_all >= POT_SITZE and A.REL.get(q["milieu"], {}).get(x[1], 0) >= _rel_ab
                        and _passt2(x[1])]
                if kand: wunsch[q["name"]] = max(kand)[1]
            elif q["milieu"] in W.MIL and q["milieu"] not in ziel: wunsch[q["name"]] = q["milieu"]
        kandidaten = {m for m in anteil if m not in ziel and m in W.MIL} | set(wunsch.values())
        # Nachtrag 1 zu v43, Punkt 1 (Schalter KT_AN=richtung_zustimmung). Zustimmung der Mitglieder im Streit um die Richtung, dieselbe
        # Rechnung wie bei einer Herausforderung ohne den Zufall. Jede Gruppe mit ihrem Anteil an den Mitgliedern stimmt für den Chef,
        # wenn seine Zustimmung (mit Groll der Gruppe, Wahl- und Umfragebilanz, Bonus des Ministerpräsidenten, Treue) über der des
        # stärksten Politikers der Gegenseite liegt (aus den bisherigen Zielmilieus oder mit einem anderen Wunsch). Hat er die Mehrheit,
        # setzt sich seine Richtung durch, ohne Gegendruck, ohne Groll daraus und ohne Abgang. Vorbild Netanyahu, Gegenbild Sharon 2005.
        # In einer Personenpartei bleibt es bei 315
        ch_mehr = None
        if RICHTUNG_ZUSTIMMUNG and not (PERSONEN_CHEF and A.TYP.get(p) == "Personen") and any(x.startswith("Knessetwahl") for _, x in s.chronik):   # wie 315 erst nach der Startwahl (FBA)
            ch_ = next((q for q in pol if q.get("chef")), None)
            if ch_ and wunsch.get(ch_["name"]) and _chef_mehrheit(s, p, f, ch_, wunsch[ch_["name"]], pol, wunsch, ziel):
                ch_mehr = (ch_["name"], wunsch[ch_["name"]])
                s.__dict__.setdefault("richtung_mehrheit_log", []).append((s.datum.isoformat(), p, ch_["name"], wunsch[ch_["name"]]))
        def druck(m):
            return anteil.get(m, 0.0) + sum(POL_GEWICHT * q["bek"] / 100 for q in pol if wunsch.get(q["name"]) == m)
        def gegen(m):
            # Machtkampf (Entscheidung 4.12.). Die Mitglieder der bisherigen Zielmilieus verteidigen, voll bei −1 oder schlechter und
            # beim Milieu, das wegfiele, halb bei 0, ein Viertel bei +1 und besser (S). Politiker aus den bisherigen Zielmilieus und alle,
            # die in eine andere Richtung ziehen, halten dagegen, Überzeugte doppelt
            if not platz and weg is None: return 99.0
            fk = lambda z: 1.0 if (z == weg or A.REL[z].get(m, 0) <= -1) else (0.5 if A.REL[z].get(m, 0) < 1 else 0.25)
            mit_ = sum(anteil.get(z, 0.0) * fk(z) for z in ziel)
            pol_ = sum(POL_GEWICHT * q["bek"] / 100 * (2 if q["typ"] == "Überzeugter" else 1) for q in pol
                       if (wunsch.get(q["name"]) not in (None, m)) or (q["name"] not in wunsch and q["milieu"] in ziel))
            return mit_ + pol_
        # 315 (Nachtrag 3 zu Folgeauftrag zu v40, Punkt 1, und Folgeauftrag zu v41, FBC, von Pascal entschieden am 14. und 15. Dezember
        # 2026, Standard, Messschalter KT_AUS=personen_chef). In einer Personenpartei setzt der Chef die Richtung, die Mitglieder sind wegen
        # der Person da, Gegendruck gibt es dort nicht. Er entscheidet nach seinem Typ (sein Wunsch oben, Egoist und Volkstribun zum Milieu mit
        # den meisten erreichbaren Wählern, die übrigen zum eigenen Milieu), aber über das Konto wie bisher, mit dem Druck für sein Milieu
        # allein (Mitglieder aus dem Milieu und sein Zug, ohne Gegendruck, damit bei klarer Mehrheit doppelt). Nur sein Wunsch zählt, andere
        # Milieus der Mitglieder nicht. Erst nach der Startwahl (FBA). Abspaltung und Groll der Gruppen bleiben, wie sie sind
        personen_ = PERSONEN_CHEF and A.TYP.get(p) == "Personen"
        if personen_:
            ch_ = next((q for q in pol if q.get("chef")), None); m_ch = wunsch.get(ch_["name"]) if ch_ else None
            if not any(x.startswith("Knessetwahl") for _, x in s.chronik): m_ch = None
            kandidaten = {m_ch} if m_ch and (platz or weg is not None) else set()
        for m in gemischt(kandidaten, p, s.startwert, s.datum.toordinal()):   # der Erste über 1 gewinnt
            if _gesperrt(s, p, m): continue
            if NUR_MEHR_MITGLIEDER and not platz and weg and mit.get(m, 0.0) <= mit.get(weg, 0.0): continue   # 519, auch wenn der Chef es will
            d_, g_ = druck(m), (0.0 if (personen_ or (ch_mehr and ch_mehr[1] == m)) else gegen(m))
            k = (p, m); kt = s.ziel_konto.get(k, 0.0) + (d_ - g_) * (2 if d_ >= 2 * g_ else 1) * 28 / 365
            s.ziel_konto[k] = max(0.0, kt)
            if s.ziel_konto[k] >= 1.0:
                if SP.ist(p): _ziel_frage(s, p, m, None if platz else weg, "Druck der Mitglieder"); break
                ziel_wechseln(s, p, m, None if platz else weg)
                s.melde(f"{p} nimmt {m} als Zielmilieu auf" + (f" und gibt {weg} auf" if weg else "") + (" (Entscheidung des Chefs)" if personen_ else ""))
                break
        # blockierte Egoisten und Volkstribunen
        # v338 (Befund 113b) nur Flügelführer und Chefs, und nur mit erwartetem Gewinn, im Verlaufstest 4 Abgänge in 18 Läufen.
        # KT_AUS=richtung_spaltung schaltet die Regel für Tests aus
        import os as _os
        if "richtung_spaltung" in set(filter(None, _os.environ.get("KT_AUS", "").split(","))): continue
        for q in pol:
            m = wunsch.get(q["name"])
            if _os.environ.get("KT_DBG_ALLE") and q["name"] == _os.environ.get("KT_DBG"): print("DBG-WUNSCH", s.datum, m, "Druck", m and round(druck(m), 2), "Gegen", m and round(gegen(m), 2), "Wünsche", {k.split()[-1]: v[:12] for k, v in wunsch.items()}, "Typ", A.TYP.get(p), "Sitze", s.sitze.get(L, 0))
            if not m or q["typ"] not in ("Egoist", "Volkstribun"): continue
            if ch_mehr and ch_mehr[0] == q["name"]: continue   # Nachtrag 1 zu v43, Punkt 1, er hat die Mitglieder hinter sich
            # v338 (Entscheidung 4.12.) gehen kann nur, wer einen Flügel anführt oder Chef ist
            if not (q.get("chef") or q.get("fluegel_anfuehrer") == f): continue
            # 330 (Doc Sperre) ein Gesperrter darf nicht Chef der neuen Partei werden
            PO._HEUTE[0] = s.datum.isoformat()
            if PO.gesperrt_heute(q): continue
            # dem Chef einer Personenpartei gehört die Partei, der Chef der stärksten Liste hat nichts zu gewinnen
            # 333 (v44, Punkt 2, Berichtigung). s.sitze ist nach Fraktionen geschlüsselt, L ist die Wahlliste. Stand die Partei auf einer
            # gemeinsamen Liste, fand der Code 0 Sitze, und der Chef ging auch ab 20 Sitzen (v495 Lauf 6, Likud mit 36 Sitzen auf der Liste
            # mit Yachad und Tkuma, Umfrage 30). Jetzt zählen die Sitze der eigenen Fraktion. Messschalter KT_AUS=chef_sitze_fraktion
            sz0 = s.sitze.get(L, 0) if "chef_sitze_fraktion" in _os.environ.get("KT_AUS", "") else \
                max([s.sitze.get(Lx, 0) for Lx, x in PO.FRAKTION_DER_LISTE.items() if x == f] + [s.sitze.get(L, 0)])
            if q.get("chef") and (A.TYP.get(p) == "Personen" or sz0 >= CHEF_MAX_SITZE or SP.ist(p)): continue   # den Chef seiner Partei führt der Spieler
            d_, g_ = druck(m), gegen(m)
            if g_ < d_: continue
            PO.groll_partei(q, p, BLOCK_GROLL * min(3.0, g_ / max(d_, 0.01)))
            if _os.environ.get("KT_DBG") and q["name"] == _os.environ.get("KT_DBG") and ((s.datum.month == 1 and s.datum.day <= 28) or _os.environ.get("KT_DBG_ALLE")): print("DBG-GROLL", s.datum, m, "Druck", round(d_, 2), "Gegen", round(g_, 2), "Groll", round(q["groll_partei"].get(p, 0)))
            # Änderung 149 (Entscheidung AX von Pascal, 7. Dezember 2026). Er geht aus Rechnung, nicht aus Kränkung. Im Jahr vor der Wahl
            # bis zum Stichtag der Listen (das Fenster, in dem auch Parteilose gründen) braucht es den Groll nicht, es genügen Wunsch,
            # Blockade und die Probeumfrage. Vorbilder Bennett Dezember 2018 und Sa'ar Dezember 2020. Außerhalb des Fensters bleibt der
            # Weg über den Groll (Abgang aus Kränkung, Gegenprobe Ya'alon 2016). Schalter KT_AUS=abgang_wahl
            t_ = s.termine.get("knesset")
            fenster_ = bool(t_) and (t_ - s.datum).days <= 365 and not PO.listen_fest(s) and "abgang_wahl" not in _os.environ.get("KT_AUS", "")
            if (q["groll_partei"].get(p, 0.0) < PO.AUSTRITT[q["typ"]][0] and not fenster_) or PO.zu_viele_parteien(): continue
            # 192 (CS). Wer aus Rechnung geht (ohne den Groll) und einen Neuheitsbonus hätte, wartet wie der Parteilose bis kurz vor dem
            # Ereignis Listen, bei einer vorgezogenen Wahl geht er also gleich nach dem Beschluss (Bennett 29. Dezember 2018)
            # 235 (Folgeauftrag zu v26, Punkt 3, Behebung eines Fehlers, Schalter KT_AUS=richtung_letzte). Geprüft wird nur alle 4 Wochen,
            # die Frist aus 192 ist 2 Wochen. Fiel eine Prüfung knapp davor (Lauf 3, 2,1 Wochen), kam die nächste erst nach dem Ereignis
            # Listen, und Bennett ging nie. Jetzt geht er bei der letzten Prüfung vor dem Ereignis Listen
            _frist = PO.GRUEND_SPAET if "richtung_letzte" in _os.environ.get("KT_AUS", "") else max(PO.GRUEND_SPAET, 4.0)
            if q["groll_partei"].get(p, 0.0) < PO.AUSTRITT[q["typ"]][0] and "gruend_wahltag" not in _os.environ.get("KT_AUS", "") \
               and W.neuheitsbonus(q["bek"], q["bel"]) > 0 and PO.wochen_bis_listen(s) > _frist: continue
            neu_ziel = list(ziel) + [m] if platz else [x if x != weg else m for x in ziel]
            if not platz and weg is None: neu_ziel = [q["milieu"], m] if q["milieu"] != m else [m]
            grs = PO.gruppen(f)
            # Flügel sind die pragmatischen Gruppen seines Milieus (offen für den Wechsel) und die Gruppen des umstrittenen Milieus
            wing = [(mm, aa, w) for mm, aa, w in grs if (mm == q["milieu"] and aa == "prag") or mm == m]
            Lf = next((Lx for Lx, x in PO.FRAKTION_DER_LISTE.items() if x == f), None)
            if not wing or not Lf: continue
            ges_ = sum(w for _, _, w in grs) or 1
            wb_ = sum(R["wb"] for R in W.M.D["regionen"].values()) or 1
            # v338 (Befund 121, Entscheidung 4.12.) Probeumfrage für die neue Partei mit seiner Position, seinen Wunschmilieus und ihm als
            # Spitzenkandidat, höchstens alle 6 Monate je Politiker (S). Der Egoist überschätzt sich
            pr_ = q.get("probe"); _bf = PO.neuheit_am_wahltag(s)   # 192 (CS), erwartete Sitze am Wahltag mit dem Rest des Neuheitsbonus
            if not pr_ or (s.datum - pr_[0]).days >= 182 or (len(pr_) > 2 and abs(pr_[2] - _bf) > 0.2 * max(pr_[2], 0.05)):
                import kern.modell as _MMp
                ls_ = getattr(s, "listen", None) or W._START_LISTEN
                sitze_p = W.probeumfrage(q["pos"], neu_ziel, (q["name"], q["bek"], q["bel"], q["milieu"]), p,
                                         sorted({mm for mm, _, _ in wing}), ls_, bonus_faktor=_bf * PO.NEU_ABSPALTUNG * PO.neu_gesicht(q))
                q["probe"] = pr_ = (s.datum, sitze_p, _bf)
            erwartet = pr_[1] * (UEBERSCHAETZUNG if q["typ"] == "Egoist" else 1.0)
            # v338 (Entscheidung 4.12.) er geht nur, wenn er mit der neuen Partei mehr Sitze erwartet, als die alte mit ihm bekäme
            # (Umfrage, Schnitt der letzten 3), nicht aus Kränkung. Bennett 2018 rechnete so
            # Sitze der Liste, auf der die Partei steht, bei einer gemeinsamen Liste nur ihr Teil nach den Sitzen der Fraktion (Ü)
            um_ = (getattr(s, "umfragen", None) or [])[-3:]
            teil_ = 1.0
            ps_L = (getattr(s, "listen", None) or W._START_LISTEN).get(L, [p])
            if len(ps_L) > 1:
                fr_ = [PO.FRAKTION_DER_PARTEI.get(x) for x in ps_L]; sz_ = [s.sitze.get(next((Lx for Lx, y in PO.FRAKTION_DER_LISTE.items() if y == fx), ""), 0) for fx in fr_]
                teil_ = (sz_[ps_L.index(p)] / sum(sz_)) if sum(sz_) else 1.0 / len(ps_L)
            alt_erw = ((sum(x[1].get(L, 0) for x in um_) / len(um_)) if um_ else s.sitze.get(Lf, 0)) * teil_
            if _os.environ.get("KT_DBG") and q["name"] == _os.environ.get("KT_DBG"): print("DBG", s.datum, q["name"], p, m, "erwartet", round(erwartet, 1), "alt", round(alt_erw, 1), "Fluegel", round(sum(w for _, _, w in wing) / ges_, 2), "Groll", round(q["groll_partei"].get(p, 0)))
            # mindestens 2 Sitze gehen mit, beim Chef zählt er selbst schon als einer (S)
            mit_ = round(sum(w for _, _, w in wing) / ges_ * s.sitze.get(Lf, 0)) + (1 if q.get("chef") else 0)
            if erwartet <= alt_erw or erwartet < MIN_SITZE or mit_ < 2:
                continue
            # 248 c (Folgeauftrag zu v30, Punkt A). Auch die Abspaltung im Streit um die Richtung ist eine Abwägung mit abnehmendem Ertrag.
            # Er vergleicht die Spitze und die Aussicht als Chef der neuen Partei (erwartete Ämter aus der Probeumfrage) mit seiner jetzigen
            # Partei, als Chef mit deren Spitze und Aussicht, sonst mit dem Wert der jetzigen Partei samt Aufstiegsaussicht. Mehr Sitze
            # allein reichen nicht, wenn er schon in einer Partei ist, die realistisch mitregiert
            if PO.AUFSTIEG:
                at_ = PO.AMT_TYP.get(q["typ"], 1)
                a_neu = erwartet / 61 * _A().n_ressorts() * PO._chance_reg_neu(s, q)   # Punkt D
                w_neu = PO.spitze_wert(q, a_neu) + 20 * at_ * min(1.0, a_neu)
                if q.get("chef"):
                    a_alt = alt_erw / 61 * _A().n_ressorts() * PO._chance_reg(s, p)   # Punkt D
                    w_alt = PO.spitze_wert(q, a_alt) + 20 * at_ * min(1.0, a_alt)
                else:
                    w_alt = PO.wert_jetzige(s, q) or 0.0
                if w_neu <= w_alt: continue
            s.melde(f"{q['name']} verlässt {p} im Streit um die Richtung ({m})")
            PO._spaltung(s, rnd, f, Lf, grs, wing, fuehrer=q, ziel=neu_ziel)
            # Änderung 153 (Entscheidung BB von Pascal). Merken, für welche Wahl er gegangen ist, beim Ereignis Listen dieser Wahl
            # rechnet der Egoist seine neue Partei ebenfalls doppelt so stark
            if q["typ"] == "Egoist" and q.get("partei") and q["partei"] != p: s.__dict__.setdefault("gegangen_fuer_wahl", {})[q["partei"]] = p
            break

# ---- v338 (Lücke 16) Haltung ändern beim Computer, nach Gewinn und Kosten ----
ACHSE_AERGER = {"kern": 7.5, "neben": 2.5, "rand": 1.0}
ACHSE_GROLL = {"kern": 30, "neben": 15, "rand": 5}

TREUE_PROGRAMM = "treue_programm" not in (os.environ.get("KT_AUS") or "").split(",")   # 339 Standard seit Bericht v45 (FBT, Pascal 16. Dezember 2026)
def _treue_daempf(s, p, fr, m, a, g, neu):
    """339 (Folgeauftrag zu v44, Punkt 3, Schalter KT_AN=treue_programm). Die Treue dämpft den Groll der Gruppen der Mitglieder, die hinter
    dem Chef stehen (Zustimmung wie in 334, gegen den stärksten Politiker der Partei, dessen Position die neue Haltung ablehnt, sonst den
    stärksten anderen). Wer hinter ihm steht, grollt mal (1 − Treue durch 100), wer nicht hinter ihm steht, voll. Politiker betrifft das nicht."""
    if not TREUE_PROGRAMM: return 1.0
    from . import politiker as PO, beliebtheit as _BLt
    ch = PO.chef(s, p)
    if not ch: return 1.0
    pol = [q for q in PO.aktive(s, p) if q is not ch]
    if not pol: return 1.0 - PO._TR.wert(s, p) / 100.0
    ax = A_ = _A().G[g]["achsen"]
    gegen_ = []
    for q in pol:
        for x, e in ax.items():
            if e["betrag"]: continue
            i = max(0, min(len(e["opts"]) - 1, e["start"] + neu))
            if abs(e["opts"][i][1] - q["pos"].get(x, 0)) > abs(e["opts"][e["start"]][1] - q["pos"].get(x, 0)): gegen_.append(q); break
    gegner = gegen_ or pol
    bil = max(0.0, min(15.0, PO._sitz_bilanz(s, p))) - min(15.0, _BLt.umfrage_verlust(s, p))
    mp = PO.MP_BONUS if ch.get("amt") == "Ministerpräsident" else 0.0
    zc = PO.zustimmung(ch, m, a, s.gruppen_groll.get((fr, m, a), 0.0), partei=p) + bil + mp + PO._TR.z(s, p)
    zo = max(PO.zustimmung(r, m, a, 0, r["typ"] == "Strippenzieher", partei=p) for r in gegner)
    return (1.0 - PO._TR.wert(s, p) / 100.0) if zc > zo else 1.0

def haltung_aendern(s):
    """Doc Aktuelle Themen Zeile Haltung ändern, Druck Zeile Parteien, Typ des Chefs. Alle 4 Wochen prüft jede Partei je aktuellem
    Thema, ob sie zur Haltung der Mehrheit ihrer Zielmilieus umschwenkt. Gewinn ist der Bonus aus dem Thema bei ihren Zielmilieus
    (bis 20 Punkte, S), Kosten sind Ärger der Milieus mit der alten Haltung (7,5, 2,5, 1 je Achse), gebrochenes Versprechen bei
    einem Kerninteresse (15) und Groll der Gruppen dagegen (30, 15, 5, durch 4). Gewichte nach Typ des Chefs, Programmparteien
    zählen den Inhalt doppelt, Überzeugte auf Kernachsen dreifach. Gleiche Anteile je Zielmilieu (Ü). Kein Zurück binnen eines Jahres (S)."""
    import datetime
    from . import themen as TH, milieus as MI
    from .regierung import _V
    from .koalition import TG
    from .politiker import FRAKTION_DER_PARTEI
    A = _A(); s.haltung_seit = getattr(s, "haltung_seit", {})
    for g, q, _ in list(getattr(s, "themen", [])):
        if g not in A.G or g in A.WIRKUNG or g in A.FEST or g == "Sperrklausel": continue
        for f in list(_V.F):
            p = _V.HAUPT.get(f)
            if p not in A.POS or p not in MM.ZIELMILIEUS or not _V.SITZE.get(f) or SP.ist(p): continue
            if s.haltung_seit.get((p, g)) and s.datum < s.haltung_seit[(p, g)]: continue
            ziel = A.ZIEL.get(p) or []
            if not ziel: continue
            h = A.haltung(p, g)
            hm = {m: TH.haltung_milieu(m, g) for m in ziel}
            # v338 (Befund 114, Entscheidung 4.12., 4b) die Zielmilieus zählen nach den Wählern der Partei aus dem Milieu
            L_ = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if p in ps), p)
            wv = {m: ((getattr(s, "wahl_milieu", None) or {}).get(L_, {}).get(m, 0.0)) for m in ziel}
            tw = sum(wv.values())
            wz = {m: (wv[m] / tw if tw > 0 else 1.0 / len(ziel)) for m in ziel}
            mehr = sum(wz[m] * hm[m] for m in ziel)
            neu = 0 if abs(mehr) < 1e-9 else (1 if mehr > 0 else -1)
            zieht = chef_zieht(s, p, g)   # 240
            if zieht is not None: neu = zieht
            if neu == h: continue
            # 89 (1.1.2) keine Partei schwenkt gegen ihre Grundrichtung um, gemessen an der Position zu Spielbeginn
            e0 = next(iter(A.G[g]["achsen"].items()), None)
            if neu and e0 and A.w(p, e0[0]) == 3: continue   # 12 auf der eigenen Kernachse kein Wechsel
            if neu and e0 and not e0[1]["betrag"]:
                gp = s.__dict__.setdefault("grund_pos", {}).setdefault(p, dict(A.POS[p])); a_, x_ = e0; i_ = max(0, min(len(x_["opts"]) - 1, x_["start"] + neu))
                if abs(x_["opts"][i_][1] - gp[a_]) > abs(x_["opts"][x_["start"]][1] - gp[a_]): continue
            gewinn = 20 * sum(wz[m] * TH.gewicht_milieu(m, g) / 0.1 * hm[m] * (neu - h) / 2 for m in ziel)
            if gewinn <= 0 and zieht is None: continue
            kosten = 0.0; ax = next(iter(A.G[g]["achsen"]), None)
            stufen = {m: (MI._stufe(m, ax) if ax else "kern") for m in W.MIL}
            # v338 (Befund 114, 4a und 4c) Ärger nach Abstand. Jedes Milieu, dem die Partei durch den Wechsel ferner rückt, ärgert sich nach
            # Stufe der Achse mal Ausschlag durch 25 (wie beim Groll), auch wenn es neutral war. Kein Wechsel, der die Partei auf einer
            # Achse aus der Spanne eines Zielmilieus schiebt oder sie dort weiter hinausschiebt
            e_ = A.G[g]["achsen"].get(ax) if ax else None
            pos_neu = dict(A.POS[p])
            if e_ and not e_["betrag"] and neu:
                alt_pos = dict(A.POS[p]); position_aus_haltung(p, g, max(0, min(len(e_["opts"]) - 1, e_["start"] + neu)))
                pos_neu = dict(A.POS[p]); A.POS[p].update(alt_pos); A.wr_leeren()
            def _raus(pos, m, a_):
                lo, hi = W.M.D["spannen"][m][a_][:2]; return max(0.0, lo - pos[a_], pos[a_] - hi)
            if zieht is None and any(_raus(pos_neu, m, a_) > _raus(A.POS[p], m, a_) + 1e-9 for m in ziel for a_ in "SNRWF"): continue
            weiter = {}
            for m in W.MIL:
                aus_ = sum(abs(pos_neu[a_] - sum(W.M.D["spannen"][m][a_][:2]) / 2) - abs(A.POS[p][a_] - sum(W.M.D["spannen"][m][a_][:2]) / 2) for a_ in A.G[g]["achsen"] if a_ in pos_neu)
                if aus_ > 0: weiter[m] = min(1.0, aus_ / 25.0)
            kosten += sum(ACHSE_AERGER[stufen[m]] * weiter[m] * wz.get(m, 0.0) for m in weiter)
            ki = A.ki_eigen(p, g)
            if ki: kosten += 15
            # v338 (Befund 109, Entscheidung vom 4. Dezember 2026) Ärger der Partner in der Koalition, deren Zielmilieus das Gesetz als
            # Kerninteresse haben und die die alte Haltung wollen, +15 Kosten je Partner wie ein gebrochenes Versprechen (Ü)
            koal_ = tuple(s.regierung.get("koalition") or ())
            partner_ = [q for q in koal_ if f in koal_ and q != f and _V.HAUPT.get(q) in A.POS and A.ki_eigen(_V.HAUPT[q], g)
                        and A.haltung(_V.HAUPT[q], g) == -neu and neu != 0] if f in koal_ else []
            kosten += 15 * len(partner_)
            kosten += sum(ACHSE_GROLL[stufen[m]] * wz[m] for m in ziel if hm[m] == -neu and hm[m] != 0) / 4
            typ = _V.CH[f]["typ"]; ti, ta, tst = TG.get(typ, (1, 1, 1))
            if A.TYP.get(p) == "Programm": kosten *= 2
            if typ == "Überzeugter" and ax and A.w(p, ax) == 3: kosten *= 3
            if gewinn * tst - kosten * ti <= 0 and zieht is None: continue
            if zieht is not None:
                import datetime as _dt; from .politiker import chef as _ch
                s.__dict__.setdefault("chef_druck", {})[p] = s.datum + _dt.timedelta(days=365); s.melde(f"{_ch(s, p)['name']} setzt in {p} bei {g} seine eigene Linie durch")
            # umschwenken
            A.HALTUNG_DYN.setdefault(g, {})[p] = neu
            e = A.G[g]["achsen"].get(ax) if ax else None
            opt = max(0, min(len(e["opts"]) - 1, e["start"] + neu)) if e and not e["betrag"] and (neu or zieht is not None) else None
            haltung_folgen(s, f, p, g, neu, opt, None, weiter, stufen, ki, ziel, hm, partner_)

CHEF_FERN = 25   # 240 wie das Fenster für nahe Partner, je Feld
def chef_zieht(s, p, g):
    """240 (Pascal, 31. Dezember 2026) Liegt der Chef einer Partei, die keine Personenpartei ist, in einem Feld weit neben ihr, setzt er dort höchstens
    einmal im Jahr eine Haltung in seine Richtung durch. Zurück kommt die neue Haltung, sonst None. Folgen wie bei jedem Haltungswechsel."""
    from .politiker import chef
    A = _A(); c = chef(s, p); ax = next(iter(A.G[g]["achsen"].items()), None)
    if not c or not ax or ax[1]["betrag"] or A.TYP.get(p) == "Personen" or not c.get("pos"): return None
    a, e = ax; diff = c["pos"].get(a, A.POS[p][a]) - A.POS[p][a]
    if abs(diff) <= CHEF_FERN or (getattr(s, "chef_druck", None) or {}).get(p, s.datum) > s.datum: return None
    ziel = min(range(len(e["opts"])), key=lambda i: abs(e["opts"][i][1] - c["pos"][a])); neu = (ziel > e["start"]) - (ziel < e["start"])
    if neu == A.haltung(p, g): return None
    jetzt = min((o[1] for o in e["opts"]), key=lambda v: abs(v - A.POS[p][a]))
    return neu if (e["opts"][e["start"] + neu][1] - jetzt) * diff > 0 else None

def haltung_folgen(s, f, p, g, neu, opt, alte_opt, weiter, stufen, ki, ziel, hm, partner_):
    """Folgen eines Haltungswechsels, für Computer und Spieler. Die neue Haltung ist schon eingetragen."""
    import datetime
    from .politiker import FRAKTION_DER_PARTEI
    A = _A()
    if opt is not None:
        vorher = dict(A.POS[p]); position_aus_haltung(p, g, opt, alte_opt); _ANS().position(s, p, vorher, dict(A.POS[p]))
        for a in A.POS[p]:
            if a in W.M.D["positionen"].get(p, {}): W.M.D["positionen"][p][a] += A.POS[p][a] - vorher[a]
    for m in weiter: s.reize.append([m, -ACHSE_AERGER[stufen[m]] * weiter[m] - (15 if ki and m in ziel else 0), f])
    # Bindung mit Bedingung (Punkt 3): ein Haltungswechsel aus eigenem Antrieb ist kein Zugeständnis und kostet keine Bindung
    # (gemessen in v117, der Likud wechselte 7 mal je Lauf und verlor jedes Mal Bindung, Netanyahu wurde 17 statt 11 mal gestürzt)
    fr = FRAKTION_DER_PARTEI.get(p, f)
    for m in ziel:
        if hm[m] == -neu and hm[m] != 0:
            for a in ("prag", "prinz", "kompr"):
                _PO_.gruppen_groll_plus(s, fr, m, a, ACHSE_GROLL[stufen[m]] * _treue_daempf(s, p, fr, m, a, g, neu))   # v338 (Lücke 249), 339
    from . import politiker as _PO; _PO.groll_gegen(s, g, neu, [p])   # v338 (Abweichung 36) neue Haltung gegen seine Position
    for q in partner_:   # v338 (Befund 109) Zufriedenheit des Partners −15, halb so viel wie eine verlorene Bedingung (Ü)
        if q in getattr(s, "zufrieden", {}): s.zufrieden[q] = max(0.0, s.zufrieden[q] - 15)
    s.haltung_seit[(p, g)] = s.datum + datetime.timedelta(days=365)
    from .personen import _bel; from .politiker import chef as _chef
    c_ = _chef(s, p)
    if W._WN.AN: _ANS().haltung(s, p, g, neu, opt)   # 69
    elif c_: _bel(c_, -5)   # 12 ein Wechsel kostet Glaubwürdigkeit
    nd_ = A.doc_vorzeichen(g, neu)   # v338 (Lücke 204) Anzeige in Doc-Vorzeichen
    s.melde(f"{p} ändert die Haltung zu {g} auf {'dafür' if nd_ > 0 else ('dagegen' if nd_ < 0 else 'neutral')}")

def ziel_auto(p, g):
    """Wunschstufe aus der Position, also ohne eigene Festlegung (Index), None bei Beträgen und Gesetzen ohne Stufen."""
    A = _A(); ax = A.G[g]["achsen"]
    if not ax or next(iter(ax.values()))["betrag"]: return None
    n = len(next(iter(ax.values()))["opts"])
    return min(range(n), key=lambda i: round(sum(A.w(p, a) * (ax[a]["opts"][i][1] - A.POS[p][a]) ** 2 for a in ax), 6))

def haltung_festlegen(s, p, g, ziel_opt):
    """Haltung des Spielers. ziel_opt ist die gewünschte Stufe (Index), bei Beträgen und Gesetzen ohne Stufen −1, 0 oder +1, None nimmt die
    Festlegung zurück. Gewirkt wird mit dem Wochenwechsel, die Folgen sind dieselben wie beim Computer (haltung_aendern)."""
    from . import themen as TH, milieus as MI
    from .regierung import _V
    from .politiker import FRAKTION_DER_PARTEI
    A = _A(); f = FRAKTION_DER_PARTEI.get(p); ax_ = A.G[g]["achsen"]; ax = next(iter(ax_), None)
    stufen_g = bool(ax_) and not ax_[ax]["betrag"]
    h_alt = A.haltung(p, g); fest = A.SPIELER_ZIEL.setdefault(g, {})
    alte_opt = fest.get(p) if stufen_g else None
    # ohne frühere Festlegung ist die alte Stufe die gezeigte Haltung, ein Schritt vom Stand in ihre Richtung oder die aus der Position
    if stufen_g and alte_opt is None:
        a0 = ziel_auto(p, g); s0 = ax_[ax]["start"]; r0 = (a0 > s0) - (a0 < s0)
        alte_opt = a0 if r0 == h_alt else max(0, min(len(ax_[ax]["opts"]) - 1, s0 + h_alt))
    if ziel_opt is None:
        fest.pop(p, None); s.haltung_ziel.pop((p, g), None); neu_opt = ziel_auto(p, g)
    else: fest[p] = ziel_opt; s.haltung_ziel[(p, g)] = ziel_opt; neu_opt = ziel_opt if stufen_g else None
    neu = A.haltung(p, g)
    if (neu_opt == alte_opt if stufen_g else neu == h_alt): return False
    ziel = A.ZIEL.get(p) or []; hm = {m: TH.haltung_milieu(m, g) for m in ziel}
    stufen = {m: (MI._stufe(m, ax) if ax else "kern") for m in W.MIL}
    pos_neu = dict(A.POS[p])
    if stufen_g:
        alt_pos = dict(A.POS[p]); position_aus_haltung(p, g, neu_opt, alte_opt); pos_neu = dict(A.POS[p]); A.POS[p].update(alt_pos); A.wr_leeren()
    weiter = {}
    for m in W.MIL:
        aus_ = sum(abs(pos_neu[a_] - sum(W.M.D["spannen"][m][a_][:2]) / 2) - abs(A.POS[p][a_] - sum(W.M.D["spannen"][m][a_][:2]) / 2) for a_ in ax_ if a_ in pos_neu)
        if aus_ > 0: weiter[m] = min(1.0, aus_ / 25.0)
    ki = A.ki_eigen(p, g) and neu != h_alt
    koal = tuple(s.regierung.get("koalition") or ())
    partner = [q for q in koal if f in koal and q != f and _V.HAUPT.get(q) in A.POS and A.ki_eigen(_V.HAUPT[q], g) and A.haltung(_V.HAUPT[q], g) == -neu and neu != 0 and neu != h_alt]
    if neu == h_alt: hm = {m: 0 for m in ziel}   # nur weiter in dieselbe Richtung, kein Seitenwechsel
    s.haltung_seit = getattr(s, "haltung_seit", {})
    haltung_folgen(s, f, p, g, neu, neu_opt, alte_opt, weiter, stufen, ki, ziel, hm, partner)
    if f in _V.F and _V.HAUPT.get(f) == p: _V.PRIO[f] = A.prioritaeten(p)
    return True

def festlegung_mitnehmen(s, klein, gross, art, vor=False):
    """208 Festgelegte Haltungen von klein gehen bei einer Fusion auf gross über, vor heißt, sie gelten auch gegen die von gross."""
    ziel_ = _A().SPIELER_ZIEL
    for d in (getattr(s, "haltung_ziel", None) or {}, getattr(s, "haltung_neu", None) or {}):
        for (p, g), z in list(d.items()):
            if p != klein: continue
            d.pop((p, g))
            if art == "fusion" and (vor or (gross, g) not in d): d[(gross, g)] = z
    for g, fest in ziel_.items():
        z = fest.pop(klein, None)
        if z is not None and art == "fusion" and (vor or gross not in fest): fest[gross] = z
    _A().wr_leeren()

def chef_und_partei(s):
    """235 (Pascal, 31. Dezember 2026) In einer Personenpartei haben Chef und Partei immer dieselbe Position. Ändert die Partei etwas, geht der Chef
    mit, ein neuer Chef und ein Gründer bringen ihre Position mit."""
    from .politiker import chef
    A = _A(); erst = getattr(s, "partei_chef", None) is None
    if erst: s.partei_chef = {}
    neu = False
    for p in list(A.POS):
        c = chef(s, p)
        if not c: continue
        war = s.partei_chef.get(p); s.partei_chef[p] = c["name"]
        if A.TYP.get(p) != "Personen" or c.get("pos") is None: continue
        if erst or war == c["name"]: c["pos"].update({a: float(A.POS[p][a]) for a in A.POS[p] if a in c["pos"]}); continue
        for a in A.POS[p]:
            if a not in c["pos"] or abs(A.POS[p][a] - c["pos"][a]) < 0.5: continue
            A.POS[p][a] = float(c["pos"][a]); neu = True
            if a in W.M.D["positionen"].get(p, {}): W.M.D["positionen"][p][a] = float(c["pos"][a])
    if neu:
        A.wr_leeren()
        if getattr(s, "listen", None): W.setze_listen(s.listen)

def haltungen_woche(s):
    """Beim Wochenwechsel werden die vorgemerkten Haltungen der Spieler gültig (Doc Gründung und Position einer Partei)."""
    for (p, g), z in list(getattr(s, "haltung_neu", {}).items()):
        s.haltung_neu.pop((p, g))
        if SP.ist(p) and p in _A().POS: haltung_festlegen(s, p, g, z)

# ---- v338 (Lücke 42) Parteityp neu bestimmen (Doc Parteitypen, Reihenfolge beim Neubestimmen ohne Stufe 1 und 2) ----
BRUECKE_STRENG = "bruecke_neu" in (__import__("os").environ.get("KT_AUS") or "").split(",")
def bruecke(ziel, verh):
    """428 (Entscheidung von Pascal vom 25. Dezember 2026). Was der Brückenpartei im Weg steht, None wenn die Milieus passen. Kein Paar darf verfeindet
    sein, und mindestens ein Paar steht bei 0, sonst gibt es nichts zu überbrücken. Vorher mussten alle Paare bei 0 stehen, KT_AUS=bruecke_neu."""
    v = [verh(a, b) or 0 for i, a in enumerate(ziel) for b in ziel[i + 1:]]
    if any(x < 0 for x in v): return "ziele_verfeindet"
    if 0 not in v or BRUECKE_STRENG and any(v): return "ziele_ohne_bruecke"
def chef_praegt(s, p):
    """217 Ein Chef prägt seine Partei, wenn er bekannter ist als jeder andere in ihr."""
    from . import politiker as PO
    ch = PO.chef(s, p); return bool(ch) and all(q["bek"] <= ch["bek"] for q in PO.aktive(s, p))
def typ_neu(s, p, anlass=""):
    """Stufe 3 Brücke, wenn die Zielmilieus eine Brücke ergeben (bruecke), Stufe 4 Klientel, wenn die Partei Kerninteressen höher gewichtet
    als die Achsen, sonst Programm. Gemessen an den Milieus der Mitglieder (Ü: Zielmilieus)."""
    A = _A()
    ziel = A.ZIEL.get(p) or []
    alt = A.TYP.get(p)
    if alt == "Personen" and anlass in ("Fusion", "Chefwechsel") and chef_praegt(s, p): return   # 217 der neue Chef prägt sie weiter
    if bruecke(ziel, lambda a, b: A.REL[a].get(b, 0)) is None: neu = "Brücke"
    else:
        ki = sum(1 for g in A.KI_MIL if A.ki_eigen(p, g) and A.haltung(p, g) != 0)
        kern = sum(1 for a, v in A.ST.get(p, {}).items() if v == 3)
        neu = "Klientel" if ki >= 2 and ki > kern and (len(ziel) == 1 or alt == "Klientel") else "Programm"   # 217 Klientel nur mit klarem Milieu
    if neu != alt:
        A.TYP[p] = neu
        if neu == "Klientel": MM.KLIENTEL.add(p)
        else: MM.KLIENTEL.discard(p)
        s.melde(f"{p} wird {neu}partei" + (f" ({anlass})" if anlass else ""))

def protest_regiert(s):
    """Nach der ersten Regierungsbeteiligung einer Protestpartei wird ihr Typ neu bestimmt."""
    A = _A()
    from .regierung import _V
    for f in s.regierung.get("koalition") or ():
        for p in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)]):
            if p and A.TYP.get(p) == "Protest": typ_neu(s, p, "erste Regierungsbeteiligung")

def protest_ziele(s):
    """Protestparteien nehmen als Zielmilieus die bis zu 4 Milieus, deren Lebenslagen am unzufriedensten mit der Regierung sind
    (−1 und −2 gelten weiter). Jährlich (Ü)."""
    A = _A()
    from . import land as LD
    unz = sorted(W.MIL, key=lambda m: LD.ergebnis(s, m))
    for p, t in list(A.TYP.items()):
        if t != "Protest" or p not in MM.ZIELMILIEUS: continue
        ziel = []
        for m in unz:
            if len(ziel) >= 4: break
            if all(A.REL[m].get(z, 0) > -1 for z in ziel): ziel.append(m)
        if ziel and sorted(ziel) != sorted(MM.ZIELMILIEUS[p]):
            MM.ZIELMILIEUS[p] = list(ziel); A.D["ZIEL"][p] = list(ziel)
