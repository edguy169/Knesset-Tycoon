"""v338 (Lücke 53 Rest) Kommunaler Wahlkampf (Doc Wahlkampf nach Regionen, Kampagnenagentur kommunal, Finanzfenster Kommunalwahlen).
Ab dem Stichtag 14 Wochen vor der Kommunalwahl eines Bezirks wirbt jede Partei, die dort im Rat sitzt oder mindestens 1 % der
Stimmen hat (Ü), in den Regionen des Bezirks. Preise anteilig nach den Wahlberechtigten der Region an allen. Die Ausgabengrenze
folgt derselben Staffel wie bei der Knesset, mit der kommunalen Einheit (56 Schekel je Wahlberechtigtem durch 120) und den
Ratssitzen auf 120 hochgerechnet (Ü). Die Agentur wird einmal gebucht, Knessetpreis mal Anteil, die Schwellen im selben
Verhältnis. Der Zuspruch wirkt als Bonus im Nutzen der Partei in der Region, die Mobilisierung auf ihre Stimmen (Ü)."""
import datetime, math
from . import waehler as W, finanzen as FI, wahlkampf as WK, modell as MM, spieler as SP

WOCHEN = 14

def _wb(): return sum(R["wb"] for R in W.M.D["regionen"].values())

def start(s, b, regs, wahltag):
    from . import kommunal as KO
    if not hasattr(s, "wk_kommunal") or s.wk_kommunal is None: s.wk_kommunal = {}
    wb = _wb()
    if SP.MENSCHEN: s.melde(f"Wahlkampf zu den Kommunalwahlen beginnt, Wahltag {wahltag.isoformat()}")   # 465
    for r in regs:
        if r not in W.M.D["regionen"]: continue
        anteil = W.M.D["regionen"][r]["wb"] / wb
        einheit = 56 * s.preis * W.M.D["regionen"][r]["wb"] / 120
        st = KO._stimmen(r, s=s); tot = sum(st.values()) or 1
        rat = s.raete.get(r, {}); n_rat = sum(rat.values()) or 31
        plan = (getattr(s, "kommunal_plan", {}) or {}).get(r)
        for p in W.PARTEIEN:
            if p not in s.fin: continue
            if plan is not None and p not in plan[0]: continue   # v338 (Lücke 182) wer verzichtet, wirbt nicht
            if plan is None and not rat.get(p) and st.get(p, 0) / tot < 0.01: continue
            sitze120 = rat.get(p, 0) * 120 / n_rat
            grenze = FI.grenze_einheiten(round(sitze120), not rat.get(p)) * einheit
            if SP.ist(p):   # der Spieler bucht selbst, in den Städten ohne Agentur, bis er eine nimmt
                s.wk_kommunal[(r, p)] = dict(wahltag=wahltag, budget=grenze, grenze=grenze, agentur=WK.AGENTUR[0][0], agentur_kosten=0.0, anteil=anteil, feld={}, rest={}); continue
            wochen = max(1, min(WOCHEN, (wahltag - s.datum).days // 7))
            stufe = 0
            for i, (mult, kost, ab) in enumerate(WK.AGENTUR):
                if i and (grenze - kost * anteil * wochen) / wochen >= ab * anteil: stufe = i
            mult, kost, _ = WK.AGENTUR[stufe]
            s.wk_kommunal[(r, p)] = dict(wahltag=wahltag, budget=grenze - kost * anteil * wochen, agentur=mult,
                                        agentur_kosten=kost * anteil, anteil=anteil, feld={}, rest={})

def spieler_nachmelden(s):
    """467 Ein Spieler darf überall antreten, auch mit unter 1 % und ohne Sitz, etwa auf einer gemeinsamen Liste. Er bekommt dort dieselbe
    Ausgabengrenze wie jede neue Liste. Vorher fehlte ihm der Eintrag, er konnte nicht werben und sah keine Grenze."""
    wk = getattr(s, "wk_kommunal", None)
    if not wk or not SP.MENSCHEN: return
    plan = getattr(s, "kommunal_plan", None) or {}
    for r, tag in sorted({r: d["wahltag"] for (r, _), d in wk.items() if d["wahltag"] >= s.datum and r not in (getattr(s, "stichwahl", None) or {})}.items()):
        rat = s.raete.get(r, {}); n = sum(rat.values()) or 31; A_ = W.M.D["regionen"][r]["wb"]
        for p in SP.alle():
            if (r, p) in wk or p not in s.fin or r in plan and p not in plan[r][0]: continue
            g = FI.grenze_einheiten(round(rat.get(p, 0) * 120 / n), not rat.get(p)) * 56 * s.preis * A_ / 120
            wk[(r, p)] = dict(wahltag=tag, budget=g, grenze=g, agentur=WK.AGENTUR[0][0], agentur_kosten=0.0, anteil=A_ / _wb(), feld={}, rest={})

def stichwahl_start(s, r, paar, tag):
    """v338 (Abweichung 52) Frist der Stichwahl, werben dürfen nur die Listen der beiden Kandidaten. Beide bekommen 10 kommunale
    Einheiten Staatsgeld, das ist auch ihre Ausgabengrenze. Der Wahlkampf der ersten Runde klingt normal ab, die Agentur läuft weiter."""
    wk = getattr(s, "wk_kommunal", None)
    if wk is None: s.wk_kommunal = wk = {}
    if r not in W.M.D["regionen"]: return
    anteil = W.M.D["regionen"][r]["wb"] / _wb()
    geld = 10 * 56 * s.preis * W.M.D["regionen"][r]["wb"] / 120
    for p in paar:
        if p not in s.fin: continue
        s.fin[p]["konto"] += geld
        d = wk.get((r, p))
        if d: d.update(wahltag=tag, budget=geld)
        else: wk[(r, p)] = dict(wahltag=tag, budget=geld, agentur=WK.AGENTUR[0][0], agentur_kosten=0.0, anteil=anteil, feld={}, rest={})

def woche(s):
    WK._ZK_IDX[0] = WK._zk_index(s)   # Laufzeit, in woche ändert sich kein Politiker
    try: return _woche(s)
    finally: WK._ZK_IDX[0] = None
def frist(s):
    """Stichtag der Kommunalwahlen, je Termin einmal. Mit Spielern läuft das schon vor ihrem Zug (kern/aktionen, zug_beginn)."""
    from .kommunal import BEZIRK
    for b, (regs, _) in BEZIRK.items():
        t = s.termine.get("kommunal " + b)
        if t and t - datetime.timedelta(weeks=WOCHEN) <= s.datum < t - datetime.timedelta(weeks=WOCHEN) + datetime.timedelta(days=7):
            if (getattr(s, "wk_kommunal_frist", None) or {}).get(b) == t: continue
            if SP.MENSCHEN: s.__dict__.setdefault("wk_kommunal_frist", {})[b] = t
            start(s, b, regs, t)
    spieler_nachmelden(s)
def _woche(s):
    from . import kommunal as KO, politiker as PO
    frist(s)
    wk = getattr(s, "wk_kommunal", None)
    if not wk: return
    for (r, p), d in list(wk.items()):
        if s.datum > d["wahltag"]: wk.pop((r, p)); continue
        rest_w = max(1, (d["wahltag"] - s.datum).days // 7 + 1)
        geld = d["budget"] / rest_w
        if d["agentur_kosten"] and not d.get("agentur_bezahlt"): WK._bezahlen(s, [p], d["agentur_kosten"])
        mult = FI.werbe_mult(s, p, d["agentur"])
        if SP.ist(p): _ausfuehren(s, r, p, d, [(a_, k_, x_) for a_, _, k_, x_ in WK.faellig(s, p, "kommunal", r)], mult, W.MIL); continue
        ziele = WK._ziele([p]) or list(W.MIL)
        def grenz(x): return WK.HALB / (x + WK.HALB) ** 2
        Rg = W.M.D["regionen"][r]
        mil = {m: Rg["wb"] * Rg["anteile"][m] for m in W.MIL}
        akt = []
        for art in ("flyer", "plakat"):
            for k in range(2):
                wert = WK.STAERKE[art] * 0.5 ** k * sum(mil[m] * grenz(d["feld"].get(m, 0.0)) for m in ziele)
                akt.append((wert / (WK.PREIS[art] * s.preis * d["anteil"]), art, k))
        # Großveranstaltung mit der Zugkraft der Politiker der Partei, kommunal dazu der Bürgermeisterkandidat (Doc wer zieht, Ü über Partei)
        wert = sum(WK.STAERKE["gross"] * WK.zugkraft(s, [p], r, m) * mil[m] * grenz(d["feld"].get(m, 0.0)) for m in ziele)
        if wert > 0: akt.append((wert / (1.4e6 * Rg["wb"] / (_wb() / 17) * s.preis), "gross", 0))
        akt.sort(key=lambda x: -x[0])
        gebucht = []
        # v338 (Lücke 241) läuft zugleich der Knessetwahlkampf und tritt die Partei dort an, zählt die Aktion zu 2/3 auf die
        # Kommunalgrenze und zu 1/3 auf die Knessetgrenze, die Wirkung zählt für beide voll
        wkn = getattr(s, "wk", None) or {}
        L_n = next((L for L, dn in (wkn.get("listen") or {}).items() if p in dn["ps"]), None)
        teil = (2 / 3) if L_n else 1.0
        for v, art, k in akt:
            preis = (WK.PREIS[art] * s.preis * d["anteil"]) if art != "gross" else 1.4e6 * Rg["wb"] / (_wb() / 17) * s.preis
            if preis * teil > geld or v <= 0: continue
            geld -= preis * teil; gebucht.append((art, k, preis))
        ausgabe = sum(x[2] for x in gebucht)
        if s.fin.get(p, {}).get("gesperrt"): gebucht = []; ausgabe = 0.0   # gesperrtes Konto, keine Werbung (Lücke 84)
        d["budget"] -= ausgabe * teil
        if L_n and p in WK.teile(s): WK.teile(s)[p]["budget"] -= ausgabe * (1 - teil)
        _ausfuehren(s, r, p, d, gebucht, mult, ziele)

def _ausfuehren(s, r, p, d, gebucht, mult, ziele):
    """Aktionen einer Partei in einer Stadt bezahlen und wirken lassen, für Computer und Spieler. gebucht sind (Art, wievielte, Preis)."""
    wkn = getattr(s, "wk", None) or {}
    L_n = next((L for L, dn in (wkn.get("listen") or {}).items() if p in dn["ps"]), None)
    ausgabe = sum(x[2] for x in gebucht)
    if ausgabe: WK._bezahlen(s, [p], ausgabe)
    for m in list(d["feld"]): d["feld"][m] *= 0.5
    for art, k, preis in gebucht:
        for m in (W.MIL if art != "gross" else ziele):
            x = WK.STAERKE[art] * 0.5 ** k * mult * (WK.zugkraft(s, [p], r, m) if art == "gross" else 1.0)
            if x <= 0: continue
            d["feld"][m] = d["feld"].get(m, 0.0) + x; d["rest"][m] = d["rest"].get(m, 0.0) + 0.1 * x
            if L_n:   # v338 (Lücke 241) Wirkung auch für die Knessetwahl in dieser Region
                Wn = wkn["w"][L_n]
                Wn["feld"][(r, m)] = Wn["feld"].get((r, m), 0.0) + x; Wn["feld_rest"][(r, m)] = Wn["feld_rest"].get((r, m), 0.0) + 0.1 * x

def bonus(s, r, p, m):
    """Zuspruch und Mobilisierung der Partei p in Region r beim Milieu m, für die Kommunalwahl."""
    d = (getattr(s, "wk_kommunal", None) or {}).get((r, p))
    if not d: return 0.0, 0.0
    x = d["feld"].get(m, 0.0) + d["rest"].get(m, 0.0)
    ue = FI.ueberlast(s, p)
    zus = WK.ZUSPRUCH * x / (x + WK.HALB) * ue
    mob = min(1.0, WK.MOBIL * x * WK.NETZ[m] / 50) * ue
    return zus, mob
