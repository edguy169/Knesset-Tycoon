from gen import *
D_L = ("Di 17. September 2019, Woche 38", "5. November 2019, in 7 Wochen", "₪ 31,2 Mio.")
D_S = ("Di 22. Oktober 2019, Woche 43", "5. November 2019, in 2 Wochen", "₪ 12,6 Mio.")
D_W = ("Di 17. März 2015, Wahltag", "heute", "₪ 44,1 Mio.")
D_R = ("Mo 23. März 2015, Woche 13", "17. März 2015, gewählt", "₪ 44,8 Mio.")
D_V = ("Mo 30. März 2015, Woche 14", "17. März 2015, gewählt", "₪ 44,7 Mio.")
D_VL = ("Mo 30. März 2015, Woche 14", "17. März 2015, gewählt", "₪ 38,0 Mio.", "Likud")
D_E = ("Mo 16. November 2015, Woche 47", "regulär November 2019", "₪ 21,3 Mio.", "Likud")
D_P = ("Mo 18. Januar 2016, Woche 3", "regulär November 2019", "₪ 24,3 Mio.")

def mh(t, sub="", extra=""):
    return f'<div class="mh"><div><h1>{t}</h1>{f"<p class=muted style=margin:4px+0+0>{sub}</p>".replace("+"," ").replace("style=margin:4px 0 0","style=\"margin:4px 0 0\"") if sub else ""}</div><div class="row">{extra}</div></div>'
def z(a, b): return f'<div class="row" style="justify-content:space-between"><span>{a}</span>{b if b.startswith("<") else "<b>"+b+"</b>"}</div>'
ZU = '<a class="btn ghost" href="Main.dc.html">Zurück ins Spiel</a>'
def opt(*o): return "".join(f"<option>{x}</option>" for x in o)

# Ereignis Listen
ang = [("Kulanu", "gelb", "vielleicht", "Liste ohne Fraktion", "Kahlon", "nach Stärke", "offen"), ("Hatnua", "gruen", "gute Chance", "Verzicht gegen Zusage", "–", "–", "Gegenangebot")]
az = "".join(f'<tr><td>{pp(p)}</td><td>{chip(f, t)}</td><td>{form}</td><td>{sp}</td><td>{s}</td><td>{st}</td><td><div class="row"><button class="btn ghost" type="button">Ablehnen</button><button class="btn" type="button">Annehmen</button></div></td></tr>' for p, f, t, form, sp, s, st in ang)
listen = ereignis("Ereignis Listen", mh("Ereignis Listen", "", chip("blau", "Runde 1 von 3")) + f'''
<div class="mb">
<section class="card"><h2>Angebote an Yesh Atid</h2><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Partner</th><th scope="col">Aussicht</th><th scope="col">Form</th><th scope="col">Spitze</th><th scope="col">Schlüssel</th><th scope="col">Stand</th><th scope="col"></th></tr></thead><tbody>{az}</tbody></table></div></section>
<div class="grid2">
<section class="card"><h2>Eigenes Angebot an Kulanu</h2>
<label class="field">Form<select>{opt("Liste ohne Fraktion","Liste mit Fraktion","Verzicht gegen Zusage")}</select></label>
<div class="grid2" style="gap:12px"><label class="field">Spitze<select>{opt("Lapid","Kahlon")}</select></label><label class="field">Listenschlüssel<select>{opt("nach Stärke","fest, 3 zu 2","fest, 1 zu 1","gesicherte Plätze")}</select></label></div>
<div class="grid2" style="gap:12px"><label class="field">Rotation<select>{opt("keine","an der Spitze der Liste","im Amt des Ministerpräsidenten")}</select></label><label class="field">Zusage<select>{opt("keine","Finanzen für Kahlon")}</select></label></div></section>
<section class="card"><h2>Vorschau</h2>{z("Aussicht", chip("gelb","vielleicht"))}{z("anderer Bieter", "Likud bietet mit")}{z("erwartete Sitze allein","12")}{z("erwartete Sitze mit Kulanu","20")}{z("Groll eigener Gruppen", chip("orange","Zentrum, prinzipientreu"))}</section></div>
</div>
<div class="mf">{ZU}<button class="btn ghost" type="button">Runde beenden</button><button class="btn" type="button">Angebot schicken</button></div>''', D_L)

stimm = ereignis("Ereignis Stimmteilungsabkommen", mh("Stimmteilungsabkommen") + f'''
<div class="mb"><section class="card"><table class="tbl"><thead><tr><th scope="col">möglicher Partner</th><th scope="col">Beziehung</th><th scope="col">bringt einen Restsitz</th><th scope="col"></th></tr></thead><tbody>
<tr><td>{pp("Zionistische Union")}</td><td>{chip("gruen","gut")}</td><td>{chip("gruen","wahrscheinlich")}</td><td><button class="btn" type="button">Abkommen schließen</button></td></tr>
<tr><td>{pp("Kulanu")}</td><td>{chip("gelb","mittel")}</td><td>{chip("gelb","möglich")}</td><td><button class="btn ghost" type="button">Abkommen schließen</button></td></tr>
<tr><td>{pp("Meretz")}</td><td>{chip("gelb","mittel")}</td><td>{chip("rot","kaum")}</td><td><button class="btn off" type="button">schon vergeben</button></td></tr>
</tbody></table></section></div>
<div class="mf"><a class="btn ghost" href="Main.dc.html">Ohne Abkommen</a></div>''', D_S)

ERG = [("Likud", 30, 12, "23,4 %", "+8,3"), ("Zionistische Union", 24, 3, "18,7 %", "+2,3"), ("Vereinte Liste", 13, 2, "10,6 %", "+1,4"), ("Yesh Atid", 11, -8, "8,8 %", "−5,5"), ("Kulanu", 10, 10, "7,5 %", "neu"), ("Jüdisches Heim", 8, -4, "6,7 %", "−2,4"), ("Shas", 7, -4, "5,7 %", "−3,0"), ("Yisrael Beiteinu", 6, -7, "5,1 %", "−3,2"), ("UTJ", 6, -1, "5,0 %", "−0,2"), ("Meretz", 5, -1, "3,9 %", "−0,6")]
ez = "".join(f'<tr{" class=me" if n=="Yesh Atid" else ""}><td>{pp(n)}</td><td><b>{s}</b></td><td>{"+" if d>0 else "−"}{abs(d)}</td><td>{a}</td><td>{g}</td></tr>' for n, s, d, a, g in ERG)
wahlabend = ereignis("Wahlabend", mh("Wahlabend, 20. Knesset") + f'''
<div class="mb"><div class="grid2">
<section class="card"><h2>Ergebnis</h2><table class="tbl"><thead><tr><th scope="col">Liste</th><th scope="col">Sitze</th><th scope="col">gegen vorher</th><th scope="col">Stimmen</th><th scope="col">gegen 2013</th></tr></thead><tbody>{ez}
<tr><td>{pp("Magen Yehudi")}</td><td>0</td><td>–</td><td>2,97 %</td><td>+1,2</td></tr></tbody></table></section>
<section class="card"><h2>Wahlbeteiligung 72,3 %</h2>
{"".join(f'{z(m,v)}<div class="bar"><span style="width:{v[:-2]}%"></span></div>' for m,v in [("Säkulares Zentrum","76 %"),("Säkulare Peripherie","70 %"),("Traditionelle","73 %"),("Nationalreligiöse","82 %"),("Ultraorthodoxe","84 %"),("Russischsprachige","65 %"),("Arabische Bürger","64 %"),("Drusen","56 %")])}</section></div></div>
<div class="mf"><a class="btn" href="Regierungsbildung.dc.html">Weiter zur Regierungsbildung</a></div>''', D_W)

J, N = "gruen", "rot"
komb = [(["Likud", "Yesh Atid", "Kulanu", "Jüdisches Heim", "Yisrael Beiteinu"], [J, None, J, J, J], "65", False), (["Likud", "Zionistische Union", "Yesh Atid"], [N, N, None], "65", False),
        (["Zionistische Union", "Yesh Atid", "Kulanu", "Meretz", "Vereinte Liste"], [J, None, N, J, N], "50, mit Tolerierung 63", True)]
def karte_k(ps, ms, s, t):
    mk = "".join(z(pp(p) + (" toleriert" if t and p == "Vereinte Liste" else ""), chip(m, "ja" if m == J else "nein") if m else '<span class="row" style="flex-wrap:nowrap"><button class="btn" type="button">ja</button><button class="btn ghost" type="button">nein</button></span>') for p, m in zip(ps, ms))
    return f'<section class="card">{z("Sitze", s)}{mk}</section>'
regbild = ereignis("Regierungsbildung", mh("Sondierung", "", chip("blau", "vor Versuch 1")) + f'''
<div class="mb"><h2>Koalitionen mit Yesh Atid</h2><div class="grid3">{"".join(karte_k(*k) for k in komb)}</div>
<section class="card"><h2>Koalitionen ohne Yesh Atid</h2><table class="tbl"><thead><tr><th scope="col">Koalition</th><th scope="col">Sitze</th><th scope="col">Markierungen</th></tr></thead><tbody>
<tr><td>Likud, Kulanu, Jüdisches Heim, Shas, UTJ</td><td>61</td><td>{chip("gruen","alle ja")}</td></tr><tr><td>Likud, Zionistische Union, Kulanu</td><td>64</td><td>{chip("rot","Zionistische Union nein")}</td></tr></tbody></table></section>
<section class="card"><h2>Empfehlung an den Präsidenten</h2><div class="row"><label class="field" style="flex:1">Yesh Atid empfiehlt<select>{opt("niemanden","Herzog","Netanyahu")}</select></label></div></section></div>
<div class="mf">{ZU}<a class="btn" href="Zuschauer.dc.html">Festlegen</a></div>''', D_R)

zusch = ereignis("Regierungsbildung, nicht beteiligt", mh("Regierungsbildung", "", chip("blau", "Netanyahu, Versuch 1 von 3")) + f'''
<div class="mb"><div class="grid2">
<section class="card"><h2>Empfehlungen</h2>{z("Netanyahu","67")}<div class="bar"><span style="width:56%"></span></div>{z("Herzog","29")}<div class="bar"><span style="width:24%"></span></div>{z("ohne Empfehlung","24")}<div class="bar"><span style="width:20%"></span></div>
<h2>Auftrag</h2>{z("Netanyahu","Frist bis 6. Mai")}</section>
<section class="card"><h2>Netanyahu versucht</h2>{z(pp("Kulanu"), chip("gruen","nimmt an"))}{z(pp("Jüdisches Heim"), chip("gelb","verlangt mehr"))}{z(pp("Shas"), chip("gruen","nimmt an"))}{z(pp("UTJ"), chip("gruen","nimmt an"))}{z("zusammen mit Likud","61 Sitze")}
<h2>Übrige Ressorts gehen an</h2><div class="row"><span>{pp("Likud")}</span><span>{pp("Shas")}</span></div>{z("Ärger der Wähler", chip("orange","Kulanu, spürbar"))}</section></div></div>
<div class="mf">{ZU}<button class="btn" type="button">Weiter</button></div>''', D_V)

koal = ereignis("Verhandlungsfenster, Partner", mh("Netanyahu verhandelt mit Yesh Atid", "", chip("blau", "Gegenangebot 1 von 2")) + f'''
<div class="mb"><div class="grid2">
<section class="card"><h2>Angebot</h2>{z("Ressorts","3, davon Finanzen und Bildung")}{z("Koalitionsgesetz","Zivilehe für alle")}{z("Rotation","keine")}{z("Bewertung", chip("gelb","knapp annehmbar"))}{z("Ärger der eigenen Wähler", chip("orange","spürbar"))}</section>
<section class="card"><h2>Gegenangebot</h2>
<label class="field">Forderung<select>{opt("Wunschressort Verteidigung","anderes Koalitionsgesetz","mehr Gewicht")}</select></label><button class="btn ghost" type="button">Gegenangebot schicken</button>
{z("übrige Ressorts gehen an","Likud, Kulanu, Jüdisches Heim")}</section></div>
<section class="card"><h2>Andere Partner</h2>{z(pp("Kulanu"), chip("gruen","nimmt an"))}{z(pp("Jüdisches Heim"), chip("gelb","verlangt mehr"))}{z(pp("Yisrael Beiteinu"), chip("gelb","verlangt mehr"))}</section></div>
<div class="mf"><a class="btn ghost" href="Main.dc.html">Ablehnen</a><button class="btn" type="button">Annehmen</button></div>''', D_V)

oz = [("Likud, Kulanu, Jüdisches Heim, Shas, UTJ", 61, "gruen", "gute Chance", True), ("Likud, Yesh Atid, Kulanu, Jüdisches Heim, Yisrael Beiteinu", 65, "gelb", "vielleicht", False)]
verh = ereignis("Verhandlungsfenster, Verhandler", mh("Koalition bilden", "", chip("blau", "Versuch 1 von 3")) + f'''
<div class="mb"><section class="card"><h2>Mögliche Koalitionen</h2><table class="tbl"><tbody>{"".join(f'<tr{" class=me" if a else ""}><td>{k}</td><td>{s} Sitze</td><td>{chip(f,t)}</td><td><button class="btn{"" if a else " ghost"}" type="button">{"gewählt" if a else "Wählen"}</button></td></tr>' for k,s,f,t,a in oz)}</tbody></table></section>
<div class="grid2">
<section class="card"><h2>Angebot an Jüdisches Heim</h2><div class="grid2" style="gap:12px"><label class="field">Ressorts<select>{opt("2","1","3")}</select></label><label class="field">erstes<select>{opt("Bildung","Justiz")}</select></label><label class="field">zweites<select>{opt("Justiz","keins benannt")}</select></label><label class="field">Rotation<select>{opt("keine","Netanyahu zuerst","Bennett zuerst")}</select></label></div>
<label class="field">Koalitionsgesetz, eins für alle zusammen<select>{opt("Kindergeld für UTJ","Nationalstaatsgesetz","keins")}</select></label>{z("Aussicht", chip("gelb","verlangt mehr"))}<button class="btn" type="button">Angebot schicken</button></section>
<section class="card"><h2>Antworten</h2>{z(pp("Kulanu"), chip("gruen","nimmt an"))}{z(pp("Shas"), chip("gruen","nimmt an"))}{z(pp("UTJ"), chip("gruen","nimmt an"))}{z(pp("Jüdisches Heim"), chip("gelb","verlangt Justiz"))}
<h2>Vorschau</h2>{z("übrige Ressorts","5 für Likud, 1 für Shas")}{z("Ärger der eigenen Wähler", chip("gruen","kaum"))}</section></div></div>
<div class="mf">{ZU}<button class="btn off" type="button">Regierung bilden, eine Antwort fehlt</button></div>''', D_VL)

ez2 = [("Yisrael Beiteinu", 67, "gelb", "vielleicht", True), ("Zionistische Union", 85, "rot", "kaum", False), ("Yesh Atid", 72, "rot", "kaum", False)]
erw = ereignis("Nachverhandlung und Erweiterung", mh("Koalition erweitern", "", chip("gelb", "61 Sitze")) + f'''
<div class="mb"><section class="card"><h2>Mögliche Partner</h2><table class="tbl"><thead><tr><th scope="col">Partei</th><th scope="col">Sitze danach</th><th scope="col">Aussicht</th><th scope="col"></th></tr></thead><tbody>{"".join(f'<tr{" class=me" if a else ""}><td>{pp(p)}</td><td>{s}</td><td>{chip(f,t)}</td><td><button class="btn{"" if a else " ghost"}" type="button">{"gewählt" if a else "Wählen"}</button></td></tr>' for p,s,f,t,a in ez2)}</tbody></table></section>
<div class="grid2"><section class="card"><h2>Angebot an Yisrael Beiteinu</h2><label class="field">Ressort<select>{opt("Verteidigung","Inneres")}</select></label><label class="field">Koalitionsgesetz<select>{opt("Rentenzuschlag für Einwanderer","keins")}</select></label>{z("Moshe Ya'alon verliert Verteidigung", chip("rot","Groll"))}</section>
<section class="card"><h2>Bisherige Partner</h2>{z(pp("Kulanu"), chip("gruen","zufrieden"))}{z(pp("Jüdisches Heim"), chip("gruen","zufrieden"))}{z(pp("Shas"), chip("orange","unzufriedener"))}{z(pp("UTJ"), chip("rot","unzufriedener"))}
{z("Ärger der Wähler schon durch Gespräche", chip("orange","spürbar"))}</section></div></div>
<div class="mf"><a class="btn ghost" href="Kabinett.dc.html">Zurück</a><button class="btn" type="button">Gespräche beginnen</button></div>''', D_E)

partv = ereignis("Verhandlungen zwischen Parteien", mh("Hatnua bietet einen Anschluss an") + f'''
<div class="mb"><div class="grid2">
<section class="card"><h2>Angebot</h2>
<label class="field">Form<select>{opt("Anschluss an Yesh Atid","Fusion zu einer neuen Partei")}</select></label>
<div class="grid2" style="gap:12px"><label class="field">Plätze für Hatnua<select>{opt("3 unter den ersten 15","2 unter den ersten 15")}</select></label><label class="field">Chef<select>{opt("Lapid","Livni")}</select></label></div>
<label class="field">Zusage<select>{opt("Ministeramt für Livni","keine")}</select></label>
<label class="field">Gesetz<select>{opt("Friedensverhandlungen mit der Autonomiebehörde","keins")}</select></label></section>
<section class="card"><h2>Wirkung</h2>{z("Aussicht eines Gegenangebots", chip("gelb","vielleicht"))}{z("Groll eigener Gruppen", chip("gelb","leicht"))}</section></div></div>
<div class="mf"><a class="btn ghost" href="Nachrichten.dc.html">Ablehnen</a><button class="btn ghost" type="button">Gegenangebot</button><button class="btn" type="button">Annehmen</button></div>''', D_P)

PF = [("Likud", 31, "Elkin"), ("Zionistische Union", 22, "Yachimovich"), ("Yesh Atid", 17, "Yachimovich"), ("Vereinte Liste", 13, "Yachimovich"), ("Kulanu", 9, "offen"), ("Jüdisches Heim", 8, "Elkin"), ("Shas", 8, "Elkin"), ("UTJ", 7, "Elkin"), ("Yisrael Beiteinu", 5, "offen")]
EL, YA = "Ze'ev Elkin", "Shelly Yachimovich"
ptab = "".join(f'<tr{" class=me" if n=="Yesh Atid" else ""}><td>{pp(n)}</td><td>{s}</td><td>{ {"Elkin": EL, "Yachimovich": YA, "offen": "offen"}[k] }</td></tr>' for n, s, k in PF)
praes = ereignis("Präsidentenwahl, Nominierung", mh("Präsidentenwahl", "", chip("blau", "Wahl am 28. Juni")) + f'''
<div class="mb"><div class="grid2">
<section class="card"><h2>Kandidaten</h2>{z(f"<b>{EL}</b>, {pp('Likud')}","54")}<div class="bar"><span style="width:45%"></span></div>{z(f"<b>{YA}</b>, {pp('Zionistische Union')}","52")}<div class="bar"><span style="width:43%"></span></div>{z("offen","14")}
<h2>Nominierung von Yesh Atid</h2><label class="field">Kandidat<select>{opt("keinen","Yael German")}</select></label><button class="btn" type="button">Festlegen</button></section>
<section class="card"><h2>Wer wen wählt</h2><table class="tbl"><thead><tr><th scope="col">Fraktion</th><th scope="col">Sitze</th><th scope="col">voraussichtlich</th></tr></thead><tbody>{ptab}</tbody></table></section></div></div>
<div class="mf">{ZU}</div>''', ("Mo 31. Mai 2021, Woche 22", "regulär November 2023", "₪ 28,4 Mio."))
praesw = ereignis("Präsidentenwahl, Wahltag", mh(f"{YA} ist Präsidentin", "", chip("blau", "1. Wahlgang")) + f'''
<div class="mb"><section class="card">{z(YA,"63")}<div class="bar"><span style="width:52.5%"></span></div>{z(EL,"55")}<div class="bar"><span style="width:46%"></span></div>{z("ungültig","2")}</section></div>
<div class="mf">{ZU}</div>''', ("Mo 28. Juni 2021, Woche 26", "regulär November 2023", "₪ 29,1 Mio."))

ST = [("Jerusalem","Nir Barkat","Likud","52 %"),("Tel Aviv-Jaffa","Ron Huldai","Yesh Atid","46 %"),("Haifa","Stichwahl am 13. November","",""),("Rischon LeZion","Dov Zur","Kulanu","43 %"),("Petach Tikwa","Stichwahl am 13. November","",""),("Aschdod","Yehiel Lasri","Kulanu","48 %"),("Netanja","Miriam Feirberg","Likud","55 %"),("Be'er Scheva","Ruvik Danilovich","Kulanu","68 %"),("Bnei Brak","Chanoch Seibert","UTJ","71 %"),("Nazareth","Ali Salam","Ra'am","58 %")]
stz = "".join(f'<tr{" class=me" if s=="Tel Aviv-Jaffa" else ""}><td><a href="#">{s}</a></td><td>{b if s!="Haifa" else "<a href=Stadtrat.dc.html>"+b+"</a>"}</td><td>{pp(p) if p else ""}</td><td>{v}</td></tr>' for s,b,p,v in ST)
RAT = [("Yesh Atid",8),("Meretz",6),("Awoda",5),("Likud",5),("Hadash",2),("Kulanu",2),("Shas",1),("UTJ",1),("Jüdisches Heim",1)]
kom = ereignis("Kommunalwahl", mh("Kommunalwahlen") + f'''
<div class="mb"><div class="grid2">
<section class="card"><h2>Bürgermeister</h2><table class="tbl"><tbody>{stz}</tbody></table></section>
<section class="card"><h2>Rat von Tel Aviv-Jaffa, 31 Sitze</h2><table class="tbl"><tbody>{"".join(f'<tr><td>{pp(n)}</td><td><b>{s}</b></td><td style="width:45%"><div class="bar"><span style="width:{s/8*100}%"></span></div></td></tr>' for n,s in RAT)}</tbody></table></section></div>
<section class="card"><h2>Ron Huldai bildet die Ratskoalition</h2>{z("Yesh Atid, Meretz, Kulanu","16 von 31")}
{z(pp("Kulanu"), chip("gruen","nimmt an"))}{z(pp("Meretz") + " verlangt den Vize-Bürgermeister", chip("grau","pokert"))}
<div class="row"><button class="btn ghost" type="button">Ablehnen</button><button class="btn ghost" type="button">Andere Koalition</button><button class="btn" type="button">Nachgeben</button></div></section></div>
<div class="mf">{ZU}</div>''', ("Di 30. Oktober 2018, Woche 44", "regulär November 2019", "₪ 30,0 Mio."))

schreibe([("Listen", "Ereignis Listen", listen), ("Stimmteilung", "Stimmteilungsabkommen", stimm), ("Wahlabend", "Wahlabend", wahlabend),
          ("Regierungsbildung", "Regierungsbildung, Sondierung", regbild), ("Koalition", "Verhandlungsfenster, Partner", koal), ("Erweiterung", "Nachverhandlung und Erweiterung", erw),
          ("Verhandlung", "Verhandlungen zwischen Parteien", partv), ("Praesident", "Präsidentenwahl, Nominierung", praes), ("Kommunalwahl", "Kommunalwahl", kom),
          ("Zuschauer", "Regierungsbildung, nicht beteiligt", zusch), ("Verhandler", "Verhandlungsfenster, Verhandler", verh), ("PraesidentWahl", "Präsidentenwahl, Wahltag", praesw)], "ereignisse")
import json
cj = json.load(open(f"{P}/canvas.json"))
for i, f in enumerate(["Listen","Stimmteilung","Wahlabend","Regierungsbildung","Zuschauer","Koalition","Verhandler","Erweiterung","Verhandlung","Praesident","PraesidentWahl","Kommunalwahl"]): cj["boards"][f"{f}.dc.html"]["x"] = i*1520
cj["notes"]["t_ereig"] = {"x": 0, "y": -300, "text": "Ereignisse vor und nach Wahlen", "kind": "title1", "maxW": 18160, "page": "ereignisse"}
json.dump(cj, open(f"{P}/canvas.json", "w"), ensure_ascii=False)
