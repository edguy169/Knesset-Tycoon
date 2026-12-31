"""Eigene Partei des Spielers beim Spielstart (Doc Eigene Partei des Spielers, Gründung und Position einer Partei) und Zehut 2015."""
import datetime, sys
from .. import waehler as W, finanzen as FI, politiker as PO, regierung as RG, parteien as PA
A = sys.modules["abgeleitet"]
import kern.modell as MM

ACHSEN = "SNRWF"
TYPEN = {"Programm": 2, "Klientel": 2, "Brücke": 4, "Personen": 4}   # Protest gibt es zur Wahl nicht
CHEF_TYPEN = ("Loyalist", "Karrierist", "Egoist", "Überzeugter", "Volkstribun", "Strippenzieher")
ANTEILE = ("pragmatisch", "prinzipientreu", "kompromisslos")
BEKANNT = (35, 45, 55)   # 441 schwer, mittel, leicht (Idee von Pascal). Ab etwa 65 bricht eine neue Partei bei den Traditionellen so stark ein, dass der Likud schon zur Startwahl abstürzt
VERBOTEN = set("+~|/\\<>\"'\n\t")   # der Kern setzt Listen mit + zusammen, Tolerierer mit ~, Groll mit |

def stufen_vorschlag(position):
    """Vorschlag nach dem Doc. Kernachsen sind die ein bis zwei Achsen am weitesten von der Mitte, Randachse die am nächsten an ihr. Eine
    zweite Kernachse gibt es, wenn sie mindestens drei Viertel so weit weg liegt wie die erste (Vorschlag, S)."""
    reihe = sorted(ACHSEN, key=lambda a: (-abs(float(position[a])), ACHSEN.index(a)))
    st = {a: 2 for a in ACHSEN}; st[reihe[0]] = 3; st[reihe[-1]] = 1
    if abs(float(position[reihe[1]])) >= 0.75 * abs(float(position[reihe[0]])): st[reihe[1]] = 3
    return st

def ziele_vorschlag(felder):
    """Der Spieler wählt, bei der Personenpartei gehört das Milieu des Chefs dazu (451). Ohne Wahl folgen sie dort aus dem Chef (Doc Parteitypen)."""
    ch = felder.get("chef") or {}
    if felder.get("ziele"): return list(felder["ziele"])
    if felder.get("typ") == "Personen" and ch.get("milieu") in W.MIL and ch.get("anteil") in ANTEILE:
        return list(PO.ziele_aus_chef(dict(milieu=ch["milieu"], anteil=ch["anteil"], pos={a: float(felder["position"][a]) for a in ACHSEN})))
    return list(felder.get("ziele") or [])

# Namen vom Start, einmal beim Laden gemerkt. Geprüft wird vor dem neuen Spiel, da stehen noch die Parteien des vorigen in den Listen
_BELEGT = set(W.PARTEIEN) | set(W._START_LISTEN) | set(RG._V.F) | set(A.POS)
def pruefen(felder, vergeben=()):
    """Grund, warum die Gründung so nicht geht, sonst None."""
    f = felder or {}; name = str(f.get("name") or "").strip(); ch = f.get("chef") or {}; pos = f.get("position") or {}
    if not 2 <= len(name) <= 40 or set(name) & VERBOTEN or name.startswith("Partei "): return "name_ungueltig"
    belegt = _BELEGT | set(vergeben)
    if name.lower() in {str(x).lower() for x in belegt}: return "name_vergeben"
    try:
        if any(not -100 <= float(pos[a]) <= 100 for a in ACHSEN): return "position_ungueltig"
    except (KeyError, TypeError, ValueError): return "position_ungueltig"
    if f.get("typ") not in TYPEN: return "typ_ungueltig"
    st = f.get("stufen")
    if st is not None:
        if set(st) != set(ACHSEN) or any(v not in (1, 2, 3) for v in st.values()): return "stufen_ungueltig"
        if not 1 <= sum(v == 3 for v in st.values()) <= 2: return "stufen_kernachsen"
    cn = str(ch.get("name") or "").strip()
    if not 2 <= len(cn) <= 40 or set(cn) & VERBOTEN: return "chef_name_ungueltig"
    if ch.get("milieu") not in W.MIL: return "chef_milieu"
    if ch.get("anteil") not in ANTEILE: return "chef_anteil"
    if ch.get("heimat") not in W.M.D["regionen"]: return "chef_heimat"
    if ch.get("typ") not in CHEF_TYPEN: return "chef_typ"
    if not isinstance(ch.get("alter"), int) or not 30 <= ch["alter"] <= 70: return "chef_alter"
    if ch.get("bekanntheit") not in BEKANNT: return "chef_bekanntheit"
    z = ziele_vorschlag(f)
    if any(m not in W.MIL for m in z) or len(set(z)) != len(z): return "ziele_ungueltig"
    if not 1 <= len(z) <= TYPEN[f["typ"]]: return "ziele_anzahl"
    if f.get("haupt") and f["haupt"] not in z: return "haupt_ungueltig"
    if f["typ"] == "Personen":
        from ..parteien import ziele_grund; return ziele_grund("Personen", z, None, ch.get("milieu"))
    if f["typ"] == "Brücke":
        from ..parteien import bruecke; return bruecke(z, lambda a, b: A.REL[a].get(b, 0))
    return None

def _aufnehmen(s, name):
    """Neue Liste vor der Startwahl. Die übrigen Listen von 2015 stehen fest, sie tritt allein an (Doc Start im Januar 2015)."""
    s.listen = getattr(s, "listen", None) or {L: list(ps) for L, ps in W._START_LISTEN.items()}
    s.listen[name] = [name]; W.setze_listen(s.listen)

def gruenden(s, felder):
    """Legt die Partei an und gibt ihren internen Namen zurück. Vorher pruefen aufrufen."""
    f = felder; name = str(f["name"]).strip(); ch = f["chef"]; typ = f["typ"]
    pos = {a: float(f["position"][a]) for a in ACHSEN}; ziel = ziele_vorschlag(f); st = dict(f.get("stufen") or stufen_vorschlag(pos))
    cn = str(ch["name"]).strip()
    if PO.person(s, cn): cn = f"{cn} ({name})"   # Groll und Zusagen laufen über den Namen
    p = dict(name=cn, partei=name, posten="Chef", milieu=ch["milieu"], heimat=ch["heimat"], jahrgang=s.datum.year - ch["alter"], typ=ch["typ"],
             anteil=ch["anteil"], nachtragend=ch.get("nachtragend") if ch.get("nachtragend") in ("versöhnlich", "normal", "nachtragend") else "normal",
             bek=int(ch["bekanntheit"]), bel=50, pos=dict(pos), status="aktiv", amt=None, chef=True, max_bek=int(ch["bekanntheit"]),
             groll_partei={}, groll_person={}, fraktion=name, lebenslauf=[], herkunft="Spieler", gebunden=None, rueckhalt_plus=0.0)
    p["ruhe"] = float(p["bel"]); p["abnutzung"] = 0.0
    if ch.get("aussehen"): p["aussehen"] = dict(ch["aussehen"])
    # keine Bindung, der Neuheitsbonus gilt wie bei jeder neuen Partei mit bekannter Spitze (Doc Neue und ähnliche Parteien)
    W.neue_partei(name, pos, ziel, asc=W.neuheitsbonus(p["bek"], p["bel"], p["name"]), klientel=typ == "Klientel")
    if f.get("haupt") in ziel and typ != "Personen": MM.HAUPTZIEL[name] = f["haupt"]
    MM.KANDIDATEN[name] = (p["name"], p["bek"], p["bel"], p["milieu"])
    kurz = {"pragmatisch": "prag", "prinzipientreu": "prinz", "kompromisslos": "kompr"}[p["anteil"]]
    mix = {m: (1.0 / len(ziel) if m in ziel else 0.0) for m in A.MIL}
    RG.neue_fraktion(name, name, name, pos, st, typ, ziel, {"name": p["name"], "typ": p["typ"], "anteil": p["anteil"], "nachtragend": p["nachtragend"]}, mix)
    PO.FRAKTION_DER_PARTEI[name] = name; s.politiker.append(p)
    k = FI._konto(name, s); k["mitglieder"] = {p["milieu"]: 100.0}; k["konto"] = 10.0 * s.fin_einheit; k["zentrale"] = 1; k["neu"] = True
    s.__dict__.setdefault("eigene_parteien", {})[name] = {"farbe": f.get("farbe"), "logo": f.get("logo"), "kurzname": f.get("kurzname"), "chef_anteil": kurz}
    PO.milieu_vertreten(s); _aufnehmen(s, name)
    # 454 (Pascal, 26. Dezember 2026) gegründet Ende November 2014, ein paar Wochen vor den Verhandlungen über die Listen
    s.chronik.append(((s.datum - datetime.timedelta(weeks=6)).isoformat(), f"{p['name']} gründet {name}"))
    return name

def zehut(s):
    """Zehut tritt 2015 nur an, wenn ein Spieler sie führt, und dann allein."""
    from .. import spiel
    spiel._zehut(s); _aufnehmen(s, "Zehut")
    # Ausgabengrenze wie eine Partei ohne Sitze, 10 Einheiten Startgeld (Doc Startkonto 2015, Tabelle Spielerpartei neu)
    k = FI._konto("Zehut", s); k["konto"] = max(k["konto"], 10.0 * s.fin_einheit)
