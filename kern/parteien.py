"""Block J, Haltung neuer Parteien, Position aus den Haltungen und Programmwechsel über die Zielmilieus (Doc v336,
Haltung neuer Parteien, Gründung und Position einer Partei, Parteitypen Zeile Wachsen).
Ü: das Streitgesetz einer Abspaltung ist das Kerninteresse mit dem größten Unterschied zwischen Flügel und Mutter."""
import sys
from . import waehler as W, modell as MM

def _A(): return sys.modules["abgeleitet"]
class _POL:
    def __getattr__(self, k):
        from . import politiker as _p; return getattr(_p, k)
_PO_ = _POL()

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

def programmwechsel(s, nur=None, nach_chefwechsel=False):
    """Druck der Mitglieder auf die Zielmilieus, vor jeder Knessetwahl (beim Ereignis Listen). Ein Milieu, das kein
    Zielmilieu ist und mehr Mitglieder hat als das schwächste, kommt dazu, wenn Platz ist und es zu keinem Zielmilieu
    bei −1 oder −2 steht. Sonst ersetzt es das schwächste, außer der Chef ist ein Überzeugter. Wer verliert, +15 Groll."""
    A = _A()
    from .politiker import chef
    from .regierung import _V
    from .politiker import FRAKTION_DER_PARTEI
    for p, f in getattr(s, "fin", {}).items():
        if nur is not None and p != nur: continue   # v338 (Lücke 147) auch gleich nach einer Fusion und nach jedem Chefwechsel
        mit = f.get("mitglieder") or {}
        ziel = list(MM.ZIELMILIEUS.get(p) or [])
        if not ziel or not mit: continue
        # v338 (Befund 108, Entscheidung vom 4. Dezember 2026) ein Zielmilieu, in dem die Partei die stärkste Liste ist, wird nie aufgegeben,
        # ein neues kommt dort nur dazu, wenn im Typ Platz ist
        Lp = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if p in ps), p)
        wmil = getattr(s, "wahl_milieu", None) or {}
        def _stark(m): return bool(wmil) and wmil.get(Lp, {}).get(m, 0.0) > 0 and wmil.get(Lp, {}).get(m, 0.0) >= max(d.get(m, 0.0) for d in wmil.values())
        tauschbar = [m for m in ziel if not _stark(m)]
        schwach = min(tauschbar or ziel, key=lambda m: mit.get(m, 0.0))
        kand = [m for m in mit if m not in ziel and mit[m] > mit.get(schwach, 0.0)
                and all(A.REL[m].get(z, 0) > -1 for z in ziel)]
        ch0 = chef(s, p)
        if nach_chefwechsel and ch0 and ch0["typ"] in ("Egoist", "Volkstribun", "Karrierist"):
            # gleich nach einem Chefwechsel tauschen diese Typen schon, wenn das Milieu mehr Wähler der Partei hat als das schwächste
            L = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if p in ps), p)
            wm = (getattr(s, "wahl_milieu", None) or {}).get(L, {})
            kand += [m for m in wm if m not in ziel and m not in kand and wm[m] > wm.get(schwach, 0.0) and all(A.REL[m].get(z, 0) > -1 for z in ziel)]
        if not kand: continue
        m = max(kand, key=lambda x: mit.get(x, 0.0))
        ch = chef(s, p); typ = A.TYP.get(p, "Programm")
        fr = FRAKTION_DER_PARTEI.get(p)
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
        s.melde(f"{p} nimmt {m} als Zielmilieu auf" + (f" und gibt {schwach} auf" if schwach not in ziel else ""))

# ---- v338 (Lücke 16) Haltung ändern beim Computer, nach Gewinn und Kosten ----
ACHSE_AERGER = {"kern": 7.5, "neben": 2.5, "rand": 1.0}
ACHSE_GROLL = {"kern": 30, "neben": 15, "rand": 5}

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
            if p not in A.POS or p not in MM.ZIELMILIEUS or not _V.SITZE.get(f): continue
            if s.haltung_seit.get((p, g)) and s.datum < s.haltung_seit[(p, g)]: continue
            ziel = A.ZIEL.get(p) or []
            if not ziel: continue
            h = A.haltung(p, g)
            hm = {m: TH.haltung_milieu(m, g) for m in ziel}
            mehr = sum(hm.values())
            neu = 0 if mehr == 0 else (1 if mehr > 0 else -1)
            if neu == h: continue
            w = 1.0 / len(ziel)
            gewinn = 20 * sum(w * TH.gewicht_milieu(m, g) / 0.1 * hm[m] * (neu - h) / 2 for m in ziel)
            if gewinn <= 0: continue
            kosten = 0.0; ax = next(iter(A.G[g]["achsen"]), None)
            stufen = {m: (MI._stufe(m, ax) if ax else "kern") for m in W.MIL}
            alte = [m for m in W.MIL if h != 0 and TH.haltung_milieu(m, g) == h]
            kosten += sum(ACHSE_AERGER[stufen[m]] * (w if m in ziel else 0.0) for m in alte)
            ki = A.ki_eigen(p, g)
            if ki: kosten += 15
            # v338 (Befund 109, Entscheidung vom 4. Dezember 2026) Ärger der Partner in der Koalition, deren Zielmilieus das Gesetz als
            # Kerninteresse haben und die die alte Haltung wollen, +15 Kosten je Partner wie ein gebrochenes Versprechen (Ü)
            koal_ = tuple(s.regierung.get("koalition") or ())
            partner_ = [q for q in koal_ if f in koal_ and q != f and _V.HAUPT.get(q) in A.POS and A.ki_eigen(_V.HAUPT[q], g)
                        and A.haltung(_V.HAUPT[q], g) == -neu and neu != 0] if f in koal_ else []
            kosten += 15 * len(partner_)
            kosten += sum(ACHSE_GROLL[stufen[m]] for m in ziel if hm[m] == -neu and hm[m] != 0) * w / 4
            typ = _V.CH[f]["typ"]; ti, ta, tst = TG.get(typ, (1, 1, 1))
            if A.TYP.get(p) == "Programm": kosten *= 2
            if typ == "Überzeugter" and ax and A.w(p, ax) == 3: kosten *= 3
            if gewinn * tst - kosten * ti <= 0: continue
            # umschwenken
            A.HALTUNG_DYN.setdefault(g, {})[p] = neu
            e = A.G[g]["achsen"].get(ax) if ax else None
            if e and not e["betrag"] and neu:
                opt = max(0, min(len(e["opts"]) - 1, e["start"] + neu))
                vorher = dict(A.POS[p]); position_aus_haltung(p, g, opt)
                for a in A.POS[p]:
                    if a in W.M.D["positionen"].get(p, {}): W.M.D["positionen"][p][a] += A.POS[p][a] - vorher[a]
            for m in alte: s.reize.append([m, -ACHSE_AERGER[stufen[m]] - (15 if ki and m in ziel else 0), f])
            fr = FRAKTION_DER_PARTEI.get(p, f)
            for m in ziel:
                if hm[m] == -neu and hm[m] != 0:
                    for a in ("prag", "prinz", "kompr"):
                        _PO_.gruppen_groll_plus(s, fr, m, a, ACHSE_GROLL[stufen[m]])   # v338 (Lücke 249)
            from . import politiker as _PO; _PO.groll_gegen(s, g, neu, [p])   # v338 (Abweichung 36) neue Haltung gegen seine Position
            for q in partner_:   # v338 (Befund 109) Zufriedenheit des Partners −15, halb so viel wie eine verlorene Bedingung (Ü)
                if q in getattr(s, "zufrieden", {}): s.zufrieden[q] = max(0.0, s.zufrieden[q] - 15)
            s.haltung_seit[(p, g)] = s.datum + datetime.timedelta(days=365)
            nd_ = A.doc_vorzeichen(g, neu)   # v338 (Lücke 204) Anzeige in Doc-Vorzeichen
            s.melde(f"{p} ändert die Haltung zu {g} auf {'dafür' if nd_ > 0 else ('dagegen' if nd_ < 0 else 'neutral')}")

# ---- v338 (Lücke 42) Parteityp neu bestimmen (Doc Parteitypen, Reihenfolge beim Neubestimmen ohne Stufe 1 und 2) ----
def typ_neu(s, p, anlass=""):
    """Stufe 3 Brücke, wenn die Zielmilieus bei 0 zueinander stehen, Stufe 4 Klientel, wenn die Partei Kerninteressen höher gewichtet
    als die Achsen, sonst Programm. Gemessen an den Milieus der Mitglieder (Ü: Zielmilieus)."""
    A = _A()
    ziel = A.ZIEL.get(p) or []
    alt = A.TYP.get(p)
    if len(ziel) >= 2 and all(A.REL[a].get(b, 0) == 0 for i, a in enumerate(ziel) for b in ziel[i + 1:]): neu = "Brücke"
    else:
        ki = sum(1 for g in A.KI_MIL if A.ki_eigen(p, g) and A.haltung(p, g) != 0)
        kern = sum(1 for a, v in A.ST.get(p, {}).items() if v == 3)
        neu = "Klientel" if ki >= 2 and ki > kern else "Programm"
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
