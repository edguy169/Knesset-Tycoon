from gen import *
from logos import *
from s_partei import z, REGIONEN, zentrale
import json, re
def tab(kopf, zeilen, me=None):
    h = "<thead><tr>" + "".join(f'<th scope="col">{x}</th>' for x in kopf) + "</tr></thead>" if kopf else ""
    return f'<div class="scroll"><table class="tbl">{h}<tbody>' + "".join(f'<tr{" class=me" if i == me else ""}>' + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for i, r in enumerate(zeilen)) + "</tbody></table></div>"
def opt(*o): return "".join(f"<option>{x}</option>" for x in o)
def linie(w, farbe="#0038B8", einheit=""):
    lo, hi = min(w), max(w); sp = (hi - lo) or 1; p = " ".join(f"{i*200/(len(w)-1)+4:.0f},{44-(v-lo)/sp*36:.0f}" for i, v in enumerate(w))
    return f'<svg width="100%" height="50" viewBox="0 0 208 50" preserveAspectRatio="none" role="img" aria-label="Verlauf"><polyline points="{p}" fill="none" stroke="{farbe}" stroke-width="2.5" vector-effect="non-scaling-stroke"/></svg>'
NACH = ("Mo 18. Januar 2016, Woche 3", "regulär November 2019", "₪ 24,3 Mio.")
def kz(t, wert, chipf, chipt, verlauf): return f'<section class="card" style="gap:8px"><div class="row" style="justify-content:space-between"><h3>{t}</h3>{chip(chipf, chipt)}</div><b style="font-size:26px">{wert}</b>{linie(verlauf)}</section>'
PR = [("Tel Aviv-Jaffa","2.810.000","orange"),("Gusch Dan","1.960.000","orange"),("Jerusalem","1.940.000","gelb"),("Bnei Brak","1.630.000","gelb"),("Rischon LeZion","1.610.000","gelb"),("Scharon und Schefela","1.540.000","gelb"),("Petach Tikwa","1.510.000","gelb"),("Netanja","1.490.000","gelb"),("Jerusalemer Berge","1.430.000","gelb"),("Aschdod","1.380.000","gelb"),("Haifa","1.360.000","gruen"),("Karmel","1.120.000","gruen"),("Judäa und Samaria","1.020.000","gruen"),("Negev","970.000","gruen"),("Be'er Scheva","950.000","gruen"),("Nazareth","910.000","gruen"),("Galiläa und Golan","860.000","gruen")]
SI = {"Jerusalem":("rot","angespannt"),"Judäa und Samaria":("rot","angespannt"),"Negev":("gelb","wachsam"),"Be'er Scheva":("gelb","wachsam"),"Aschdod":("gelb","wachsam")}
lage = f'''<div class="head"><h1>Lage des Landes</h1><label class="field" style="flex-direction:row;align-items:center;gap:10px">Verlauf seit<select>{opt("Januar 2015","einem Jahr","vier Jahren")}</select></label></div>
<div class="grid3">{kz("Wachstum","2,6 %","gelb","mittel",[2.5,2.3,2.4,2.6,2.6])}{kz("Arbeitslosigkeit","5,2 %","gruen","niedrig",[5.3,5.4,5.3,5.2,5.2])}{kz("Inflation","−0,6 %","gelb","sehr niedrig",[-1,-1,-.9,-.7,-.6])}
{kz("Defizit im Haushalt","2,1 %","gruen","unter der Grenze",[2.15,2.3,2.2,2.1,2.1])}{kz("Staatsschulden","64,1 %","gelb","mittel",[64.8,64.6,64.5,64.3,64.1])}{kz("Leitzins","0,1 %","gruen","niedrig",[.1,.1,.1,.1,.1])}
<section class="card" style="grid-column:span 2"><h2>Regionen</h2>{tab(["Region","Wohnung mit 4 Zimmern","Sicherheitslage"], [[f"<b>{r}</b>", f"₪ {p}", chip(*SI.get(r, ("gruen","ruhig")))] for r,p,f in PR])}</section>
<div style="display:flex;flex-direction:column;gap:20px"><section class="card"><h2>Haushalt</h2>{z("Ausgaben im Jahr","₪ 326 Mrd.")}{z("Einnahmen im Jahr","₪ 302 Mrd.")}{z("Bonität","A+")}</section>
<section class="card"><h2>Sicherheit</h2>{"".join(z(n, chip(f,t)) for n,f,t in [("Iran","rot","hoch"),("Hisbollah","orange","mittel"),("Hamas","orange","mittel"),("Judäa und Samaria","orange","mittel")])}</section>
<section class="card"><h2>Bevölkerung</h2>{"".join(f'{z(n, f"{v} %")}<div class="bar"><span style="width:{v*3.5}%"></span></div>' for n,v in [("Traditionelle",26),("Säkulares Zentrum",19),("Russischsprachige",13),("Arabische Bürger",13),("Nationalreligiöse",10),("Ultraorthodoxe",9),("Säkulare Peripherie",8),("Drusen",1)])}</section></div></div>'''

T = [("2016",[("14. Mai","Bestätigung der Regierung","blau","Regierung","Bestaetigung")]),("2017",[("20. Januar","neue Regierung in den USA","grau","Ausland","Ressorts")]),
     ("2018",[("24. Juli","Wahlkampf in den Städten beginnt","gelb","Kommunal","WahlkampfKommunal"),("26. September","Listen zu den Kommunalwahlen","gelb","Kommunal","KommunalListen"),("16. Oktober","Stimmteilung in den Städten","gelb","Kommunal","KommunalStimmteilung"),("30. Oktober","Kommunalwahlen in den 10 Großstädten","gelb","Kommunal","Kommunalwahl")]),
     ("2019",[("30. Juli","Wahlkampf beginnt","blau","Knessetwahl","Wahlkampf"),("17. September","Ereignis Listen","blau","Knessetwahl","Listen"),("22. Oktober","Stimmteilungsabkommen","blau","Knessetwahl","Stimmteilung"),("5. November","Knessetwahl","blau","Knessetwahl","Wahlabend")]),("2021",[("12. Mai","Nominierung zur Präsidentenwahl","grau","Präsident","Praesident"),("9. Juni","Präsidentenwahl","grau","Präsident","PraesidentWahl")])]
kal = f'''<div class="head"><h1>Kalender</h1><label class="field" style="flex-direction:row;align-items:center;gap:10px">zeigen<select>{opt("alle Termine","Knessetwahl","Kommunal","Regierung")}</select></label></div>
<div class="grid3"><section class="card" style="grid-column:span 2;gap:20px">{"".join(f'<div><h2 style="padding-bottom:8px">{j}</h2>{tab([], [[f"<b style='display:inline-block;width:120px'>{d}</b>", f"<a style='display:inline-block;width:330px' href={chr(34)}{l}.dc.html{chr(34)}>{t}</a>", chip(f,a)] for d,t,f,a,l in ts])}</div>' for j,ts in T)}</section>
<div style="display:flex;flex-direction:column;gap:20px"><section class="card"><h2>Als Nächstes</h2><b style="font-size:20px">Bestätigung der Regierung</b>{z("14. Mai 2016","in 17 Wochen")}</section><section class="card"><h2>Eigene Vorhaben</h2>{z("Umfrage zum Milieu","fertig am 1. Februar")}{z("Parteizentrale Stufe 5","fertig am 18. April")}</section></div></div>'''
schreibe([("Lage","Lage des Landes",spiel("Lage des Landes","Lage",lage,NACH))], "land")
schreibe([("Kalender","Kalender",spiel("Kalender","Kalender",kal,NACH))], "spiel")

# Wahlkampf gemeinsame Liste und kommunal
LI = ("Mo 19. Januar 2015, Woche 4", "17. März 2015, in 8 Wochen", "₪ 46,2 Mio.", "Awoda")
gb = [("Plakate","ganzes Land","4 Wochen","₪ 280.000","₪ 213.000","₪ 67.000"),("Internet","Säkulares Zentrum","4 Wochen","₪ 2.240.000","₪ 1.702.000","₪ 538.000"),("Kampagnenagentur","groß","bis zur Wahl","₪ 1.350.000","₪ 1.026.000","₪ 324.000")]
wl = f'''<div class="head"><div><h1>Wahlkampf</h1><p>gemeinsame Liste {pp("Zionistische Union")}</p></div><b>Ausgabengrenze ₪ 48,0 Mio., frei ₪ 44,1 Mio.</b></div>
<div class="grid3"><section class="card"><h2>Aktion buchen</h2><label class="field">Werbeart<select>{opt("Internet","Flyer","Plakate","Großveranstaltung")}</select></label><label class="field">Ziel<select>{opt("Säkulares Zentrum","alle Milieus")}</select></label><label class="field">Dauer<select>{opt("1 Woche","4 Wochen")}</select></label>{z("Preis","₪ 560.000")}{z("davon Awoda","₪ 426.000")}{z("davon Hatnua","₪ 134.000")}<button class="btn" type="button">Buchen</button></section>
<section class="card"><h2>Wer zahlt</h2>{z(pp("Awoda"),"76 %")}<div class="bar"><span style="width:76%"></span></div>{z(pp("Hatnua"),"24 %")}<div class="bar"><span style="width:24%"></span></div><span>Jede Partei zahlt nach ihrem Anteil an den sicheren Plätzen der Liste.</span></section>
<section class="card"><h2>Konten</h2>{z(pp("Awoda"),"₪ 46,2 Mio.")}{z(pp("Hatnua"),"₪ 14,9 Mio.")}<h2>Es plant</h2>{z("Awoda","größere Partei der Liste")}</section>
<section class="card" style="grid-column:span 3"><h2>Gebucht</h2>{tab(["Art","Ziel","Dauer","Preis","Awoda","Hatnua"], gb)}</section></div>'''
ANT = [("Tel Aviv-Jaffa",337),("Haifa",211),("Rischon LeZion",189),("Petach Tikwa",176)]
def ts(x): return f"₪ {round(x/1000)*1000:,}".replace(",", ".")
wkm = f'''<div class="head"><div><h1>Wahlkampf</h1><p>Kommunalwahlen am 30. Oktober 2018</p></div></div>
<div class="grid3"><section class="card"><h2>Aktion buchen</h2><label class="field">Stadt<select>{opt("Haifa","Tel Aviv-Jaffa","Rischon LeZion","Petach Tikwa")}</select></label><label class="field">Werbeart<select>{opt("Großveranstaltung","Flyer","Plakate","Internet")}</select></label><label class="field">Termin<select>{opt("21. Oktober","28. Oktober")}</select></label>{z("Preis", ts(1400000*211/346))}<button class="btn" type="button">Buchen</button></section>
<section class="card" style="grid-column:span 2"><h2>Städte</h2>{tab(["Stadt","Kandidat","Agentur","ausgegeben","Aussicht"], [["<b>Tel Aviv-Jaffa</b>","Ron Huldai","mittel",ts(690000),chip("gruen","gute Chance")],["<b>Haifa</b>","Yona Yahav","klein",ts(420000),chip("gelb","offen")],["<b>Rischon LeZion</b>","Kandidat vor Ort","keine",ts(60000),chip("rot","kaum")],["<b>Petach Tikwa</b>","Kandidat vor Ort","keine",ts(85000),chip("orange","eher nicht")]])}</section>
<section class="card" style="grid-column:span 3"><h2>Gebucht</h2>{tab(["Stadt","Art","Dauer","Preis"], [["Tel Aviv-Jaffa","Plakate","4 Wochen",ts(70000*4*337/5882)],["Haifa","Flyer","4 Wochen",ts(15000*4*211/5882)],["Haifa","Kampagnenagentur klein","bis zur Wahl",ts(15000*8*211/5882)]])}</section></div>'''
# Parteizentrale mit Rat
SH = ("Mo 18. Januar 2016, Woche 3", "regulär November 2019", "₪ 14,2 Mio.", "Shas")
pr = f'''<div class="head"><div class="row">{logo("Shas",56)}<div><h1>Parteizentrale</h1><p>Shas, Klientelpartei</p></div></div></div>
<div class="grid3"><section class="card"><h2>Chef</h2><div class="row"><a href="Profil.dc.html">Aryeh Deri</a></div>{z("Typ","Strippenzieher")}{z("Bekanntheit","90")}{z("Beliebtheit","50")}{z("eingesetzt","vom Rat")}</section>
<section class="card" style="grid-column:span 2"><h2>Rat der Weisen</h2>{z("Wer Chef ist","bestimmt der Rat nach jeder Knessetwahl")}{z("Herausforderung des Chefs", chip("gruen","nicht möglich"))}{z("Groll der Gruppen gegen die Partei", chip("gruen","zählt halb"))}{z("strenge Ultraorthodoxe", chip("gruen","wählen die Partei wegen des Rats"))}<h2>Rat ablegen</h2><span>Der Rat gründet dann sofort eine neue Partei und nimmt fast alle ultraorthodoxen Wähler und Politiker mit. Das lässt sich nicht rückgängig machen.</span><button class="btn ghost" type="button" style="align-self:flex-start">Rat ablegen</button></section>
<section class="card" style="grid-column:span 3"><h2>Rabbiner bei anderen Parteien</h2>{tab(["Politiker","Partei","Rabbiner","Anhänger"], [['<a href="Profil.dc.html">Eli Yishai</a>',pp("Yachad"),"eigener Rabbiner", chip("orange","wenige")]])}</section></div>'''
schreibe([("WahlkampfListe","Wahlkampf einer gemeinsamen Liste",spiel("Wahlkampf einer gemeinsamen Liste","Wahlkampf",wl,LI)),("WahlkampfKommunal","Wahlkampf in den Städten",spiel("Wahlkampf in den Städten","Wahlkampf",wkm,("Mo 15. Oktober 2018, Woche 42","regulär November 2019","₪ 28,9 Mio."))),("ParteizentraleRat","Parteizentrale mit Rat",spiel("Parteizentrale mit Rat","Parteizentrale",pr,SH))], "partei", 1750)
# Logos
alle = ["Likud","Awoda","Hatnua","Yesh Atid","Kulanu","Jüdisches Heim","Tkuma","Shas","UTJ","Yisrael Beiteinu","Meretz","Hadash","Ra'am","Balad","Ta'al","Otzma","Yachad","Zehut","Zionistische Union","Vereinte Liste"]
lg = frei("Logos und Zeichen", f'''<div style="min-height:900px;background:#F4F7FC"><div style="max-width:1300px;margin:0 auto;padding:32px 24px;display:flex;flex-direction:column;gap:20px"><h1>Logos und Zeichen</h1>
<section class="card"><h2>Parteien und Listen</h2><div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px">{"".join(f'<div class="row" style="flex-wrap:nowrap">{logo(p,64)}<b>{p}</b></div>' for p in alle)}</div></section>
<section class="card"><h2>Ressorts</h2><div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;color:#0038B8">{"".join(f'<div class="row" style="flex-wrap:nowrap">{ress(r,40)}<b style="color:#0B1B3F">{r}</b></div>' for r in R)}</div></section><section class="card"><h2>Flagge</h2><svg width="176" height="128" viewBox="0 0 220 160" role="img" aria-label="Flagge Israels" style="border:1px solid #D6DEEE"><path fill="#fff" d="M0 0h220v160H0z"/><path fill="#0038B8" d="M0 15h220v25H0zM0 120h220v25H0z"/><path d="M110 51 135 94H85ZM110 109 85 66h50Z" fill="none" stroke="#0038B8" stroke-width="5.500"/></svg></section></div></div>''')
schreibe([("Logos","Logos und Zeichen",lg)], "rahmen")
cj = json.load(open(f"{P}/canvas.json")); B = cj["boards"]
def lege(ns, y=0):
    for i, n in enumerate(ns): B[n+".dc.html"]["x"], B[n+".dc.html"]["y"] = i*1520, y
lege(["Main","MainSpieler","Nachrichten","Karte","Kalender"]); lege(["Milieus","Lage"]); lege(["Menue","Spielstart","Gruendung","Aussehen","Optionen","Speichern","Logos"]); lege(["WahlkampfListe","WahlkampfKommunal","ParteizentraleRat"], 1750)
cj["notes"]["t_partei2"] = {"x":0,"y":1450,"text":"Andere Lagen","kind":"title1","maxW":4480,"page":"partei"}
json.dump(cj, open(f"{P}/canvas.json","w"), ensure_ascii=False)
