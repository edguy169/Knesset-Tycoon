"""Block D, Computerwahlkampf nach Regionen (Doc v336, Wahlkampf nach Regionen, Wie der Computer plant, Zugkraft, Agentur).
Ü insgesamt: der Zuspruch wirkt im Wählermodell je Milieu, also über die Regionen gemittelt nach den Wahlberechtigten des
Milieus, die Mobilisierung je Region und Milieu. Der Plan wird wöchentlich gierig nach Stimmen je Schekel gebaut statt einmal
am Stichtag mit Anlässen. Werbung zielt nur auf die Zielmilieus der Liste."""
import math, os
import numpy as np
from . import waehler as W, modell as MM, finanzen as FI, spieler as SP

STAERKE = {"flyer": 1.0, "plakat": 4.0, "internet": 15.0, "gross": 40.0}
PREIS = {"flyer": 15000.0, "plakat": 70000.0}   # landesweit je Woche
PREIS_NETZ = float(os.environ.get("KT_PREIS_NETZ") or 5e5)   # Internet, alle Milieus zusammen je Woche
NETZ = {"Säkulares Zentrum": 50, "Säkulare Peripherie": 40, "Traditionelle": 55, "Nationalreligiöse": 80, "Ultraorthodoxe": 95,
        "Russischsprachige": 45, "Arabische Bürger": 75, "Drusen": 85}
INTERNET = {"Säkulares Zentrum": 1.2, "Säkulare Peripherie": 1.1, "Traditionelle": 1.1, "Nationalreligiöse": 0.9, "Ultraorthodoxe": 0.3,
            "Russischsprachige": 0.8, "Arabische Bürger": 0.7, "Drusen": 0.9}
AGENTUR = [(0.9, 0, 0), (1.0, 15000, 150000), (1.1, 45000, 300000), (1.2, 135000, 900000), (1.35, 405000, 1.8e6)]
ZUSPRUCH, HALB, MOBIL = 0.3, 50.0, 0.00095
WOCHEN = 14

def _wb_r(r): return W.M.D["regionen"][r]["wb"]
def _wb(): return sum(_wb_r(r) for r in W.M.D["regionen"])
def _mil_r(r, m): return _wb_r(r) * W.M.D["regionen"][r]["anteile"][m]
def _mil(m): return sum(_mil_r(r, m) for r in W.M.D["regionen"])

def _ziele(ps):
    z = []
    for p in ps:
        for m in MM.ZIELMILIEUS.get(p, []):
            if m not in z: z.append(m)
    return z

_ZK_IDX = [None]   # Laufzeit: aktive, nicht gesperrte Politiker je Partei, gilt nur während eines Aufrufs von woche (gleiches Ergebnis)
def _zk_index(s):
    d = {}; heute = s.datum.isoformat()
    for q in s.politiker:
        if q.get("status") != "aktiv": continue
        if q.get("sperre_bis") and heute < q["sperre_bis"]: continue   # v338 (Lücke 163) Gesperrte ziehen nicht
        d.setdefault(q.get("partei"), []).append(q)
    return d
def zugkraft(s, ps, r, m):
    """Politiker der Liste, sortiert, der stärkste voll, jeder weitere halb so viel, höchstens das Doppelte des stärksten."""
    rel = MM.REL_MIL
    werte = []
    idx = _ZK_IDX[0] if _ZK_IDX[0] is not None else _zk_index(s)
    for q in (x for p_ in dict.fromkeys(ps) for x in idx.get(p_, ())):
        km = q["milieu"]
        if km == m: mf = 1.75 if q.get("typ") == "Volkstribun" else 1.5
        else:
            v = rel.get(km, {}).get(m, 0); mf = 1 + (0.225 if q.get("typ") == "Volkstribun" else 0.15) * v
        z = q.get("bek", 0) / 100 * ((W._WN.beliebtheit(q, m) / 50 * (1.17 if q.get("typ") == "Volkstribun" else 1.0)) if W._WN.AN else q.get("bel", 50) / 50 * mf) * (1.2 if q.get("heimat") == r else 1.0)
        werte.append(z)
    werte.sort(reverse=True)
    if not werte: return 0.0
    return min(sum(w * 0.5 ** i for i, w in enumerate(werte)), 2 * werte[0])

def start(s, listen, wahltag):
    """Am Stichtag (oder sofort, wenn die Wahl näher ist). Grenzen, Agentur, leere Wahlkampfwerte."""
    grenze = FI.stichtag(s, listen)
    wochen = max(1, min(WOCHEN, (wahltag - s.datum).days // 7))
    s.wk = {"wahltag": wahltag, "listen": {}, "w": {}, "start": s.datum}
    if SP.MENSCHEN: s.melde(f"Wahlkampf zur Knesset beginnt, Wahltag {wahltag.isoformat()}")   # 465
    for L, ps in listen.items():
        s.wk["listen"][L] = dict(ps=list(ps), kopf=ps[0], ziele=_ziele(ps)); s.wk["w"][L] = dict(feld={}, feld_rest={}, netz={}, netz_rest={})
        for p, a in anteile_zahler(s, ps).items(): s.wk.setdefault("partei", {})[p] = _eintrag(s, p, grenze[L] * a, wochen)

# 111, 112 (Pascal, 31. Dezember 2026) Auf einer gemeinsamen Liste plant und bezahlt jede Partei ihren eigenen Wahlkampf. Die Grenze der Liste wird nach
# dem Zahlschlüssel geteilt, die Wirkung zählt für die ganze Liste. Das Thema gibt die stärkste Partei vor (kern/themen.py)
def _eintrag(s, p, g, wochen):
    """Der Wahlkampf einer Partei. budget ist, was bis zu ihrem Teil der Grenze noch frei ist. Ein Spieler bucht selbst."""
    if SP.MENSCHEN and SP.ist(p): return _spieler_eintrag(s, p, g)
    mult, kost, _ = _agentur(g, wochen)
    return dict(ps=[p], budget=g - kost * wochen, agentur=mult, agentur_kosten=kost, kopf=p, ziele=_ziele([p]))
def teile(s):
    """Partei -> ihr Wahlkampf. Spielstände bis 1.1 hatten einen je Liste, der wird nach dem Schlüssel geteilt."""
    wk = getattr(s, "wk", None)
    if not wk: return {}
    if "partei" not in wk:
        wk["partei"] = {}; wo = max(1, (wk["wahltag"] - s.datum).days // 7)
        for d in wk["listen"].values():
            for p, a in anteile_zahler(s, d["ps"]).items():
                g = max(0.0, d.get("budget", 0.0)) * a
                if d.get("spieler") == p: wk["partei"][p] = dict(ps=[p], budget=g, agentur=d["agentur"], agentur_kosten=d["agentur_kosten"], kopf=p, ziele=_ziele([p]), spieler=p, **{k: d[k] for k in ("agentur_bezahlt", "agentur_ab") if k in d})
                else: wk["partei"][p] = _eintrag(s, p, g, wo)
    return wk["partei"]

def _agentur(g, wochen):
    stufe = 0
    for i, (mult, kost, ab) in enumerate(AGENTUR):
        if i and (g - kost * wochen) / wochen >= ab: stufe = i
    return AGENTUR[stufe]

def listen_abgleichen(s, listen):
    """240 (Folgeauftrag zu v29, Punkt 2). Der Stichtag liegt jetzt vor dem Ereignis Listen. Ändern sich die Listen im Wahlkampf
    (Ereignis Listen, Gründung nach dem Stichtag, Auflösung), bekommt jede neue Liste ihre Ausgabengrenze aus den Sitzen ihrer Parteien
    am Stichtag (neue Parteien wie neue Listen, Doc Ausgabengrenze), abzüglich dessen, was ihre Parteien seit dem Stichtag schon
    ausgegeben haben. Der Wahlkampfwert der alten Listen geht anteilig nach der Zahl ihrer Parteien mit. Einen Vorschuss bekommt nur,
    wer am Stichtag Sitze hatte (gezahlt am Stichtag). Echt gaben 2019 auch neue Listen Wahlkampfgeld aus."""
    wk = getattr(s, "wk", None)
    if not wk: return
    alt = wk["listen"]; alt_p = dict(teile(s)); neu_p = {}
    if {L: tuple(d["ps"]) for L, d in alt.items()} == {L: tuple(ps) for L, ps in listen.items()}: return
    wochen = max(1, (wk["wahltag"] - s.datum).days // 7)
    start = wk.get("start", s.datum)
    neu_l = {}; neu_w = {}
    for L, ps in listen.items():
        if L in alt and tuple(alt[L]["ps"]) == tuple(ps):
            neu_l[L] = alt[L]; neu_w[L] = wk["w"][L]; neu_p.update({p: alt_p[p] for p in ps if p in alt_p}); continue
        sitze = 0; neu = True; aus = {}
        for p in ps:
            f = FI._konto(p, s)
            sitze += f.get("sitze_stichtag", 0); neu = neu and f.get("neu", True)
            aus[p] = sum(y for d_, y in f.get("werbung", []) if d_ >= start)
        g = FI.grenze_einheiten(round(sitze), neu) * s.fin_einheit
        for p, a in anteile_zahler(s, ps).items():
            if SP.MENSCHEN and SP.ist(p): neu_p[p] = _spieler_eintrag(s, p, g * a - aus[p], alt_p.get(p), wochen)
            else: neu_p[p] = _eintrag(s, p, max(0.0, g * a - aus[p]), wochen)
        neu_l[L] = dict(ps=list(ps), kopf=ps[0], ziele=_ziele(ps))
        Wd = dict(feld={}, feld_rest={}, netz={}, netz_rest={})
        for Lo, d in alt.items():
            anteil = len(set(d["ps"]) & set(ps)) / max(1, len(d["ps"]))
            if anteil <= 0: continue
            for key in Wd:
                for k, v in wk["w"][Lo][key].items(): Wd[key][k] = Wd[key].get(k, 0.0) + anteil * v
        neu_w[L] = Wd
    wk["listen"] = neu_l; wk["w"] = neu_w; wk["partei"] = neu_p

def anteile_zahler(s, ps):
    """Anteil jeder Partei an den Kosten der Liste, wie in _bezahlen."""
    u = getattr(s, "umfrage_partei_sitze", {}) or {}; sitze = FI.partei_sitze(s); gew = {p: u.get(p, sitze.get(p, 0)) for p in ps}
    if sum(gew.values()) <= 0: gew = {p: 1.0 for p in ps}
    t = sum(gew.values()); return {p: gew[p] / t for p in ps}
def fehlbetrag(s, p, ps, betrag):
    """489 Was dem Spieler zum Buchen fehlt. Bezahlt wird sofort, jeder Partner seinen Anteil, notfalls auf Kredit, was er nicht hat, zahlt p mit.
    Die eigene Partei nimmt dafür keinen Kredit von allein auf."""
    meins = betrag
    for q, a in anteile_zahler(s, ps).items():
        if q == p: continue
        f = FI._konto(q, s); meins -= min(betrag * a, max(0.0, f["konto"]) + f.get("ruecklage", 0.0) + max(0.0, FI.kreditrahmen(s, q) - f["schuld"]))
    return max(0.0, meins - max(0.0, FI._konto(p, s)["konto"]) - FI._konto(p, s).get("ruecklage", 0.0))
def _aus_ruecklage(f, x):
    """2. Erst Konto und Rücklage, dann Kredit."""
    y = min(f.get("ruecklage", 0.0), max(0.0, x - max(0.0, f["konto"])))
    if y > 0: f["ruecklage"] -= y; f["konto"] += y

def _bezahlen(s, ps, betrag):
    """v338 (Lücke 85) Die Partner zahlen nach ihrem Anteil an den sicheren Plätzen der Liste, angenähert über ihre Sitze in der
    letzten Umfrage nach Listenschlüssel (Stimmenanteil). Fehlt Geld, Kredit nach den normalen Regeln, den Rest zahlt, wer plant (ps[0])."""
    u = getattr(s, "umfrage_partei_sitze", {}) or {}
    sitze = FI.partei_sitze(s)
    gew = {p: u.get(p, sitze.get(p, 0)) for p in ps}
    if sum(gew.values()) <= 0: gew = {p: 1.0 for p in ps}
    t = sum(gew.values()); bezahlt = 0.0; rest = 0.0
    for p in ps:
        f = FI._konto(p, s); x = betrag * gew[p] / t
        _aus_ruecklage(f, x)
        if f["konto"] < x: FI.kredit(s, p, x - f["konto"])
        y = min(x, max(0.0, f["konto"])); f["konto"] -= y; FI.buchen(s, f, "wahlkampf", -y); bezahlt += y; rest += x - y
        f["werbung"].append((s.datum, y))
    if rest > 0 and len(ps) > 1:   # den Rest zahlt, wer plant
        wer = SP.planer(s, ps); f = FI._konto(wer, s)
        _aus_ruecklage(f, rest)
        if f["konto"] < rest: FI.kredit(s, wer, rest - f["konto"])
        y = min(rest, max(0.0, f["konto"])); f["konto"] -= y; FI.buchen(s, f, "wahlkampf", -y); bezahlt += y; f["werbung"].append((s.datum, y))
    return bezahlt

def woche(s):
    wk = getattr(s, "wk", None)
    if not wk: return
    _ZK_IDX[0] = _zk_index(s)   # Laufzeit, in woche ändert sich kein Politiker
    try: return _woche(s, wk)
    finally: _ZK_IDX[0] = None
def _woche(s, wk):
    rest_w = max(1, (wk["wahltag"] - s.datum).days // 7 + 1)
    regionen = list(W.M.D["regionen"]); wb = _wb()
    je = teile(s); reihe = []; zahl = {}   # zahl, wie oft eine Liste dieselbe Aktion im selben Gebiet diese Woche schon hat, jede weitere zählt halb
    for L, d_l in wk["listen"].items():
        Wd = wk["w"][L]
        for key in list(Wd["feld"]): Wd["feld"][key] *= 0.5   # Wahlkampfwert, halbiert je Woche, ein Zehntel jeder Woche bleibt bis zur Wahl
        for key in list(Wd["netz"]): Wd["netz"][key] *= 0.5
        ant = anteile_zahler(s, d_l["ps"]); reihe += [(L, je[p]) for p in sorted(d_l["ps"], key=lambda x: -ant[x]) if p in je]
    for L, d in reihe:
        ps = d["ps"]; ziele = list(d["ziele"])
        if d.get("spieler"):   # geplant hat der Spieler, die Ausführung ist dieselbe
            if d["agentur_kosten"] and not d.get("agentur_bezahlt"): _bezahlen(s, ps, d["agentur_kosten"])
            geb = [(a_, z_, k_ + zahl.get((L, a_, z_), 0), x_) for a_, z_, k_, x_ in faellig(s, d["spieler"], "knesset")]
            for a_, z_, _, _ in geb: zahl[(L, a_, z_)] = zahl.get((L, a_, z_), 0) + 1
            _ausfuehren(s, wk, L, d, geb, FI.werbe_mult(s, ps[0], d["agentur"], ps), getattr(s, "wk_kommunal", None) or {})
            continue
        if not ziele: continue
        # Ausnahme Stimmenfang (Doc), in den letzten 4 Wochen (S) bei befreundeten Milieus (+1, +2), wenn die Liste um Platz eins
        # kämpft (in der letzten Umfrage unter den ersten zwei, höchstens 5 Sitze zurück, S) und dort ab 5 % hat (S)
        if rest_w <= 4 and s.umfragen:
            u = s.umfragen[-1][1]; top = sorted(u.values(), reverse=True)
            if L in u and len(top) > 1 and u[L] >= top[1] and top[0] - u[L] <= 5:
                wm = (getattr(s, "wahl_milieu", None) or {}).get(L, {})
                for m in W.MIL:
                    if m in ziele or not any(MM.REL_MIL.get(z, {}).get(m, 0) >= 1 for z in d["ziele"]): continue
                    if wm.get(m, 0) >= 0.05 * _mil(m) * 0.7: ziele.append(m)
        mult = FI.werbe_mult(s, ps[0], d["agentur"], ps)
        geld = d["budget"] / rest_w
        # Agentur zahlen
        if d["agentur_kosten"]: _bezahlen(s, ps, d["agentur_kosten"])
        Wd = wk["w"][L]
        # v338 (Lücke 53) an der Hürde zählt die Chance, nahe der Hürde ist jede Stimme mehr wert (S, bis dreifach)
        import math as _ma
        from . import sitze as _SZ
        a_l = 100 * float((getattr(s, "umfrage_anteile", {}) or {}).get(L, 0.05))
        pf = 0.5 * (1 + _ma.erf((_SZ.HUERDE * 100 - a_l) / (W.WIRK_SD * _ma.sqrt(2))))
        huerdenwert = 1 + 2 * 4 * pf * (1 - pf)
        # der Egoist überschätzt die Zugkraft seiner Großveranstaltungen (S, ×1,3)
        from . import politiker as _PO
        ego = 1.3 if (_PO.chef(s, ps[0]) or {}).get("typ") == "Egoist" else 1.0
        # Kandidaten-Aktionen mit Wert je Schekel. Wert ist Stärke mal Wähler der Zielmilieus im Ziel mal Grenznutzen (Ü)
        def grenz(x): return HALB / (x + HALB) ** 2
        akt = []
        for art in ("flyer", "plakat"):
            for k in range(zahl.get((L, art, None), 0), zahl.get((L, art, None), 0) + 2):
                wert = STAERKE[art] * 0.5 ** k * sum(_mil(m) * grenz(Wd["feld"].get(("*", m), 0.0)) for m in ziele)
                akt.append((wert / (PREIS[art] * s.preis), art, None, k))
        for m in ziele:
            preis = PREIS_NETZ * _mil(m) / wb * s.preis
            for k in range(zahl.get((L, "internet", m), 0), zahl.get((L, "internet", m), 0) + 2):
                wert = STAERKE["internet"] * INTERNET[m] * 0.5 ** k * _mil(m) * grenz(Wd["netz"].get(m, 0.0))
                akt.append((wert / preis, "internet", m, k))
        for r in regionen:
            preis = 1.4e6 * _wb_r(r) / (wb / 17) * s.preis
            wert = ego * sum(STAERKE["gross"] * zugkraft(s, ps, r, m) * _mil_r(r, m) * grenz(Wd["feld"].get((r, m), 0.0)) for m in ziele)
            k = zahl.get((L, "gross", r), 0); wert *= 0.5 ** k
            if wert > 0: akt.append((wert / preis, "gross", r, k))
        akt = [(v * huerdenwert, a, z, k) for v, a, z, k in akt]
        akt.sort(key=lambda x: -x[0])
        gebucht = []
        wkk = getattr(s, "wk_kommunal", None) or {}
        for v, art, ziel, k in akt:
            if art in ("flyer", "plakat"): preis = PREIS[art] * s.preis
            elif art == "internet": preis = PREIS_NETZ * _mil(ziel) / wb * s.preis
            else: preis = 1.4e6 * _wb_r(ziel) / (wb / 17) * s.preis
            # v338 (Lücke 241) in einer Region mit beiden Wahlkämpfen zählt eine Aktion zu 1/3 auf die Knessetgrenze und zu 2/3
            # auf die Kommunalgrenze der Parteien, die dort antreten
            komm = [p for p in ps if (ziel, p) in wkk] if art == "gross" else []
            anteil_k = (1 / 3) if komm else 1.0
            if preis * anteil_k > geld: continue
            geld -= preis * anteil_k; gebucht.append((art, ziel, k, preis))
            if komm:
                for p in komm: wkk[(ziel, p)]["budget"] -= preis * (1 - anteil_k) / len(komm)
        ausgabe = sum(x[3] for x in gebucht)
        knesset_teil = sum(x[3] * ((1 / 3) if (x[0] == "gross" and any((x[1], p) in wkk for p in ps)) else 1.0) for x in gebucht)
        d["budget"] -= knesset_teil
        for art, ziel, _, _ in gebucht: zahl[(L, art, ziel)] = zahl.get((L, art, ziel), 0) + 1
        _ausfuehren(s, wk, L, d, gebucht, mult, wkk)
    wirkung(s)

def _ausfuehren(s, wk, L, d, gebucht, mult, wkk):
    """Die Aktionen einer Liste in dieser Woche bezahlen und wirken lassen, für Computer und Spieler. gebucht sind (Art, Ziel, wievielte
    derselben Art im selben Gebiet, Preis). Ziel ist bei Flyern und Plakaten None (ganzes Land) oder eine Region."""
    from . import politiker as _PO
    ps = d["ps"]; Wd = wk["w"][L]
    _bezahlen(s, ps, sum(x[3] for x in gebucht))
    def lokal(ziel, m, x):   # v338 (Lücke 241) die Wirkung zählt auch für die Kommunalwahl voll
        for p in ps:
            dk = wkk.get((ziel, p))
            if dk: dk["feld"][m] = dk["feld"].get(m, 0.0) + x; dk["rest"][m] = dk["rest"].get(m, 0.0) + 0.1 * x
    for art, ziel, k, preis in gebucht:
        if art in ("flyer", "plakat"):
            for m in W.MIL:
                x = STAERKE[art] * 0.5 ** k * mult; key = (ziel or "*", m)
                Wd["feld"][key] = Wd["feld"].get(key, 0.0) + x
                Wd["feld_rest"][key] = Wd["feld_rest"].get(key, 0.0) + 0.1 * x
                if ziel: lokal(ziel, m, x)
        elif art == "internet":
            x = STAERKE["internet"] * INTERNET[ziel] * 0.5 ** k * mult
            Wd["netz"][ziel] = Wd["netz"].get(ziel, 0.0) + x
            Wd["netz_rest"][ziel] = Wd["netz_rest"].get(ziel, 0.0) + 0.1 * x
        else:
            # v338 (Lücke 53) eine Großveranstaltung bringt dem Chef Bekanntheit (+0,5 je Veranstaltung, S, bis zur Obergrenze)
            s.__dict__.setdefault("veranstaltungen", []).append((s.datum, L, ziel))   # gelaufene Großveranstaltungen aller Listen, nur zum Anzeigen
            ch_ = _PO.chef(s, ps[0])
            if ch_: _PO.bek_wochen(ch_, 2, s.zufall)   # v338 (Lücke 53) für den Chef zwei Wochen je Veranstaltung (Doc Bekanntheit)
            for m in W.MIL:
                x = STAERKE["gross"] * zugkraft(s, ps, ziel, m) * mult * 0.5 ** k
                if x <= 0: continue
                Wd["feld"][(ziel, m)] = Wd["feld"].get((ziel, m), 0.0) + x
                Wd["feld_rest"][(ziel, m)] = Wd["feld_rest"].get((ziel, m), 0.0) + 0.1 * x
                lokal(ziel, m, x)

# ---- Buchungen des Spielers. Die Ausgabengrenze sperrt beim Buchen, bezahlt wird je Woche ----
def _spieler_eintrag(s, p, g, alt=None, wochen=None):
    """Der Wahlkampf eines Spielers. Ändert sich die Liste in der Frist, laufen seine Buchungen und seine Agentur weiter und bleiben abgezogen."""
    mult, kost = AGENTUR[0][:2]; mehr = {}
    if wochen is None: s.buchungen = [b for b in getattr(s, "buchungen", []) if b["wahl"] != "knesset" or b["partei"] != p]
    else:
        if alt and alt.get("spieler"): mult, kost = alt["agentur"], alt["agentur_kosten"]; mehr = {k: alt[k] for k in ("agentur_bezahlt", "agentur_ab") if k in alt}
        g -= (0.0 if mehr.get("agentur_bezahlt") else kost * wochen) + sum(offen(b, s.datum) for b in getattr(s, "buchungen", []) if b["partei"] == p and b["wahl"] == "knesset" and not b.get("bezahlt"))   # 489 was beim Buchen bezahlt ist, steht schon unter den Ausgaben
    return dict(ps=[p], budget=max(0.0, g), agentur=mult, agentur_kosten=kost, kopf=p, ziele=_ziele([p]), spieler=p, **mehr)

def liste_von(s, p):
    """Der laufende Wahlkampf der Partei, auch auf einer gemeinsamen Liste ihr eigener, sonst None."""
    return teile(s).get(p)

def preis_woche(s, art, ziel, stadt=False):
    """Preis einer Aktion je Woche oder je Veranstaltung. ziel None ist das ganze Land oder alle Milieus. In einer Stadt gelten dieselben
    Preise nach dem Anteil ihrer Wahlberechtigten."""
    wb = _wb()
    if art in PREIS: return PREIS[art] * s.preis * (1.0 if ziel is None else _wb_r(ziel) / wb)
    if art == "internet": return PREIS_NETZ * s.preis * (sum(_mil(m) for m in (W.MIL if ziel is None else [ziel])) / wb)
    return 1.4e6 * s.preis * (sum(_wb_r(r) for r in (W.M.D["regionen"] if ziel is None else [ziel])) / (wb / 17))

def offen(b, tag):
    """Noch nicht gelaufener Teil einer Buchung in Schekel."""
    if b["art"] == "gross": return sum(x[2] for x in b["termine"] if x[0] >= tag)
    return b["je_woche"] * max(0, (b["bis"] - max(tag, b["von"])).days // 7 + (1 if b["bis"] >= max(tag, b["von"]) else 0))

def buchung_bauen(s, p, wahl, art, ziel, wochen, anzahl):
    """Buchung ab dieser Woche. Großveranstaltungen sind Termine, anzahl je Region, gleichmäßig über den Zeitraum verteilt."""
    import datetime
    woche_ = datetime.timedelta(days=7); bis = s.datum + (wochen - 1) * woche_; termine = []
    if art == "gross":
        orte = [r for _ in range(anzahl) for r in (list(W.M.D["regionen"]) if ziel is None else [ziel])]
        for i, r in enumerate(orte): termine.append([s.datum + int((i + 0.5) * wochen / len(orte)) * woche_, r, preis_woche(s, "gross", r)])
        je = 0.0; ges = sum(x[2] for x in termine)
    else: je = preis_woche(s, art, ziel); ges = je * wochen
    return dict(partei=p, wahl=wahl, art=art, ziel=ziel, von=s.datum, bis=bis, wochen=wochen, anzahl=anzahl, termine=termine, je_woche=je, preis=ges)

def faellig(s, p, wahl, ort=None):
    """Aktionen eines Spielers in dieser Woche in der Form der Ausführung. Jede weitere derselben Art im selben Gebiet zählt halb so viel,
    mehr als das Doppelte einer einzelnen geht dadurch nie (Doc Wahlkampf nach Regionen). Reicht das Geld nicht, fällt die Aktion aus."""
    out = []; zahl = {}
    d = liste_von(s, p) if wahl == "knesset" else None; ps = d["ps"] if d else [p]
    geld = sum(max(0.0, FI._konto(q, s)["konto"]) + FI._konto(q, s).get("ruecklage", 0.0) + max(0.0, FI.kreditrahmen(s, q) - FI._konto(q, s)["schuld"]) for q in ps)
    bs = [b for b in getattr(s, "buchungen", []) if b["partei"] == p and b["wahl"] == wahl and (ort is None or b["ziel"] == ort)]
    for b in sorted(bs, key=lambda b: b["ziel"] is not None):   # landesweit zuerst
        if b["art"] == "gross": lauf = [("gross", r, x) for tag, r, x in b["termine"] if tag <= s.datum < tag + __import__("datetime").timedelta(days=7)]
        elif not b["von"] <= s.datum <= b["bis"]: continue
        elif b["art"] == "internet":
            ms = W.MIL if b["ziel"] is None else [b["ziel"]]; lauf = [("internet", m, preis_woche(s, "internet", m)) for m in ms]
        else: lauf = [(b["art"], b["ziel"], b["je_woche"])]
        if b.get("bezahlt"): lauf = [(a_, z_, 0.0) for a_, z_, _ in lauf]   # 489 beim Buchen ganz bezahlt
        kosten = sum(x[2] for x in lauf)
        if not lauf: continue
        if not b.get("bezahlt") and (kosten > geld or any(FI._konto(q, s).get("gesperrt") for q in ps)):
            s.melde(f"{p} kann {b['art']} diese Woche nicht bezahlen, die Aktion fällt aus"); b.setdefault("aus", []).append(s.datum); continue
        geld -= kosten
        for art, z, x in lauf:
            k = zahl.get((art, z), 0) + (zahl.get((art, None), 0) if z is not None and art in PREIS else 0)
            zahl[(art, z)] = zahl.get((art, z), 0) + 1; out.append((art, z, k, x))
    return out

def _wert_feld(Wd, r, m):
    return (Wd["feld"].get(("*", m), 0.0) + Wd["feld"].get((r, m), 0.0) + Wd["feld_rest"].get(("*", m), 0.0)
            + Wd["feld_rest"].get((r, m), 0.0))

def _wert_netz(Wd, m):
    return Wd["netz"].get(m, 0.0) + Wd["netz_rest"].get(m, 0.0)

def wirkung(s):
    """Zuspruch als Bonus im Nutzen aller Parteien der Liste je Gruppe, Mobilisierung je Region und Milieu."""
    from . import mobil; mobil.sichtbarkeit(s)
    wk = getattr(s, "wk", None)
    W.WAHLKAMPF.clear(); MM.MOB_WK.clear()
    if not wk: return
    regionen = list(W.M.D["regionen"])
    for L, d in wk["listen"].items():
        Wd = wk["w"][L]; ue = FI.ueberlast_liste(s, d["ps"])   # v338 (Lücke 85)
        for m in W.MIL:
            tot = _mil(m) or 1.0
            zus = 0.0
            for r in regionen:
                x = _wert_feld(Wd, r, m) + _wert_netz(Wd, m)
                zus += _mil_r(r, m) / tot * ZUSPRUCH * x / (x + HALB)
                mob = min(1.0, MOBIL * (_wert_feld(Wd, r, m) * NETZ[m] / 50 + _wert_netz(Wd, m))) * ue
                if mob > 0: MM.MOB_WK.setdefault((m, r), {})[L] = mob
            if zus > 0:
                # v338 (Abweichung 71) Erstwähler bis zur nächsten Wahl anderthalbfach beweglich, nach ihrem Anteil im Milieu
                beweg = 1 + 0.5 * min(1.0, (getattr(s, "erst_seit_wahl", {}) or {}).get(m, 0.0))
                for p in d["ps"]: W.WAHLKAMPF[(m, p)] = max(W.WAHLKAMPF.get((m, p), 0.0), zus * ue * beweg)

def ende(s):
    s.wk = None; W.WAHLKAMPF.clear(); MM.MOB_WK.clear()

KALIBRIERT = [False]
START_UMFRAGE = {"Meretz": 4.1, "Yachad": 3.5}   # Prozent, Umfragen vom Februar 2015 (Times of Israel 16.2.2015, Americans for Peace Now 20.2.2015)
def kalibrieren(s):
    """Die Startwahl ist mit dem Wahlkampf aller Computerparteien geeicht (Doc, Ausgangswert). Einmal je Prozess wird der
    Wahlkampf 2015 vom Start bis zur Wahl durchgerechnet und die Ausgangswerte der Listen so nachgezogen, dass die Wahl 2015
    mit Wahlkampf herauskommt wie vorher ohne."""
    if KALIBRIERT[0]: return
    import copy, math as _m
    from . import reset
    fin = copy.deepcopy(s.fin)
    ziel = W.ZIEL_2015
    if ziel is None:
        # Ziel ist das echte Ergebnis 2015. Vorher war es das Startbild, zu diesem Zeitpunkt neu gerechnet, und das lag für die
        # Listen an der Hürde daneben (Meretz 4,34 statt 3,99 %, Yachad 3,62 statt 3,02 % und damit über der Hürde)
        import kern.modell as _MMz
        ziel = {L: float(v) for L, v in zip(W.LN, _MMz.ECHT_V)}; W.ZIEL_2015 = ziel
    # v338 (Befund 106) Bewerber um das Amt zum Start aus dem Ziel 2015, danach wird mit ihnen geeicht
    from . import wahl as _wa
    from . import koalition as _ko_
    W.AMT_KOAL[:] = _ko_.amt_koalition(s)   # 203
    W.amt_setzen(_wa.knessetwahl(ziel, W.ANDERE_ANTEIL, []), W._START_LISTEN); W.AMT_START[:] = list(W.AMT_KAND); W.AMT_KNAPP_START[0] = W.AMT_KNAPP[0]
    if W.REG_AN:   # 293 (R3) Chance zu regieren zum Start aus dem Ziel 2015, danach wird mit ihr geeicht
        from . import regierung as _RGc
        W.REG_CHANCE.clear(); W.REG_CHANCE.update(_RGc.chance_parteien(_wa.knessetwahl(ziel, W.ANDERE_ANTEIL, [])))
        W.REG_START.clear(); W.REG_START.update(W.REG_CHANCE)
    t = s.termine["knesset"]
    start(s, W._START_LISTEN, t)
    tag = s.datum
    import datetime
    while s.datum <= t:
        woche(s); s.datum += datetime.timedelta(days=7)
    s.datum = tag
    # Die Eichung rechnet wie das Spiel, also mit dem Abzug an der Hürde (Doc Wirksamkeit). Das echte Ergebnis 2015 enthält schon,
    # dass Wähler eine Liste an der Hürde verlassen haben. Ohne den Abzug in der Eichung startete Meretz bei 3,9 % und fiel bis zur
    # Wahl von selbst auf 3,2 %. Die Chance zu scheitern kommt hier aus dem Ziel 2015, im Spiel aus den Umfragen
    from . import sitze as _SZe
    W.WIRK.clear(); W.RETT.clear()
    for L, ps in W._START_LISTEN.items():
        # Die Wähler kennen im Januar nicht das Ergebnis vom März. Für die beiden Listen an der Hürde zählen die echten Umfragen
        # vom Februar 2015 (Ü, Meretz 4 bis 6 Sitze, Yachad 4 bis 5, also etwa 4,1 und 3,5 %), sonst das Ergebnis
        a_ = START_UMFRAGE.get(L, 100 * float(ziel.get(L, 0.0)))
        pf = 0.5 * (1 + _m.erf((_SZe.HUERDE * 100 - a_) / (W.WIRK_SD * _m.sqrt(2))))
        for q in ps: W.WIRK[q] = -0.4 * pf; W.RETT[q] = pf * (1 - pf)
    # Die erwartete Koalition (milieus.koalitionserwartung) wirkt schon bei der Startwahl und gehört deshalb in die Eichung. Der übrige
    # Zusatznutzen (Laune, Themen) ist beim Start noch nicht gerechnet
    _zus_alt = W.ZUSATZ
    if W.ZUSATZ is None:
        try:
            from . import milieus as _MIk; W.ZUSATZ = _MIk.koalitionserwartung(s)
        except Exception: W.ZUSATZ = None
    for _ in range(30):   # v338 (Befund 106) mehr Schritte, der Bonus für das Amt verschiebt die Ausgangswerte stärker
        if W.eich_schritt(ziel) <= W.EICH_TOLERANZ: break
    FI._START_W.clear(); FI._START_W.update(FI.waehler_gruppen())   # 141
    W.ZUSATZ = _zus_alt
    # Folgeauftrag zu v12, Punkt 1. Die Eichung rechnet den Stand vom Januar, bis zur Wahl im März verschieben Wahlkampf, Ereignisse und
    # die gemessenen Umfragen das Ergebnis. Der gemessene mittlere Versatz je Liste (daten/eich_wahltag.json, aus
    # uebergabe/diag/eich_wahltag.py) kommt hier dazu, damit die Startwahl im Mittel das echte Ergebnis trifft. Schalter eich_wahltag
    if "eich_wahltag" not in W._os_aus() and not W._WN.AN:   # der gemessene Versatz gilt für das alte Modell, das neue wird am Ende von 1.2 neu gemessen
        try:
            import json as _je, os as _oe
            for L_, v_ in _je.load(open(_oe.path.join(W._DATEN, W.daten_datei("eich_wahltag_gegen.json") if (W.FLUEGEL_GEGEN and _oe.path.exists(_oe.path.join(W._DATEN, "eich_wahltag_gegen.json"))) else "eich_wahltag.json"), encoding="utf-8")).items():
                if L_ in W.ASC_START: W.ASC_START[L_] += v_
        except FileNotFoundError: pass
    W.PARTEI_ASC.clear(); W.PARTEI_ASC.update(W._partei_asc())
    if reset._SNAP is not None:
        reset._SNAP[0][("W", "PARTEI_ASC")] = copy.deepcopy(W.PARTEI_ASC); reset._SNAP[0][("W", "ASC_START")] = copy.deepcopy(W.ASC_START)
    s.fin = fin; ende(s); KALIBRIERT[0] = True
