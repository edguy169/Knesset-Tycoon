"""Rote Linien und Kipppunkte (Zustandsdaten 2015). Konzept v331.
Stärke 1 bewegt 5 Punkte, 2 um 15, 3 um 30. Der Reiz halbiert sich in einem Jahr, solange der Auslöser besteht, bleibt die Hälfte als Dauerreiz.
Bei Bedrohungen verschärft eine positive Zahl, bei Beziehungen senkt sie den Wert. „Je nach Regierung“ (USA): (Demokraten, Republikaner) (S)."""
import datetime
from . import land as LD

def _opt(s, g):
    A = LD.A
    if g not in A.G or not A.G[g]["achsen"]: return None
    return next(iter(A.G[g]["achsen"].values()))["start"]

GEGNER = ("Hamas", "Hisbollah", "Iran", "Judäa und Samaria")
PARTNER = ("USA", "EU", "Russland", "Golfstaaten", "Ägypten und Jordanien", "Autonomiebehörde")
# Auslöser: Bedingung über den Stand der Gesetze, Stärken je Einheit
AUSLOESER = {
    # v338 (Lücke 78) Angriff auf das Atomprogramm oder Kommandeure des Iran
    "Einsatz gegen den Iran": (lambda s: bool(LD.gegen(s, "Iran")),
                  {"Hamas": 1, "Hisbollah": 2, "USA": (2, -1), "EU": 1, "Russland": 2, "Golfstaaten": 1, "Ägypten und Jordanien": 1}),
    "Annexion": (lambda s: (_opt(s, "Zukunft von Judäa und Samaria") or 0) >= 4,
                 {"Hamas": 2, "Hisbollah": 1, "Iran": 1, "Judäa und Samaria": 3, "USA": (3, 1), "EU": 3, "Russland": 1, "Golfstaaten": 3,
                  "Ägypten und Jordanien": 3, "Autonomiebehörde": 3}),
    "Siedlungsausbau": (lambda s: _opt(s, "Außenposten") == 2 or LD.verhaeltnis(s, "Baubudget für Gemeinden in Judäa und Samaria") >= 1.5
                        or _opt(s, "Abzugsgesetz von 2005") == 1,   # v338 (Lücke 189) Nord-Samaria aufgehoben wie Siedlungsausbau
                 {"Judäa und Samaria": 2, "USA": (2, 1), "EU": 2, "Golfstaaten": 1, "Ägypten und Jordanien": 1, "Autonomiebehörde": 1}),
    "Tempelberg": (lambda s: _opt(s, "Jüdisches Gebet auf dem Tempelberg") == 0,
                 {"Hamas": 3, "Hisbollah": 1, "Iran": 1, "Judäa und Samaria": 3, "USA": 1, "EU": 1, "Golfstaaten": 2,
                  "Ägypten und Jordanien": 3, "Autonomiebehörde": 1}),
    "Gelder einbehalten": (lambda s: (_opt(s, "Gelder der Autonomiebehörde") or 0) == 2,
                 {"Judäa und Samaria": 1, "USA": 1, "EU": 1, "Autonomiebehörde": 2}),
    "Gesetze gegen arabische Bürger": (lambda s: _opt(s, "Nationalstaatsgesetz") == 0 or _opt(s, "Befugnisse von Polizei und Sicherheitsdienst") == 2
                 or _opt(s, "Familienzusammenführung und Staatsbürgerschaft") == 2,   # v338 (Lücke 189) Entzug mit Ausweisung
                 {"USA": 1, "EU": 1}),
    "Medienaufsicht": (lambda s: _opt(s, "Staatliche Aufsicht über öffentliche Medien") == 0, {"EU": 1}),   # v338 (Lücke 189) EU schwach
    "Konversion und Enkelklausel": (lambda s: _opt(s, "Konversion") == 3 or LD.opt_name(s, "Rückkehrgesetz") == "ohne Enkelklausel", {"USA": 1}),
    "Friedensverhandlungen": (lambda s: _opt(s, "Friedensverhandlungen mit der Autonomiebehörde") == 0,
                 {"Hamas": 1, "Judäa und Samaria": -2, "USA": -2, "EU": -3, "Russland": -1, "Golfstaaten": -2,
                  "Ägypten und Jordanien": -2, "Autonomiebehörde": -2}),
    "Atomabkommen bekämpfen": (lambda s: _opt(s, "Haltung zum Atomabkommen") == 0 and s.status["atomabkommen"], {"USA": (2, 1), "EU": 1}),
    "Ausgleich verhandeln": (lambda s: _opt(s, "Haltung zum Atomabkommen") == 1 and s.status["atomabkommen"], {"USA": -1}),
    # v338 (Lücke 222) Atomwaffensperrvertrag ja ist Dauerwirkung, entspannt EU sowie Ägypten und Jordanien je −1, solange er gilt
    "Atomwaffensperrvertrag": (lambda s: LD.opt_name(s, "Beitritt zum Atomwaffensperrvertrag") == "ja", {"EU": -1, "Ägypten und Jordanien": -1}),
    "freiwillige Ausreise": (lambda s: _opt(s, "Ausreise der Palästinenser") == 1,
                 {"Hamas": 1, "Judäa und Samaria": 1, "USA": (2, -1), "EU": 2, "Russland": 1, "Golfstaaten": 2, "Ägypten und Jordanien": 3, "Autonomiebehörde": 2}),
    "erzwungene Umsiedlung": (lambda s: _opt(s, "Ausreise der Palästinenser") == 2,
                 {"Hamas": 3, "Hisbollah": 2, "Iran": 2, "Judäa und Samaria": 3, "USA": (3, 1), "EU": 3, "Russland": 2, "Golfstaaten": 3,
                  "Ägypten und Jordanien": 3, "Autonomiebehörde": 3}),
    "Rückkehr nach Gaza": (lambda s: _opt(s, "Abzugsgesetz von 2005") == 2,
                 {"Hamas": 3, "Judäa und Samaria": 1, "USA": (2, 1), "EU": 2, "Russland": 1, "Golfstaaten": 2, "Ägypten und Jordanien": 2, "Autonomiebehörde": 1}),
    "gemeinsamer Staat": (lambda s: _opt(s, "gemeinsamer Staat mit gleicher Staatsbürgerschaft") == 0,
                 {"Hamas": 1, "Judäa und Samaria": -2, "USA": (1, 2)}),
    "Abriegelung vollständig": (lambda s: _opt(s, "Abriegelung von Gaza") == 2,
                 {"Hamas": 1, "Judäa und Samaria": 1, "USA": (2, 1), "EU": 2, "Russland": 1, "Golfstaaten": 2, "Ägypten und Jordanien": 3, "Autonomiebehörde": 1}),
    "Todesstrafe": (lambda s: _opt(s, "Todesstrafe") == 2, {"USA": (1, 0), "EU": 2}),
    "Einsatz in Gaza": (lambda s: bool(LD.gegen(s, "Hamas")),
                 {"Hisbollah": 2, "Iran": 1, "Judäa und Samaria": 2, "USA": 1, "EU": 2, "Russland": 1, "Golfstaaten": 2, "Ägypten und Jordanien": 2, "Autonomiebehörde": 1}),
    "Einsatz im Libanon": (lambda s: bool(LD.gegen(s, "Hisbollah")),
                 {"Hamas": 1, "Iran": 2, "USA": 1, "EU": 1, "Russland": 2, "Ägypten und Jordanien": 1}),
}
PUNKTE = {1: 5, 2: 15, 3: 30}

def _staerke(s, wert):
    if isinstance(wert, tuple): wert = wert[0] if s.status["washington"] == "Demokraten" else wert[1]
    if wert == 0: return 0.0
    return PUNKTE[abs(wert)] * (1 if wert > 0 else -1)

EINSATZ_KEY = {"Iran": "Einsatz gegen den Iran", "Hamas": "Einsatz in Gaza", "Hisbollah": "Einsatz im Libanon"}

def einmal_begrenzt(s, ziel):
    """v338 (Lücke 210) ein aufgeflogener verdeckter Einsatz zählt wie ein begrenzter, die roten Linien des Ziels einmal mit der
    Regel für begrenzte Einsätze (eine Stärke schwächer, halb so stark)."""
    k = EINSATZ_KEY.get(ziel)
    if not k or k not in AUSLOESER: return
    for e, w in AUSLOESER[k][1].items():
        if isinstance(w, tuple): w = w[0] if s.status["washington"] == "Demokraten" else w[1]
        if w: w = (abs(w) - 1) * (1 if w > 0 else -1)
        p = _staerke(s, w)
        if not p: continue
        p *= 0.5
        if e in GEGNER: LD.reiz_bedrohung(s, e, p, rot=True, ausloeser=k)
        else: s.beziehung[e]["reize"].append([-p, False, k])

def neu(s):
    s.rot_aktiv = {}        # Auslöser -> Datum, seit wann er besteht
    s.kipp = {"pa_aus": False, "eu_aussetzung": False, "golf_abkommen": False, "aj_eingefroren": False}

FRONT = {"Einsatz gegen den Iran": "Iran", "Einsatz in Gaza": "Hamas", "Einsatz im Libanon": "Hisbollah"}   # 57
def woche(s):
    for k, (bed, wirk) in AUSLOESER.items():
        an = bool(bed(s))
        if an and k not in s.rot_aktiv:
            s.rot_aktiv[k] = s.datum
            # Sammlung: bei einem Einsatz mit Anlass zählen die Reize der Partner mal (1 minus Anlass durch 150)
            fak = 1.0; klein = False
            E_ = LD.gegen(s, FRONT.get(k)) if k in FRONT else None
            if E_:
                fak = max(0.0, 1 - LD.anlass(s, E_["ziel"]) / 150)
                klein = E_["umfang"] == "begrenzt"     # (Ü) begrenzte Einsätze eine Stärke schwächer
            for e, w in wirk.items():
                if isinstance(w, tuple): w = w[0] if s.status["washington"] == "Demokraten" else w[1]
                if klein and w: w = (abs(w) - 1) * (1 if w > 0 else -1)
                p = _staerke(s, w)
                if not p: continue
                if klein: p *= 0.5                       # v332: begrenzte Einsätze zusätzlich halb so stark (S)
                if e in GEGNER: LD.reiz_bedrohung(s, e, p, rot=True, ausloeser=k)   # v338 (Befund 98) Auslöser für das Nicht-Stapeln
                else: s.beziehung[e]["reize"].append([-p * (fak if e in PARTNER else 1.0), False, k])
            s.melde(f"Rote Linie: {k}")
            # v338 (Befund 100) rote Linien der palästinensischen Seite radikalisieren die arabischen Bürger mit derselben Stärke
            if not k.startswith("Einsatz"):
                pal = [_staerke(s, (w[0] if s.status["washington"] == "Demokraten" else w[1]) if isinstance(w, tuple) else w)
                       for e, w in wirk.items() if e in ("Judäa und Samaria", "Autonomiebehörde", "Hamas")]
                pal = [x for x in pal if x and x > 0]
                if pal: LD.stimmung_arab(s, max(pal))
            if k == "erzwungene Umsiedlung":   # v338 (Lücke 78) Ägypten und Jordanien fallen sofort unter 20
                b = s.beziehung["Ägypten und Jordanien"]; b["grund"] = min(b["grund"], 19.0); b["reize"] = [r for r in b["reize"] if r[0] < 0]
        elif an and k in FRONT and (E_ := LD.gegen(s, FRONT[k])) and E_["umfang"] in ("groß", "Kontrolle"):
            # v338 (Lücke 180) bei einem großen Einsatz setzen die Partner Woche für Woche Reize, mal (1 minus Anlass durch 150),
            # je Woche ein Zehntel der Stärke beim Beginn (S)
            fak = max(0.0, 1 - LD.anlass(s, E_["ziel"]) / 150)
            for e, w in wirk.items():
                if e in GEGNER or e not in PARTNER: continue
                if isinstance(w, tuple): w = w[0] if s.status["washington"] == "Demokraten" else w[1]
                p = _staerke(s, w)
                if p: s.beziehung[e]["reize"].append([-0.1 * p * fak])
        elif not an and k in s.rot_aktiv:
            del s.rot_aktiv[k]
    # Dauerreiz: solange der Auslöser besteht, bleibt die Hälfte (Ü: als Abzug vom Grundwert der Woche, nicht kumuliert)
    s.dauerreiz = {}
    for k in s.rot_aktiv:
        if k.startswith("Einsatz"): continue
        for e, w in AUSLOESER[k][1].items():
            s.dauerreiz[e] = s.dauerreiz.get(e, 0.0) + _staerke(s, w) / 2
    kipppunkte(s)
    # v338 (Lücke 190) solange die Zusammenarbeit ruht, +20 Bedrohung aus Judäa und Samaria als Dauerreiz
    if s.kipp.get("pa_aus"): s.dauerreiz["Judäa und Samaria"] = s.dauerreiz.get("Judäa und Samaria", 0.0) + 20

def kipppunkte(s):
    K = s.kipp
    pa = LD.beziehung(s, "Autonomiebehörde")
    if not K["pa_aus"] and pa < 30:
        K["pa_aus"] = True; s.melde("Die Autonomiebehörde beendet die Sicherheitszusammenarbeit")
    elif K["pa_aus"] and pa > 40:
        K["pa_aus"] = False; s.melde("Die Sicherheitszusammenarbeit läuft wieder an")
    eu = LD.beziehung(s, "EU")
    if not K["eu_aussetzung"] and eu < 10:
        K["eu_aussetzung"] = True; s.melde("Die EU setzt die Handelsvorteile aus dem Assoziierungsabkommen aus")
    elif K["eu_aussetzung"] and eu >= 20: K["eu_aussetzung"] = False
    s.land["eu_abzug"] = 0.1 if K["eu_aussetzung"] else 0.0
    aj = LD.beziehung(s, "Ägypten und Jordanien")
    if not K["aj_eingefroren"] and aj < 20: K["aj_eingefroren"] = True; s.melde("Ägypten und Jordanien frieren den Frieden ein")
    elif K["aj_eingefroren"] and aj >= 30: K["aj_eingefroren"] = False
    # v338 (Lücke 78) unter 10 Truppen an den Grenzen, die Sicherheitslage im Süden, Norden und in Judäa und Samaria steigt
    if aj < 10 and hasattr(s, "lage_reize"):
        if not K.get("aj_truppen"): K["aj_truppen"] = True; s.melde("Ägypten und Jordanien ziehen Truppen an den Grenzen zusammen")
        for r in ("Restregion Süd", "Be'er Scheva", "Restregion Nord", "Westjordanland"):
            if r in s.lage_reize: s.lage_reize[r].append([2.0])
    elif K.get("aj_truppen") and aj >= 15: K["aj_truppen"] = False
    # bei 0 mit erzwungener Umsiedlung oder Annexion von ganz Judäa und Samaria wird der Friedensvertrag gekündigt, Krieg selten möglich
    ausl = "erzwungene Umsiedlung" in s.rot_aktiv or (_opt(s, "Zukunft von Judäa und Samaria") or 0) >= 5
    if aj <= 0 and ausl and not K.get("frieden_gekuendigt"):
        K["frieden_gekuendigt"] = True; s.melde("Ägypten und Jordanien kündigen den Friedensvertrag, die Gaslieferungen enden")
    elif K.get("frieden_gekuendigt") and aj > 30:   # v338 (Lücke 170) der Vertrag lebt erst über 30 wieder auf
        K["frieden_gekuendigt"] = False; s.melde("Ägypten und Jordanien setzen den Friedensvertrag wieder in Kraft")
    if K.get("frieden_gekuendigt") and not s.status.get("krieg_aj") and aj <= 0 and ausl and s.zufall.random() < 1 - 0.9 ** (1 / 52):   # solange Wert und Auslöser bestehen
        # v338 (Abweichung 78) Ägypten und Jordanien kommen als Ziel ins Einsatzfenster, begrenzt oder groß, mit eigener Bedrohung
        # (S Grundwert 70) und Verlusten in der Größenordnung von 1973
        s.melde("Krieg mit Ägypten und Jordanien"); s.status["krieg_aj"] = True
        s.bedrohung.setdefault("Ägypten und Jordanien", {"basis": 70.0, "reize": []})
        LD._anschlag_aerger(s, 60, "Ägypten und Jordanien")
    if s.status.get("krieg_aj") and not K.get("frieden_gekuendigt"):
        s.status["krieg_aj"] = False; s.melde("Der Krieg mit Ägypten und Jordanien endet mit dem Friedensvertrag")
    if not K["golf_abkommen"] and LD.beziehung(s, "Golfstaaten") > 60 and "Annexion" not in s.rot_aktiv \
            and not (s.sperre.get("golf") and s.datum < s.sperre["golf"]):
        # v338 (Lücke 212) Ereignis mit Entscheidung des Ministerpräsidenten. Ü er nimmt an, außer seine Partei zielt auf die
        # arabischen Bürger (dann ein Jahr später neu). Wirkung (S, Doc nennt keine, Widerspruch vorgelegt) Grundwert der
        # Golfstaaten +15 und Handel über Wachstum +0,1 Punkte
        koal = s.regierung.get("koalition") or ()
        kopf = LD._V.HAUPT.get(koal[0]) if koal else None
        if kopf and "Arabische Bürger" in (LD.A.ZIEL.get(kopf) or []):
            s.sperre["golf"] = s.datum + datetime.timedelta(days=365); s.melde("Die Regierung lehnt ein Normalisierungsabkommen mit den Golfstaaten ab")
        else:
            K["golf_abkommen"] = True; s.beziehung["Golfstaaten"]["grund"] += 15; s.melde("Normalisierungsabkommen mit Golfstaaten")


def un_rede(s):
    """v338 (Lücke 78) Rede vor der UN-Vollversammlung als fester Termin jedes Jahr Ende September. Ein Ministerpräsident mit harter
    Linie bei Sicherheit (ab 40, S) hält eine scharfe Rede, rote Linie bei USA und EU mit Stärke 1."""
    koal = s.regierung.get("koalition") or ()
    if not koal: return
    from . import spieler as SP
    mp = SP.fuehrt(koal[0])
    if mp:   # 90 der Spieler entscheidet selbst, ohne Antwort nach der Haltung seines Chefs
        SP.frage_spaeter(s, mp, "unrede", "Verteidigung", {"jahr": s.datum.year}, ["scharf", "gemaessigt", "nicht"], standard="scharf" if _ton_scharf(s, koal) else "gemaessigt", wochen=1, schluessel="unrede")
        return
    un_rede_halten(s, _ton_scharf(s, koal))

def _ton_scharf(s, koal):
    """90. Es zählt die eigene Haltung des Ministerpräsidenten, ohne ihn die Parteilinie."""
    from . import politiker as PO
    ch = PO.chef(s, LD._V.HAUPT[koal[0]])
    return ((ch.get("pos") or {}).get("S") if ch else None or LD.A.POS[LD._V.HAUPT[koal[0]]]["S"]) >= 40

def un_rede_halten(s, scharf):
    # v338 (Abweichung 78) der Ton wirkt auch zuhause über die Achse Sicherheit. Scharf hebt die Zustimmung bei Milieus mit harter
    # Linie (Mitte der Spanne ab 40, S) und kostet bei denen mit weicher (unter −10, S), gemäßigt wirkt umgekehrt und hebt die
    # Beziehung zu USA und EU. Stärke zuhause 5 (S), wie eine kleine gute Tat
    for e in ("USA", "EU"): s.beziehung[e]["reize"].append([(-1 if scharf else 1) * _staerke(s, 1)])
    for m in LD.W.MIL:
        lo, hi = LD.W.M.D["spannen"][m]["S"][:2]; mitte = (lo + hi) / 2
        if mitte >= 40: (LD.freude if scharf else LD.aerger)(s, m, 5)
        elif mitte < -10: (LD.aerger if scharf else LD.freude)(s, m, 5)
    from . import ansehen; ansehen.un(s, "scharf" if scharf else "gemaessigt")   # 69
    s.melde(("Scharfe" if scharf else "Gemäßigte") + " Rede des Ministerpräsidenten vor der UN")


# ---- Kosten roter Linien vor der Entscheidung (Doc Kerninteressen, Zeile Computer: Kosten sind auch Reize über rote Linien) ----
ROT_GESETZE = {"Zukunft von Judäa und Samaria", "Außenposten", "Baubudget für Gemeinden in Judäa und Samaria", "Abzugsgesetz von 2005",
               "Jüdisches Gebet auf dem Tempelberg", "Gelder der Autonomiebehörde", "Nationalstaatsgesetz",
               "Befugnisse von Polizei und Sicherheitsdienst", "Familienzusammenführung und Staatsbürgerschaft",
               "Staatliche Aufsicht über öffentliche Medien", "Konversion", "Rückkehrgesetz", "Ausreise der Palästinenser",
               "Abriegelung von Gaza", "Todesstrafe"}

def kosten(s, g, d):
    """Kosten eines Schritts d beim Gesetz g über rote Linien, auf der Skala des Gewichts eines Gesetzes (Kernachse voll etwa 1,5
    bis 2,4). Löst der Schritt eine rote Linie neu aus, zählt ihr stärkster verschärfender Reiz, Punkte durch 10 (S), also 3 bei
    Stärke 3, 1,5 bei Stärke 2 und 0,5 bei Stärke 1. Einsätze zählen hier nicht, sie haben ihre eigene Entscheidung."""
    A = LD.A
    if g not in ROT_GESETZE or g not in A.G or not A.G[g]["achsen"] or s is None or not hasattr(s, "status"): return 0.0
    ax = A.G[g]["achsen"]
    key = (g, d, tuple((e["start"], e.get("n", 0)) for e in ax.values()), s.status.get("washington"), s.datum)
    c = s.__dict__.setdefault("_rot_kosten", {})
    if key in c: return c[key]
    if len(c) > 400: c.clear()
    from . import gesetze as GZ
    lin = [k for k in AUSLOESER if not k.startswith("Einsatz")]
    def an():
        out = set()
        for k in lin:
            try:
                if AUSLOESER[k][0](s): out.add(k)
            except Exception: pass
        return out
    vor = an(); alt = {a: (e["start"], e.get("n"), e.get("start0")) for a, e in ax.items()}
    try:
        for a, e in ax.items():
            if e["betrag"]:
                e.setdefault("start0", e["start"]); e["start"] = GZ.betrag_nach(g, a, e, d); e["n"] = e.get("n", 0) + d
            else: e["start"] = max(0, min(len(e["opts"]) - 1, e["start"] + d))
        nach = an()
    finally:
        for a, e in ax.items():
            st, n, s0 = alt[a]; e["start"] = st
            for kk, v in (("n", n), ("start0", s0)):
                if v is None: e.pop(kk, None)
                else: e[kk] = v
    k_ = 0.0
    for k in nach - vor:
        k_ = max([k_] + [_staerke(s, w) for w in AUSLOESER[k][1].values()])
    c[key] = k_ / 10.0
    return c[key]
