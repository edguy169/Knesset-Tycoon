"""Hebräische Parteinamen in lateinischer Schrift, Würfel und kleiner Übersetzer für das Gründungsfenster. Arbeitet ohne Netz mit einem Wörterbuch.
Regeln der Sprache. Das Adjektiv steht hinter dem Nomen und richtet sich nach ihm, mit Artikel (Ha) bekommen ihn beide. „Bewegung der Hoffnung“ ist eine
Verbindung, das erste Wort steht dann in seiner Verbindungsform (Tnua wird Tnuat), den Artikel trägt nur das zweite."""
import random, re
# deutsch (mehrere Wörter mit |), englisch, hebräisch, Geschlecht (m, f, mp, fp), Verbindungsform, deutsch im Genitiv für die Bedeutung
_N = """partei|party|Miflaga|f|Mifleget|der Partei
bewegung|movement|Tnua|f|Tnuat|der Bewegung
bund|bündnis|allianz|alliance|covenant|Brit|f|Brit|des Bundes
front|front|Chazit|f|Chazit|der Front
liste|list|Reshima|f|Reshimat|der Liste
union|vereinigung|union|Ichud|m|Ichud|der Union
einheit|unity|Achdut|f|Achdut|der Einheit
lager|camp|Machane|m|Machane|des Lagers
block|bloc|Gush|m|Gush|des Blocks
weg|way|path|Derech|f|Derech|des Weges
haus|heim|house|home|Bayit|m|Beit|des Hauses
stimme|voice|Kol|m|Kol|der Stimme
kraft|force|strength|Koach|m|Koach|der Kraft
macht|power|Otzma|f|Otzmat|der Macht
mitte|zentrum|centre|center|Merkaz|m|Merkaz|der Mitte
linke|left|Smol|m|Smol|der Linken
rechte|right|Yamin|m|Yemin|der Rechten
zukunft|future|Atid|m|Atid|der Zukunft
hoffnung|hope|Tikva|f|Tikvat|der Hoffnung
frieden|friede|peace|Shalom|m|Shlom|des Friedens
sicherheit|security|Bitachon|m|Bitchon|der Sicherheit
freiheit|freedom|liberty|Cherut|f|Cherut|der Freiheit
gerechtigkeit|justice|Tzedek|m|Tzedek|der Gerechtigkeit
gleichheit|equality|Shivyon|m|Shivyon|der Gleichheit
volk|people|Am|m|Am|des Volkes
land|land|country|Eretz|f|Eretz|des Landes
staat|state|Medina|f|Medinat|des Staates
nation|nation|Uma|f|Umat|der Nation
heimat|homeland|Moledet|f|Moledet|der Heimat
bürger|citizens|Ezrachim|mp|Ezrachei|der Bürger
arbeiter|workers|Poalim|mp|Poalei|der Arbeiter
arbeit|labour|labor|work|Avoda|f|Avodat|der Arbeit
familie|family|Mishpacha|f|Mishpachat|der Familie
kinder|children|Yeladim|mp|Yaldei|der Kinder
jugend|youth|Noar|m|Noar|der Jugend
frauen|women|Nashim|fp|Neshot|der Frauen
wandel|veränderung|change|Shinui|m|Shinui|des Wandels
wende|turn|Mifne|m|Mifne|der Wende
anfang|start|Hatchala|f|Hatchalat|des Anfangs
beginn|beginning|Reshit|f|Reshit|des Beginns
licht|light|Or|m|Or|des Lichts
sonne|sun|Shemesh|f|Shemesh|der Sonne
stern|star|Kochav|m|Kochav|des Sterns
löwe|lion|Arye|m|Arye|des Löwen
adler|eagle|Nesher|m|Nesher|des Adlers
baum|tree|Etz|m|Etz|des Baumes
wurzeln|roots|Shorashim|mp|Shorshei|der Wurzeln
quelle|spring|Maayan|m|Maayan|der Quelle
brücke|bridge|Gesher|m|Gesher|der Brücke
tor|gate|Shaar|m|Shaar|des Tores
turm|tower|Migdal|m|Migdal|des Turmes
schild|shield|Magen|m|Magen|des Schildes
schwert|sword|Cherev|f|Cherev|des Schwertes
feuer|fire|Esh|f|Esh|des Feuers
geist|wind|spirit|Ruach|f|Ruach|des Geistes
meer|sea|Yam|m|Yam|des Meeres
berg|mountain|Har|m|Har|des Berges
tal|valley|Emek|m|Emek|des Tales
wüste|desert|Midbar|m|Midbar|der Wüste
stadt|city|Ir|f|Ir|der Stadt
dorf|village|Kfar|m|Kfar|des Dorfes
bauern|farmers|Chaklaim|mp|Chaklaei|der Bauern
zionismus|zionism|Tzionut|f|Tzionut|des Zionismus
judentum|judaism|Yahadut|f|Yahadut|des Judentums
glaube|glauben|faith|Emuna|f|Emunat|des Glaubens
tora|torah|Tora|f|Torat|der Tora
tradition|tradition|Masoret|f|Masoret|der Tradition
erbe|heritage|Moreshet|f|Moreshet|des Erbes
gesetz|recht|law|Chok|m|Chok|des Gesetzes
demokratie|democracy|Demokratya|f|Demokratyat|der Demokratie
verantwortung|responsibility|Achrayut|f|Achrayut|der Verantwortung
würde|ehre|dignity|honour|honor|Kavod|m|Kvod|der Würde
stolz|pride|Gaava|f|Gaavat|des Stolzes
mut|courage|Ometz|m|Ometz|des Mutes
wahrheit|truth|Emet|f|Emet|der Wahrheit
vernunft|reason|Tvuna|f|Tvunat|der Vernunft
wissen|knowledge|Daat|f|Daat|des Wissens
bildung|education|Chinuch|m|Chinuch|der Bildung
gesundheit|health|Briut|f|Briut|der Gesundheit
wirtschaft|economy|Kalkala|f|Kalkalat|der Wirtschaft
wohlfahrt|welfare|Revacha|f|Revachat|der Wohlfahrt
fortschritt|progress|Kidma|f|Kidmat|des Fortschritts
reform|reform|Reforma|f|Reformat|der Reform
erneuerung|renewal|Hitchadshut|f|Hitchadshut|der Erneuerung
revolution|revolution|Mahapecha|f|Mahapechat|der Revolution
natur|nature|Teva|m|Teva|der Natur
umwelt|environment|Sviva|f|Svivat|der Umwelt
erde|boden|soil|earth|Adama|f|Admat|der Erde
herz|heart|Lev|m|Lev|des Herzens
hand|hand|Yad|f|Yad|der Hand
traum|dream|Chalom|m|Chalom|des Traumes
vision|vision|Chazon|m|Chazon|der Vision
ziel|goal|Matara|f|Matarat|des Zieles
gemeinschaft|gemeinde|community|Kehila|f|Kehilat|der Gemeinschaft
gesellschaft|society|Chevra|f|Chevrat|der Gesellschaft
generation|generation|Dor|m|Dor|der Generation
mehrheit|majority|Rov|m|Rov|der Mehrheit
rentner|pensioners|Gimlaim|mp|Gimlaei|der Rentner
einwanderer|immigrants|Olim|mp|Olei|der Einwanderer
siedler|settlers|Mityashvim|mp|Mityashvei|der Siedler
osten|east|Mizrach|m|Mizrach|des Ostens
norden|north|Tzafon|m|Tzfon|des Nordens
süden|south|Darom|m|Drom|des Südens
westen|west|Maarav|m|Maarav|des Westens
krone|crown|Keter|m|Keter|der Krone
zelt|tent|Ohel|m|Ohel|des Zeltes
wächter|guardians|Shomrim|mp|Shomrei|der Wächter
pioniere|pioneers|Chalutzim|mp|Chalutzei|der Pioniere
freunde|friends|Chaverim|mp|Chavrei|der Freunde
alternative|alternative|Alternativa|f|Alternativat|der Alternative
initiative|initiative|Yozma|f|Yozmat|der Initiative
ordnung|order|Seder|m|Seder|der Ordnung
souveränität|sovereignty|Ribonut|f|Ribonut|der Souveränität
unabhängigkeit|independence|Atzmaut|f|Atzmaut|der Unabhängigkeit"""
_EIGEN = {"israel": "Yisrael", "israels": "Yisrael", "jerusalem": "Yerushalayim", "jerusalems": "Yerushalayim", "zion": "Tzion", "zions": "Tzion", "negev": "HaNegev", "galiläa": "HaGalil", "galiläas": "HaGalil", "galilee": "HaGalil", "golan": "HaGolan", "haifa": "Haifa", "tel aviv": "Tel Aviv"}
# deutsch, englisch, m, f, mp, fp
_A = """neu|new|Chadash|Chadasha|Chadashim|Chadashot
stark|strong|Chazak|Chazaka|Chazakim|Chazakot
frei|free|Chofshi|Chofshit|Chofshiyim|Chofshiyot
jüdisch|jewish|Yehudi|Yehudit|Yehudim|Yehudiyot
israelisch|israeli|Yisraeli|Yisraelit|Yisraelim|Yisraeliyot
national|national|Leumi|Leumit|Leumiyim|Leumiyot
sozial|social|Chevrati|Chevratit|Chevratiyim|Chevratiyot
demokratisch|democratic|Demokrati|Demokratit|Demokratiyim|Demokratiyot
liberal|liberal|Liberali|Liberalit|Liberaliyim|Liberaliyot
zionistisch|zionist|Tzioni|Tzionit|Tzioniyim|Tzioniyot
religiös|religious|Dati|Datit|Datiyim|Datiyot
säkular|secular|Chiloni|Chilonit|Chiloniyim|Chiloniyot
grün|green|Yarok|Yeruka|Yerukim|Yerukot
blau|blue|Kachol|Kchula|Kchulim|Kchulot
weiß|white|Lavan|Levana|Levanim|Levanot
rot|red|Adom|Aduma|Adumim|Adumot
groß|great|big|Gadol|Gdola|Gdolim|Gdolot
vereint|vereinigt|united|Meuchad|Meuchedet|Meuchadim|Meuchadot
gemeinsam|joint|common|Meshutaf|Meshutefet|Meshutafim|Meshutafot
ehrlich|gerade|straight|honest|Yashar|Yeshara|Yesharim|Yesharot
gerecht|just|Tzodek|Tzodeket|Tzodkim|Tzodkot
sicher|safe|secure|Batuach|Betucha|Betuchim|Betuchot
jung|young|Tzair|Tzeira|Tzeirim|Tzeirot
dritt|third|Shlishi|Shlishit|Shlishiyim|Shlishiyot
ander|other|Acher|Acheret|Acherim|Acherot
gut|good|Tov|Tova|Tovim|Tovot
modern|modern|Moderni|Modernit|Moderniyim|Moderniyot
konservativ|conservative|Shamrani|Shamranit|Shamraniyim|Shamraniyot
unabhängig|independent|Atzmai|Atzmait|Atzmaiyim|Atzmaiyot
arabisch|arab|arabic|Aravi|Aravit|Araviyim|Araviyot
russisch|russian|Rusi|Rusit|Rusiyim|Rusiyot
orientalisch|mizrahi|Mizrachi|Mizrachit|Mizrachiyim|Mizrachiyot
progressiv|fortschrittlich|progressive|Mitkadem|Mitkademet|Mitkadmim|Mitkadmot
echt|wahr|true|real|Amiti|Amitit|Amitiyim|Amitiyot
hell|bright|Bahir|Behira|Behirim|Behirot
traditionell|traditional|Masorti|Masortit|Masortiyim|Masortiyot"""
_SATZ = {"wir": "Anachnu", "we": "Anachnu", "zusammen": "Beyachad", "together": "Beyachad", "wir alle": "Kulanu", "vorwärts": "Kadima", "forward": "Kadima", "morgen": "Machar", "tomorrow": "Machar"}
_UNSER = {"Eretz": "Artzeinu", "Bayit": "Beiteinu", "Am": "Ameinu", "Derech": "Darkeinu", "Atid": "Atideinu", "Kol": "Koleinu", "Moledet": "Moladeteinu", "Tikva": "Tikvateinu"}

_FORM = {"m": 0, "f": 1, "mp": 2, "fp": 3}
def _lies():
    n, a = {}, {}
    for z in _N.split("\n"):
        t = z.split("|"); heb, g, st, gen = t[-4:]; e = dict(heb=heb, g=g, st=st, gen=gen, de=t[0], en=t[-5])
        for w in t[:-4]: n.setdefault(w, e)
    for z in _A.split("\n"):
        t = z.split("|"); e = dict(f=t[-4:], de=t[0], en=t[-5])
        for w in t[:-4]: a.setdefault(w, e)
    return n, a
NOMEN, ADJ = _lies()
_ARTIKEL = {"der", "die", "das", "des", "dem", "den", "the"}; _GEN = {"der", "des", "of", "von"}; _FUER = {"für", "for"}; _UND = {"und", "and", "&"}
_BINDE = {"Miflaga", "Tnua", "Brit", "Chazit", "Reshima", "Ichud", "Machane", "Kol", "Koach", "Bayit", "Merkaz", "Gush"}   # zweiter Teil eines zusammengesetzten Wortes wie Friedenspartei

def _nomen(w):
    for x in (w, *(w[:-len(e)] for e in ("es", "en", "s", "n", "e") if w.endswith(e) and len(w) - len(e) > 2)):
        if x in NOMEN: return NOMEN[x]
def _adj(w):
    for x in (w, *(w[:-len(e)] for e in ("er", "es", "en", "em", "e") if w.endswith(e))):
        if x in ADJ: return ADJ[x]
def _gross(w): return w[:1].upper() + w[1:]

def uebersetzen(text):
    """{"ok", "name", "fehlt": [Wörter ohne Eintrag]}. Bei fehlenden Wörtern gibt es keinen Namen, halb übersetzt wird nichts."""
    roh = re.sub(r"[^\wäöüßÄÖÜ&' -]", " ", str(text)).replace("-", " "); ganz = " ".join(roh.lower().split())
    if not ganz: return {"ok": False, "name": "", "fehlt": []}
    if ganz in _SATZ: return {"ok": True, "name": _SATZ[ganz], "fehlt": []}
    ws = ganz.replace("tel aviv", "tel_aviv").split(); fehlt = []; gruppen = []; best = False; adj = []; bind = None; unser = False
    # Gruppen aus Adjektiven und einem Nomen, dazwischen Bindewörter
    for i, w in enumerate(ws):
        w = w.replace("_", " "); hat = bool(gruppen) and not adj and bind is None
        if w in _UND: bind = "und"; continue
        if w in _FUER: bind = "fuer"; continue
        if w in _GEN and hat: bind = "gen"; best = w != "von"; continue
        if w in _ARTIKEL: best = True; continue
        if w in ("unser", "unsere", "unseres", "unserer", "our"): unser = True; bind = bind or ("gen" if hat else None); continue
        if w in _EIGEN: gruppen.append(dict(eigen=_EIGEN[w], bind=bind or ("gen" if gruppen else None))); bind = None; best = False; continue
        n = _nomen(w); a = _adj(w)
        if a and (not n or i + 1 < len(ws)) and not (n and w in NOMEN and w not in ADJ): adj.append(a); continue
        if n:
            gruppen.append(dict(n=n, adj=adj, best=best, bind=bind or ("und" if gruppen else None), unser=unser)); adj = []; best = False; bind = None; unser = False; continue
        kopf = next((k for k in sorted(NOMEN, key=len, reverse=True) if NOMEN[k]["heb"] in _BINDE and w.endswith(k) and _nomen(w[:-len(k)])), None)
        if kopf:   # Friedenspartei
            gruppen.append(dict(n=NOMEN[kopf], adj=adj, best=best, bind=bind or ("und" if gruppen else None), unser=unser)); gruppen.append(dict(n=_nomen(w[:-len(kopf)]), adj=[], best=True, bind="gen", unser=False))
            adj = []; best = False; bind = None; unser = False; continue
        fehlt.append(w)
    if fehlt: return {"ok": False, "name": "", "fehlt": fehlt}
    if adj:   # „Die Grünen“, ein Adjektiv allein steht in der Mehrzahl, sonst männlich
        k = 2 if best and ws[-1].endswith("en") else 0; gruppen.append(dict(eigen=" ".join(("Ha" if best else "") + a["f"][k] for a in adj), bind=bind))
    aus = []; i = 0
    while i < len(gruppen):
        g = gruppen[i]; vor = {"und": "Ve", "fuer": "Lemaan "}.get(g["bind"] if i else None, "")
        if "eigen" in g: aus.append(vor + g["eigen"]); i += 1; continue
        n = g["n"]; kette = i + 1 < len(gruppen) and gruppen[i + 1]["bind"] == "gen"
        if kette:
            z = gruppen[i + 1]; zweit = z["eigen"] if "eigen" in z else _einzeln(z); t = n["st"] + " " + zweit
            # Adjektive des ersten Wortes stehen hinter der ganzen Verbindung und tragen den Artikel, wenn das zweite Wort bestimmt ist
            be = "eigen" in z or z["best"] or z["unser"]; t += "".join(" " + ("Ha" if be else "") + a["f"][_FORM[n["g"]]] for a in g["adj"]); i += 2
        else: t = _einzeln(g); i += 1
        aus.append(vor + t)
    return {"ok": True, "name": " ".join(_gross(x) for x in aus), "fehlt": []}
def _einzeln(g):
    n = g["n"]; f = _FORM[n["g"]]
    if g["unser"]:
        k = _UNSER.get(n["heb"]) if not g["adj"] else None
        return k or "Ha" + n["heb"] + "".join(" Ha" + a["f"][f] for a in g["adj"]) + " Shelanu"
    ha = "Ha" if g["best"] else ""; return ha + n["heb"] + "".join(" " + ha + a["f"][f] for a in g["adj"])

# Würfel. Nur Verbindungen, die als Parteiname taugen. Namen echter israelischer Parteien und Listen fallen weg, so gut sie bekannt sind
_KOPF = ["bewegung", "bund", "front", "stimme", "kraft", "weg", "haus", "lager", "brücke", "tor", "licht", "wächter", "pioniere", "union"]
_ZWEIT = ["hoffnung", "freiheit", "gerechtigkeit", "zukunft", "volk", "land", "bürger", "arbeit", "frieden", "sicherheit", "einheit", "verantwortung", "würde", "wahrheit", "vernunft", "fortschritt", "erneuerung", "tradition", "erbe", "glaube", "familie", "gemeinschaft", "generation", "negev", "galiläa", "israel", "jerusalem", "wüste", "süden", "norden", "gleichheit", "bildung"]
_ALLEIN = ["wende", "mut", "licht", "quelle", "wurzeln", "beginn", "vision", "vernunft", "verantwortung", "initiative", "gemeinschaft", "erbe", "tor", "stern", "turm"]
_EIGENSCHAFT = ["neu", "stark", "frei", "israelisch", "national", "sozial", "demokratisch", "liberal", "zionistisch", "vereint", "gemeinsam", "ehrlich", "ander", "grün", "jung", "unabhängig"]
_MITADJ = ["mitte", "weg", "stimme", "kraft", "bund", "bewegung", "front", "wende", "generation", "zukunft", "anfang", "brücke", "union", "initiative", "horizont"]
_ECHT = {x.lower() for x in ("Tikva Chadasha", "Yesh Atid", "Kulanu", "Kadima", "Shinui", "HaAvoda", "HaDerech HaShlishit", "Derech Chadasha", "Yamin Chadash", "HaYamin HaChadash", "Derech Eretz", "Moledet", "HaBayit HaYehudi", "HaTnua", "HaTikva", "Hatikva", "Ometz", "Atzmaut", "Or", "Gesher", "Tkuma", "Koach HaAm", "Kol HaAm", "Ichud Leumi", "HaIchud HaLeumi", "Shivyon", "Brit HaAm", "Merkaz Chofshi", "HaMerkaz HaChofshi", "HaMachane HaDemokrati", "Machane Demokrati", "HaMachane HaTzioni", "Machane Tzioni", "HaMachane HaLeumi", "Achdut HaAvoda", "Tnuat HaCherut", "Tnuat HaAvoda", "Brit Leumit", "Mifleget HaAvoda", "HaDemokratim", "Derech HaShalom", "Beit Yisrael", "Koach Demokrati", "Chazit HaShalom", "HaMerkaz HaLiberali", "Merkaz Liberali", "Yozma Chadasha", "Tnuat HaMerkaz")}
def wuerfeln(belegt=(), rnd=None):
    """{"name", "bedeutung": {"de", "en"}}, übersetzt wird aus dem deutschen Namen"""
    r = rnd or random.SystemRandom(); weg = _ECHT | {str(x).lower() for x in belegt}
    while True:
        art = r.random()
        if art < .45:
            k, z = r.choice(_KOPF), r.choice(_ZWEIT); gen = _EIGEN_GEN.get(z) or NOMEN[z]["gen"]; de = f"{_gross(k)} {gen[:4] + _gross(gen[4:]) if z in NOMEN else gen}"
            en = f"{_gross(NOMEN[k]['en'])} of " + (("the " if z in ("volk", "land", "bürger", "familie", "gemeinschaft", "wüste", "süden", "norden", "zukunft") else "") + _gross(NOMEN[z]["en"]) if z in NOMEN else {"negev": "the Negev", "galiläa": "the Galilee"}.get(z, _gross(z)))
        elif art < .85:
            a, n = r.choice(_EIGENSCHAFT), r.choice([x for x in _MITADJ if x in NOMEN]); de = ("Die " if NOMEN_GESCHLECHT[n] == "f" else "Der ") * (r.random() < .5)
            de += a_endung(a, NOMEN_GESCHLECHT[n], bool(de)) + " " + _gross(n); en = "The " * de.startswith(("Die ", "Der ")) + _gross(ADJ[a]["en"]) + " " + _gross(NOMEN[n]["en"])
        else: n = r.choice(_ALLEIN); de = {"f": "Die ", "m": "Der ", "n": "Das ", "p": "Die "}[NOMEN_GESCHLECHT[n]] + _gross(n); en = "The " + _gross(NOMEN[n]["en"])
        u = uebersetzen(de)
        if u["ok"] and u["name"].lower() not in weg and len(u["name"]) <= 28: return {"name": u["name"], "bedeutung": {"de": de, "en": en}}
_EIGEN_GEN = {"negev": "des Negev", "galiläa": "Galiläas", "israel": "Israels", "jerusalem": "Jerusalems"}
NOMEN_GESCHLECHT = {**{n: "f" for n in ("mitte", "stimme", "kraft", "bewegung", "front", "wende", "generation", "zukunft", "brücke", "union", "initiative", "quelle", "vision", "vernunft", "verantwortung", "gemeinschaft")}, **{n: "m" for n in ("weg", "bund", "anfang", "mut", "beginn", "stern", "turm")}, "licht": "n", "erbe": "n", "tor": "n", "wurzeln": "p"}
def a_endung(a, g, artikel): return _gross(a) + ("e" if g == "f" or artikel else "er") if not artikel else a + "e"
