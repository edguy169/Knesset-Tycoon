"""Zeichnet jedes Formular aus web/seiten/fragen.js mit gestellten Angaben in der Form von Teil 1, auf Deutsch und Englisch, bei 1280x720.
Findet Fehler der Konsole, fehlende Texte und zu breite Felder auch bei Fragen, die in einem Testspiel selten kommen, und prüft, was die Formulare zurückgeben."""
import os, sys, tempfile, warnings
warnings.filterwarnings("ignore"); W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [W, os.path.join(W, "tests")]
os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp(prefix="knesset_"))
from test_oberflaeche_seiten import PRUEFE, echte_namen
K = ["Likud", "Kulanu", "JH", "Shas", "UTJ"]; VT = {"Finanzen": "Kulanu", "Justiz": "JH", "Außen": "Likud", "Inneres": "Shas", "Gesundheit": "UTJ"}; J = ["annehmen", "ablehnen"]; G = "Wehrdienst für Ultraorthodoxe"
F = {   # Art -> (Partei, Bildschirm, Angaben, Antworten)
    "alte_liste": ("Awoda", "Listen", dict(liste=["Awoda", "Hatnua"], form="mit_fraktion", abgelehnt=0, sitze_schluessel=17, sitze_umfrage=19), J + ["gegenangebot"]),
    "plaetze": ("Awoda", "Listen", dict(liste=["Awoda", "Hatnua"], partei="Hatnua", plaetze=2), ["geben", "ablehnen"]),
    "startliste": ("Meretz", "Listen", dict(moeglich=[dict(liste=["Awoda", "Hatnua"], will=dict(mit_fraktion=True, ohne_fraktion=False), sitze_allein=5, sitze_gemeinsam=5, sitze_liste=28), dict(liste=["Likud"], will=dict(mit_fraktion=False, ohne_fraktion=False), sitze_allein=5, sitze_gemeinsam=3, sitze_liste=31)]), ["allein", "antreten"]),
    "listenname": ("Meretz", "Listen", dict(liste=["Awoda", "Meretz"], name="Gush HaMerkaz", bedeutung="Block der Mitte"), ["benennen"]),
    "liste_erweitern": ("Awoda", "Listen", dict(liste=["Awoda", "Hatnua"], neu=["Awoda", "Hatnua", "Meretz"], form="ohne_fraktion"), ["zustimmen", "ablehnen"]),
    "liste_angebot": ("Meretz", "Listen", dict(von="Awoda", liste=["Awoda", "Hatnua", "Meretz"], form="ohne_fraktion", zugestaendnisse=[["platz", 2], ["zusage", 1]], runde=2), J),
    "listen": ("Meretz", "Listen", dict(runde=1, liste=["Meretz"], angebote=[dict(id="Awoda+Hatnua", liste=["Awoda", "Hatnua"], form="mit_fraktion", spitze="Awoda", sitze_allein=5, sitze_gemeinsam=6)],
               moeglich=[dict(liste=["Yesh Atid"], farbe=dict(mit_fraktion="rot", ohne_fraktion="gelb"), bietet_mit=True)], unpassend=[dict(liste=["Shas"],art="achse",achse="R",a="Meretz",b="Shas")], ergebnis=dict(partner=["Yesh Atid"], ergebnis="verlangt_mehr", konkurrenz=False)), ["weiter", "annehmen", "gegenangebot", "ablehnen", "anbieten"]),
    "verzicht_angebot": ("Meretz", "Listen", dict(partner="Awoda", zusage="Ministeramt"), J), "verzicht_zusage": ("Likud", "Listen", dict(partei="Otzma", zusage="Ministeramt"), ["zusagen", "ablehnen"]),
    "eintritt": ("Yesh Atid", "Erweiterung", dict(kopf="Likud", koalition=K + ["YA"], ressorts=["Außen"], gesetz=["YA", "Zivilehe"], runde=1, verteilung=VT, erweiterung=True), J + ["gegenangebot"]),
    "erweiterung_antwort": ("Likud", "Erweiterung", dict(koalition=K + ["YB"], runde=1, ja=["YA"], forderungen={"YB": {"ressort": "Außen", "gesetz": "Zivilehe"}}, verteilung=VT, gesetz=None), ["nachgeben", "ablehnen"]),
    "tolerieren": ("Hadash", "Koalition", dict(kopf="ZU", koalition=["ZU", "YA", "Meretz"], tolerierer=["VL"], gesetz=["Meretz", "Zivilehe"], runde=1, versuch=2), ["ja", "enthaltung", "nein"]),
    "angebot": ("Kulanu", "Koalition", dict(kopf="Likud", koalition=K, tolerierer=[], ressorts=["Finanzen", "Bau, Verkehr und Infrastruktur"], gesetz=["UTJ", G], rotation=["Likud", "Kulanu"], verteilung=dict(VT, _rot=["Likud", "Kulanu"]), runde=2, versuch=1, aerger="orange"), J + ["gegenangebot"]),
    "nachbessern": ("Likud", "Verhandler", dict(koalition=K, tolerierer=["YB"], runde=1, antworten={"Kulanu": "gegen", "JH": "ja", "Shas": "nein", "UTJ": "gegen", "~YB": "ent"}, pokert=["UTJ"], forderungen={"Kulanu": {"ressorts": ["Inneres"], "rotation": ["Kulanu", "Likud"]}, "UTJ": {"ressorts": [], "gewicht": True}},
                    angebot=dict(anzahl={"Kulanu": 2, "JH": 2, "Shas": 2, "UTJ": 1}, benannt={"Finanzen": "Kulanu"}, gesetz=["UTJ", G], rotation=None)), ["nachgeben", "ablehnen", "neues_angebot", "abbrechen"]),
    "einheitsregierung": ("Yesh Atid", "Kabinett", dict(kopf="Likud"), ["beitreten", "ablehnen"]), "rotation_anspruch": ("Likud", "KabinettRotation", dict(partner="Kulanu", neuer_chef="Yair Lapid"), ["ja", "nein"]),
    "bestaetigung": ("Yesh Atid", "Bestaetigung", dict(regierung=K, rolle="opposition"), ["dafuer", "dagegen", "enthaltung"]),
    "veto": ("Likud", "Veto", dict(was="aufloesung", von="Kulanu"), ["zulassen", "veto"]), "veto ": ("Likud", "Veto", dict(was="einsatz", von="Kulanu", ziel="Hamas", umfang="groß", eigene_wahl="begrenzt"), ["zulassen", "veto"]),
    "oeffentlich": ("Shas", "Abstimmung", dict(gesetz=G, richtung=1, wo="Ressort", gegen="YB", schutz=["Ultraorthodoxe", "Traditionelle"]), ["oeffentlich", "still"]),
    "runde": ("Likud", "Politik", dict(vorgemerkt=dict(gesetz=G, richtung=-1), hindernis="partner_schwarz"), ["einbringen", "passen"]),
    "zielmilieu": ("Likud", "Parteizentrale", dict(neu="Drusen", weg="Traditionelle", anlass="mitglieder"), ["aufnehmen", "ablehnen"]),
    "abspaltung": ("Likud", "Parteizentrale", dict(alt="Likud", neu="Kulanu", chef_alt="Benjamin Netanyahu", chef_neu="Moshe Kahlon", sitze_alt=20, sitze_neu=6), ["bleiben", "wechseln"]),
    "nominierung": ("Likud", "Praesident", dict(kandidaten=["Yuli Edelstein"], wahl="2021-06-02"), ["Yuli Edelstein", "niemand"]),
    "buendnis": ("Meretz", "Verhandlung", dict(partei="Awoda", form="fusion", name_bleibt="Awoda"), J),
    "buendnis_gegenangebot": ("Awoda", "Verhandlung", dict(partei="Meretz", form="anschluss", chef=None, zusage=False, gesetz=None, plaetze=0, klein="Meretz", gross="Awoda", verlangt=dict(plaetze=2, zusage=True, gesetz="Zivilehe")), J),
    "buendnis_spieler": ("Meretz", "Verhandlung", dict(partei="Awoda", form="fusion", chef="Yitzhak Herzog", zusage=True, gesetz="Zivilehe", plaetze=-1, klein="Meretz", gross="Awoda", spieler_bleibt=0), J + ["gegenangebot"]),
    "anwerben_gegenangebot": ("Likud", "Anwerben", dict(politiker="Yair Lapid", verlangt="amt_sofort", angebot="keins"), J),
    "rat_angebot": ("Likud", "Stadtrat", dict(stadt="Haifa", kopf="Yesh Atid", koalition=["Yesh Atid", "Likud", "Awoda"], vize="Awoda", runde=1, rat=31, regional=False, sitze={"Yesh Atid": 7, "Likud": 6, "Awoda": 5}, parteien={"Yesh Atid": ["Yesh Atid"], "Likud": ["Likud"], "Awoda": ["Awoda"]}, meine="Likud"), J + ["vize_verlangen"]),
    "rat_angebot ": ("Kulanu", "Stadtrat", dict(stadt="Restregion Haifa", kopf="Likud", koalition=["Likud", "Awoda+Hatnua", "Kulanu", "Shas"], vize=None, runde=1, rat=31, regional=True, sitze={"Likud": 6, "Awoda+Hatnua": 4, "Kulanu": 4, "Shas": 3}, parteien={"Likud": ["Likud"], "Awoda+Hatnua": ["Awoda", "Hatnua"], "Kulanu": ["Kulanu"], "Shas": ["Shas"]}, meine="Kulanu"), J),
    "kommunal_listen": ("Kulanu", "KommunalListen", dict(runde=2, orte=[dict(stadt="Haifa", hat_bm=True, aussicht="gelb", liste=["Kulanu", "Tkuma"], angebote=[dict(id="Likud", liste=["Likud"], form="mit_fraktion", spitze="Likud", sitze_allein=3, sitze_gemeinsam=5)],
        moeglich=[dict(liste=["Yisrael Beiteinu"], farbe=dict(mit_fraktion="gelb", ohne_fraktion="orange"), bietet_mit=True), dict(liste=["Yesh Atid"], farbe=dict(mit_fraktion="rot", ohne_fraktion="rot"), bietet_mit=False)], unpassend=[dict(liste=["Hadash"], art="achse", achse="N", a="Kulanu", b="Hadash"), dict(liste=["UTJ"], art="rat", a="UTJ", b="Kulanu")],
        ergebnisse=[dict(partner=["Tkuma"], ergebnis="angenommen"), dict(partner=["Otzma"], ergebnis="verlangt_mehr")], ueberboten=[dict(partner=["Jüdisches Heim"], von=["Likud"], liste=["Likud", "Jüdisches Heim"])]),
        dict(stadt="Restregion Haifa", hat_bm=False, aussicht="rot", liste=["Kulanu"], angebote=[], moeglich=[], unpassend=[], ergebnisse=[], ueberboten=[])]), ["schicken", "weiter"]),
    "kommunal_antreten": ("Kulanu", "KommunalListen", dict(orte=[dict(stadt="Haifa", hat_bm=True, liste=["Kulanu", "Tkuma"], spitze="Kulanu", form=False, aussicht="gruen", ergebnisse=[], ueberboten=[], verzicht=False, eigener=True, partner_kandidat=None, leute=["Moshe Kahlon"],
        andere=[dict(partei="Likud", liste=["Likud"], person=None, amt=True)], abgelehnt="Likud", wahl=None), dict(stadt="Restregion Haifa", hat_bm=False, liste=["Kulanu"], spitze="Kulanu", form=None, aussicht="rot", ergebnisse=[], ueberboten=[], verzicht=True, eigener=False, partner_kandidat=None, leute=[], andere=[], abgelehnt=None, wahl=None)]), ["festlegen"]),
    "liste_nachbessern": ("Kulanu", "Listen", dict(partner=["Tkuma"], liste=["Kulanu"], form="mit_fraktion", runde=1, fuehrt=True), ["nachbessern", "lassen"]),
    "liste_nachbessern ": ("Kulanu", "KommunalListen", dict(partner=["Tkuma"], liste=["Kulanu"], form="mit_fraktion", runde=1, fuehrt=True, stadt="Haifa", hat_bm=True), ["nachbessern", "lassen"]),
    "mitglied_preis": ("Likud", "Verhandler", dict(partei_m="Yesh Atid", fraktion_m="ZU", koalition=["Likud", "ZU"], forderung=dict(ressorts=["Justiz"], gesetz="Kindergeld"), reicht_ohne=True, sitze=8), ["zahlen", "ablehnen"]),
    "tempelberg": ("Likud", "Nachrichten", dict(ereignis="tempelberg"), ["halten", "abbauen"]), "unbekannt": ("Likud", "Nachrichten", dict(partei="Shas", betrag=5e6), ["annehmen", "ablehnen"])}
# Art, Antwort -> was das Formular ohne Änderung zurückgibt
SOLL = {("alte_liste", "gegenangebot"): {"plaetze": 1}, ("runde", "einbringen"): {"gesetz": G, "richtung": -1}, ("nachbessern", "nachgeben"): {"parteien": ["Kulanu", "UTJ"]},
        ("buendnis_spieler", "gegenangebot"): {"form": "fusion", "chef": "Yitzhak Herzog", "zusage": True, "gesetz": "Zivilehe", "plaetze": -1}, ("kommunal_listen", "schicken"): {"orte": {}}, ("kommunal_antreten", "festlegen"): {"orte": {"Haifa": {"eigener": True}, "Restregion Haifa": {"antreten": True}}}, ("listen", "anbieten"): {"ziel": "Yesh Atid", "form": "ohne_fraktion"},
        ("nachbessern", "neues_angebot"): {"angebot": {"anzahl": {"Kulanu": 2, "JH": 2, "Shas": 2, "UTJ": 1}, "benannt": {"Finanzen": "Kulanu"}, "ohne_gb": [], "gesetz": ["UTJ", G], "rotation": None}}}
def test_formulare(bilder=None):
    from playwright.sync_api import sync_playwright
    from oberflaeche import attrappe
    from oberflaeche.bruecke import Bruecke, mitschrift
    from oberflaeche.server import starte
    from kern import spiel
    p = attrappe.Partie.neu(1, [{"partei": "Likud"}]); [spiel.woche(p.s) for _ in range(14)]; b = Bruecke(p); mitschrift(p); sv = starte(b); aus = []; echt = echte_namen()
    with sync_playwright() as pw:
        pg = pw.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None).new_page(viewport={"width": 1280, "height": 720}); kon = []
        pg.on("console", lambda m: kon.append(m.text) if m.type in ("error", "warning") else None); pg.on("pageerror", lambda e: kon.append("Ausnahme " + str(e)))
        pg.goto("http://127.0.0.1:%d/index.html?seite=Main" % sv.server_address[1]); pg.wait_for_function("document.body.dataset.fertig")
        for sp in ("de", "en"):
            pg.evaluate("async s => { await py('sprache_setzen', s); await sprache(s); }", sp)
            for art, (partei, schirm, daten, antworten) in F.items():
                p.spieler[0]["partei"] = partei; p.fragen = lambda f={"id": "j0", "art": art.strip(), "bildschirm": schirm, "partei": partei, "daten": daten, "antworten": antworten, "pflicht": True, "bis": None}: [f]
                kon.clear(); pg.evaluate("async n => { delete document.body.dataset.fertig; await zeige(n, {frage: 'j0'}); }", schirm); d = pg.evaluate(PRUEFE)
                aus += [(art, sp, x) for x in d["fehler"] + kon + ["echter Name " + x for x in set(echt.findall(d["text"]))]]
                knoepfe = pg.evaluate("[...document.querySelectorAll('[data-antwort]')].map(k => [k.dataset.antwort, werte(k)])"); fehlt = set(antworten) - {k for k, _ in knoepfe}
                if fehlt: aus.append((art, sp, f"Antwort ohne Knopf {sorted(fehlt)}"))
                for k, w in knoepfe:
                    if (art, k) in SOLL and w != SOLL[art, k]: aus.append((art, sp, f"{k} gibt {w}"))
                if bilder and sp == "de": os.makedirs(bilder, exist_ok=True); pg.screenshot(path=f"{bilder}/{art.strip()}{'_2' if art != art.strip() else ''}.png")
    sv.shutdown(); assert not aus, "\n".join(map(str, aus))
if __name__ == "__main__": test_formulare(sys.argv[1] if len(sys.argv) > 1 else None); print(len(F), "Formulare gut")
