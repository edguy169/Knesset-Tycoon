"""Bevölkerung und Wanderung (Zustandsdaten 2015 Bevölkerung, Wanderung, Wechsel über die Lage im Land). Konzept v324.
Takt einmal im Jahr. Erstwähler aus den Ankern der Herkunft (v325)."""
from . import waehler as W
from . import land as LD

ZUZUG = {"Russischsprachige": 0.53, "Traditionelle": 0.19, "Nationalreligiöse": 0.165, "Säkulares Zentrum": 0.115}
NEIGUNG = {"Säkulares Zentrum": 1.5, "Säkulare Peripherie": 0.8, "Traditionelle": 0.8, "Nationalreligiöse": 0.6,
           "Ultraorthodoxe": 0.2, "Russischsprachige": 2.0, "Arabische Bürger": 0.4, "Drusen": 0.3}
UMZUG = {"Jerusalem": -7800, "Tel Aviv-Jaffa": -1000, "Haifa": -1100, "Bnei Brak": -2500, "Be'er Scheva": -1500, "Nazareth": -300,
         "Rischon LeZion": 500, "Aschdod": 600, "Netanja": 900, "Petach Tikwa": 3000, "Restregion Jerusalem": 4000,
         "Westjordanland": 3500, "Restregion Zentrum": 4500, "Restregion Haifa": 1200, "Restregion Tel Aviv": -2000,
         "Restregion Nord": -600, "Restregion Süd": -1400}
SAEK = ["Säkulares Zentrum", "Säkulare Peripherie"]
# Grundraten je Jahr: von, [(nach, Anteil)], Rate
WECHSEL = [("Ultraorthodoxe", [("Nationalreligiöse", 0.40), ("Traditionelle", 0.25), ("säkular", 0.35)], 0.005),
           ("Nationalreligiöse", [("Traditionelle", 1.0)], 0.005), ("Nationalreligiöse", [("Ultraorthodoxe", 1.0)], 0.0005),
           ("Traditionelle", [("säkular", 1.0)], 0.004), ("Traditionelle", [("Nationalreligiöse", 1.0)], 0.0015),
           ("Säkulares Zentrum", [("Traditionelle", 1.0)], 0.001), ("Säkulare Peripherie", [("Traditionelle", 1.0)], 0.001),
           ("Säkulare Peripherie", [("Säkulares Zentrum", 1.0)], 0.003), ("Säkulares Zentrum", [("Säkulare Peripherie", 1.0)], 0.001)]

def neu(s):
    s.ausgewandert_neu = {m: 0.0 for m in LD.MIL}

def _abs(R): return {m: R["wb"] * R["anteile"][m] for m in LD.MIL}
def _setze(R, mix):
    R["wb"] = sum(mix.values())
    for m in LD.MIL: R["anteile"][m] = mix[m] / R["wb"]

def _laune_milieu(s, m):
    import kern.milieus as MI
    L = MI.laune(s); an = W.M.D["anteile"][m]; tot = sum(an[a] for a in MI.ANT)
    return sum(an[a] * L[(m, a)] for a in MI.ANT) / tot if tot else 0.0

KF = {"Pflicht": 1.5, "Förderung nach Kernfächern": 1.25, "Teilförderung": 1.0, "volle Förderung": 0.8}
def kernfach_faktor(s):
    """v338 (Lücken 112, 145, Doc Schule) Faktor der Kernfächer, die der Jahrgang erlebt hat, mit 10 Jahren Verzögerung.
    Pflicht ×1,5, Förderung nach Kernfächern ×1,25, Teilförderung ×1 (Start), volle Förderung ×0,8. Vor dem Start gilt die Teilförderung."""
    g = "Kernfächer an ultraorthodoxen Schulen"
    if g not in LD.A.G: return 1.0
    h = s.__dict__.setdefault("kf_hist", {})
    h[s.datum.year] = LD.opt_name(s, g)
    return KF.get(h.get(s.datum.year - 10, "Teilförderung"), 1.0)

def bildung(s):
    """Bildungsstand je Milieu, Index 100 beim Start. Ziel 60 mal Schulbudget durch Start plus 40 mal Hochschulbudget durch Start,
    bei den Ultraorthodoxen mal Faktor der Kernfächer, Kinderbetreuung leicht, Studiengebühren leicht senkend. Jedes Jahr ein Zehntel des Wegs."""
    if not hasattr(s, "bildung"): s.bildung = {m: 100.0 for m in LD.MIL}
    for m in LD.MIL:
        z = 60 * LD.verhaeltnis(s, "Schulbudget") + 40 * LD.verhaeltnis(s, "Hochschulbudget")
        z *= LD.faktor(s, "Kinderbetreuung", 1, "leicht") * LD.faktor(s, "Studiengebühren", -1, "leicht")
        if m == "Ultraorthodoxe" and "Kernfächer an ultraorthodoxen Schulen" in LD.A.G:
            z *= kernfach_faktor(s)   # v338 (Lücke 112) Faktor wie bei den Erstwählern
        s.bildung[m] += 0.1 * (z - s.bildung[m])

def _anstieg(s, r):
    """v338 (Lücke 146) Anstieg der Sicherheitslage der Region seit dem Start."""
    if not hasattr(s, "lage"): return 0.0
    st = s.__dict__.setdefault("lage_start", dict(s.lage))
    if r is None: return max(0.0, max(s.lage[x] - st.get(x, s.lage[x]) for x in s.lage))
    return max(0.0, s.lage.get(r, 0.0) - st.get(r, s.lage.get(r, 0.0)))

def faktoren(s, von, nach, r=None):
    """Faktoren der Wechselraten (Wechsel über die Lage im Land), zwischen 0,5 und 2. v338 (Lücke 146) Bremse nach der
    Sicherheitslage der Region seit dem Start, Richtung religiöser umgekehrt, auch säkular zu traditionell."""
    f = 1.0
    if von == "Ultraorthodoxe":
        arb = LD.PROFIL[von]["an"] + LD.PROFIL[von]["se"]
        f *= s.bildung[von] / 100                                   # Fähigkeit
        # v338 (Lücke 214) Gelegenheit, Anteil der Arbeitnehmer und Selbständigen im Profil durch Start (profil.jahr bewegt ihn)
        f *= arb / max(1e-6, s.__dict__.setdefault("uo_arb0", arb))
        if "Wehrdienst für Ultraorthodoxe" in LD.A.G: f *= {0: 1.1, 1: 1.0, 2: 0.95}.get(2 if s.erledigt.get("Berufsarmee") == 1 else int(LD._opt_index(s, "Wehrdienst für Ultraorthodoxe")), 1.0)   # v338 (Lücke 111) Pflicht ×1,1, Freistellung und Berufsarmee ×0,95
        f *= (1 / LD.verhaeltnis(s, "Förderung religiöser Einrichtungen")) ** 0.5
    elif nach in ("Traditionelle", "säkular") and von in ("Nationalreligiöse", "Traditionelle"):
        f *= (LD.ARMUT0[von] / s.armut[von]) ** 0.5
        f *= 1 - 0.5 * _anstieg(s, r) / 100
    elif nach in ("Nationalreligiöse", "Ultraorthodoxe") or (nach == "Traditionelle" and von in ("Säkulares Zentrum", "Säkulare Peripherie")):
        f *= 1 + 0.5 * _anstieg(s, r) / 100
    elif von == "Säkulare Peripherie" and nach == "Säkulares Zentrum":
        f *= s.bildung[von] / 100 * 5.3 / max(2.0, s.land["arbeitslos"])
        f *= s.land.get("infra", 60.0) / 60.0   # v338 (Lücke 74) mal Zustand von Straßen und Bahn durch Start
        if "Zuweisungen an die Städte" in LD.A.G: f *= LD.verhaeltnis(s, "Zuweisungen an die Städte") ** -0.1   # v338 (Lücke 224) halten vor Ort (S)
    return max(0.5, min(2.0, f))

def gemeinsamer_staat(s):
    """v338 (Lücke 181, Doc Gesetze und Ressorts) beim gemeinsamen Staat mit gleicher Staatsbürgerschaft, auch nach einer Annexion
    ohne Staatsbürgerschaft, zählen die neuen Bürger zum Milieu der arabischen Bürger, Gaza wird dafür eine neue Region. Einmal.
    Zahlen (S) etwa 1,6 Mio. Wahlberechtigte in Judäa und Samaria, 1,1 Mio. in Gaza (Bevölkerung mal Anteil der Erwachsenen)."""
    if s.__dict__.get("gemeinsamer_staat_da") or LD.opt_name(s, "gemeinsamer Staat mit gleicher Staatsbürgerschaft") != "ja": return
    s.gemeinsamer_staat_da = True
    reg = W.M.D["regionen"]
    if "Westjordanland" in reg:
        R = reg["Westjordanland"]; mix = _abs(R); mix["Arabische Bürger"] = mix.get("Arabische Bürger", 0.0) + 1.6e6; _setze(R, mix)
    if "Gaza" not in reg:
        vorlage = reg.get("Westjordanland") or next(iter(reg.values()))
        R = {k: v for k, v in vorlage.items() if k not in ("wb", "anteile")}
        R["wb"] = 1.1e6; R["anteile"] = {m: (1.0 if m == "Arabische Bürger" else 0.0) for m in LD.MIL}
        reg["Gaza"] = R
        if hasattr(s, "lage"): s.lage["Gaza"] = s.lage.get("Westjordanland", 50.0); s.lage_reize["Gaza"] = []
        if hasattr(s, "lage_start"): s.lage_start["Gaza"] = s.lage["Gaza"]
        if hasattr(s, "raete"): s.raete["Gaza"] = {}
    s.melde("Gemeinsamer Staat, die Palästinenser in Judäa und Samaria und Gaza werden Bürger, Gaza wird eine eigene Region")

# Geburtenrate je Milieu (Doc Zustandsdaten, Kinder je Frau), Russischsprachige wie Säkulare (Ü)
GEBURT0 = {"Säkulares Zentrum": 2.2, "Säkulare Peripherie": 2.2, "Traditionelle": 2.2, "Nationalreligiöse": 3.13,
           "Ultraorthodoxe": 6.9, "Russischsprachige": 2.2, "Arabische Bürger": 3.32, "Drusen": 2.19}

def geburtenrate(s):
    """v338 (Lücke 193, Doc Geburtenrate) jedes Milieu läuft auf ein Ziel zu, Start mal (Kindergeld durch Start) hoch 0,15,
    Mutterschaftsurlaub und Kinderbetreuung leicht nach der Hebelregel, die Lücke halbiert sich in einem Jahr. Je Jahr gemerkt."""
    g = s.__dict__.setdefault("geburt", dict(GEBURT0))
    f = (LD.verhaeltnis(s, "Kindergeld") ** 0.15 if "Kindergeld" in LD.A.G else 1.0)
    f *= LD.faktor(s, "Mutterschaftsurlaub", 1, "leicht") if "Mutterschaftsurlaub" in LD.A.G else 1.0
    f *= LD.faktor(s, "Kinderbetreuung", 1, "leicht") if "Kinderbetreuung" in LD.A.G else 1.0
    for m in g: g[m] += 0.5 * (GEBURT0[m] * f - g[m])
    s.__dict__.setdefault("geburt_hist", {})[s.datum.year] = dict(g)

def praegung(s):
    """v338 (Abweichung 71) jedes Jahr verschiebt sich die Spanne eines Milieus um den Anteil der Erstwähler mal der Stimmung der Achse
    in den Jahren davor (die Strömung, die gerade gilt). Bei den Jungen bleibt dieser Teil, er geht in die Grundspanne ein."""
    import kern.milieus as MI
    sa = getattr(s, "stroemung", {}); s0 = getattr(s, "spannen0", None)
    if not s0: return
    for a in "SNRWF":
        dax = sum(r[0] * 0.5 ** r[1] for r in sa.get(a, []))
        if abs(dax) < 0.1: continue
        for m in LD.MIL:
            q = getattr(s, "erst_anteil", {}).get(m, 0.0)
            lo, hi = s0[m][a]; s0[m][a] = (max(-100.0, lo + q * dax), min(100.0, hi + q * dax))
    s.stroemung_gerechnet = None   # beim nächsten Monatsersten neu rechnen

def jahr(s):
    bildung(s)
    reg = W.M.D["regionen"]
    alle = {r: _abs(R) for r, R in reg.items()}
    milsum = {m: sum(alle[r][m] for r in reg) for m in LD.MIL}
    # Wechsel zwischen Milieus (Faktoren beim Start 1, hier noch ohne Kennzahlen)
    for von, ziele, rate in WECHSEL:
        for r in reg:
            fl = alle[r][von] * rate * faktoren(s, von, ziele[0][0] if len(ziele) == 1 else "säkular", r); alle[r][von] -= fl
            for nach, t in ziele:
                if nach == "säkular":
                    z = alle[r][SAEK[0]] + alle[r][SAEK[1]] or 1.0
                    for sm in SAEK: alle[r][sm] += fl * t * alle[r][sm] / z
                else: alle[r][nach] += fl * t
    # Erstwähler (S, v325): ein Jahrgang etwa 150.000 Kinder (unter 18 gut 2,7 Mio. durch 18). Aus den Ankern im Doc
    # 71,3 % jüdisch, 25,7 % arabisch (ohne Ostjerusalem 85 % davon mit Wahlrecht), Rest Drusen und andere,
    # 18 % der 0- bis 19-Jährigen ultraorthodox, 5 % davon starten außerhalb. Übrige jüdische Kinder nach Wahlberechtigten mal Elternanteil,
    # Kinder der Russischsprachigen ins Säkulare Zentrum und die Säkulare Peripherie.
    J = 150000
    neu_m = {m: 0.0 for m in LD.MIL}
    neu_m["Arabische Bürger"] = J * 0.257 * 0.85; neu_m["Drusen"] = J * 0.016
    # v338 (Lücke 55) Kernfächer-Faktor der Erstwähler, Pflicht lässt mehr Kinder außerhalb starten (S, je Stufe 25 %)
    kf = kernfach_faktor(s)   # v338 (Lücke 145) mit 10 Jahren Verzögerung, Werte nach Doc
    raus = min(0.2, 0.05 * kf)
    h = J * 0.18; neu_m["Ultraorthodoxe"] = h * (1 - raus)
    for nach, t in (("Nationalreligiöse", 0.40), ("Traditionelle", 0.25), ("Säkulares Zentrum", 0.175), ("Säkulare Peripherie", 0.175)):
        neu_m[nach] += h * raus * t
    rest = J * 0.713 - h
    jued = ["Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Nationalreligiöse", "Russischsprachige"]
    gew = {m: milsum[m] * LD.PROFIL[m]["el"] for m in jued}; tg = sum(gew.values())
    for m in jued:
        x = rest * gew[m] / tg
        if m == "Russischsprachige":
            z = milsum[SAEK[0]] + milsum[SAEK[1]]
            for sm in SAEK: neu_m[sm] += x * milsum[sm] / z
        else: neu_m[m] += x
    # v338 (Lücke 193) ab 2033 folgen die Erstwähler der Geburtenrate der Jahrgänge 18 Jahre vorher
    geburtenrate(s)
    gh = s.__dict__.get("geburt_hist", {}).get(s.datum.year - 18)
    if gh:
        for m in neu_m: neu_m[m] *= gh.get(m, GEBURT0[m]) / GEBURT0[m]
    for m, x in neu_m.items():
        for r in reg: alle[r][m] += x * alle[r][m] / milsum[m]
    # v338 (Abweichung 71, Doc Erstwähler) Bindung, sie bringen nur die halbe Bindung ihrer Herkunftsgruppe mit, die Bindung der
    # Zielgruppe ist das gewichtete Mittel. Beweglichkeit und Prägung über den Anteil der Erstwähler je Milieu
    import numpy as _np
    vg = dict(zip(W.PAARE, W.VG)); ea = s.__dict__.setdefault("erst_seit_wahl", {}); s.erst_anteil = {}
    for m, x in neu_m.items():
        if milsum[m] <= 0: continue
        q = x / (milsum[m] + x); s.erst_anteil[m] = q; ea[m] = ea.get(m, 0.0) + q
        for k in vg:
            if k[0] == m: vg[k] *= (1 - q) + 0.5 * q
    W.VG = _np.array([vg[k] for k in W.PAARE])
    praegung(s)
    # Sterbefälle, Rentner mal Grundrate mal 1,1 hoch (Lebenserwartung beim Start minus jetzt), 2015 etwa 44.500
    rent = {m: milsum[m] * LD.PROFIL[m]["re"] / 100 for m in LD.MIL}
    rate = 44500 / sum(rent.values()); tote = 0.0
    for m in LD.MIL:
        f = rate * 1.1 ** (LD.LEBEN0[m] - s.leben[m])
        for r in reg:
            x = alle[r][m] * LD.PROFIL[m]["re"] / 100 * f; alle[r][m] -= x; tote += x
    # Zuwanderung, 28.000 mal 73 % Wahlberechtigte, Eingliederungshilfe nach der Hebelregel
    zu = 28000 * 0.73 * LD.faktor(s, "Eingliederungshilfe für Einwanderer", 1, "") if "Eingliederungshilfe für Einwanderer" in LD.A.G else 28000 * 0.73
    # v338 (Lücke 55) Rückkehrgesetz, Enkelklausel und Konversion auf die jüdische Zuwanderung (S)
    # v338 (Abweichung 55) Rückkehrgesetz abschaffen beendet die jüdische Zuwanderung, Enkelklausel streichen senkt die aus der
    # früheren Sowjetunion um 50 % (Russischsprachige), Konversion nur über das Oberrabbinat −5 %
    zu *= 0.0 if LD.opt_name(s, "Rückkehrgesetz") == "abschaffen" else 1.0
    zu *= 0.95 if LD.opt_name(s, "Konversion") == "Oberrabbinat auch fürs Rückkehrgesetz" else 1.0
    enkel = 0.5 if LD.opt_name(s, "Rückkehrgesetz") == "ohne Enkelklausel" else 1.0
    for m, t in ZUZUG.items():
        for r in reg: alle[r][m] += zu * t * (enkel if m == "Russischsprachige" else 1.0) * alle[r][m] / milsum[m]
    if getattr(s, "welle", None):
        # v338 (Lücke 55) Herkunft der Welle, aus Russland und der Ukraine vor allem Russischsprachige (S)
        # v338 (Lücke 191, Abweichung 55) Herkunft nach der Tabelle, Rückkehrgesetz und Eingliederungshilfe wie beim normalen Zuzug,
        # ohne Enkelklausel halbiert sich eine Welle aus der früheren Sowjetunion
        from . import ereignisse as _ER
        herk = s.welle.get("herkunft", "Russland, Ukraine, Belarus")
        w = s.welle["monat"] * 12 * 0.73
        w *= LD.faktor(s, "Eingliederungshilfe für Einwanderer", 1, "") if "Eingliederungshilfe für Einwanderer" in LD.A.G else 1.0
        w *= 0.0 if LD.opt_name(s, "Rückkehrgesetz") == "abschaffen" else 1.0
        if herk == "Russland, Ukraine, Belarus" and LD.opt_name(s, "Rückkehrgesetz") == "ohne Enkelklausel": w *= 0.5
        for m, t in _ER.WELLE_HERKUNFT[herk][1].items():
            for r in reg: alle[r][m] += w * t * alle[r][m] / milsum[m]
    # Familienzusammenführung, offen bringt 5.000 Wahlberechtigte im Jahr zu den arabischen Bürgern (v338 Abweichung 55, Doc)
    if LD.opt_name(s, "Familienzusammenführung und Staatsbürgerschaft") == "offen wie bei allen Ehepartnern":
        m = "Arabische Bürger"
        for r in reg: alle[r][m] += 5000 * alle[r][m] / milsum[m]
    # Abwanderung, Grundrate so, dass 2015 etwa 12.200 gehen, Faktor 1 minus Laune durch 40, zwischen 0,75 und 3
    basis = 12200 / sum(NEIGUNG[m] * milsum[m] for m in LD.MIL)
    weg = 0.0
    for m in LD.MIL:
        f = max(0.75, min(3.0, 1 - _laune_milieu(s, m) / 40)) * LD.abwanderung_faktor(s, m)   # v338 (Lücke 48)
        if m == "Säkulares Zentrum" and hasattr(s, "wohnpreis"):   # v338 (Lücke 75) Wohnpreis treibt die Abwanderung (S)
            f *= (sum(s.wohnpreis[r] / LD.WOHNPREIS0[r] for r in s.wohnpreis) / max(1, len(s.wohnpreis))) ** 0.5
        for r in reg:
            x = basis * NEIGUNG[m] * alle[r][m] * f
            s.ausgewandert_neu[m] += x; weg += x
    # Rückkehr 1,1 % der Ausgewanderten (nur die im Spiel neu Gegangenen werden geführt)
    for m in LD.MIL: s.ausgewandert_neu[m] *= 1 - 0.011
    # Umzug, Bilanz 2015 je Region nach den Anteilen der Milieus. v338 (Lücke 55) das Baubudget zieht nach Judäa und Samaria,
    # Räumung von Außenposten und Aufhebung des Abzugsgesetzes bewegen Menschen (S)
    umzug = dict(UMZUG)
    # v338 (Abweichung 55, Doc Wanderung Judäa und Samaria) das Baubudget kauft Wohnungen, beim Start etwa 1.900 im Jahr, sie kommen
    # drei Jahre nach dem Beschluss dazu, je Wohnung über dem Stand von 2015 ziehen 3,1 Menschen aus den übrigen Regionen zu, gemischt
    # wie Nationalreligiöse und Ultraorthodoxe dort (Wahlberechtigte mal 0,73, Ü)
    bau = s.__dict__.setdefault("js_bau", [])
    v_ = LD.verhaeltnis(s, "Baubudget für Gemeinden in Judäa und Samaria") if "Baubudget für Gemeinden in Judäa und Samaria" in LD.A.G else 1.0
    bau.append((s.datum.year + 3, 1900 * v_))
    fertig = sum(n - 1900 for j, n in bau if j == s.datum.year)
    s.js_bau = [(j, n) for j, n in bau if j > s.datum.year]
    zuzug_js = 3.1 * 0.73 * fertig
    # Räumung, die Bewohner ziehen in den Negev und nach Scharon und Schefela (Außenposten etwa 2.000, Ü)
    raeum = 2000 if LD.opt_name(s, "Außenposten") == "räumen" and not s.__dict__.get("geraeumt_aussenposten") else 0
    if raeum: s.geraeumt_aussenposten = True
    # v338 (Lücke 181, Doc Zukunft von Judäa und Samaria) Räumung oder Annexion bewegen Bevölkerung. Staat mit den Siedlungsblöcken
    # räumt die Gemeinden außerhalb der Blöcke (S ein Fünftel der Wahlberechtigten der Region), Grenzen von 1967 und Rückzug räumen alle.
    # Annexion verstärkt den Umzug nach Judäa und Samaria (S Jordantal anderthalbfach, ganz doppelt). Einmal je Stufe
    zj = LD.opt_name(s, "Zukunft von Judäa und Samaria")
    js_wb = sum(alle["Westjordanland"].values()) if "Westjordanland" in alle else 0
    teil = {"Staat mit den Siedlungsblöcken": 0.2, "Staat in den Grenzen von 1967": 1.0, "Rückzug mit Rückkehrrecht": 1.0}.get(zj, 0.0)
    schon = s.__dict__.setdefault("js_geraeumt", 0.0)
    if teil > schon:
        raeum += (teil - schon) / (1 - schon) * js_wb if schon < 1 else 0.0; s.js_geraeumt = teil
    fak_ann = {"Annexion des Jordantals": 1.5, "Annexion von ganz Judäa und Samaria ohne Staatsbürgerschaft": 2.0}.get(zj, 1.0)
    if fak_ann != 1.0 and "Westjordanland" in umzug: umzug["Westjordanland"] *= fak_ann
    if LD.opt_name(s, "Abzugsgesetz von 2005") != "gilt ganz": umzug["Westjordanland"] = umzug.get("Westjordanland", 0) + 1000
    # v338 (Lücke 260, Doc Gaza) neue Gemeinden nach der Rückkehr nach Gaza zählen zu Judäa und Samaria und wachsen über dasselbe
    # Baubudget (Ü ein Anteil des Zuzugs nach dem Abzugsgesetz und dem Bau, nach dem Verhältnis Gaza zu Nord-Samaria je die Hälfte).
    # Endet die Kontrolle, werden sie geräumt wie 2005
    E_ = getattr(s, "einsatz", None)
    unter_kontrolle = bool(E_) and E_.get("ziel") == "Hamas" and E_.get("umfang") == "Kontrolle"
    if LD.opt_name(s, "Abzugsgesetz von 2005") == "ganz aufgehoben mit Rückkehr nach Gaza" and unter_kontrolle:
        s.gaza_siedler = getattr(s, "gaza_siedler", 0.0) + 500 * v_
    if getattr(s, "gaza_siedler", 0.0) > 0 and not unter_kontrolle:
        raeum += s.gaza_siedler; s.melde(f"Räumung der Gemeinden in Gaza, {s.gaza_siedler:.0f} Menschen"); s.gaza_siedler = 0.0
    if hasattr(s, "wohnpreis"):   # v338 (Lücke 75) teure Regionen verlieren, je 10 % über 2015 2.000 im Jahr (S)
        for r, w in s.wohnpreis.items():
            if r in umzug: umzug[r] -= 20000 * (w / LD.WOHNPREIS0[r] - 1)
    # v338 (Lücke 259) die Umzugsbilanzen ergeben zusammen null wie 2015, die Zusatzwerte werden auf alle Regionen nach ihrer Größe
    # gegengebucht
    ex = sum(umzug.values()) - sum(UMZUG.values())
    if ex:
        tot_all = sum(sum(alle[r].values()) for r in umzug if r in reg) or 1.0
        for r in umzug:
            if r in reg: umzug[r] -= ex * sum(alle[r].values()) / tot_all
    for r, b in umzug.items():
        if r not in reg: continue
        tot = sum(alle[r].values())
        for m in LD.MIL: alle[r][m] += b * alle[r][m] / tot
    js = "Westjordanland"
    if js in reg and (zuzug_js or raeum):
        mix = {m: alle[js][m] for m in ("Nationalreligiöse", "Ultraorthodoxe")}; tm = sum(mix.values()) or 1
        andere = [r for r in reg if r != js]; ta = sum(sum(alle[r].values()) for r in andere) or 1
        for m, x in mix.items():
            n_m = zuzug_js * x / tm
            for r in andere:
                w = sum(alle[r].values()) / ta; ab = min(alle[r][m], n_m * w); alle[r][m] -= ab; alle[js][m] += ab
        if raeum:
            ziel = [r for r in ("Restregion Süd", "Restregion Zentrum") if r in reg]
            for m in LD.MIL:
                x = raeum * alle[js][m] / max(1.0, sum(alle[js].values())); alle[js][m] -= x
                for r in ziel: alle[r][m] += x / len(ziel)
    for r, R in reg.items(): _setze(R, alle[r])
    gemeinsamer_staat(s)
    # Ausgewanderte bleiben im Verzeichnis und wählen nicht
    import kern.modell as MM
    if MM.WBET.get("ausland"):
        if not hasattr(s, "ausland0"): s.ausland0 = dict(MM.WBET["ausland"])
        for m in LD.MIL:
            tot = sum(alle[r][m] for r in alle)   # Gaza kommt erst mit dem gemeinsamen Staat dazu
            MM.WBET["ausland"][m] = min(0.9, s.ausland0.get(m, 0.0) + s.ausgewandert_neu[m] / tot)
    neu_sum = {m: sum(alle[r][m] for r in alle) for m in LD.MIL}
    s.melde("Bevölkerung " + ", ".join(f"{m[:5]} {neu_sum[m] / sum(neu_sum.values()) * 100:.1f}" for m in LD.MIL) + f", Abwanderung {weg:.0f}, Tote {tote:.0f}")
