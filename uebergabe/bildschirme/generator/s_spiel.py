from gen import *

NACH = ("Mo 18. Januar 2016, Woche 3", "regulär November 2019", "₪ 24,3 Mio.")
def abfrage(t, k): return f'<div class="row" style="justify-content:space-between"><h3>{t}</h3><div class="row">{k}</div></div>'
MELD = [("Yoav Galant tritt aus Kulanu aus.", "Grund ist ein Posten, den er nicht bekam", "blau", "Austritt", "17. Januar"),
        ("Protest der Säkularen Peripherie in Be'er Scheva.", "Anlass Wohnpreise, etwa 4.000 Teilnehmer", "orange", "Protest", "16. Januar"),
        ("Shas verhindert den Verkehr am Schabbat gegen Likud.", "Schutz für Ultraorthodoxe", "blau", "Regierung", "15. Januar"),
        ("Anschlag in Tel Aviv vereitelt.", "Der Schin Bet nimmt zwei Verdächtige fest", "rot", "Sicherheit", "15. Januar"),
        ("Ermittlung gegen Silvan Shalom, Likud.", "Verdacht auf Bestechung", "grau", "Skandal", "14. Januar"),
        ("Sicherheit ist den Wählern wieder wichtiger.", "Die Achse steigt bei Traditionellen und Russischsprachigen", "grau", "Achsen", "13. Januar"),
        ("Avigdor Lieberman besucht ein Altersheim in Aschdod.", "PR-Aktion", "gruen", "PR-Aktion", "12. Januar")]
nachr = f'''<div class="head"><h1>Nachrichten</h1><a class="btn ghost" href="#">Monatsbilanz Dezember</a></div>
<div class="tabs"><a class="on" href="#">Alle</a><a href="#">Angebote und Abfragen</a><a href="#">Parteien und Politiker</a><a href="#">Proteste und Sicherheit</a><a href="#">Ausland</a></div>
<div class="grid3">
<section class="card" style="grid-column:span 2"><h2>Angebote und Abfragen</h2>
{abfrage("Hatnua bietet einen Anschluss an", '<a class="btn" href="Verhandlung.dc.html">Verhandeln</a>')}
{abfrage("Netanyahu fragt nach einem Eintritt in die Regierung", '<a class="btn" href="Koalition.dc.html">Verhandeln</a>')}
{abfrage("Ofer Shelah fordert den Vorsitz heraus", '<button class="btn ghost" type="button">Annehmen</button><button class="btn" type="button">Ablehnen</button>')}</section>
<section class="card"><h2>Lager in den Umfragen</h2>
<div class="row" style="justify-content:space-between"><span>rechtes Lager</span><b>63</b></div><div class="bar"><span style="width:52.5%"></span></div>
<div class="row" style="justify-content:space-between"><span>Mitte und links</span><b>33</b></div><div class="bar"><span style="width:27.5%"></span></div>
<div class="row" style="justify-content:space-between"><span>ohne Empfehlung</span><b>24</b></div><div class="bar"><span style="width:20%"></span></div></section>
<section class="card" style="grid-column:span 2"><h2>Zeitung, Woche 3</h2><table class="tbl"><thead><tr><th scope="col">Meldung</th><th scope="col">Bereich</th><th scope="col">Datum</th></tr></thead><tbody>
{"".join(f'<tr><td><b>{t}</b> {x}</td><td>{chip(f,b)}</td><td>{d}</td></tr>' for t,x,f,b,d in MELD)}</tbody></table></section>
<section class="card"><h2>Angekündigt</h2><table class="tbl"><tbody>
<tr><td>14. Mai 2016</td><td><a href="Bestaetigung.dc.html">Bestätigung der Regierung</a></td></tr><tr><td>26. September 2018</td><td><a href="KommunalListen.dc.html">Listen, kommunal</a></td></tr><tr><td>16. Okt. 2018</td><td><a href="KommunalStimmteilung.dc.html">Stimmteilung, kommunal</a></td></tr><tr><td>30. Okt. 2018</td><td><a href="Kommunalwahl.dc.html">Kommunalwahlen</a></td></tr>
<tr><td>17. Sept. 2019</td><td><a href="Listen.dc.html">Ereignis Listen</a></td></tr><tr><td>5. Nov. 2019</td><td>Knessetwahl</td></tr><tr><td>Mai 2021</td><td><a href="Praesident.dc.html">Präsidentenwahl</a></td></tr></tbody></table></section>
</div>'''


GRENZE = [(35.105,33.09),(35.25,33.10),(35.42,33.06),(35.52,33.12),(35.57,33.28),(35.75,33.33),(35.82,33.28),(35.89,33.20),(35.85,33.08),(35.83,32.95),(35.79,32.78),(35.65,32.68),(35.57,32.64),(35.55,32.40),(35.55,32.00),(35.52,31.77),(35.47,31.60),(35.42,31.35),(35.40,31.10),(35.38,30.95),(35.33,30.80),(35.20,30.50),(35.15,30.20),(35.05,29.90),(34.98,29.60),(34.96,29.55),(34.90,29.49),(34.87,29.75),(34.73,30.17),(34.52,30.60),(34.40,30.90),(34.27,31.22),(34.37,31.35),(34.49,31.53),(34.53,31.59),(34.55,31.67),(34.64,31.80),(34.70,31.93),(34.76,32.07),(34.80,32.20),(34.85,32.33),(34.88,32.45),(34.92,32.62),(34.95,32.75),(34.96,32.83),(35.02,32.82),(35.07,32.93),(35.09,33.00)]
STAEDTE = [("Nazareth",35.30,32.70,1),("Haifa",35.00,32.79,1),("Netanja",34.86,32.32,1),("Tel Aviv-Jaffa",34.78,32.08,-1),("Bnei Brak",34.83,32.09,0),("Petach Tikwa",34.89,32.09,1),("Rischon LeZion",34.80,31.96,1),("Jerusalem",35.22,31.77,1),("Aschdod",34.65,31.80,-1),("Be'er Scheva",34.79,31.25,1)]
def _xy(lon,lat): return ((lon-34.15)*260, (33.40-lat)*260*1.18)
def _pfad(pts): return "M " + " L ".join(f"{_xy(*p)[0]:.1f} {_xy(*p)[1]:.1f}" for p in pts) + " Z"
_c = ""
for n,lon,lat,seite in STAEDTE:
    x,y=_xy(lon,lat); _c += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#0038B8"/>'
    if n=="Bnei Brak": _c += f'<text x="{x:.1f}" y="{y-10:.1f}" font-family="Heebo,sans-serif" font-size="13" fill="#0B1B3F">{n}</text>'
    if seite: _c += f'<text x="{x+(10 if seite>0 else -10):.1f}" y="{y+4:.1f}" text-anchor="{"start" if seite>0 else "end"}" font-family="Heebo,sans-serif" font-size="13" fill="#0B1B3F">{n}</text>'
from shapely.geometry import Polygon, Point, MultiPoint
from shapely.ops import voronoi_diagram, unary_union
LAND = Polygon(GRENZE).buffer(0)
JS = Polygon([(35.21,32.55),(35.38,32.52),(35.62,32.40),(35.62,31.35),(35.22,31.36),(34.90,31.38),(34.95,31.60),(35.02,31.72),(35.17,31.72),(35.17,31.86),(35.00,31.88),(34.97,32.15),(35.00,32.40),(35.10,32.52)]).buffer(0).intersection(LAND)
REST = LAND.difference(JS)
KERNE = {"Galiläa und Golan": [(35.15,33.02),(35.40,32.95),(35.70,33.05),(35.45,32.75),(35.35,32.58),(35.50,32.50),(35.72,32.80),(35.22,32.88)],
         "Karmel": [(35.05,32.74),(34.95,32.58),(35.12,32.62),(35.02,32.46),(34.91,32.47),(35.07,32.84)],
         "Scharon und Schefela": [(34.90,32.33),(34.93,32.20),(34.93,31.92),(34.80,31.83),(34.90,31.75)],
         "Gusch Dan": [(34.80,32.05),(34.82,32.13)], "Jerusalemer Berge": [(35.08,31.78),(35.00,31.72),(35.22,31.79)],
         "Negev": [(34.60,31.62),(34.75,31.50),(34.85,31.36),(34.45,31.30),(34.80,30.90),(35.10,31.10),(35.35,31.20),(35.00,30.30),(34.95,29.80)]}
pts = [(r, p) for r, ps in KERNE.items() for p in ps]
zellen = list(voronoi_diagram(MultiPoint([p for _, p in pts]), envelope=LAND.buffer(1)).geoms)
FL = {r: unary_union([z for z in zellen if any(z.contains(Point(p)) for rr, p in pts if rr == r)]).intersection(REST) for r in KERNE}
FL["Judäa und Samaria"] = JS
STARK = {"Galiläa und Golan": "Vereinte Liste", "Karmel": "Likud", "Scharon und Schefela": "Likud", "Gusch Dan": "Likud", "Jerusalemer Berge": "Likud", "Negev": "Likud", "Judäa und Samaria": "Jüdisches Heim",
         "Jerusalem": "Likud", "Tel Aviv-Jaffa": "Zionistische Union", "Bnei Brak": "UTJ", "Rischon LeZion": "Likud", "Petach Tikwa": "Likud", "Netanja": "Likud", "Haifa": "Zionistische Union", "Nazareth": "Vereinte Liste", "Aschdod": "Likud", "Be'er Scheva": "Likud"}
def ringe(g):
    return [list(x.exterior.coords) for x in (g.geoms if hasattr(g, "geoms") else [g]) if x.geom_type == "Polygon" and x.area > 0.0005]
_f = "".join(f'<path d="{_pfad(ri)}" fill="{FARBE[STARK[r]]}" fill-opacity=".28" stroke="#fff" stroke-width="2.5" stroke-linejoin="round" style="cursor:pointer"><title>{r}</title></path>' for r, g in FL.items() for ri in ringe(g))
def ort(t, lon, lat, anker="middle"): return f'<text x="{_xy(lon,lat)[0]:.1f}" y="{_xy(lon,lat)[1]:.1f}" text-anchor="{anker}" font-family="Heebo,sans-serif" font-size="12.5" font-weight="600" fill="#46516A">{t}</text>'
_c = ""
for n,lon,lat,seite in STAEDTE:
    x,y=_xy(lon,lat); an = n=="Haifa"
    _c += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{8 if an else 6}" fill="{FARBE[STARK[n]]}" stroke="{"#0B1B3F" if an else "#fff"}" stroke-width="2" style="cursor:pointer"><title>{n}</title></circle>'
    if n=="Bnei Brak": _c += f'<text x="{x:.1f}" y="{y-10:.1f}" font-family="Heebo,sans-serif" font-size="13" fill="#0B1B3F">{n}</text>'
    if seite: _c += f'<text x="{x+(11 if seite>0 else -11):.1f}" y="{y+4:.1f}" text-anchor="{"start" if seite>0 else "end"}" font-family="Heebo,sans-serif" font-size="13" fill="#0B1B3F">{n}</text>'
KARTE_SVG = f'<svg width="100%" viewBox="-60 -20 560 1240" role="img" aria-label="Karte Israels mit 17 Regionen">{_f}<path d="{_pfad(GRENZE)}" fill="none" stroke="#0038B8" stroke-width="2" stroke-linejoin="round"/>{_c}{ort("Galiläa und Golan",35.52,32.98)}{ort("Karmel",35.06,32.60)}{ort("Judäa und Samaria",35.28,32.20)}{ort("Negev",34.86,30.75)}{ort("Scharon und Schefela",34.70,32.24,"end")}{ort("Gusch Dan",34.62,32.00,"end")}{ort("Jerusalemer Berge",35.02,31.66)}</svg>'

HAIFA = [("Zionistische Union","25,3 %"),("Likud","20,7 %"),("Yesh Atid","11,3 %"),("Kulanu","8,5 %"),("Vereinte Liste","8,3 %"),("Yisrael Beiteinu","8,0 %")]
BM = {"Jerusalem":"Nir Barkat","Tel Aviv-Jaffa":"Ron Huldai","Haifa":"Yona Yahav","Rischon LeZion":"Dov Zur","Petach Tikwa":"Itzik Braverman","Aschdod":"Yehiel Lasri","Netanja":"Miriam Feirberg","Be'er Scheva":"Ruvik Danilovich","Bnei Brak":"Chanoch Seibert","Nazareth":"Ali Salam"}
zeil = "".join(f'<tr{" class=me" if n=="Haifa" else ""}><td><a href="#">{n}</a></td><td>{pp(STARK[n])}</td><td>{BM.get(n,"–")}</td></tr>' for n in list(BM)+list(FL))
karte = f'''<div class="head"><h1>Karte</h1>
<label class="field" style="flex-direction:row;align-items:center;gap:10px">Färben nach<select><option>stärkste Liste bei der letzten Wahl</option><option>Bürgermeister</option><option>Sicherheitslage</option></select></label></div>
<div class="grid2"><section class="card" style="align-items:center">{KARTE_SVG}</section>
<div style="display:flex;flex-direction:column;gap:16px;min-width:0">
<section class="card"><div class="row" style="justify-content:space-between"><h2>Haifa</h2>{chip("blau","Großstadt")}</div>
<div class="row" style="justify-content:space-between"><span>Bürgermeister</span><b>Yona Yahav</b></div><div class="row" style="justify-content:space-between"><span>nächste Kommunalwahl</span><b>30. Oktober 2018</b></div>
<h3>Knessetwahl März 2015</h3><table class="tbl"><tbody>{"".join(f'<tr><td>{pp(n)}</td><td>{v}</td></tr>' for n,v in HAIFA)}</tbody></table></section>
<section class="card"><h2>Regionen</h2><table class="tbl"><thead><tr><th scope="col">Region</th><th scope="col">stärkste Liste</th><th scope="col">Bürgermeister</th></tr></thead><tbody>{zeil}</tbody></table></section></div></div>'''

schreibe([("Nachrichten", "Nachrichten und Zeitung", spiel("Nachrichten und Zeitung", "Nachrichten", nachr, NACH)),
          ("Karte", "Karte", spiel("Karte", "Karte", karte, NACH))], "spiel")
import json
cj = json.load(open(f"{P}/canvas.json"));
cj["boards"]["Nachrichten.dc.html"]["x"] = 1520; cj["boards"]["Karte.dc.html"]["x"] = 3040; cj["boards"]["Karte.dc.html"]["h"] = 1500
json.dump(cj, open(f"{P}/canvas.json", "w"), ensure_ascii=False)
