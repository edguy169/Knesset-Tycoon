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
    # v338 (Befund 113, Entscheidung vom 4. Dezember 2026) der regelmäßige Druck der Mitglieder läuft über das Konto in richtung().
    # Hier bleiben nur Fusion und Chefwechsel, der schnelle Tausch nach einem Chefwechsel nur bei jungen Parteien und Personenparteien
    if nur is None: return
    for p, f in getattr(s, "fin", {}).items():
        if nur is not None and p != nur: continue   # v338 (Lücke 147) auch gleich nach einer Fusion und nach jedem Chefwechsel
        if nach_chefwechsel and not (_jung(s, p) or _A().TYP.get(p) == "Personen"): continue
        mit = f.get("mitglieder") or {}
        ziel = list(MM.ZIELMILIEUS.get(p) or [])
        if not ziel or not mit: continue
        # v338 (Befund 108, Entscheidung vom 4. Dezember 2026) ein Zielmilieu, in dem die Partei die stärkste Liste ist, wird nie aufgegeben,
        # ein neues kommt dort nur dazu, wenn im Typ Platz ist
        Lp = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if p in ps), p)
        wmil = getattr(s, "wahl_milieu", None) or {}
        def _stark(m): return bool(wmil) and wmil.get(Lp, {}).get(m, 0.0) > 0 and wmil.get(Lp, {}).get(m, 0.0) >= max(d.get(m, 0.0) for d in wmil.values())
        tauschbar = [m for m in ziel if not _stark(m) and not _gesperrt(s, p, m)]
        schwach = min(tauschbar or ziel, key=lambda m: mit.get(m, 0.0))
        kand = [m for m in mit if m not in ziel and mit[m] > mit.get(schwach, 0.0) and not _gesperrt(s, p, m)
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
        _sperren(s, p, m, schwach if schwach not in ziel else None)
        s.melde(f"{p} nimmt {m} als Zielmilieu auf" + (f" und gibt {schwach} auf" if schwach not in ziel else ""))


# ---- v338 (Befund 113, Entscheidung vom 4. Dezember 2026) Druck und Gegendruck beim Zielmilieu ----
POL_GEWICHT = 0.2      # (S) Zug eines Politikers, mal Bekanntheit durch 100
SPERRE_JAHRE = 8       # (S) ein aufgegebenes Milieu kommt so lange nicht zurück, ein neues geht so lange nicht
BLOCK_GROLL = 2.0      # (S) Groll je 4 Wochen mal (Gegendruck durch Druck), höchstens mal 3
JUNG_JAHRE = 8         # (Ü) zwei Legislaturen
TREUE = 0.25           # (S) Gegendruck aus dem eigenen Programm gegen jeden Wechsel, Parteien drehen sich nicht nur nach den Wählern
NEU_ANTEIL = 0.25      # (S) Anteil der erreichbaren neuen Wähler, den eine Abspaltung erwarten kann
MIN_SITZE = 4          # (S) erwartete Sitze, ab denen einer mit seinem Flügel geht, sonst tritt er nach den üblichen Regeln aus

def _jung(s, p):
    seit = getattr(s, "partei_seit", {}).get(p)
    return seit is not None and (s.datum - seit).days < JUNG_JAHRE * 365

def _gesperrt(s, p, m): return (getattr(s, "ziel_sperre", {}) or {}).get((p, m), s.datum) > s.datum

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
    """Wähler des Milieus, in dessen Spannen die Position des Politikers liegt (Ü), minus die, die die Partei schon wählen."""
    if not all(W.M.D["spannen"][m][ax][0] <= q["pos"][ax] <= W.M.D["spannen"][m][ax][1] for ax in "SNRWF"): return 0.0
    wb = sum(R["wb"] * R["anteile"].get(m, 0) for R in W.M.D["regionen"].values())
    return wb - ((getattr(s, "wahl_milieu", {}) or {}).get(L, {}).get(m, 0.0))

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
        tauschbar = [m for m in ziel if not stark(m) and not _gesperrt(s, p, m)]
        weg = None if platz else (min(tauschbar, key=lambda m: anteil.get(m, 0.0)) if tauschbar else None)
        pol = [q for q in PO.aktive(s, p)]
        wunsch = {}
        for q in pol:
            if q["typ"] in ("Egoist", "Volkstribun") and q["bek"] >= 40:
                if not platz and weg is None: continue   # kein Wechsel möglich, also auch kein Ziel
                # er zieht dorthin, wo jemand mit seiner Position die meisten Wähler fände (Spannen des Milieus), nicht die alte Partei
                kand = [(_potenzial_person(s, q, L, m), m) for m in W.MIL if m not in ziel and not _gesperrt(s, p, m)]
                kand = [x for x in kand if x[0] > 0]
                if kand: wunsch[q["name"]] = max(kand)[1]
            elif q["milieu"] in W.MIL and q["milieu"] not in ziel: wunsch[q["name"]] = q["milieu"]
        kandidaten = {m for m in anteil if m not in ziel and m in W.MIL} | set(wunsch.values())
        def druck(m):
            return anteil.get(m, 0.0) + sum(POL_GEWICHT * q["bek"] / 100 for q in pol if wunsch.get(q["name"]) == m)
        def gegen(m):
            if not platz and weg is None: return 99.0
            geg = {z for z in ziel if A.REL[z].get(m, 0) <= -1} | ({weg} if weg else set())
            return TREUE + sum(anteil.get(z, 0.0) for z in geg) + sum(POL_GEWICHT * q["bek"] / 100 * (2 if q["typ"] == "Überzeugter" else 1)
                                                            for q in pol if q["milieu"] in geg and q["name"] not in wunsch)
        for m in kandidaten:
            if _gesperrt(s, p, m): continue
            d_, g_ = druck(m), gegen(m)
            k = (p, m); kt = s.ziel_konto.get(k, 0.0) + (d_ - g_) * (2 if d_ >= 2 * g_ else 1) * 28 / 365
            s.ziel_konto[k] = max(0.0, kt)
            if s.ziel_konto[k] >= 1.0:
                neu = list(ziel) + [m] if platz else [x if x != weg else m for x in ziel]
                fr = PO.FRAKTION_DER_PARTEI.get(p)
                if fr and weg:
                    for a in ("prag", "prinz", "kompr"): PO.gruppen_groll_plus(s, fr, weg, a, 15)
                MM.ZIELMILIEUS[p] = neu; A.D["ZIEL"][p] = list(neu); _sperren(s, p, m, weg)
                for x in list(s.ziel_konto):
                    if x[0] == p: s.ziel_konto[x] = 0.0
                s.melde(f"{p} nimmt {m} als Zielmilieu auf" + (f" und gibt {weg} auf" if weg else ""))
                break
        # blockierte Egoisten und Volkstribunen
        for q in pol:
            m = wunsch.get(q["name"])
            if not m or q["typ"] not in ("Egoist", "Volkstribun"): continue
            # dem Chef einer Personenpartei gehört die Partei, der Chef der stärksten Liste hat nichts zu gewinnen
            if q.get("chef") and (A.TYP.get(p) == "Personen" or (s.sitze.get(L, 0) and s.sitze.get(L, 0) >= max(s.sitze.values()))): continue
            d_, g_ = druck(m), gegen(m)
            if g_ < d_: continue
            PO.groll_partei(q, p, BLOCK_GROLL * min(3.0, g_ / max(d_, 0.01)))
            if q["groll_partei"].get(p, 0.0) < PO.AUSTRITT[q["typ"]][0] or PO.zu_viele_parteien(): continue
            neu_ziel = list(ziel) + [m] if platz else [x if x != weg else m for x in ziel]
            if not platz and weg is None: neu_ziel = [q["milieu"], m] if q["milieu"] != m else [m]
            grs = PO.gruppen(f)
            # Flügel sind die pragmatischen Gruppen seines Milieus (offen für den Wechsel) und die Gruppen des umstrittenen Milieus
            wing = [(mm, aa, w) for mm, aa, w in grs if (mm == q["milieu"] and aa == "prag") or mm == m]
            Lf = next((Lx for Lx, x in PO.FRAKTION_DER_LISTE.items() if x == f), None)
            if not wing or not Lf: continue
            ges_ = sum(w for _, _, w in grs) or 1
            wb_ = sum(R["wb"] for R in W.M.D["regionen"].values()) or 1
            erwartet = sum(w for _, _, w in wing) / ges_ * s.sitze.get(Lf, 0) + NEU_ANTEIL * 120 * max(0.0, _potenzial_person(s, q, L, m)) / wb_
            if erwartet < MIN_SITZE or round(sum(w for _, _, w in wing) / ges_ * s.sitze.get(Lf, 0)) < 2:
                continue
            s.melde(f"{q['name']} verlässt {p} im Streit um die Richtung ({m})")
            PO._spaltung(s, rnd, f, Lf, grs, wing, fuehrer=q, ziel=neu_ziel)
            break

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
