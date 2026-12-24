from gen import *
from logos import ress, logo
import json
from s_knesset import G, wahl, z, RESS, kab, HALT, tabs
from s_ereignis import mh, opt, ZU
D = json.load(open("/home/claude/spiel/daten/daten.json"))
MIL = D["MIL"]
def nur(**k): return k
OPP = ("Mo 2. November 2015, Woche 45", "regulär November 2019", "₪ 24,6 Mio.")
def tab(kopf, zeilen, me=None):
    h = "<thead><tr>" + "".join(f'<th scope="col">{x}</th>' for x in kopf) + "</tr></thead>" if kopf else ""
    return f'<div class="scroll"><table class="tbl">{h}<tbody>' + "".join(f'<tr{" class=me" if i == me else ""}>' + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for i, r in enumerate(zeilen)) + "</tbody></table></div>"
def karte(titel, inhalt, span=1): return f'<section class="card"{f" style=\"grid-column:span {span}\"" if span > 1 else ""}>{f"<h2>{titel}</h2>" if titel else ""}{inhalt}</section>'

# ---------- Spieler am Zug, Wahlwoche
from s_main import body as mbody
zug = mbody.replace(chip("gelb","Wahlkampf läuft, noch 8 Wochen"), chip("gelb","Wahlwoche, Entscheidungen dieser Woche zählen noch")).replace("16. Januar 2015", "13. März 2015").replace("<tr><td>3. März</td><td><a href=\"Stimmteilung.dc.html\">Stimmteilungsabkommen</a></td></tr>\n", "")
h = spiel("Hauptansicht, mehrere Spieler", "Main", zug, ("Mo 16. März 2015, Woche 12", "17. März 2015, diese Woche", "₪ 44,1 Mio."))
h = h.replace('<div class="spacer"></div>', '<div class="spacer"></div>\n<span class="chip c-gelb">Spieler 1 von 2 am Zug</span>').replace(">Woche beenden</button>", ">Zug beenden</button>")
schreibe([("MainSpieler", "Hauptansicht, mehrere Spieler in der Wahlwoche", h)], "spiel")

# ---------- Opposition
HM = ["für alle, auch gleichgeschlechtlich", "alle Strömungen", "landesweit", "frei", "₪ 0,5 Mrd.", "Wahlfreiheit", "ja"]
gz = ""
for (n, stand, opts, an, grau, ki, th, rl, kn), hm in zip(G, HM):
    fest = n == "Öffentlicher Verkehr am Schabbat"
    gz += f'''<tr><td><a href="Gesetz.dc.html"><b>{n}</b></a></td><td>{stand}</td><td>{wahl(opts, hm).replace('style="', 'style="font-weight:700;' if fest else 'style="color:#5A6680;')}</td>
<td><div class="row" style="gap:6px">{chip("orange",ki) if ki else ""}{chip("blau",th) if th else ""}</div></td></tr>'''
politik = f'''<div class="head"><h1>Politik</h1><label class="field" style="flex-direction:row;align-items:center;gap:10px">Partei<select><option>Yesh Atid (eigene)</option><option>Likud</option><option>Shas</option></select></label></div>
<section class="card"><div class="row" style="gap:28px"><span><b>Kernachsen</b> Wirtschaft, Religion und Staat</span><span><b>Prioritäten</b> Wehrdienst für Ultraorthodoxe, Wohnungsbau</span></div><div class="row" style="gap:28px"><span><b>nächste Runde</b> Likud in Woche 47</span>{chip("grau","Opposition, bringt keine Gesetze ein")}</div></section>
{tabs}
<section class="card"><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Gesetz</th><th scope="col">aktueller Stand</th><th scope="col">Haltung, grau folgt aus der Position</th><th scope="col">Markierungen</th></tr></thead><tbody>{gz}</tbody></table></div></section>'''
minister = tab(["Ressort", "Minister", "Partei"], [[r, f'<a href="Profil.dc.html">{m}</a>', pp(p)] for r, m, p in kab])
ZF = [("Kulanu","gruen","zufrieden"),("Jüdisches Heim","gelb","unzufrieden"),("Shas","gruen","zufrieden"),("UTJ","rot","blockiert")]
def zf(ohne=None): return "".join(z(pp(p), chip(f, t)) for p, f, t in ZF if p != ohne)
kabopp = f'''<div class="head"><div><h1>Kabinett</h1><p>34. Regierung, seit 14. Mai 2015, 61 Sitze</p></div>{chip("grau","Yesh Atid in der Opposition")}</div>
<div class="grid3">{karte("Minister", minister, 2)}{karte("Zufriedenheit der Partner", zf())}</div>'''
kabpart = f'''<div class="head"><div><h1>Kabinett</h1><p>34. Regierung, seit 14. Mai 2015, 61 Sitze</p></div>{chip("blau","Kulanu in der Regierung")}</div>
<div class="grid3">{karte("Minister", minister, 2)}<section class="card"><h2>Zufriedenheit der anderen Partner</h2>{zf("Kulanu")}<h2>Koalition verlassen</h2>{z("Regierung ohne Kulanu", chip("rot","51 Sitze, keine Mehrheit"))}{z("Kulanu verliert", "Finanzen")}<button class="btn" type="button">Koalition verlassen</button></section></div>'''
def rt(an): return '<div class="tabs">' + "".join(f'<a{" class=on" if r==an else ""} href="#"><span class="row" style="gap:6px">{ress(r,18)}{r}</span></a>' for r in RESS) + '</div>'
verta = f'''<div class="head"><div><h1>Verteidigung</h1><p>Minister Moshe Ya'alon</p></div>{chip("grau","über Einsätze entscheidet die Regierung")}</div>{rt("Verteidigung")}
<div class="grid3">{karte("Bedrohungen", z("Iran", chip("rot","hoch"))+z("Hisbollah", chip("orange","mittel"))+z("Hamas", chip("orange","mittel"))+z("Judäa und Samaria", chip("rot","steigt")))}
{karte("Laufender Einsatz", z("Ziel","Hamas, begrenzt")+z("Dauer","2 Wochen")+z("Bedrohung", chip("gruen","sinkt")))}
{karte("Gesetze", "".join(z(n, '<a href="PolitikOpp.dc.html">Haltung</a>') for n in ("Wehrdienst für Ultraorthodoxe","Abriegelung von Gaza","Verteidigungsbudget")))}</div>'''
neuo = f'''<div class="head"><div><h1>Neuwahl und Vertrauen</h1><p>Regierung 61 von 120 Sitzen, UTJ blockiert</p></div>{chip("blau","Isaac Herzog ist Oppositionsführer")}</div>
<div class="grid2">
<section class="card"><h2>Misstrauensvotum</h2><h3>Alternativregierung</h3>{"".join(f'<label class="row" style="gap:8px;min-height:32px"><input type="checkbox"{" checked" if a else ""}> {pp(n)} <b>{s}</b> {chip(f,t)}</label>' for n,s,a,f,t in [("Yesh Atid",11,1,"gruen","ja"),("Meretz",5,1,"gruen","ja"),("Kulanu",10,1,"orange","umstritten"),("Yisrael Beiteinu",6,1,"rot","nein"),("Vereinte Liste",13,0,"rot","nein")])}
{z("mit Zionistische Union","56 von 61 nötigen Ja")}<label class="field">Finanzen<select>{opt("Kahlon","Lapid")}</select></label><label class="field">Verteidigung<select>{opt("Amir Peretz","Lapid")}</select></label>
<button class="btn" type="button">Misstrauensvotum versuchen</button>{z("nach einem Fehlschlag gesperrt","6 Monate")}</section>
<div style="display:flex;flex-direction:column;gap:20px">{karte("Auflösungsgesetz", z("Stimmen","59 von 61")+'<div class="bar"><span style="width:49%"></span></div><button class="btn off" type="button">Einbringen, es fehlen 2 Stimmen</button>')}
{karte("Bestätigung der Regierung", z("Termin","14. Mai 2016")+z("dafür","55")+z("dagegen","59"))}</div></div>'''
ROT = [("Amt des Ministerpräsidenten","Benjamin Netanyahu","Likud"),("Wechsel-Ministerpräsident","Yair Lapid","Yesh Atid"),("Verteidigung","Yaakov Peri","Yesh Atid"),("Finanzen","Moshe Kahlon","Kulanu"),("Außen","Yael German","Yesh Atid"),("Justiz","Yariv Levin","Likud"),("Inneres","Gilad Erdan","Likud"),("Bildung","Meir Cohen","Yesh Atid"),("Gesundheit","Yoav Galant","Kulanu"),("Bau, Verkehr und Infrastruktur","Yisrael Katz","Likud"),("Wirtschaft und Soziales","Ofer Shelah","Yesh Atid"),("Religionsangelegenheiten","Miri Regev","Likud")]
kabrot = f'''<div class="head"><div><h1>Kabinett</h1><p>35. Regierung, seit 20. Januar 2020, 66 Sitze</p></div></div>
<div class="grid3">{karte("Minister", tab(["Ressort","Minister","Partei"], [[r, f'<a href="Profil.dc.html">{m}</a>', pp(p)] for r,m,p in ROT], 1), 2)}
<div style="display:flex;flex-direction:column;gap:20px">{karte("Wechsel im Amt", z("jetzt","Benjamin Netanyahu")+z("ab 20. Januar 2022","Yair Lapid")+'<div class="bar"><span style="width:40%"></span></div>'+z("noch","62 Wochen"))}
{karte("Zufriedenheit der Partner", z(pp("Likud"), chip("gelb","unzufrieden"))+z(pp("Kulanu"), chip("gruen","zufrieden")))}
{karte("Knesset auflösen", z("Benjamin Netanyahu", chip("rot","legt ein Veto ein"))+'<button class="btn off" type="button">Knesset auflösen</button>')}</div></div>'''
W3 = ("Mo 9. November 2020, Woche 46", "regulär November 2023", "₪ 27,2 Mio.")
KP = ("Mo 2. November 2015, Woche 45", "regulär November 2019", "₪ 15,8 Mio.", "Kulanu")
AW = ("Mo 2. November 2015, Woche 45", "regulär November 2019", "₪ 19,3 Mio.", "Awoda")
SH = ("Mo 16. November 2015, Woche 47", "regulär November 2019", "₪ 12,7 Mio.", "Shas")
best = ereignis("Bestätigung der Regierung", mh("Bestätigung der Regierung") + f'''<div class="mb"><div class="grid2">
{karte("Fraktionen", tab(["Fraktion","Sitze","Stimme"], [[pp(n), s, chip(f,t)] for n,s,f,t in [("Likud",30,"gruen","dafür"),("Kulanu",10,"gruen","dafür"),("Jüdisches Heim",8,"gruen","dafür"),("Shas",7,"gruen","dafür"),("UTJ",6,"gruen","dafür"),("Zionistische Union",24,"rot","dagegen"),("Vereinte Liste",13,"rot","dagegen"),("Yesh Atid",11,"rot","dagegen"),("Yisrael Beiteinu",6,"rot","dagegen"),("Meretz",5,"rot","dagegen")]], 7))}
<section class="card"><h2>Erwartung</h2>{z("dafür","61")}<div class="bar"><span style="width:51%"></span></div>{z("dagegen","59")}<div class="bar"><span style="width:49%;background:#8E1B1B"></span></div>{z("fällt sie durch","Neuwahl in 18 Wochen")}
<h2>Yesh Atid stimmt</h2><div class="row"><button class="btn ghost" type="button">dafür</button><button class="btn" type="button">dagegen</button><button class="btn ghost" type="button">Enthaltung</button></div></section></div></div>
<div class="mf">{ZU}<button class="btn" type="button">Abstimmen</button></div>''', ("Mo 16. Mai 2016, Woche 20", "regulär November 2019", "₪ 25,1 Mio."))
zust = ereignis("Zustimmung gefragt", mh("Zustimmung gefragt") + f'''<div class="mb"><section class="card"><h2>Wehrdienst für Ultraorthodoxe</h2>{z("eingebracht von","Moshe Ya'alon, Likud")}{z("Vorschlag","Pflicht mit Strafen")}{z("nötig ist","Religionsangelegenheiten, Shas")}</section>
<div class="grid2">{karte("Zustimmen", z("Ultraorthodoxe", chip("schwarz","Kerninteresse verletzt"))+z("Beziehung zu Likud", chip("gruen","bleibt gleich")))}{karte("Ablehnen", z("Ultraorthodoxe", chip("gruen","zufrieden"))+z("Beziehung zu Likud", chip("orange","sinkt")))}</div></div>
<div class="mf"><button class="btn ghost" type="button">Zustimmen</button><button class="btn" type="button">Ablehnen</button></div>''', SH)
veto = ereignis("Veto des Ministerpräsidenten", mh("Yair Lapid will die Knesset auflösen") + f'''<div class="mb"><div class="grid2">{karte("Zulassen", z("Wahl","in 18 Wochen")+z("Ministerpräsident bis zur Wahl","Benjamin Netanyahu")+z("Umfrage für Likud","27 Sitze"))}{karte("Veto", z("Regierung","bleibt")+z("Wechsel im Amt","20. Januar 2022")+z(pp("Yesh Atid"), chip("orange","unzufriedener")))}</div></div>
<div class="mf"><button class="btn ghost" type="button">Zulassen</button><button class="btn" type="button">Veto einlegen</button></div>''', W3[:2] + ("₪ 30,6 Mio.", "Likud"))
def fl(inner, an): return f'<button type="button" aria-pressed="{"true" if an else "false"}" style="padding:8px;background:#fff;border:{"3px solid #0038B8" if an else "1px solid #C5D0E4"};border-radius:10px;cursor:pointer"><svg width="100%" viewBox="0 0 150 100" role="img" aria-label="Entwurf einer Flagge">{inner}<rect width="150" height="100" fill="none" stroke="#C5D0E4"/></svg></button>'
F1 = '<rect width="150" height="100" fill="#fff"/><rect width="150" height="22" fill="#2E86DE"/><rect y="78" width="150" height="22" fill="#2F8F5B"/>'
F2 = '<rect width="50" height="100" fill="#2E86DE"/><rect x="50" width="50" height="100" fill="#fff"/><rect x="100" width="50" height="100" fill="#2F8F5B"/>'
F3 = '<rect width="150" height="100" fill="#fff"/><path d="M0 100 L75 30 L150 100 Z" fill="#C9A66B"/><circle cx="75" cy="30" r="14" fill="#E0A100"/>'
F4 = '<rect width="150" height="100" fill="#2E86DE"/><path d="M0 60 Q37 45 75 60 T150 60 V100 H0 Z" fill="#fff"/><path d="M0 78 Q37 63 75 78 T150 78 V100 H0 Z" fill="#2F8F5B"/>'
staat = ereignis("Gemeinsamer Staat", mh("Der gemeinsame Staat ist beschlossen") + f'''<div class="mb"><section class="card"><label class="field">Name des Staats<input value="Bund von Jordan und Meer"></label></section>
{karte("Flagge", '<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px">' + fl(F1,1)+fl(F2,0)+fl(F3,0)+fl(F4,0) + '</div>')}</div><div class="mf"><button class="btn" type="button">Festlegen</button></div>''', ("Mo 4. März 2024, Woche 10", "regulär November 2027", "₪ 22,0 Mio.", "Vereinte Liste"))
schreibe([("PolitikOpp","Politik, Opposition",spiel("Politik, Opposition","Politik",politik,OPP)),("KabinettOpp","Kabinett, Opposition",spiel("Kabinett, Opposition","Kabinett",kabopp,OPP)),("KabinettPartner","Kabinett, Partner",spiel("Kabinett, Partner","Kabinett",kabpart,KP)),
          ("VerteidigungOpp","Ressort Verteidigung, Opposition",spiel("Verteidigung, Opposition","Ressorts",verta,OPP)),("NeuwahlOpp","Neuwahl und Vertrauen, Oppositionsführer",spiel("Neuwahl und Vertrauen, Oppositionsführer","Neuwahl",neuo,AW)),("KabinettRotation","Kabinett mit Wechsel im Amt",spiel("Kabinett mit Wechsel im Amt","Kabinett",kabrot,W3)),
          ("Veto","Veto des Ministerpräsidenten",veto),("Zustimmung","Zustimmung gefragt",zust),("Bestaetigung","Bestätigung der Regierung",best),("GemeinsamerStaat","Gemeinsamer Staat",staat)], "knesset", 1750)

# ---------- Kommunal
STD = [("Jerusalem","antreten","vor Ort",3,""),("Tel Aviv-Jaffa","lokales Bündnis","Ron Huldai",8,"Meretz bietet ein Bündnis an"),("Haifa","antreten","Yona Yahav",7,""),("Rischon LeZion","antreten","vor Ort",6,""),("Petach Tikwa","antreten","vor Ort",7,""),("Aschdod","antreten","vor Ort",2,""),("Netanja","antreten","vor Ort",1,""),("Be'er Scheva","verzichten","–",0,"unterstützt Ruvik Danilovich"),("Bnei Brak","verzichten","–",0,""),("Nazareth","verzichten","–",0,"")]
kl = ereignis("Ereignis Listen, kommunal", mh("Listen zu den Kommunalwahlen","",chip("blau","Runde 1 von 3")) + f'''<div class="mb">{karte("Yesh Atid in den Städten", tab(["Stadt","Entscheidung","Kandidat","erwartete Sitze",""], [[f"<b>{s}</b>", wahl(["antreten","lokales Bündnis","verzichten"], e), k if k=="–" else wahl([k,"keiner"], k), n, t] for s,e,k,n,t in STD], 1))}
<div class="grid2"><section class="card"><h2>Bündnis mit Meretz in Tel Aviv-Jaffa</h2>{z("Aussicht", chip("gruen","gute Chance"))}<div class="grid2" style="gap:12px"><label class="field">Form<select>{opt("Liste ohne Fraktion","Liste mit Fraktion")}</select></label><label class="field">Schlüssel<select>{opt("nach Stärke","fest, 1 zu 1","gesicherte Plätze")}</select></label></div><div class="row"><button class="btn ghost" type="button">Ablehnen</button><button class="btn ghost" type="button">Gegenangebot</button><button class="btn" type="button">Annehmen</button></div></section>
{karte("Vorschau", z("Sitze in Tel Aviv-Jaffa allein","8 von 31")+z("Sitze zusammen","14 von 31")+z("Ron Huldai bleibt Bürgermeister", chip("gruen","wahrscheinlich")))}</div></div>
<div class="mf">{ZU}<button class="btn" type="button">Runde beenden</button></div>''', ("Mi 26. September 2018, Woche 39", "regulär November 2019", "₪ 29,2 Mio."))
ks = ereignis("Stimmteilungsabkommen, kommunal", mh("Stimmteilungsabkommen in den Städten") + f'''<div class="mb">{karte("", tab(["Stadt","möglicher Partner","Beziehung","bringt einen Restsitz",""], [[f"<b>{s}</b>", pp(p), chip(f,t), chip(g,u), f'<button class="btn{"" if i==0 else " ghost"}" type="button">Abkommen schließen</button>'] for i,(s,p,f,t,g,u) in enumerate([("Haifa","Awoda","gruen","gut","gruen","wahrscheinlich"),("Rischon LeZion","Awoda","gruen","gut","gelb","möglich"),("Petach Tikwa","Kulanu","gelb","mittel","gelb","möglich"),("Jerusalem","Meretz","gelb","mittel","rot","kaum")])]))}</div>
<div class="mf"><a class="btn ghost" href="Main.dc.html">Fertig</a></div>''', ("Di 16. Oktober 2018, Woche 42", "regulär November 2019", "₪ 28,8 Mio."))
RH = [("Yesh Atid",7),("Kulanu",5),("Awoda",4),("Yisrael Beiteinu",3),("Likud",2),("Meretz",2),("Shas",2),("UTJ",2),("Hadash",2),("Jüdisches Heim",1),("Balad",1)]
sr = ereignis("Verhandlung im Stadtrat", mh("Yona Yahav bildet die Ratskoalition in Haifa","",chip("blau","Versuch 1 von 3")) + f'''<div class="mb"><div class="grid2">{karte("Rat, 31 Sitze", tab([], [[pp(n), f"<b>{s}</b>", f'<div class="bar" style="width:150px"><span style="width:{s/7*100:.0f}%"></span></div>'] for n,s in RH]))}
<div style="display:flex;flex-direction:column;gap:20px">{karte("Koalitionen", tab([], [["Yesh Atid, Awoda, Likud, Yisrael Beiteinu","16", chip("gruen","gute Chance"), '<button class="btn" type="button">gewählt</button>'],["Yesh Atid, Kulanu, Awoda","16", chip("gelb","vielleicht"), '<button class="btn ghost" type="button">Wählen</button>']], 0))}
<section class="card"><h2>Vize-Bürgermeister</h2><label class="field">geht an<select>{opt("Awoda","Yisrael Beiteinu","Likud","Yesh Atid")}</select></label>{z(pp("Awoda"), chip("gruen","nimmt an"))}{z(pp("Likud"), chip("gruen","nimmt an"))}{z(pp("Yisrael Beiteinu")+" verlangt den Posten", chip("grau","pokert"))}
<div class="row"><button class="btn ghost" type="button">Ablehnen</button><button class="btn" type="button">Nachgeben</button></div></section></div></div></div><div class="mf">{ZU}</div>''', ("Di 13. November 2018, Woche 46", "regulär November 2019", "₪ 28,1 Mio."))
RG = [("Awoda",7),("Likud",6),("Yesh Atid",5),("Kulanu",3),("Shas",3),("Yisrael Beiteinu",3),("Meretz",2),("Jüdisches Heim",1),("Otzma",1)]
ar = ereignis("Kommunalwahl, Arcade", mh("Kommunalwahlen im Bezirk Tel Aviv","",chip("blau","Arcade")) + f'''<div class="mb"><div class="grid2">{karte("Bürgermeister", tab(["Stadt","gewählt","Partei",""], [["Tel Aviv-Jaffa","Ron Huldai",pp("Yesh Atid"),"46 %"],["Bnei Brak","Chanoch Seibert",pp("UTJ"),"71 %"]])+"<h2>Regionalrat Gusch Dan</h2>"+z("Awoda, Yesh Atid, Meretz, Kulanu","17 von 31")+z("Vorsitz", "<span>"+pp("Awoda")+"</span>")+z(pp("Yesh Atid"), chip("gelb","gefragt"))+'<div class="row"><button class="btn ghost" type="button">Ablehnen</button><button class="btn" type="button">Annehmen</button></div>')}
{karte("Rat von Gusch Dan, 31 Sitze", tab([], [[pp(n), f"<b>{s}</b>", f'<div class="bar" style="width:150px"><span style="width:{s/7*100:.0f}%"></span></div>'] for n,s in RG]))}</div></div><div class="mf">{ZU}</div>''', ("Di 6. November 2018, Woche 45", "regulär November 2019", "₪ 28,3 Mio."))
schreibe([("KommunalListen","Ereignis Listen, kommunal",kl),("KommunalStimmteilung","Stimmteilungsabkommen, kommunal",ks),("Stadtrat","Verhandlung im Stadtrat",sr),("KommunalArcade","Kommunalwahl, Arcade",ar)], "ereignisse", 1750)

# ---------- Archiv
AD = ("Mo 18. Januar 2016, Woche 3", "regulär November 2019", "₪ 24,3 Mio.")
AT = [("Archiv","Parteien"),("ArchivRegierungen","Regierungen"),("ArchivAemter","Ämter"),("ArchivWahlen","Wahlen"),("ArchivUmfragen","Umfragen")]
def at(on): return '<div class="tabs">' + "".join(f'<a{" class=on" if f==on else ""} href="{f}.dc.html">{t}</a>' for f,t in AT) + '</div>'
def arch(on, inh): return spiel(f"Archiv, {dict(AT)[on]}", "Archiv", f'<div class="head"><h1>Statistik und Chroniken</h1></div>{at(on)}{inh}', AD)
import chronik_daten as C
from rename_namen import F2E
def pf(n): return pp(F2E[n]) if n in F2E else f'<span class="dot" style="background:{C_ALT.get(n,"#8B95A8")}"></span>{n}'
C_ALT = {"Poalei HaAretz":"#C62828","Brit HaPoalim":"#C62828","Yachdav":"#C62828","Achvat Poalim":"#E06666","Poalim Meuchadim":"#A8323E","HaDror":"#1F4FA3","Gush HaDror":"#1F4FA3","Maoz mit Artzeinu":"#1F4FA3","HaMerkaz HaTzioni":"#5B8DD6","HaEzrach":"#5B8DD6","Dat VeUma":"#2A6B3F","Chazit HaEmuna":"#2A6B3F","Poalei HaRuach":"#4E8C61","Agudat HaTorah":"#3D3D3D","Chazit HaTorah":"#3D3D3D","Hal'a":"#14A3C7","Tnuat HaMifne":"#F08A24","Mifne":"#F08A24","HaKidma":"#E0A100","Brit Aduma":"#E05A47","Brit Aduma Chadasha":"#E05A47"}
par = f'''<section class="card"><div class="row" style="justify-content:space-between"><div class="row">{logo("Likud",48)}<h2>Likud</h2></div><label class="field" style="flex-direction:row;align-items:center;gap:10px">Partei<select>{opt("Likud","Awoda","Yesh Atid","Jüdisches Heim","Shas","UTJ","Meretz","Yisrael Beiteinu","Hadash")}</select></label></div>
{tab(["Jahr","Ereignis"], [[y,t] for y,t in reversed(C.PART["Maoz"] + [("März 2015","30 Sitze, Boaz Nachmani bleibt Ministerpräsident")])])}</section>'''
def mpz(n): return f'<b>{n}</b>'
RR = [("34.","Boaz Nachmani","Maoz","Maoz, Kol Echad, HaBayit HaLeumi, Keter Sfarad, Brit HaTorah","14. Mai 2015","","im Amt")] + C.REG[::-1]
reg = karte("Regierungen seit 1948", tab(["Nr.","Ministerpräsident","Koalition","von","bis","Ende"], [[r[0], mpz(r[1]), r[3], r[4], r[5] or "heute", r[6]] for r in RR], 0)) + karte("Minister der 34. Regierung", minister)
aem = f'''<div class="grid2">{karte("Ministerpräsidenten", tab(["Name","Partei","von","bis"], [[mpz(n), p, v, b or "heute"] for n,p,v,b in C.MP[::-1]]))}<div style="display:flex;flex-direction:column;gap:20px">{karte("Präsidenten", tab(["Name","von","bis","Ende"], [[mpz(n), v, b or "heute", e or "im Amt"] for n,v,b,e in C.PRAES[::-1]]))}
{karte("Bürgermeister", tab(["Stadt","Name","seit"], [["Jerusalem","Nir Barkat","2008"],["Tel Aviv-Jaffa","Ron Huldai","1998"],["Haifa","Yona Yahav","2003"],["Rischon LeZion","Dov Zur","2013"],["Petach Tikwa","Itzik Braverman","2013"],["Aschdod","Yehiel Lasri","2008"],["Netanja","Miriam Feirberg","1998"],["Be'er Scheva","Ruvik Danilovich","2008"],["Bnei Brak","Chanoch Seibert","2013"],["Nazareth","Ali Salam","2014"]]))}</div></div>'''
from s_ereignis import ERG
def balken(e): return '<div style="display:flex;height:22px;border-radius:5px;overflow:hidden;gap:1px;background:#fff">' + "".join(f'<div title="{n} {s}" style="flex:{s};background:{FARBE[F2E[n]] if n in F2E else C_ALT.get(n,"#B4BCCB")}"></div>' for n,s in e) + '</div>'
def zeile(w): return f'''<div style="display:grid;grid-template-columns:190px minmax(0,1fr);gap:6px 18px;padding:12px 0;border-top:1px solid #EEF2F8"><div><b>{w["knesset"]}. Knesset</b><br>{w["datum"]}<br>Beteiligung {w["beteiligung"]}</div><div style="display:flex;flex-direction:column;gap:8px">{balken(w["sitze"])}<div class="row" style="gap:2px 14px;font-size:13px">{"".join(f'<span>{pf(n)} <b>{s}</b></span>' for n,s in w["sitze"])}</div></div></div>'''
wah = f'''<div class="grid3"><section class="card" style="grid-column:span 2"><h2>20. Knesset, 17. März 2015</h2>{tab(["Liste","Stimmen","Sitze","gegen vorher"], [[pp(n), a, f"<b>{s}</b>", f"{'+' if d>0 else '−'}{abs(d)}"] for n,s,d,a,g in ERG] + [[pp("Magen Yehudi"),"2,97 %","0","–"]], 3)}</section>
<div style="display:flex;flex-direction:column;gap:20px">{karte("Gemeinsame Listen", z(pp("Zionistische Union"),"Awoda, Hatnua")+z(pp("Vereinte Liste"),"Hadash, Ra'am, Balad, Ta'al")+z(pp("Jüdisches Heim"),"Jüdisches Heim, Tkuma")+z(pp("Magen Yehudi"),"Otzma, Yachad"))}
{karte("Stimmteilungsabkommen", "".join(f"<span>{pp(a)} mit {b}</span>" for a,b in [("Likud","Jüdisches Heim"),("Yisrael Beiteinu","Kulanu"),("Zionistische Union","Meretz"),("Shas","UTJ")]))}</div></div>
<section class="card" style="gap:0"><h2 style="padding-bottom:12px">Alle Wahlen seit 1949</h2>{"".join(zeile(w) for w in C.WAHLEN[::-1])}</section>'''
VU = [("16. Jan. 2015",24,24,12,12,13,9,8,7,6,5),("13. Feb. 2015",25,24,12,12,12,8,8,7,6,6),("13. März 2015",24,24,12,12,13,9,8,7,6,5),("18. Dez. 2015",27,20,17,13,11,7,8,7,6,4),("15. Jan. 2016",26,20,18,13,11,6,8,7,7,4)]
UN = ["Likud","Zionistische Union","Yesh Atid","Vereinte Liste","Jüdisches Heim","Kulanu","Shas","UTJ","Yisrael Beiteinu","Meretz"]
assert all(sum(v[1:]) == 120 for v in VU), [sum(v[1:]) for v in VU]
def lin(i): return f'<polyline points="{" ".join(f"{k*140+30},{170-v[i+1]*5}" for k,v in enumerate(VU))}" fill="none" stroke="{FARBE[UN[i]]}" stroke-width="3"/>'
umf = f'''<section class="card"><div class="row" style="justify-content:space-between"><h2>Öffentliche Umfragen, Sitze</h2><label class="field" style="flex-direction:row;align-items:center;gap:10px">zeigen<select>{opt("öffentliche","eigene, Wahlabsicht","eigene, Milieu")}</select></label></div>
<svg width="100%" viewBox="0 0 620 175" role="img" aria-label="Verlauf der Sitze in den Umfragen">{"".join(f'<line x1="0" x2="620" y1="{170-y*5}" y2="{170-y*5}" stroke="#E3E8F1"/><text x="2" y="{167-y*5}" font-family="Heebo,sans-serif" font-size="9" fill="#46516A">{y}</text>' for y in (0,10,20,30))}{"".join(lin(i) for i in range(10))}</svg>
{tab(["Liste"]+[v[0] for v in VU], [[pp(n)]+[v[i+1] for v in VU] for i,n in enumerate(UN)], 2)}</section>'''
schreibe([("Archiv","Archiv, Parteien",arch("Archiv",par)),("ArchivRegierungen","Archiv, Regierungen",arch("ArchivRegierungen",reg)),("ArchivAemter","Archiv, Ämter",arch("ArchivAemter",aem)),("ArchivWahlen","Archiv, Wahlen",arch("ArchivWahlen",wah)),("ArchivUmfragen","Archiv, Umfragen",arch("ArchivUmfragen",umf))], "archiv")

# ---------- Editor
ET = [("Editor","Parteien"),("EditorPolitiker","Politiker"),("EditorMilieus","Milieus"),("EditorGesetze","Gesetze"),("EditorBeziehungen","Beziehungen"),("EditorSperrklausel","Sperrklausel")]
IN = 'style="width:84px;min-height:36px;border:1px solid #C5D0E4;border-radius:6px;padding:0 8px;font:inherit"'
def inp(v, l): return f'<input aria-label="{l}" value="{v}" {IN}>'
def sel(l, *o): return f'<label class="field">{l}<select>{opt(*o)}</select></label>'
def fe(l, v): return f'<label class="field">{l}<input value="{v}"></label>'
def edi(on, inh): return frei(f"Editor, {dict(ET)[on]}", f'''<div style="min-height:900px;background:#F4F7FC"><div style="height:28px;background:#fff;border-top:14px solid #0038B8"></div><div style="max-width:1300px;margin:0 auto;padding:32px 24px;display:flex;flex-direction:column;gap:20px">
<div class="head"><h1>Editor, Szenario 2015</h1><div class="row"><a class="btn ghost" href="Menue.dc.html">Zurück</a><button class="btn" type="button">Speichern</button></div></div>
<div class="tabs">{"".join(f'<a{" class=on" if f==on else ""} href="{f}.dc.html">{t}</a>' for f,t in ET)}</div>{inh}</div></div>''')
def liste(t, xs, an): return f'<section class="card" style="gap:2px"><h2>{t}</h2>' + "".join(f'<a href="#" style="display:flex;min-height:34px;align-items:center;padding:0 8px;border-radius:6px;text-decoration:none;color:#0B1B3F;{"background:#E8EEFB;font-weight:700" if x==an else ""}">{pp(x) if t=="Parteien" else x}</a>' for x in xs) + '</section>'
AX = [("W","Wirtschaft"),("R","Religion und Staat"),("S","Sicherheit"),("F","Freiheit und Ordnung"),("N","Nation")]
ST = {3:"Kernachse",2:"Nebenachse",1:"Randachse"}
pa = [x for x in D["PARTEIEN"] if x in D["POS"]]; pa += [x for x in D["POS"] if x not in pa]
eP = f'''<div class="grid3">{liste("Parteien", pa, "Yesh Atid")}<section class="card" style="grid-column:span 2"><h2>{pp("Yesh Atid")}</h2><div class="grid3" style="gap:12px">{sel("Parteityp","Personenpartei","Programmpartei","Klientelpartei")}{sel("Chef","Yair Lapid","Ofer Shelah")}{sel("Heimatstadt des Chefs","Tel Aviv-Jaffa")}{fe("Wunschressorts","Finanzen, Bildung")}{fe("Zielmilieus","Säkulares Zentrum")}{fe("Mitglieder","3.720")}</div>
<h2>Position und Stufen</h2>{tab(["Achse","Position","Stufe"], [[n, inp(f"{D['POS']['Yesh Atid'][a]:+.0f}".replace("-","−"), n), wahl(list(ST.values()), ST[D["ST"]["Yesh Atid"][a]])] for a,n in AX])}</section></div>'''
P15 = json.load(open("/home/claude/spiel/daten/politiker_2015.json")); la = next(p for p in P15 if p["name"]=="Yair Lapid")
ePo = f'''<div class="grid3">{liste("Politiker", ["Yair Lapid","Yael German","Meir Cohen","Ofer Shelah","Yaakov Peri","Ron Huldai","Yona Yahav"], "Yair Lapid")}<section class="card" style="grid-column:span 2"><h2>Yair Lapid</h2><div class="grid3" style="gap:12px">{fe("Name","Yair Lapid")}{sel("Partei","Yesh Atid","Likud","parteilos")}{fe("Jahrgang",la["jahrgang"])}{sel("Milieu",*MIL)}{sel("Anteil","pragmatisch","prinzipientreu","kompromisslos")}{sel("Typ","Überzeugter","Loyalist","Karrierist","Egoist","Volkstribun","Strippenzieher")}{sel("Heimatstadt","Tel Aviv-Jaffa","Haifa")}{fe("Bekanntheit","95")}{fe("Beliebtheit","46")}</div>
<h2>Position</h2>{tab(["Achse","Wert"], [[n, inp(f"{la['pos'][a]:+.0f}".replace("-","−"), n)] for a,n in AX])}</section></div>'''
SP = [(-60,70,20),(-100,-40,25),(-70,40,15),(-90,-20,25),(10,70,15)]
eM = f'''<div class="grid3">{liste("Milieus", MIL, "Säkulares Zentrum")}<section class="card" style="grid-column:span 2"><h2>Säkulares Zentrum</h2>{tab(["Achse","von","bis","Gewicht"], [[n, inp(f"{a:+d}".replace("-","−"), n+" von"), inp(f"{b:+d}".replace("-","−"), n+" bis"), inp(g, n+" Gewicht")] for (_,n),(a,b,g) in zip(AX,SP)])}
<h2>Wählergruppen</h2><div class="grid3" style="gap:12px">{fe("pragmatisch","42 %")}{fe("prinzipientreu","40 %")}{fe("kompromisslos","18 %")}</div><h2>Kerninteressen</h2><div class="grid3" style="gap:12px">{sel("erstes","Richterwahl und Gerichte, dagegen")}{sel("zweites","Aufsicht über öffentliche Medien, dagegen")}{sel("drittes","Öffentlicher Verkehr am Schabbat, dafür")}</div></section></div>'''
eG = f'''{tabs}<section class="card">{tab(["Gesetz","Stand beim Start"], [[f"<b>{g[0]}</b>", wahl(g[2], g[1] if g[1] in g[2] else g[2][-1])] for g in G])}</section>'''
def rel(v): return f"{v:+.0f}".replace("-","−") if v else "0"
KM = {"Säkulares Zentrum":"Säk. Zentrum","Säkulare Peripherie":"Säk. Peripherie","Nationalreligiöse":"Nationalrel.","Ultraorthodoxe":"Ultraorth.","Russischsprachige":"Russischspr.","Arabische Bürger":"Arab. Bürger"}
eB = karte("Verhältnisse der Milieus", tab([""]+[KM.get(m,m) for m in MIL], [[f"<b>{m}</b>"]+["–" if m==n else f'<select aria-label="{m} zu {n}" style="min-height:36px;border:1px solid #C5D0E4;border-radius:6px;font:inherit;background:#fff">'+"".join(f'<option{" selected" if w==D["REL"][m][n] else ""}>{rel(w)}</option>' for w in (-2,-1,0,1,2))+"</select>" for n in MIL] for m in MIL])) + f'''<section class="card"><h2>Beziehung zwischen zwei Parteien</h2><div class="grid3" style="gap:12px">{sel("Partei","Yesh Atid","Likud")}{sel("zu","Likud","Kulanu","Shas")}{fe("Ausnahme vom berechneten Wert","0")}</div></section>'''
eS = f'''<div class="grid2">{karte("Knesset", fe("Sperrklausel beim Start","3,25 %"))}{karte("Stadträte", fe("Hürde, Teil der Stimmen für einen Sitz","75 %"))}</div>'''
schreibe([("Editor","Editor, Parteien",edi("Editor",eP)),("EditorPolitiker","Editor, Politiker",edi("EditorPolitiker",ePo)),("EditorMilieus","Editor, Milieus",edi("EditorMilieus",eM)),("EditorGesetze","Editor, Gesetze",edi("EditorGesetze",eG)),("EditorBeziehungen","Editor, Beziehungen",edi("EditorBeziehungen",eB)),("EditorSperrklausel","Editor, Sperrklausel",edi("EditorSperrklausel",eS))], "archiv")
cj = json.load(open(f"{P}/canvas.json")); B = cj["boards"]
def lege(namen, y): 
    for i, n in enumerate(namen): B[n+".dc.html"]["x"], B[n+".dc.html"]["y"] = i*1520, y
lege(["Main","MainSpieler","Nachrichten","Karte"], 0); lege([f for f,_ in AT], 0); lege([f for f,_ in ET], 1750)
cj["notes"]["t_archiv"]["text"] = "Archiv"; cj["notes"]["t_archiv"]["maxW"] = 7520
def note(k, y, t, page, w): cj["notes"][k] = {"x":0,"y":y-300,"text":t,"kind":"title1","maxW":w,"page":page}
note("t_editor",1750,"Editor","archiv",9040); note("t_knesset2",1750,"Andere Rollen und Abstimmungen","knesset",13600); note("t_ereig2",1750,"Kommunal","ereignisse",6000)
json.dump(cj, open(f"{P}/canvas.json","w"), ensure_ascii=False)
