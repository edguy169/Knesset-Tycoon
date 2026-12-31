"""316 (Nachtrag 3 zu Folgeauftrag zu v40, Punkt 3, Entscheidung von Pascal vom 14. Dezember 2026, Schalter KT_AN=verhindern, nach der
Messung Standard). Verhindern wird belohnt wie Durchsetzen.

Maß ist die Drohung aus dem Doc (Wählermodell, Drohung), Schärfe mal Macht, Macht ist die Chance der fordernden Partei zu regieren, in
der Regierung 1. Senkt eine Partei die Drohung gegen ein Milieu oder eine Lebenslage, wird ihr das angerechnet wie ein durchgesetztes
Gesetz, das den Wunsch erfüllt (Freude des Milieus beim Beschluss, halbe Stärke, plus das Viertel für die einbringende Partei, beides an
die verhindernde Partei, weil sie allein gehandelt hat). Es zählt nur, was sonst durchgekommen wäre. Die Drohung des Doc gilt nur für
Kerninteressen, die Erweiterung auf die Lebenslagen ist Teil der Entscheidung (Gewicht ist der Anteil der Lebenslage im Milieu).

Sichtbarkeit. Regierung ablehnen, Koalition verlassen und Neuwahl auslösen sind immer sichtbar. Blockieren in der Abstimmung und im
Kabinett ist nur sichtbar, wenn die Partei es öffentlich macht, das kostet Groll bei der blockierten Partei. Volkstribun immer öffentlich,
Strippenzieher nie, die übrigen wägen Gewinn gegen Groll ab, ohne Schwelle. Die Gegenwirkung (Ärger über das Verweigern) bleibt."""
import os
from . import regierung, spieler as SP
_V = regierung._V

AN = "verhindern" not in (os.environ.get("KT_AUS") or "").split(",")   # Standard seit 15. Dezember 2026, Bildung und Kabinett neu gefasst (326), Messschalter KT_AUS=verhindern
FAKTOR = float(os.environ.get("KT_VERH_FAKTOR", "9.375"))   # (S) 1,25 mal halbe Freude eines ganzen Kerninteresses (15), siehe oben
GROLL = float(os.environ.get("KT_VERH_GROLL", "5"))         # (S) Groll der blockierten Partei beim Öffentlichmachen
GROLL_IN_REIZ = 0.2                                          # (S) Umrechnung Groll in Laune der eigenen Zielmilieus für die Abwägung


def _A():
    import sys
    return sys.modules["abgeleitet"]


def _gesetze_milieu(m):
    """Gesetze, an denen das Milieu hängt, mit gewünschter Richtung und Gewicht (Kerninteresse 1, Lebenslage Anteil im Milieu)."""
    from . import land as LD
    A = _A(); out = []
    for g, (mils, hm) in A.KI_MIL.items():
        if m in mils and g in A.G: out.append((g, hm, 1.0))
    for k, gs in LD.LL_GESETZE.items():
        w = LD.PROFIL.get(m, {}).get(k, 0) / 100
        if w <= 0: continue
        for g, r in gs:
            if g in A.G: out.append((g, r, w))
    return out


def _schaerfe(p, g, hm):
    from . import themen as TH
    try: return TH._schaerfe(p, g, hm)
    except Exception: return 0.0


def _macht(f, gov):
    if f in gov: return 1.0
    if not _V.SITZE.get(f): return 0.0
    if f in _V.KANDIDAT: return 0.5
    return 0.3 if any(_V.LAGER.get((f, k)) for k in _V.KANDIDAT) else 0.0


def drohung(gov, m):
    """Je Gesetz des Milieus die Drohung bei Regierung gov (Menge von Fraktionen). Ergebnis Gesetz -> (Drohung, Gewicht)."""
    A = _A(); out = {}
    for g, hm, w in _gesetze_milieu(m):
        dr = max([_schaerfe(_V.HAUPT[f], g, hm) * _macht(f, gov) for f in _V.F if _V.HAUPT.get(f) in A.POS and _V.SITZE.get(f)] or [0.0])
        if dr > out.get(g, (0.0, 0.0))[0]: out[g] = (dr, w)
    return out


def gewinn(gov_ohne, gov_mit):
    """Gutschrift je Milieu, wenn statt gov_mit (was sonst gekommen wäre) gov_ohne gilt."""
    from . import waehler as W
    out = {}
    for m in W.MIL:
        a, b = drohung(gov_mit, m), drohung(gov_ohne, m)
        # je Milieu die größte Senkung über seine Gesetze, nicht die Summe. Eine Regierung beschließt etwa 6 Gesetze im Jahr, wer sie
        # verhindert, verhindert nicht jedes Gesetz, das eine ihrer Parteien will (Messung v467, mit der Summe bis 97 je Anlass)
        v = max([w * max(0.0, dr - b.get(g, (0.0, 0.0))[0]) for g, (dr, w) in a.items()] or [0.0])
        if v > 1e-6: out[m] = FAKTOR * v
    return out


def _gutschrift(s, f, gew, was, sichtbar=True, gegen=None):
    if not gew: return
    if not sichtbar: return
    for m, v in gew.items(): s.reize.append([m, v, f, 0.0])
    log = s.__dict__.setdefault("verhindern_log", [])
    log.append((s.datum.isoformat(), f, was, {m: round(v, 2) for m, v in gew.items()}, tuple(gegen or ())))
    mil = ", ".join(sorted(gew, key=lambda m: -gew[m])[:3])
    s.melde(f"{f} verhindert {was}" + (f" gegen {'+'.join(gegen)}" if gegen else "") + f" (Schutz für {mil})")


def oeffentlich(s, f, gew, gegen):
    """Macht die Partei die Blockade öffentlich? Nach dem Typ des Chefs, die übrigen wägen ohne Schwelle ab (Gewinn bei den eigenen
    Zielmilieus gegen den Groll)."""
    typ = (_V.CH.get(f) or {}).get("typ")
    if typ == "Volkstribun": return True
    if typ == "Strippenzieher": return False
    ziel = set(_A().ZIEL.get(_V.HAUPT.get(f), []))
    g_eigen = sum(v for m, v in gew.items() if m in ziel)
    return g_eigen > GROLL_IN_REIZ * GROLL * len([q for q in gegen if q != f])


def _groll(s, f, gegen):
    from . import politiker as PO
    cf = PO.chef(s, _V.HAUPT.get(f))
    for q in gegen:
        cq = PO.chef(s, _V.HAUPT.get(q))
        if cf and cq and cq is not cf: PO.groll_person(cq, cf["name"], GROLL)


def bildung(s, r, sz=None):
    """326 (Folgeauftrag zu v41, Punkt 2, ersetzt die Regel aus 316 für die Bildung). Zum Verhindern gehört, aktiv etwas zu tun.
    Gutschrift nur, wenn a die Option wirklich verhandelt wurde (Versuche der Bildung, nicht jede rechnerische Mehrheit), b die Partei
    darauf angesprochen war und nicht ja sagte (Partner oder Tolerierer), c ihr Nein entscheidend war (alle anderen sagten ja). Dazu die
    gebildete Regierung, die an der Neuwahl scheiterte, wenn genau eine Partei lieber wählen wollte (bildung_log). Gezählt wird gegen das
    Ergebnis der Bildung (gebildete Regierung oder keine). Je Partei der Mittelwert über ihre Fälle. Immer sichtbar."""
    if not AN and not NEIN_GROLL: return
    final = set(r.get("combo") or ()) if r.get("combo") else set()
    kand = []
    for kopf, c, antw, *_ in list(_V.VERSUCHE):
        if antw == "ok" or not isinstance(antw, dict): continue
        nein = [x.lstrip("~") for x, a in antw.items() if a != "ja"]
        if len(nein) != 1: continue
        P = {x for x in c if not str(x).startswith("~")}
        kand.append((nein[0], P, "Versuch"))
    for voll, wer in getattr(s, "bildung_log", []) or []:
        if len(wer) == 1: kand.append((wer[0], {x for x in voll.split("+") if not x.startswith("~")}, "Neuwahl"))
    _nein_groll(s, sorted({f for f, c, art in kand if not (f in final and c <= final)}))
    sam = {}
    for f, c, art in kand:
        if f in final and c <= final: continue
        sam.setdefault(f, []).append((gewinn(final, c), c))
    if not AN: return
    for f, xs in sam.items():
        gw = {}
        for g_, c in xs:
            for m, v in g_.items(): gw[m] = gw.get(m, 0.0) + v / len(xs)
        geg = sorted({x for _, c in xs for x in c if x != f and x not in final})
        _gutschrift(s, f, gw, "eine Regierung", True, geg)


NEIN_GROLL = "nein_groll" not in (os.environ.get("KT_AUS") or "").split(",")   # 331 Standard seit Folgeauftrag zu v44 (FBK), Messschalter KT_AUS=nein_groll
def _nein_groll(s, wer):
    """331 (FBG eingeschränkt, Werte S). Lehnt der Chef eine wirklich verhandelte Option ab (Bedingungen wie 326 a bis c), grollen die
    Politiker der eigenen Partei mit Ämtergewicht über 1 (Karrieristen 2, Egoisten und Strippenzieher 1,5) ihrer Partei, 15 mal
    Ämtergewicht. Austritt und Wechsel laufen über die vorhandenen Schwellen nach Typ. Kein Groll der Gruppen, keine Wirkung auf die
    Wähler. Vorbild die sechs Abgeordneten Bennetts, die im Dezember 2026 zu Eisenkot gingen. Gilt auch, wenn AN (Verhindern) aus ist"""
    if not NEIN_GROLL: return
    from . import politiker as PO
    for f in wer:
        p = _V.HAUPT.get(f)
        if not p: continue
        for q in PO.aktive(s, p):
            if q.get("chef"): continue
            at = PO.AMT_TYP.get(q["typ"], 1)
            if at > 1: PO.groll_partei(q, p, 15 * at)
        s.__dict__.setdefault("nein_groll_log", []).append((s.datum.isoformat(), f))


def austritt(s, f, koal_vorher, sz):
    """Verlässt f die Koalition oder löst eine Neuwahl aus. Zählt nur, wenn die übrigen danach keine Mehrheit haben (sonst kommt die
    Drohung trotzdem durch). Immer sichtbar."""
    if not AN: return
    rest = [x for x in koal_vorher if x != f]
    if sum(sz.get(x, 0) for x in rest) >= 61: return
    gw = gewinn(set(), set(koal_vorher))
    _gutschrift(s, f, gw, "die Politik der Regierung", True, rest)


def _gew_vorlage(g, d):
    """Gutschrift je Milieu für ein verhindertes Gesetz g in Richtung d. Schärfe der Vorlage nach Stufen, Macht 1."""
    from . import waehler as W
    A = _A(); out = {}
    ax = A.G[g]["achsen"]
    if not ax: sch = 1.0
    else:
        e0 = next(iter(ax.values()))
        sch = 0.5 if e0["betrag"] else min(1.0, abs(d) / max(1, len(e0["opts"]) - 1))
    for m in W.MIL:
        v = max([w * sch for gg, hm, w in _gesetze_milieu(m) if gg == g and d * hm < 0] or [0.0])
        if v > 1e-6: out[m] = FAKTOR * v
    return out


def blockade(s, f, g, d, gegen, wo):
    """Blockade einer Vorlage in der Abstimmung oder im Kabinett. Sichtbar nur, wenn öffentlich gemacht."""
    if not AN: return
    key = (f, g, d, s.regierung.get("seit") or str((s.regierung.get("koalition") or ("",))[0]))
    gesehen = s.__dict__.setdefault("verhindern_gesehen", set())
    if wo == "Kabinett":
        if key in gesehen: return
        gesehen.add(key)
    gw = _gew_vorlage(g, d)
    if not gw: return
    gegen = [q for q in gegen if q != f]
    if SP.fuehrt(f):   # der Spieler entscheidet selbst, ob er es öffentlich macht (Änderung 326), im nächsten Zug
        pub = False
        SP.frage_spaeter(s, SP.fuehrt(f), "oeffentlich", "Abstimmung", {"gesetz": g, "richtung": d, "wo": wo, "gegen": gegen, "schutz": sorted(gw, key=lambda m: (-gw[m], m))[:3]},
                         ["oeffentlich", "still"], standard="still", wochen=2, schluessel=(g, d), intern={"f": f, "gewinn": gw, "was": f"{g} ({wo})", "gegen": gegen})
    else: pub = oeffentlich(s, f, gw, gegen)
    s.__dict__.setdefault("verhindern_blockaden", []).append((s.datum.isoformat(), f, g, d, wo, pub))
    if not pub: return
    from . import ansehen; ansehen.verhindert(s, f, g, d)   # 69
    _groll(s, f, gegen)
    _gutschrift(s, f, gw, f"{g} ({wo})", True, gegen)
