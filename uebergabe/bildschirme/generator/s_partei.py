from gen import *
from logos import logo
MIL = ['Säkulares Zentrum', 'Säkulare Peripherie', 'Traditionelle', 'Nationalreligiöse', 'Ultraorthodoxe', 'Russischsprachige', 'Arabische Bürger', 'Drusen']
GROLL = {"gruen": "kein Groll", "gelb": "leicht", "orange": "spürbar", "rot": "stark", "schwarz": "kurz vor dem Bruch"}

def achsen(werte):
    out = ""
    for (n, lo, hi), (w, st) in zip([("Wirtschaft", "Sozialstaat", "freier Markt"), ("Religion und Staat", "säkular", "religiös"), ("Sicherheit und Konflikt", "Verhandlung", "harte Linie"), ("Freiheit und Ordnung", "liberal", "Ordnung"), ("Nation", "antizionistisch", "Nationalstaat")], werte):
        left = (w + 100) / 2
        out += f'''<div style="display:grid;grid-template-columns:minmax(0,1fr) 90px;gap:2px 12px;align-items:center"><span style="grid-column:span 2"><b>{n}</b> {w:+d}</span>
<div style="position:relative;height:22px"><div style="position:absolute;top:10px;left:0;right:0;height:2px;background:#D6DEEC"></div><div style="position:absolute;top:3px;left:calc({left}% - 8px);width:16px;height:16px;border-radius:50%;background:#0038B8"></div></div>
<span class="muted">{st}</span></div>'''
    return out

# Raster Milieus x Anteile
raster_rows = [("Säkulares Zentrum", ["gruen", "gelb", "gruen"], (28, 24, 4)), ("Säkulare Peripherie", ["gruen", "gelb", "gelb"], (7, 6, 1)), ("Traditionelle", ["gelb", "gelb", "gelb"], (9, 7, 2)), ("Russischsprachige", ["gruen", "gruen", "gelb"], (6, 5, 1))]
raster = '<table class="tbl"><thead><tr><th scope="col">Milieu</th><th scope="col">Anteil an den Mitgliedern</th><th scope="col">pragmatisch</th><th scope="col">prinzipientreu</th><th scope="col">kompromisslos</th></tr></thead><tbody>'
for m, g, s in raster_rows:
    raster += f'<tr><td><b>{m}</b></td><td>{sum(s)} %</td>' + "".join(f'<td><b>{y} %</b> {chip(x, GROLL[x])}</td>' for x, y in zip(g, s)) + '</tr>'
raster += '</tbody></table>'

zentrale = f'''<div class="head"><div class="row">{logo("Yesh Atid",56)}<div><h1>Parteizentrale</h1><p>Yesh Atid, Personenpartei</p></div></div>
<div class="row"><select aria-label="Partei" style="min-height:44px;border:1px solid #C5D0E4;border-radius:8px;padding:0 10px;font:inherit;background:#fff"><option>Yesh Atid</option><option>Likud (geschätzt)</option><option>Kulanu (geschätzt)</option></select><a class="btn ghost" href="Anbieten.dc.html">Anschluss oder Fusion anbieten</a><a class="btn" href="Aufstellung.dc.html">Listenaufstellung</a></div></div>
<div class="grid3">
<section class="card"><h2>Chef</h2>
<div class="row"><div data-picture-slot style="width:72px;height:72px;border-radius:50%;background:#E8EEFB;display:flex;align-items:center;justify-content:center;font-size:12px">Porträt</div>
<div><h3><a href="Profil.dc.html">Yair Lapid</a></h3><span class="muted">Überzeugter, pragmatisch, Säkulares Zentrum</span></div></div>
<div class="row" style="justify-content:space-between"><span>Bekanntheit</span><b>95</b></div><div class="row" style="justify-content:space-between"><span>Beliebtheit</span><b>46</b></div></section>
<section class="card"><h2>Stand</h2>
<div class="row" style="justify-content:space-between"><span>Sitze</span><b>19</b></div>
<div class="row" style="justify-content:space-between"><span>öffentliche Umfrage</span><b>12 Sitze</b></div>
<div class="row" style="justify-content:space-between"><span>Zielmilieus</span><b>Säkulares Zentrum</b></div></section>
<section class="card"><h2>Flügel</h2>
<span>zurzeit keiner</span></section>
<section class="card" style="grid-column:span 2"><div class="row" style="justify-content:space-between"><h2>Gruppen der Partei</h2></div>{raster}</section>
<section class="card"><h2>Position und Stufen</h2>{achsen([(20,"Kernachse"),(-65,"Kernachse"),(5,"Nebenachse"),(-30,"Nebenachse"),(35,"Nebenachse")])}</section>
</div>'''

pol = [("Yair Lapid", "Yesh Atid", "Überzeugter", "Vorsitz", "", 95, 46, "gruen", "gruen", ""),
       ("Yael German", "Yesh Atid", "Überzeugter", "", "", 40, 55, "gruen", "gelb", ""),
       ("Meir Cohen", "Yesh Atid", "Loyalist", "", "", 35, 55, "gruen", "gruen", ""),
       ("Ofer Shelah", "Yesh Atid", "Überzeugter", "", "Verteidigung", 35, 50, "gelb", "orange", ""),
       ("Yaakov Peri", "Yesh Atid", "Karrierist", "", "Inneres", 50, 50, "gelb", "gelb", ""),
       ("Benjamin Netanyahu", "Likud", "Egoist", "Ministerpräsident", "", 99, 57, "gruen", "gruen", ""),
       ("Gideon Sa'ar", "Likud", "Egoist", "", "", 80, 56, "rot", "schwarz", ""),
       ("Moshe Kahlon", "Kulanu", "Karrierist", "Vorsitz", "Finanzen", 80, 47, "gruen", "gruen", ""),
       ("Aryeh Deri", "Shas", "Strippenzieher", "Vorsitz", "", 90, 50, "gruen", "gruen", ""),
       ("Avigdor Lieberman", "Yisrael Beiteinu", "Volkstribun", "Außenminister", "Verteidigung", 95, 51, "gelb", "gruen", "")]
pz = "".join(f'<tr{" class=me" if pa=="Yesh Atid" and n=="Yair Lapid" else ""}><td><a href="Profil.dc.html">{n}</a></td><td>{pp(pa) if pa!="parteilos" else "parteilos"}</td><td>{t}</td><td>{a or "–"}</td><td>{an or "–"}</td><td>{b}</td><td>{be}</td><td>{chip(g1, GROLL[g1])}</td><td>{chip(g2, GROLL[g2])}</td></tr>' for n, pa, t, a, an, b, be, g1, g2, x in pol)
politiker = f'''<div class="head"><div><h1>Politiker</h1></div>
<label class="field" style="flex-direction:row;align-items:center;gap:10px">Partei<select><option>alle</option><option>Yesh Atid</option><option>Likud</option></select></label></div>
<section class="card"><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Name</th><th scope="col">Partei</th><th scope="col">Typ</th><th scope="col">Amt</th><th scope="col">Anspruch</th><th scope="col">Bekanntheit</th><th scope="col">Beliebtheit</th><th scope="col">Groll gegen Partei</th><th scope="col">Groll gegen Chef</th></tr></thead><tbody>{pz}
<tr><td><a href="Profil.dc.html">Silvan Shalom</a></td><td>{pp("Likud")}</td><td>Karrierist</td><td>–</td><td>–</td><td>80</td><td>45</td><td colspan="2">{chip("grau","gesperrt, noch 14 Wochen")}</td></tr>
</tbody></table></div></section>'''

profil = f'''<div class="head"><div><h1>Yair Lapid</h1><p>{pp("Yesh Atid")}, Vorsitz</p></div><a class="btn ghost" href="Politiker.dc.html">Alle Politiker</a></div>
<div class="grid3">
<section class="card"><div data-picture-slot style="width:100%;aspect-ratio:1/1;border-radius:12px;background:#E8EEFB;display:flex;align-items:center;justify-content:center">Porträt</div>
<table class="tbl"><tbody>
<tr><td class="muted">Milieu</td><td>Säkulares Zentrum</td></tr><tr><td class="muted">Anteil</td><td>pragmatisch</td></tr>
<tr><td class="muted">Typ</td><td>Überzeugter</td></tr><tr><td class="muted">Heimatstadt</td><td>Tel Aviv-Jaffa</td></tr>
<tr><td class="muted">Jahrgang</td><td>1963</td></tr><tr><td class="muted">Bekanntheit</td><td>95</td></tr><tr><td class="muted">Beliebtheit</td><td>46</td></tr>
</tbody></table></section>
<section class="card" style="grid-column:span 2"><h2>Lebenslauf</h2>
<table class="tbl"><thead><tr><th scope="col">Zeit</th><th scope="col">Station</th></tr></thead><tbody>
<tr><td>2012</td><td>gründet Yesh Atid</td></tr><tr><td>2013</td><td>Spitzenkandidat, 19 Sitze</td></tr>
<tr><td>2013 bis 2014</td><td>Finanzminister in der Regierung Netanyahu</td></tr><tr><td>Dezember 2014</td><td>entlassen, die Regierung bricht</td></tr>
<tr><td>2015</td><td>Spitzenkandidat zur 20. Knesset</td></tr></tbody></table>
<h2>Beliebtheit</h2>
<svg width="100%" height="120" viewBox="0 0 600 120" preserveAspectRatio="none" role="img" aria-label="Verlauf der Beliebtheit, von 58 auf 46 gefallen"><polyline points="0,40 100,42 200,55 300,70 400,66 500,78 600,74" fill="none" stroke="#0038B8" stroke-width="3"/><line x1="0" y1="119" x2="600" y2="119" stroke="#D6DEEC"/></svg>
<div class="row" style="justify-content:space-between"><span>Januar 2013, 58</span><b>Januar 2015, 46</b></div>
</section>
</div>'''

anw = [("Eyal Mizrahi", "parteilos", "Karrierist", "gruen", "beste Wahl für ihn"), ("Ronit Ben-Ami", "parteilos", "Überzeugter", "gruen", "beste Wahl für sie"),
       ("Erel Margalit", "Awoda", "Egoist", "gelb", "käme, ginge aber lieber woandershin"), ("Noam Harel", "parteilos", "Karrierist", "gelb", "käme, ginge aber lieber woandershin"),
       ("Yaakov Litzman", "UTJ", "Loyalist", "rot", "kommt nicht"), ("Moriya Weinberg", "Otzma", "Überzeugter", "rot", "kommt nicht"), ("Hodaya Amitai", "Tkuma", "Loyalist", "rot", "kommt nicht"), ("Samah Hamdan", "Ra'am", "Karrierist", "rot", "kommt nicht")]
az = "".join(f'<tr><td><a href="Profil.dc.html">{n}</a></td><td>{pp(pa) if pa!="parteilos" else "parteilos"}</td><td>{t}</td><td>{chip(f, x)}</td><td><div class="row"><button class="btn{" off" if f=="rot" else ""}" type="button" style="white-space:nowrap">Anbieten</button></div></td></tr>' for n, pa, t, f, x in anw)
anwerben = f'''<div class="head"><div><h1>Anwerben</h1></div></div>
<div class="grid3">
<section class="card" style="grid-column:span 2"><h2>Politiker anderer Parteien und Parteilose</h2><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Name</th><th scope="col">jetzt</th><th scope="col">Typ</th><th scope="col">Aussicht</th><th scope="col"></th></tr></thead><tbody>{az}</tbody></table></div></section>
<section class="card"><h2>Angebot an Ronit Ben-Ami</h2>
<label class="field">Art<select><option>Zusage für nach der Wahl</option><option>Amt sofort</option><option>Kandidatur bei einer Kommunalwahl</option></select></label>
<label class="field">Amt<select><option>Inneres</option><option>Gesundheit</option></select></label>
<span>{chip("gruen","beste Wahl für sie")}</span><button class="btn" type="button">Angebot schicken</button></section>
<section class="card" style="grid-column:span 3"><h2>Bewerbungen</h2>
<div class="row" style="justify-content:space-between"><div><h3>Noa Shapira möchte zu Yesh Atid</h3><span class="muted">parteilos, Säkulare Peripherie, pragmatisch</span></div><div class="row"><button class="btn ghost" type="button">Ablehnen</button><button class="btn" type="button">Aufnehmen</button></div></div></section>
</div>'''

bars = "".join(f'<rect x="{i*48+8}" y="{120-h}" width="32" height="{h}" fill="#0038B8"/>' for i, h in enumerate([60, 64, 66, 70, 72, 78, 84, 90, 96, 100, 104, 110]))
mitglieder = f'''<div class="head"><div><h1>Mitglieder</h1><p>zusammen 3.750, höchstens möglich 77.000</p></div></div>
<div class="grid3">
<section class="card" style="grid-column:span 2"><h2>Mitglieder je Milieu und Anteil</h2><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Milieu</th><th scope="col">pragmatisch</th><th scope="col">prinzipientreu</th><th scope="col">kompromisslos</th><th scope="col">zusammen</th></tr></thead><tbody>
<tr><td>Säkulares Zentrum</td><td>1.070</td><td>910</td><td>150</td><td>2.130</td></tr>
<tr><td>Säkulare Peripherie</td><td>260</td><td>220</td><td>40</td><td>520</td></tr>
<tr><td>Russischsprachige</td><td>230</td><td>170</td><td>20</td><td>420</td></tr>
<tr><td>Traditionelle</td><td>330</td><td>290</td><td>60</td><td>680</td></tr>
</tbody></table></div></section>
<section class="card"><h2>Seit Spielbeginn</h2>
<div class="row" style="justify-content:space-between"><span>Eintritte</span><b>+41</b></div>
<div class="row" style="justify-content:space-between"><span>Anwerbebüro</span><span>26</span></div><div class="row" style="justify-content:space-between"><span>Werbung</span><span>15</span></div>
<div class="row" style="justify-content:space-between"><span>Austritte</span><b>−11</b></div>
<div class="row" style="justify-content:space-between"><span>natürlicher Abgang</span><span>8</span></div><div class="row" style="justify-content:space-between"><span>Enttäuschung</span><span>3</span></div></section>
<section class="card" style="grid-column:span 3"><h2>Verlauf</h2><table class="tbl"><thead><tr><th scope="col">Woche 1</th><th scope="col">Woche 2</th><th scope="col">Woche 3</th><th scope="col">Woche 4</th></tr></thead><tbody><tr><td>3.720</td><td>3.731</td><td>3.740</td><td><b>3.750</b></td></tr></tbody></table></section>
</div>'''

def z(a, b): return f'<div class="row" style="justify-content:space-between"><span>{a}</span>{b if b.startswith("<") else "<b>"+b+"</b>"}</div>'
gebaeude = f'''<div class="head"><div><h1>Gebäude</h1></div><b>laufende Ausgaben, frei ₪ 24,8 Mio.</b></div>
<div class="grid3">
<section class="card"><div class="row" style="justify-content:space-between"><h2>Parteizentrale</h2>{chip("blau","Stufe 4")}</div>
{z("Auslastung", chip("gelb","105 %"))}<div class="bar"><span style="width:100%;background:#E0A100"></span></div>
<span>Die Partei ist etwas zu groß für diese Zentrale. Werbung wirkt deshalb 2 % schwächer.</span>
{z("Auslastung nach Ausbau", chip("gruen","53 %"))}{z("Auslastung nach Abstufen", chip("rot","191 %"))}{z("Unterhalt in der Woche", "₪ 129.000")}
<button class="btn" type="button">Auf Stufe 5, ₪ 1,3 Mio., 39 Wochen</button><button class="btn ghost" type="button">Auf Stufe 3 abstufen</button></section>
<section class="card"><div class="row" style="justify-content:space-between"><h2>Anwerbebüro</h2>{chip("blau","groß")}</div>
{z("neue Mitglieder in der Woche", "etwa 13")}{z("Unterhalt in der Woche", "₪ 1.080")}
<button class="btn off" type="button">höchste Stufe</button><button class="btn ghost" type="button">Abreißen</button></section>
<section class="card"><div class="row" style="justify-content:space-between"><h2>Propaganda Center</h2>{chip("grau","nicht gebaut")}</div>
{z("Werbung", "stärker")}{z("Bekanntheit der Politiker", "wächst schneller")}{z("Unterhalt in der Woche", "₪ 25.000")}
<button class="btn" type="button">Bauen, ₪ 3 Mio., 26 Wochen</button></section>
</div>'''

finanzen = f'''<div class="head"><div><h1>Finanzen</h1></div></div>
<div class="grid3">
<section class="card"><h2>Einnahmen im Monat</h2>{z("Staatsgeld", "₪ 1.644.000")}{z("Beiträge", "₪ 20.000")}<h2>Ausgaben im Monat</h2>{z("Unterhalt der Gebäude", "₪ 564.000")}</section>
<section class="card"><h2>Ausgabengrenzen</h2>{z("laufende Ausgaben 2015", "frei ₪ 24,8 Mio.")}<div class="bar"><span style="width:21%"></span></div>
{z("Wahlkampf", "frei ₪ 41,5 Mio.")}<div class="bar"><span style="width:10%"></span></div></section>
<section class="card"><h2>Rücklage</h2>{z("Stand", "₪ 0")}{z("Zins im Jahr", "1,05 %")}
<label class="field">Betrag<input value="10.000.000"></label><div class="row"><button class="btn ghost" type="button">Einzahlen</button><button class="btn off" type="button">Auszahlen</button></div></section>
<section class="card" style="grid-column:span 2"><h2>Kredit vom Staat</h2>
<div class="grid2" style="gap:12px">{z("Rahmen", "₪ 30,7 Mio.")}{z("Schuld", "₪ 0")}{z("Zins im Jahr", "2,1 %")}{z("Monatsrate", "₪ 0")}</div>
<div class="row"><label class="field" style="flex:1">Betrag<input value="500.000"></label><button class="btn" type="button" style="align-self:flex-end">Aufnehmen</button><button class="btn off" type="button" style="align-self:flex-end">Zurückzahlen</button></div></section>
<section class="card"><h2>Staatskontrolleur</h2><span>noch kein Prüfbericht</span><h2>Großspenden</h2><span>kein Angebot</span></section>
</div>'''

REGIONEN = ["Tel Aviv-Jaffa", "Jerusalem", "Haifa", "Rischon LeZion", "Petach Tikwa", "Aschdod", "Netanja", "Be'er Scheva", "Bnei Brak", "Nazareth", "Gusch Dan", "Scharon und Schefela", "Karmel", "Galiläa und Golan", "Jerusalemer Berge", "Judäa und Samaria", "Negev"]
REGOPT = "".join(f"<option>{r}</option>" for r in REGIONEN)
wk = [("Plakate", "Tel Aviv-Jaffa", "4 Wochen", "₪ 16.000"), ("Internet", "Säkulares Zentrum", "3 Wochen", "₪ 1.680.000"), ("Großveranstaltung", "Tel Aviv-Jaffa", "7. März", "₪ 1.364.000"), ("Kampagnenagentur", "groß", "10 Wochen bis zur Wahl", "₪ 1.350.000")]
wz = "".join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in wk)
wahlkampf = f'''<div class="head"><div><h1>Wahlkampf</h1><p>Frist bis zur Wahl am 17. März</p></div><b>Ausgabengrenze ₪ 45,9 Mio., frei ₪ 41,5 Mio.</b></div>
<div class="grid3">
<section class="card"><h2>Aktion buchen</h2>
<label class="field">Werbeart<select><option>Flyer</option><option selected>Plakate</option><option>Internet</option><option>Großveranstaltung</option></select></label>
<label class="field">Ziel<select><option>ganzes Land</option>{REGOPT}</select></label>
<label class="field">Dauer<select><option>2 Wochen</option><option selected>4 Wochen</option></select></label>
{z("Preis", "₪ 280.000")}<button class="btn" type="button">Buchen</button></section>
<section class="card"><h2>Kampagnenagentur</h2>
<table class="tbl"><thead><tr><th scope="col">Stufe</th><th scope="col">in der Woche</th><th scope="col"></th></tr></thead><tbody><tr><td>klein</td><td>₪ 15.000</td><td></td></tr><tr><td>mittel</td><td>₪ 45.000</td><td></td></tr><tr class="me"><td>groß</td><td>₪ 135.000</td><td>{chip("blau","gebucht")}</td></tr><tr><td>gigantisch</td><td>₪ 405.000</td><td></td></tr></tbody></table>
<button class="btn off" type="button">je Wahl nur einmal</button></section>
<section class="card"><h2>Großveranstaltungen</h2><table class="tbl"><tbody><tr><td>7. März</td><td>Yesh Atid in Tel Aviv-Jaffa</td></tr><tr><td>10. März</td><td>Likud in Jerusalem</td></tr><tr><td>14. März</td><td>Zionistische Union in Haifa</td></tr></tbody></table></section>
<section class="card" style="grid-column:span 3"><h2>Gebucht</h2><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Art</th><th scope="col">Ziel</th><th scope="col">Dauer</th><th scope="col">Preis</th></tr></thead><tbody>{wz}</tbody></table></div></section>
</div>'''

inst = [("Likud", 23, 24, 25), ("Zionistische Union", 24, 23, 25), ("Yesh Atid", 12, 12, 12), ("Vereinte Liste", 12, 12, 12), ("Jüdisches Heim", 14, 13, 12), ("Kulanu", 9, 9, 9), ("Shas", 8, 8, 8), ("UTJ", 7, 7, 7), ("Yisrael Beiteinu", 6, 7, 5), ("Meretz", 5, 5, 5)]
iz = "".join(f'<tr{" class=me" if n=="Yesh Atid" else ""}><td>{pp(n)}</td><td>{a}</td><td>{b}</td><td>{c}</td><td><b>{round((a+b+c)/3)}</b></td></tr>' for n, a, b, c in inst)
umfragen = f'''<div class="head"><div><h1>Umfragen</h1></div></div>
<div class="grid3">
<section class="card"><h2>Umfrage bestellen</h2>
<label class="field">Stufe<select><option>Wahlabsicht</option><option>Milieu</option><option>Milieu im Detail</option><option>Gesetz</option></select></label>
<label class="field">Befragte<select><option>1.000</option></select></label>
<label class="field">Gebiet<select><option>landesweit</option>{REGOPT}</select></label>
<div class="row" style="justify-content:space-between"><span>Preis</span><b>₪ 40.000</b></div><button class="btn" type="button">Bestellen</button></section>
<section class="card" style="grid-column:span 2"><div class="row" style="justify-content:space-between"><h2>Öffentliche Umfrage, 16. Januar</h2></div>
<div class="scroll"><table class="tbl"><thead><tr><th scope="col">Liste</th><th scope="col">Institut A</th><th scope="col">Institut B</th><th scope="col">Institut C</th><th scope="col">Schnitt</th></tr></thead><tbody>{iz}</tbody></table></div></section>
<section class="card" style="grid-column:span 3"><h2>Eigene Umfrage, Wahlabsicht, 12. Januar</h2><span class="muted">1.000 Befragte, Messfehler ± 3 Punkte</span>
<svg width="100%" height="120" viewBox="0 0 600 120" preserveAspectRatio="none" role="img" aria-label="Yesh Atid in den eigenen Umfragen zwischen 10 und 13 Sitzen"><polyline points="0,70 120,62 240,66 360,58 480,54 600,56" fill="none" stroke="#14A3C7" stroke-width="3"/><polyline points="0,30 120,34 240,28 360,36 480,40 600,38" fill="none" stroke="#1F4FA3" stroke-width="3"/></svg>
<div class="row muted"><span>{pp("Yesh Atid")} 12 Sitze</span><span>{pp("Likud")} 24 Sitze</span></div></section>
<section class="card" style="grid-column:span 3"><h2>Umfrage zum Milieu, Säkulares Zentrum, 12. Januar</h2><div class="row" style="gap:28px"><span>Wahlbeteiligung <b>76 %</b></span><span>{pp("Zionistische Union")} <b>38 %</b></span><span>{pp("Yesh Atid")} <b>22 %</b></span><span>{pp("Meretz")} <b>12 %</b></span></div></section>
</div>'''

NACH = ("Mo 18. Januar 2016, Woche 3", "regulär November 2019", "₪ 24,3 Mio.")
VOR19 = ("Mo 9. September 2019, Woche 37", "5. November 2019, in 8 Wochen", "₪ 31,8 Mio.")
pt = [("Hatnua", "gruen", "will reden"), ("Kulanu", "gelb", "vielleicht"), ("Meretz", "rot", "will nicht reden"), ("Awoda", "rot", "will nicht reden")]
anbieten = f"""<div class="head"><h1>Anschluss oder Fusion anbieten</h1><a class="btn ghost" href="Parteizentrale.dc.html">Zurück</a></div>
<div class="grid2"><section class="card"><h2>Partei</h2><table class="tbl"><tbody>{"".join(f'<tr{" class=me" if n=="Hatnua" else ""}><td>{pp(n)}</td><td>{chip(f,t)}</td><td><button class="btn{" off" if f=="rot" else " ghost"}" type="button">Wählen</button></td></tr>' for n,f,t in pt)}</tbody></table></section>
<section class="card"><h2>Angebot an Hatnua</h2><label class="field">Form<select><option>Anschluss an Yesh Atid</option><option>Fusion zu einer neuen Partei</option></select></label>
<div class="grid2" style="gap:12px"><label class="field">Plätze für Hatnua<select><option>2 unter den ersten 15</option><option>3 unter den ersten 15</option></select></label><label class="field">Chef<select><option>Lapid</option><option>Livni</option></select></label></div>
<label class="field">Zusage<select><option>Ministeramt für Livni</option><option>keine</option></select></label><label class="field">Gesetz<select><option>Friedensverhandlungen mit der Autonomiebehörde</option><option>keines</option></select></label>
<div class="row" style="justify-content:space-between"><span>Aussicht</span>{chip("gelb","vielleicht")}</div><div class="row" style="justify-content:space-between"><span>Groll eigener Gruppen</span>{chip("gelb","leicht")}</div><button class="btn" type="button">Angebot schicken</button></section></div>"""
ag = [("Säkulares Zentrum, pragmatisch", 30, 4, "gruen", "zufrieden"), ("Säkulares Zentrum, prinzipientreu", 25, 3, "gruen", "zufrieden"), ("Säkulare Peripherie, pragmatisch", 13, 2, "gruen", "zufrieden"), ("Traditionelle, pragmatisch", 18, 1, "orange", "bekommt Groll"), ("Russischsprachige, pragmatisch", 14, 2, "gruen", "zufrieden")]
aufst = f"""<div class="head"><h1>Listenaufstellung</h1><a class="btn ghost" href="Parteizentrale.dc.html">Zurück</a></div>
<section class="card"><div class="row" style="justify-content:space-between"><h2>Aussichtsreiche Plätze</h2><b>12 von 12 vergeben</b></div><table class="tbl"><thead><tr><th scope="col">Gruppe</th><th scope="col">Anteil an den Mitgliedern</th><th scope="col">Plätze</th><th scope="col">Wirkung</th></tr></thead><tbody>
{"".join(f'<tr><td><b>{g}</b></td><td>{a} %</td><td><div class="row"><button class="btn ghost" type="button" aria-label="ein Platz weniger für {g}">−</button><b>{n}</b><button class="btn ghost" type="button" aria-label="ein Platz mehr für {g}">+</button></div></td><td>{chip(f,t)}</td></tr>' for g,a,n,f,t in ag)}</tbody></table>
<div class="row" style="justify-content:flex-end"><button class="btn ghost" type="button">Nach Anteil verteilen</button><a class="btn" href="Parteizentrale.dc.html">Festlegen</a></div></section>"""
S = [("Parteizentrale", "Parteizentrale", zentrale), ("Politiker", "Politiker", politiker), ("Profil", "Politikerprofil", profil), ("Anwerben", "Anwerben", anwerben),
     ("Mitglieder", "Mitglieder", mitglieder), ("Gebaeude", "Gebäude", gebaeude), ("Finanzen", "Finanzen", finanzen), ("Wahlkampf", "Wahlkampf", wahlkampf), ("Umfragen", "Umfragen", umfragen), ("Anbieten", "Anschluss oder Fusion anbieten", anbieten), ("Aufstellung", "Listenaufstellung", aufst)]
AUF = {"Profil": "Politiker", "Anbieten": "Parteizentrale", "Aufstellung": "Parteizentrale"}
DAT = {"Anwerben": NACH, "Anbieten": NACH, "Aufstellung": VOR19}
schreibe([(f, t, spiel(t, AUF.get(f, f), h, DAT.get(f, DATUM))) for f, t, h in S], "partei")
import json
cj = json.load(open(f"{P}/canvas.json")); cj["notes"]["t_partei"] = {"x": 0, "y": -300, "text": "Eigene Partei", "kind": "title1", "maxW": 16640, "page": "partei"}
json.dump(cj, open(f"{P}/canvas.json", "w"), ensure_ascii=False)
