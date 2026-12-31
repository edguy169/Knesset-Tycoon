"""Block E, Parteienfinanzierung, Mitglieder, Gebäude, Finanzfenster (Doc v336, Abschnitt Parteienfinanzierung).
Gerechnet in Schekel. Vereinfachungen gegenüber dem Doc sind mit Ü markiert, Schätzwerte mit S.
Ü insgesamt: Mitglieder je Milieu statt je Milieu und Anteil, keine Rücklage, keine Stadträte im Monatsgeld,
Großspenden und Staatskontrolleur kommen mit den Skandalen."""
from . import sitze as _SZ
import math, datetime
from . import waehler as W, modell as MM, spieler as SP

EINHEIT0 = 1.37e6
BEITRAG0 = 64.0
# Sitze am Stichtag der Wahl 2015, also in der 19. Knesset (2013), auf die Startparteien umgelegt (S)
STICHTAG_2015 = {"Likud": 18, "Yisrael Beiteinu": 13, "Awoda": 16, "Hatnua": 5, "Yesh Atid": 19, "Jüdisches Heim": 10, "Tkuma": 2,   # v338 (Lücke 117) Doc Sitze Januar 2015
                 "Shas": 11, "UTJ": 7, "Meretz": 6, "Hadash": 4, "Ra'am": 3, "Ta'al": 1, "Balad": 3, "Kulanu": 0, "Otzma": 0, "Yachad": 0}
MITGLIEDER0 = {"Likud": 100000, "Awoda": 49000, "Jüdisches Heim": 25000, "Meretz": 16000, "Yesh Atid": 3720, "Kulanu": 3150,
               "Shas": 2420, "Yisrael Beiteinu": 2150, "UTJ": 2100, "Hadash": 1720, "Hatnua": 1640, "Otzma": 450, "Yachad": 800, "Ra'am": 1030,
               "Balad": 1030, "Tkuma": 710, "Ta'al": 690, "Zehut": 500}
# Parteizentrale: (reicht bis Größe, Unterhalt je Woche, Bau)
# 440 der Unterhalt liegt an der Schwelle bei etwa 80 statt 60 % der laufenden Einnahmen. Was in vier Jahren übrig bleibt, reicht so ungefähr
# für das, was eine Wahl über das Wahlkampfgeld hinaus kostet. Vorher sammelten die Parteien bei seltenen Wahlen Hunderte Millionen an
ZENTRALE = [(50000, 1000, 0), (150000, 61000, 0.3e6), (275000, 101000, 0.6e6), (500000, 172000, 1.2e6), (1e6, 329000, 2.5e6), (math.inf, 573000, 5e6)]
BUERO = {0: (0, 0, 0.0), 1: (40000, 240, 3.125), 2: (120000, 720, 6.25), 3: (360000, 2160, 12.5)}   # Bau, Unterhalt, je 100.000 Anhänger. 74 Wirkung fünffach, Preis doppelt
BUERO_AB = {1: 150000, 2: 300000, 3: 450000}
CENTER = {0: (0, 0, 0.0), 1: (3e6, 25000, 0.2), 2: (8e6, 60000, 0.3)}
CENTER_AB = {1: 50e6, 2: 100e6}
START_GEB = {"Likud": (6, 3, 2), "Awoda": (5, 3, 1), "Yesh Atid": (4, 3, 0), "Kulanu": (4, 2, 0), "Jüdisches Heim": (4, 1, 0),
             "Shas": (3, 2, 0), "Yisrael Beiteinu": (3, 1, 0), "UTJ": (3, 1, 0), "Meretz": (3, 1, 0), "Hadash": (3, 1, 0),
             "Hatnua": (3, 1, 0), "Ra'am": (2, 0, 0), "Balad": (2, 0, 0), "Ta'al": (2, 0, 0), "Tkuma": (2, 0, 0), "Otzma": (1, 0, 0), "Yachad": (1, 1, 0)}

def grenze_einheiten(sitze, neu=False):
    if neu or sitze <= 5: return 10.0
    if sitze <= 10: return 2.0 * sitze
    return min(70.0, 20 + 1.5 * (sitze - 10))

def _wb():
    return sum(R["wb"] for R in W.M.D["regionen"].values())

def anhaenger(s, p):
    """Wahlabsicht der Partei mal Wahlberechtigte, aus der letzten öffentlichen Umfrage (die Partei rechnet mit ihr)."""
    a = getattr(s, "umfrage_anteile", None) or {}
    from . import umfragen
    eig = umfragen.letzte(s, p) if hasattr(s, "eigene_umfragen") else None
    if eig: a = eig[1]   # die Partei rechnet mit ihrer letzten eigenen Umfrage
    for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items():
        if p in ps:
            v = getattr(s, "partei_v", {}).get(p)
            anteil = a.get(L, 0.0) * (v if v is not None else 1.0 / len(ps))
            return anteil * _wb() * 0.7
    return 0.0

def anhaenger_jahr(s, p, merken=False):
    """178 Schnitt der Anhänger über die letzten zwölf Monate, für die Obergrenze der Mitglieder. Eine schlechte Umfrage allein kostet so
    keine Mitglieder. merken nimmt den Stand dieser Woche auf (einmal je Woche)."""
    v = s.__dict__.setdefault("anhang_verlauf", {}); an = anhaenger(s, p) or 0.0
    if merken: v[p] = (v.get(p, []) + [round(an)])[-52:]
    x = v.get(p); return sum(x) / len(x) if x else an
def anhang_zusammen(s, klein, gross):
    """178 Nach Fusion oder Anschluss zählen die Anhänger beider Parteien."""
    v = getattr(s, "anhang_verlauf", None) or {}; a, b = v.get(gross, []), v.pop(klein, [])
    if a and b: v[gross] = [x + (b[i - len(a)] if len(a) - i <= len(b) else b[0]) for i, x in enumerate(a)]

def _konto(p, s):
    if p not in s.fin:
        s.fin[p] = dict(konto=0.0, schuld=0.0, mitglieder={}, zentrale=1, buero=0, center=0, abbau=[], werbung=[], vorschuss=0.0,
                        sitze_stichtag=0, neu=True)
    return s.fin[p]

def _mitglieder_verteilen(s, p, n):
    import sys as _sy
    ziel = MM.ZIELMILIEUS.get(p) or (_sy.modules["abgeleitet"].ZIEL.get(p) if "abgeleitet" in _sy.modules else None) or [W.MIL[0]]   # v338 (Lücke 234)
    return {m: n / len(ziel) for m in ziel}   # Ü, auf die Zielmilieus statt nach Anhängern je Milieu und Anteil

def neu(s):
    s.fin_einheit = EINHEIT0; s.beitrag = BEITRAG0; s.fin = {}; s.preis = 1.0
    for p in list(W.PARTEIEN) + (["Zehut"] if "Zehut" not in W.PARTEIEN else []):   # v338 (Lücke 234) Zehut ist zum Start gegründet
        f = _konto(p, s)
        z, b, c = START_GEB.get(p, (1, 0, 0)); f["zentrale"], f["buero"], f["center"] = z, b, c
        f["mitglieder"] = _mitglieder_verteilen(s, p, MITGLIEDER0.get(p, 100))
        f["sitze_stichtag"] = STICHTAG_2015.get(p, 0); f["neu"] = p not in STICHTAG_2015 or STICHTAG_2015[p] == 0
        g = grenze_einheiten(f["sitze_stichtag"], f["neu"]) * s.fin_einheit
        f["konto"] = g + 26 * unterhalt(f) + START_GUTHABEN.get(p, 0.0)   # v338 (Lücke 84) Guthaben laut Staatskontrolleur
        if p == "Zehut": f["konto"] = 80000.0   # v338 (Lücke 84) Geld seiner Gründer (S)

# 141 (Pascal) Mitglieder sind, wer die Partei wählt, je Milieu und je pragmatisch, prinzipientreu, kompromisslos. Zum Start aus den Wählern von 2015,
# nach jeder Wahl aus denen der letzten. Haredische Parteien haben zum Start nur Ultraorthodoxe
_START_W = {}
def waehler_gruppen():
    """(Partei, Milieu, Anteil) -> Stimmen aus der letzten Rechnung des Modells."""
    sp = W.M.R.get("share_P"); D = W.M.D; out = {}
    if sp is None: return out
    for g, (m, a) in enumerate(MM.GRUPPEN):
        x = D["anteile"][m].get(a, 0.0) * D["beteiligung"][m].get(a, 0.0) * sum(R["wb"] * R["anteile"][m] for R in D["regionen"].values())
        for j, p in enumerate(W.PARTEIEN[:sp.shape[1]]): out[(p, m, a)] = x * float(sp[g, j])
    return out
def fluegel_merken(s, w):
    for p, f in s.fin.items():
        d = {}
        for m in W.MIL:
            x = {a: w.get((p, m, a), 0.0) for a in ("prag", "prinz", "kompr")}; t = sum(x.values())
            if t > 0: d[m] = {a: v / t for a, v in x.items()}
        if d: f["anteile"] = d
def start_mitglieder(s):
    from .politiker import haredisch
    if not _START_W: return
    for p, f in s.fin.items():
        n = sum(f["mitglieder"].values()); x = {m: sum(_START_W.get((p, m, a), 0.0) for a in ("prag", "prinz", "kompr")) for m in W.MIL}
        if haredisch(p): x = {"Ultraorthodoxe": 1.0}
        t = sum(x.values())
        if t > 0 and p in W.PARTEIEN: f["mitglieder"] = {m: n * v / t for m, v in x.items() if v / t >= 0.01}
    fluegel_merken(s, _START_W)

START_GUTHABEN = {"Hadash": 2.8e6, "Hatnua": 0.8e6, "Ta'al": 0.3e6}
BAUZEIT = {"zentrale": {2: 8, 3: 13, 4: 26, 5: 39, 6: 52}, "buero": {1: 4, 2: 8, 3: 12}, "center": {1: 26, 2: 39}}   # Wochen (Doc Gebäude)

def bau_fertig(s):
    """v338 (Lücke 84) Aufrüsten kostet den Unterschied im Baupreis und die Bauzeit der neuen Stufe, die alte arbeitet bis dahin weiter."""
    for p, f in s.fin.items():
        rest = []
        for art, stufe, fertig in f.get("bau", []):
            if s.datum >= fertig: f[art] = max(f[art], stufe)
            else: rest.append((art, stufe, fertig))
        f["bau"] = rest

def _bauen(s, f, art, stufe):
    if any(a == art for a, _, _ in f.get("bau", [])): return
    f.setdefault("bau", []).append((art, stufe, s.datum + datetime.timedelta(weeks=BAUZEIT[art].get(stufe, 0))))

def stufen_daten(art, stufe):
    """Baupreis und Unterhalt je Woche einer Gebäudestufe."""
    if art == "zentrale": return ZENTRALE[stufe - 1][2], ZENTRALE[stufe - 1][1]
    return ({"buero": BUERO, "center": CENTER}[art][stufe])[:2]

def bau_grund(s, p, art, stufe):
    """Grund, warum die Partei nicht auf diese Stufe bauen kann, sonst None. Ändert nichts."""
    f = s.fin.get(p); hoechst = {"zentrale": 6, "buero": 3, "center": 2}
    if art not in hoechst or f is None: return "gebaeude_unbekannt"
    if not isinstance(stufe, int) or not f[art] < stufe <= hoechst[art]: return "stufe_ungueltig"
    if any(a == art for a, _, _ in f.get("bau", [])): return "wird_gebaut"
    (k1, u1), (k0, u0) = stufen_daten(art, stufe), stufen_daten(art, f[art])
    if f.get("gesperrt"): return "konto_gesperrt"
    return None if ausgabengrenze_ok(s, p, k1 - k0, u1 - u0, buchen=False) else "ausgabengrenze"

def bauen(s, p, art, stufe):
    """Aufrüsten kostet den Unterschied im Baupreis, die alte Stufe arbeitet bis zum Ende der Bauzeit weiter. Für Computer und Spieler."""
    if bau_grund(s, p, art, stufe): return False
    f = s.fin[p]; (k1, u1), (k0, u0) = stufen_daten(art, stufe), stufen_daten(art, f[art])
    if not ausgabengrenze_ok(s, p, k1 - k0, u1 - u0): return False
    f["konto"] -= k1 - k0; buchen(s, f, "bau", k0 - k1); _bauen(s, f, art, stufe); return True

def abstufen(s, p, art, stufe):
    """Abstufen und Abreißen ohne Erlös. Bei der Parteizentrale läuft der alte Unterhalt noch 26 Wochen, bei den anderen endet er sofort
    (Doc Gebäude, Für alle Gebäude)."""
    f = s.fin[p]
    if art == "zentrale": f["abbau"].append([ZENTRALE[f["zentrale"] - 1][1], 26])
    f[art] = stufe

def buchen(s, f, art, x):
    """81 Kontobuch der letzten fünf Wochen für den Finanzbericht, rechnet selbst nichts."""
    if x:
        ab = s.datum - datetime.timedelta(days=35)
        f["buch"] = [e for e in f.get("buch", []) if e[0] > ab] + [(s.datum, art, x)]

def unterhalt(f):
    return ZENTRALE[f["zentrale"] - 1][1] + BUERO[f["buero"]][1] + CENTER[f["center"]][1] + sum(x[0] for x in f["abbau"])

def partei_sitze(s):
    """Sitze je Partei. Nach einer Wahl aus listenereignis, sonst aus den Fraktionen (Mitglieder gleich geteilt, Ü)."""
    d = dict(getattr(s, "sitze_parteien", None) or {})
    if d: return d
    # v338 (Lücke 117) vor der ersten Wahl gelten die Sitze der 19. Knesset im Januar 2015 (Doc Startdaten)
    if not s.sitze and not getattr(s, "letzte_wahl", None): return {p: float(n) for p, n in STICHTAG_2015.items() if n}
    from .regierung import _V
    for f, n in _V.SITZE.items():
        ps = [x for x in _V.MITGLIEDER.get(f, [_V.HAUPT[f]]) if x in W.PARTEIEN] or [_V.HAUPT[f]]
        for x in ps: d[x] = d.get(x, 0) + n / len(ps)
    # Startlisten 2015 nach den Mitgliedern der Liste
    for L, ps in W._START_LISTEN.items():
        if L in (s.sitze or {}) and not any(x in d for x in ps):
            for x in ps: d[x] = s.sitze[L] / len(ps)
    return d

def zins(s):
    return max(0.5, 2.1 + (s.land["leitzins"] - 0.1)) / 100   # S, Zins des Staates für neue Schulden

def woche(s):
    _S[0] = s
    bau_fertig(s)
    sitze = partei_sitze(s)
    monat = s.datum.day <= 7
    for p in list(s.fin):
        f = s.fin[p]
        # Unterhalt und Beiträge jede Woche
        f["konto"] -= unterhalt(f); buchen(s, f, "unterhalt", -unterhalt(f))
        j = s.datum.year; a = f.get("ausgaben_jahr", (j, 0.0))   # v338 (Lücke 84) Unterhalt zählt zu den laufenden Ausgaben
        f["ausgaben_jahr"] = (j, (a[1] if a[0] == j else 0.0) + unterhalt(f))
        f["abbau"] = [[u, w - 1] for u, w in f["abbau"] if w > 1]
        n = sum(f["mitglieder"].values())
        f["konto"] += n * s.beitrag / 52; buchen(s, f, "beitraege", n * s.beitrag / 52)
        # Mitglieder, natürlicher Abgang 0,1 % je Woche, Schwankung, Obergrenze 15 % der Wahlabsicht mal Überlast
        an = anhaenger_jahr(s, p, merken=True)   # 178
        ober = 0.15 * an * ueberlast(s, p) if an else n
        unter = sum(1 for q in s.politiker if q.get("partei") == p and q.get("status") == "aktiv")
        # v338 (Lücke 167) Schwankung wie im Original, mal 1 plus Zufall mit Streuung 0,5 %, in je einem Viertel der Wochen +1 oder −1,
        # beides für alle Teile gleich
        z_ = s.zufall.gauss(0, 0.005); r_ = s.zufall.random(); eins = 1 if r_ < 0.25 else (-1 if r_ < 0.5 else 0)
        for m in f["mitglieder"]:
            x = f["mitglieder"][m] * (1 - 0.001) * (1 + z_) + (eins * f["mitglieder"][m] / n if n else 0.0)
            if n > ober > 0: x -= 0.02 * (n - ober) * f["mitglieder"][m] / n
            f["mitglieder"][m] = max(0.0, x)
        if n: grund_merken(s, f, abgang=-0.001 * n, schwankung=0.999 * n * z_ + eins, obergrenze=-0.02 * (n - ober) if n > ober > 0 else 0.0)
        if sum(f["mitglieder"].values()) < unter: _zugang(f, p, unter - sum(f["mitglieder"].values()), "politiker")
        # Anwerbebüro
        if f["buero"] and an:
            _zugang(f, p, BUERO[f["buero"]][2] * (anhaenger(s, p) or 0.0) / 1e5 * max(0.0, 1 - n / max(ober, 1)), "buero")
        if monat:
            f["konto"] += 0.06 * s.fin_einheit * (sitze.get(p, 0) + 1) if sitze.get(p, 0) > 0 else 0.0
            buchen(s, f, "staatsgeld", 0.06 * s.fin_einheit * (sitze.get(p, 0) + 1) if sitze.get(p, 0) > 0 else 0.0)
            # 425 Monatsgeld gibt es nur für Sitze in der Knesset, Stadträte bringen nur das Wahlkampfgeld nach der Kommunalwahl
            if RATSGELD: f["konto"] += _ratsgeld(s, p)
            j_ = s.datum.year; mj = f.get("monatsgeld_jahr", (j_, 0.0))
            f["monatsgeld_jahr"] = (j_, (mj[1] if mj[0] == j_ else 0.0) + _monatsgeld(s, p))
            # Rücklage zur Hälfte des Kreditzinses, monatlich gutgeschrieben
            f["ruecklage"] = f.get("ruecklage", 0.0) * (1 + zins(s) / 2 / 12)
            # Zins und Rate bis zum regulären Wahltermin
            if f["schuld"] > 0:
                i = zins(s) / 12
                f["schuld"] *= 1 + i
                n_m = max(1, (s.termine.get("knesset", s.datum) - s.datum).days // 30)
                rate = f["schuld"] * i / (1 - (1 + i) ** -n_m) if i > 0 else f["schuld"] / n_m
                rate = min(rate, f["schuld"]); f["schuld"] -= rate; f["konto"] -= rate; buchen(s, f, "rate", -rate)
        # Kein Dispo, fehlt Geld, zuerst aus der Rücklage, dann Kredit bis zum Rahmen, sonst ist das Konto gesperrt (v338 Lücke 84)
        if f["konto"] < 0 and f.get("ruecklage", 0) > 0:
            x = min(f["ruecklage"], -f["konto"]); f["ruecklage"] -= x; f["konto"] += x
        if f["konto"] < 0 and not (sitze.get(p, 0) == 0 and f["schuld"] > 0): kredit(s, p, -f["konto"])
        f["gesperrt"] = f["konto"] < 0
        if f["gesperrt"]: f["konto"] *= 1 + zins(s) / 52   # auf das Minus kommt der Kreditzins
        # überschüssiges Geld über einem halben Jahr Unterhalt geht in die Rücklage (Ü)
        ueber = f["konto"] - 26 * unterhalt(f) - f.get("vorschuss", 0.0)
        if ueber > 0 and not getattr(s, "wk", None) and not SP.ist(p): f["konto"] -= ueber * 0.1; f["ruecklage"] = f.get("ruecklage", 0.0) + ueber * 0.1
    if s.datum.month == 12 and s.datum.day > 24:
        inf = 1 + s.land["inflation"] / 100
        s.fin_einheit *= inf; s.beitrag *= inf; s.preis *= inf

_S = [None]
def grund_merken(s, f, **zahlen):
    """Eintritte (plus) und Austritte (minus) nach Grund, im laufenden Kalenderjahr, nur zum Anzeigen (Doc Bildschirme, Mitglieder). Die
    abgeschlossenen Jahre stehen in mitglieder_gruende_jahre."""
    j = s.datum.year
    if f.get("mitglieder_gruende_jahr") != j:
        if f.get("mitglieder_gruende"): f.setdefault("mitglieder_gruende_jahre", {})[f["mitglieder_gruende_jahr"]] = f["mitglieder_gruende"]
        f["mitglieder_gruende_jahr"] = j; f["mitglieder_gruende"] = {}
    g = f["mitglieder_gruende"]
    for k, x in zahlen.items():
        if x: g[k] = g.get(k, 0.0) + float(x)

def _zugang(f, p, n, grund="wahl"):
    """Neue Mitglieder verteilen sich wie die Anhänger der Partei auf die Milieus (Wahlabsicht der Liste je Milieu, Ü)."""
    s = _S[0]; vert = None
    if s is not None and getattr(s, "wahl_milieu", None):
        L = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if p in ps), None)
        vert = s.wahl_milieu.get(L)
    if not vert:
        t = sum(f["mitglieder"].values()) or 1.0
        vert = dict(f["mitglieder"]) if t > 1 else {m: 1.0 for m in (MM.ZIELMILIEUS.get(p) or [W.MIL[0]])}
    t = sum(vert.values()) or 1.0
    for m, x in vert.items(): f["mitglieder"][m] = f["mitglieder"].get(m, 0.0) + n * x / t
    if s is not None: grund_merken(s, f, **{grund: n})

def kreditrahmen(s, p):
    f = s.fin[p]
    sitze = partei_sitze(s).get(p, 0)
    monate = max(0, (s.termine.get("knesset", s.datum) - s.datum).days // 30)
    erw = 0.06 * s.fin_einheit * (sitze + 1) * monate if sitze else 0.0
    erw += (sitze + 1) * s.fin_einheit if sitze else 0.0
    erw += 0.5 * sum(f["mitglieder"].values()) * s.beitrag / 12 * monate
    if not sitze:   # neue Listen und Abspaltungen mit ihren Sitzen in der letzten Umfrage
        u = getattr(s, "umfrage_partei_sitze", {}).get(p, 0)
        erw = (u + 1) * s.fin_einheit if u else 0.0
    return erw

def kredit(s, p, betrag):
    f = s.fin[p]
    frei = max(0.0, kreditrahmen(s, p) - f["schuld"])
    x = min(betrag, frei)
    f["schuld"] += x; f["konto"] += x
    return x

def ueberlast(s, p):
    f = s.fin.get(p)
    if not f: return 1.0
    groesse = anhaenger(s, p) + 3 * sum(f["mitglieder"].values())
    kap = ZENTRALE[f["zentrale"] - 1][0]
    return 1.0 if groesse <= kap else math.sqrt(kap / groesse)

def ueberlast_liste(s, ps):
    """v338 (Lücke 85) Überlast einer gemeinsamen Liste aus allen Partnern zusammen."""
    groesse = kap = 0.0
    for p in ps:
        f = s.fin.get(p)
        if not f: continue
        groesse += anhaenger(s, p) + 3 * sum(f["mitglieder"].values()); kap += ZENTRALE[f["zentrale"] - 1][0]
    return 1.0 if not kap or groesse <= kap else math.sqrt(kap / groesse)

def werbe_mult(s, p, agentur, ps=None):
    """Agentur und Propaganda Center, der größere Aufschlag voll, der kleinere halb, gegenüber keiner Agentur (0,9).
    v338 (Lücke 85) bei einer gemeinsamen Liste das beste Center der Partner."""
    a = agentur - 0.9
    c = max([CENTER[s.fin[q]["center"]][2] for q in (ps or [p]) if q in s.fin] or [0.0])
    return 0.9 + max(a, c) + 0.5 * min(a, c)

def gebaeude_pruefen(s):
    """Nach jeder Knessetwahl, Computerregeln aus dem Doc."""
    for p, f in s.fin.items():
        if SP.ist(p): continue   # der Spieler baut selbst (bauen, abstufen)
        an = anhaenger(s, p); n = sum(f["mitglieder"].values())
        groesse = an + 3 * n
        laufend = 0.06 * s.fin_einheit * (partei_sitze(s).get(p, 0) + 1) * 12 / 52 + n * s.beitrag / 52
        stufe = next(i + 1 for i, z in enumerate(ZENTRALE) if z[0] >= groesse)
        while stufe > 1 and ZENTRALE[stufe - 1][1] > 0.95 * laufend: stufe -= 1
        if stufe < f["zentrale"]: f["abbau"].append([ZENTRALE[f["zentrale"] - 1][1], 26])
        elif stufe > f["zentrale"]: bauen(s, p, "zentrale", stufe)   # v338 (Lücke 84) Bauzeit
        if stufe < f["zentrale"]: f["zentrale"] = stufe
        b = max([0] + [k for k, ab in BUERO_AB.items() if an >= ab])
        gebaut = b > f["buero"] and bauen(s, p, "buero", b)   # v338 (Lücke 84) Grenze und Bauzeit
        if not gebaut and f["buero"] and an < BUERO_AB[f["buero"]] * 2 / 3: f["buero"] -= 1
        wg = sum(x for d, x in f["werbung"] if (s.datum - d).days <= 4 * 365)
        c = max([0] + [k for k, ab in CENTER_AB.items() if wg >= ab])
        gebaut = c > f["center"] and bauen(s, p, "center", c)
        if not gebaut and f["center"] and wg < CENTER_AB[f["center"]] * 2 / 3: f["center"] -= 1

def stichtag(s, listen):
    """Vorschuss und Ausgabengrenze, 14 Wochen vor der Wahl."""
    sitze = partei_sitze(s)
    grenze = {}
    for L, ps in listen.items():
        tot = 0; neu = True
        for p in ps:
            f = _konto(p, s)
            f["sitze_stichtag"] = sitze.get(p, 0); f["neu"] = sitze.get(p, 0) == 0
            tot += sitze.get(p, 0); neu = neu and f["neu"]
            v = 0.7 * sitze.get(p, 0) * s.fin_einheit if sitze.get(p, 0) else 0.0
            f["vorschuss"] = v
            # 439 bei der Startwahl ersetzt das Startgeld den Vorschuss (Doc Startkonto 2015), er wird nur verrechnet, nicht noch einmal
            # ausgezahlt. Vorher bekamen alle zusammen 113 Millionen zu viel. Alt mit KT_AUS=start_vorschuss
            if getattr(s, "wahlen_gezaehlt", 0) or "start_vorschuss" in (_os.environ.get("KT_AUS") or "").split(","): f["konto"] += v
        grenze[L] = grenze_einheiten(round(tot), neu) * s.fin_einheit
    return grenze

def nach_wahl(s, ergebnis_listen, anteile):
    """Wahlkampfgeld, Trostgeld, Verrechnung des Vorschusses, Eintritte nach Niederlagen."""
    neu_sitze = getattr(s, "sitze_parteien", None) or {}
    stimmen_je_sitz = _wb() * 0.7 / 120
    for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items():
        for p in ps:
            f = _konto(p, s)
            alt = f["sitze_stichtag"]; nn = neu_sitze.get(p, 0)
            if nn: geld = ((alt + nn) / 2 + 1 if not f["neu"] else nn + 1) * s.fin_einheit
            elif anteile.get(L, 0) > 0.01: geld = s.fin_einheit / len(ps)
            else: geld = 0.0
            f["konto"] += geld - f["vorschuss"]; f["vorschuss"] = 0.0
            if nn and nn < alt: _zugang(f, p, (alt - nn) * stimmen_je_sitz * 0.002)
            elif not nn and anteile.get(L, 0) >= _SZ.HUERDE * 2 / 3: _zugang(f, p, 4 * stimmen_je_sitz * 0.002)
            elif not nn and anteile.get(L, 0) < _SZ.HUERDE / 3:
                grund_merken(s, f, wahl=-0.25 * sum(f["mitglieder"].values()))
                for m in f["mitglieder"]: f["mitglieder"][m] *= 0.75
    gebaeude_pruefen(s)

# ---- v338 (Lücke 43) Mitglieder, Enttäuschung, Zugang durch Werbung, Gründer ----
def gruender(s, p, milieu):
    """Neugründungen im laufenden Spiel starten mit 100 Gründern aus Milieu und Anteil des Chefs (Ü je Milieu). v338 (Lücke 84)
    Startgeld, so dass die Parteizentrale der Stufe 1 vier Jahre bezahlt ist, 4 mal (52.000 minus Beiträge der Gründer im Jahr)."""
    f = _konto(p, s); f["mitglieder"] = {milieu: 100.0}
    f["konto"] += max(0.0, 4 * (52000 * s.preis - 100 * s.beitrag))

def kommunal_wahlgeld(s, r, alt, neu):
    """v338 (Abweichung 84, Doc Finanzfenster Kommunalwahlen) Wahlkampfgeld nach der Kommunalwahl genauso wie national, Sitze im alten
    und neuen Rat geteilt durch zwei plus eins, bei Parteien ohne alten Sitz neue Sitze plus eins. Ein Ratssitz zählt 120 durch die
    Größe des Rats kommunale Einheiten. Wer nicht antritt, bekommt nichts, wer keinen Sitz holt, auch nicht (Ü)."""
    if r not in W.M.D["regionen"]: return
    einheit = 56 * s.preis * W.M.D["regionen"][r]["wb"] / 120 * 120 / (sum(neu.values()) or 31)
    for p, nn in neu.items():
        if not nn or p not in getattr(s, "fin", {}): continue
        a = alt.get(p, 0)
        _konto(p, s)["konto"] += ((a + nn) / 2 + 1 if a else nn + 1) * einheit

# 425 (Entscheidung von Pascal vom 25. Dezember 2026) kein Monatsgeld für Stadträte. Alt mit KT_AN=ratsgeld, nur zum Vergleichen
import os as _os
RATSGELD = "ratsgeld" in (_os.environ.get("KT_AN") or "").split(",")
def _ratsgeld(s, p):
    """Monatsgeld für Stadträte, 6 % der kommunalen Einheit je Sitz. Die kommunale Einheit ist das Geld der Gemeinde (56 Schekel je
    Wahlberechtigtem, mit der Inflation) durch 120, ein Ratssitz zählt wie 120 durch die Größe des Rats Einheiten (Ü)."""
    out = 0.0
    for r, rs in (getattr(s, "raete", {}) or {}).items():
        n = rs.get(p, 0)
        if not n or r not in W.M.D["regionen"]: continue
        groesse = sum(rs.values()) or 31
        out += 0.06 * 56 * s.preis * W.M.D["regionen"][r]["wb"] / 120 * n * 120 / groesse
    return out

def _monatsgeld(s, p):
    sitze = partei_sitze(s).get(p, 0)
    return (0.06 * s.fin_einheit * (sitze + 1) if sitze else 0.0) + (_ratsgeld(s, p) if RATSGELD else 0.0)

def ausgabengrenze_ok(s, p, kosten, unterhalt_neu=0.0, buchen=True):
    """v338 (Lücken 84, 131, Doc Finanzfenster) laufende Ausgaben je Kalenderjahr höchstens 1,6 mal das Monatsgeld des Jahres.
    Gerechnet werden die Ausgaben bisher plus Baupreis plus Unterhalt nach dem Bau für die restlichen Wochen,
    gegen 1,6 mal (Monatsgeld bisher plus jetziges Monatsgeld mal restliche Monate). Parteien ohne Monatsgeld haben die Grenze nicht,
    sie bremst nur ihr Konto."""
    f = s.fin.get(p)
    if not f or f.get("gesperrt"): return False
    mg = _monatsgeld(s, p); j = s.datum.year
    aj = f.get("ausgaben_jahr", (None, 0.0))
    if aj[0] != j:
        aj = (j, 0.0)
        if buchen: f["ausgaben_jahr"] = aj
    if not mg: return f["konto"] >= kosten
    rest_w = max(0, (datetime.date(j, 12, 31) - s.datum).days // 7); rest_m = max(0, 12 - s.datum.month)
    bisher = f.get("monatsgeld_jahr", (j, 0.0)); bisher = bisher[1] if bisher[0] == j else 0.0
    grenze = 1.6 * (bisher + mg * rest_m)
    plan = aj[1] + kosten + (unterhalt(f) + unterhalt_neu) * rest_w
    ok = plan <= grenze
    if ok and buchen: f["ausgaben_jahr"] = (j, f["ausgaben_jahr"][1] + kosten)
    return ok

def enttaeuschung(s, p, verlust_je_milieu):
    """Jeder Teil der Mitglieder verliert denselben Anteil wie seine Anhänger (Ü über den Ärger der Entscheidung, 1 % je Punkt,
    höchstens 90 %, S)."""
    f = getattr(s, "fin", {}).get(p)
    if not f: return
    for m, x in verlust_je_milieu.items():
        if x > 0 and m in f["mitglieder"]: grund_merken(s, f, enttaeuschung=-f["mitglieder"][m] * min(0.9, x)); f["mitglieder"][m] *= 1 - min(0.9, x)

def werbung_zugang(s):
    """Im Wahlkampf je Woche Zugang aus dem Zuwachs des Wahlkampfwerts je Milieu, 0,000005 mal Faktor (Mittel 3, Ü) mal Zuwachs mal
    Stimmung (1 plus Empörung durch 50) mal Anhänger mal Lücke zur Obergrenze."""
    wk = getattr(s, "wk", None)
    if not wk: return
    alt = s.__dict__.setdefault("_werbung_alt", {})
    for L, d in wk["listen"].items():
        Wd = wk["w"].get(L)
        if not Wd: continue
        p = d["ps"][0]; f = s.fin.get(p)
        if not f: continue
        an = anhaenger_jahr(s, p); ober = 0.15 * an
        n = sum(f["mitglieder"].values())
        if not an or n >= ober: continue
        vert = (getattr(s, "wahl_milieu", {}) or {}).get(L, {}); tot = sum(vert.values()) or 1.0
        for m in W.MIL:
            w = sum(v for (r, mm), v in Wd["feld"].items() if mm == m) + Wd["netz"].get(m, 0.0)
            zu = max(0.0, w - alt.get((L, m), 0.0)); alt[(L, m)] = w
            if not zu: continue
            stim = 1 + getattr(s, "empoerung", {}).get(m, 0.0) / 50
            neu = 0.000005 * 3 * zu * stim * an * vert.get(m, 0.0) / tot * (1 - n / ober)
            if neu > 0: f["mitglieder"][m] = f["mitglieder"].get(m, 0.0) + neu; grund_merken(s, f, werbung=neu)


def monatspruefung(s):
    """v338 (Lücke 84, Doc Gebäude Computer) Jeden Monat prüft der Computer sein Geld. Reichen Konto, Rücklage und erwartete Einnahmen der
    nächsten 6 Monate nicht für den Unterhalt, baut er das teuerste Gebäude ab (Büro, dann Center, dann eine Stufe der Zentrale)."""
    if s.datum.day > 7: return
    sitze = partei_sitze(s)
    for p, f in s.fin.items():
        if SP.ist(p): continue
        ein = 6 * (0.06 * s.fin_einheit * (sitze.get(p, 0) + 1) if sitze.get(p, 0) else 0.0) + 26 * sum(f["mitglieder"].values()) * s.beitrag / 52
        mg = _monatsgeld(s, p)
        ueber = mg and unterhalt(f) * 52 > 1.6 * 12 * mg   # v338 (Lücke 84) Unterhalt über der Grenze, der Computer stuft ab
        if f["konto"] + f.get("ruecklage", 0.0) + ein >= 26 * unterhalt(f) and not ueber: continue
        # v338 (Lücke 84) zuerst das Propaganda Center, dann das Anwerbebüro, dann die Parteizentrale, bis es passt
        for _ in range(8):
            if f["center"]: f["abbau"].append([CENTER[f["center"]][1], 26]); f["center"] -= 1
            elif f["buero"]: f["abbau"].append([BUERO[f["buero"]][1], 26]); f["buero"] -= 1
            elif f["zentrale"] > 1: f["abbau"].append([ZENTRALE[f["zentrale"] - 1][1], 26]); f["zentrale"] -= 1
            else: break
            laufend = ZENTRALE[f["zentrale"] - 1][1] + BUERO[f["buero"]][1] + CENTER[f["center"]][1]
            if (not mg or laufend * 52 <= 1.6 * 12 * mg) and f["konto"] + f.get("ruecklage", 0.0) + ein >= 26 * laufend: break
