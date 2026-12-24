from gen import *
from logos import ress
D2 = REGIERT
POS = {"Yesh Atid": (20,-65,5,-30,35), "Likud": (30,20,65,40,65), "Zionistische Union": (-40,-60,-30,-50,20), "Meretz": (-55,-85,-70,-80,10), "Kulanu": (-15,-10,30,-20,50)}
def z(a, b): return f'<div class="row" style="justify-content:space-between"><span>{a}</span>{b if b.startswith("<") else "<b>"+b+"</b>"}</div>'
def wahl(opts, an): return '<select style="min-height:44px;border:1px solid #C5D0E4;border-radius:8px;padding:0 10px;font:inherit;background:#fff;max-width:300px">' + "".join(f'<option{" selected" if o==an else ""}>{o}</option>' for o in opts) + "</select>"
SITZE = [("Likud", 30), ("Zionistische Union", 24), ("Vereinte Liste", 13), ("Yesh Atid", 11), ("Kulanu", 10), ("Jüdisches Heim", 8), ("Shas", 7), ("Yisrael Beiteinu", 6), ("UTJ", 6), ("Meretz", 5)]
REG = {"Likud", "Kulanu", "Jüdisches Heim", "Shas", "UTJ"}

def halbkreis():
    import math
    pts = []
    rows = [(150, 24), (180, 28), (210, 32), (240, 36)]
    for r, n in rows:
        for i in range(n):
            a = math.pi - math.pi * (i + .5) / n
            pts.append((a, r))
    pts.sort(key=lambda x: -x[0])
    farben = []
    for n, s in SITZE: farben += [FARBE[n]] * s
    out = ""
    for (a, r), f in zip(pts, farben):
        out += f'<circle cx="{300+r*math.cos(a):.1f}" cy="{270-r*math.sin(a):.1f}" r="7" fill="{f}"/>'
    return f'<svg width="100%" viewBox="0 0 600 290" role="img" aria-label="Sitzverteilung der 20. Knesset, 120 Sitze">{out}<text x="300" y="262" text-anchor="middle" font-family="Heebo" font-size="28" font-weight="700" fill="#0B1B3F">120</text></svg>'

sz = "".join(f'<tr{" class=me" if n=="Likud" else ""}><td>{pp(n)}</td><td>{s}</td><td>{chip("blau","Regierung") if n in REG else chip("grau","Opposition")}</td></tr>' for n, s in SITZE)
parlament = f'''<div class="head"><div><h1>Parlament</h1><p>20. Knesset, gewählt am 17. März 2015</p></div><span class="chip c-blau">Regierung 61 Sitze</span></div>
<div class="grid2"><section class="card">{halbkreis()}</section>
<section class="card"><h2>Fraktionen</h2><table class="tbl"><thead><tr><th scope="col">Fraktion</th><th scope="col">Sitze</th><th scope="col">Seite</th></tr></thead><tbody>{sz}</tbody></table>
</section></div>'''

RESS = ["Religionsangelegenheiten", "Bildung", "Verteidigung", "Gesundheit", "Inneres", "Finanzen", "Außen", "Bau, Verkehr und Infrastruktur", "Justiz", "Wirtschaft und Soziales", "Amt des Ministerpräsidenten"]
tabs = '<div class="tabs">' + "".join(f'<a{" class=on" if r=="Religionsangelegenheiten" else ""} href="#"><span class="row" style="gap:6px">{ress(r,18)}{r}</span></a>' for r in RESS) + '</div>'
G = [("Zivilehe", "nur für Konfessionslose", ["für alle, auch gleichgeschlechtlich", "für alle", "nur für Konfessionslose"], "nur für Konfessionslose", 1, "Kerninteresse Russischsprachige, wollen Zivilehe", "", "", "Vormerken"),
     ("Konversion", "staatliche Konversionsgerichte", ["alle Strömungen", "Ortsrabbiner", "staatliche Konversionsgerichte", "nur Oberrabbinat"], "staatliche Konversionsgerichte", 1, "", "", "", "Vormerken"),
     ("Öffentlicher Verkehr am Schabbat", "nur alte Ausnahmen", ["landesweit", "Gemeinden mit eigenen Linien", "nur alte Ausnahmen"], "Gemeinden mit eigenen Linien", 0, "Kerninteresse Säkulares Zentrum, will mehr Verkehr", "aktuelles Thema", "rote Linie UTJ", "vorgemerkt"),
     ("Läden am Schabbat", "Gemeinden entscheiden", ["frei", "Gemeinden entscheiden", "Zustimmung des Innenministers"], "Gemeinden entscheiden", 1, "", "", "", "Vormerken"),
     ("Förderung religiöser Einrichtungen", "₪ 1 Mrd.", ["₪ 0,5 Mrd.", "₪ 1 Mrd.", "₪ 1,5 Mrd."], "₪ 1 Mrd.", 1, "Kerninteresse Ultraorthodoxe, wollen mehr", "", "", "Vormerken"),
     ("Religiöse Gerichte", "nur Ehe und Scheidung", ["Trennung", "Wahlfreiheit", "nur Ehe und Scheidung", "dazu Zivilsachen"], "nur Ehe und Scheidung", 1, "", "", "", "Vormerken"),
     ("Gebetsbereich für alle Strömungen an der Klagemauer", "nein", ["ja", "nein"], "nein", 1, "", "", "", "Vormerken")]
gz = ""
for n, stand, opts, an, grau, ki, th, rl, kn in G:
    gz += f'''<tr><td><a href="Gesetz.dc.html"><b>{n}</b></a></td><td>{stand}</td><td>{wahl(opts, an).replace('style="', 'style="color:#5A6680;' if grau else 'style="font-weight:700;')}</td>
<td><div class="row" style="gap:6px">{chip("orange",ki) if ki else ""}{chip("blau",th) if th else ""}{chip("rot",rl) if rl else ""}</div></td>
<td><button class="btn{"" if kn=="vorgemerkt" else " ghost"}" type="button">{kn}</button></td></tr>'''
politik = f'''<div class="head"><h1>Politik</h1>
<label class="field" style="flex-direction:row;align-items:center;gap:10px">Partei<select><option>Likud (eigene)</option><option>Yesh Atid</option><option>Shas</option></select></label></div>
<section class="card"><div class="row" style="gap:28px"><span><b>Kernachsen</b> Sicherheit, Nation</span><span><b>Prioritäten</b> Nationalstaatsgesetz, Baubudget für Gemeinden in Judäa und Samaria</span></div>
<div class="row" style="gap:28px"><span><b>nächste Runde</b> Likud in Woche 47</span><span><b>danach</b> Kulanu in Woche 55</span><button class="btn ghost" type="button">Passen</button></div></section>
{tabs}
<section class="card"><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Gesetz</th><th scope="col">aktueller Stand</th><th scope="col">Haltung, grau folgt aus der Position</th><th scope="col">Markierungen</th><th scope="col"></th></tr></thead><tbody>{gz}</tbody></table></div></section>'''

# eine Haltung je Fraktion für Gesetz und Abstimmung
HALT = [("Likud", 30, "gruen", "dafür", "eigener Vorschlag"), ("Kulanu", 10, "gruen", "dafür", ""), ("Jüdisches Heim", 8, "rot", "dagegen", ""), ("Shas", 7, "rot", "dagegen", "Kernachse"), ("UTJ", 6, "schwarz", "dagegen, tritt sonst aus", "rote Linie"),
        ("Zionistische Union", 24, "gruen", "dafür", ""), ("Vereinte Liste", 13, "gruen", "dafür", ""), ("Yesh Atid", 11, "gruen", "dafür", "Kerninteresse der Zielmilieus"), ("Yisrael Beiteinu", 6, "gruen", "dafür", "Kernachse"), ("Meretz", 5, "gruen", "dafür", "Kerninteresse der Zielmilieus")]
hz = "".join(f'<tr{" class=me" if n=="Likud" else ""}><td>{pp(n)}</td><td>{s}</td><td>{chip(f,t)}</td><td>{g}</td></tr>' for n, s, f, t, g in HALT)
gesetz = f'''<div class="head"><div><h1>Öffentlicher Verkehr am Schabbat</h1><p>jetzt nur alte Ausnahmen, Vorschlag Gemeinden mit eigenen Linien</p></div><div class="row"><a class="btn ghost" href="Politik.dc.html">Zurück</a><button class="btn ghost" type="button">Umfrage zum Gesetz, ₪ 40.000</button><a class="btn" href="Abstimmung.dc.html">Zur Abstimmung</a></div></div>
<div class="grid2">
<section class="card"><h2>Kerninteresse</h2>{z("Säkulares Zentrum will mehr Verkehr", chip("gruen","sehr stark dafür"))}
<h2>Milieus mit Religion und Staat als Kernachse</h2>{z("Ultraorthodoxe", chip("schwarz","sehr stark dagegen"))}{z("Russischsprachige", chip("gruen","stark dafür"))}
<h2>Lebenslagen, die es spüren</h2>{z("Studierende", chip("gruen","dafür"))}{z("Arbeitnehmer", chip("gruen","dafür"))}
<h2>Zufriedenheit der Partner</h2>{z(pp("Kulanu"), chip("gruen","bleibt gleich"))}{z(pp("Jüdisches Heim"), chip("orange","sinkt"))}{z(pp("Shas"), chip("rot","sinkt stark"))}{z(pp("UTJ"), chip("schwarz","tritt aus"))}
<h2>Ausland und Sicherheit</h2><span>keine rote Linie</span></section>
<section class="card"><h2>Fraktionen</h2><table class="tbl"><thead><tr><th scope="col">Fraktion</th><th scope="col">Sitze</th><th scope="col">Haltung</th><th scope="col">Grund</th></tr></thead><tbody>{hz}</tbody></table>
<h2>Zuständiges Ressort</h2>{z("Religionsangelegenheiten, David Azoulay (Shas)", chip("rot","blockiert"))}</section></div>'''

az = "".join(f'<tr{" class=me" if n=="Likud" else ""}><td>{pp(n)}</td><td>{s}</td><td>{chip(f,t)}</td></tr>' for n, s, f, t, g in HALT)
abstimmung = f'''<div class="head"><div><h1>Abstimmung</h1><p>Öffentlicher Verkehr am Schabbat, Gemeinden mit eigenen Linien</p></div><a class="btn ghost" href="Gesetz.dc.html">Zurück</a></div>
<div class="grid2"><section class="card"><h2>Haltung der Fraktionen</h2><table class="tbl"><thead><tr><th scope="col">Fraktion</th><th scope="col">Sitze</th><th scope="col">Haltung</th></tr></thead><tbody>{az}</tbody></table></section>
<section class="card"><h2>Erwartete Mehrheit</h2>
{z("dafür","99")}<div class="bar"><span style="width:82.5%"></span></div>{z("dagegen","21")}<div class="bar"><span style="width:17.5%;background:#8E1B1B"></span></div>
<button class="btn off" type="button">Einbringen</button><span><b>David Azoulay (Shas)</b> hält Religionsangelegenheiten und blockiert.</span>
<h2>Öffentlich machen</h2>{z("Säkulares Zentrum", chip("gruen","Freude für Likud"))}{z("Russischsprachige", chip("gruen","Freude für Likud"))}{z(pp("Shas"), chip("rot","Groll +5"))}<button class="btn" type="button">Öffentlich machen</button></section></div>'''

kab = [("Amt des Ministerpräsidenten", "Benjamin Netanyahu", "Likud"), ("Außen", "Benjamin Netanyahu", "Likud"), ("Verteidigung", "Moshe Ya'alon", "Likud"), ("Finanzen", "Moshe Kahlon", "Kulanu"),
       ("Justiz", "Ayelet Shaked", "Jüdisches Heim"), ("Bildung", "Naftali Bennett", "Jüdisches Heim"), ("Inneres", "Silvan Shalom", "Likud"), ("Bau, Verkehr und Infrastruktur", "Yisrael Katz", "Likud"),
       ("Gesundheit", "Yaakov Litzman", "UTJ"), ("Wirtschaft und Soziales", "Aryeh Deri", "Shas"), ("Religionsangelegenheiten", "David Azoulay", "Shas")]
kz = "".join(f'<tr><td>{r}</td><td><a href="Profil.dc.html">{m}</a></td><td>{pp(p)}</td></tr>' for r, m, p in kab)
zuf = [("Kulanu", "gruen", "zufrieden"), ("Jüdisches Heim", "gelb", "unzufrieden"), ("Shas", "gruen", "zufrieden"), ("UTJ", "rot", "blockiert")]
zz = "".join(z(pp(p), chip(f,t)) for p, f, t in zuf)
kabinett = f'''<div class="head"><div><h1>Kabinett</h1><p>34. Regierung, seit 14. Mai 2015, 61 Sitze</p></div><a class="btn" href="Erweiterung.dc.html">Koalition erweitern</a></div>
<div class="grid3"><section class="card" style="grid-column:span 2"><h2>Minister</h2><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Ressort</th><th scope="col">Minister</th><th scope="col">Partei</th></tr></thead><tbody>{kz}</tbody></table></div>{z("Wechsel im Amt des Ministerpräsidenten","nicht vereinbart")}</section>
<section class="card"><h2>Zufriedenheit der Partner</h2>{zz}
<h2>Partner entlassen</h2>{z("Regierung ohne UTJ", chip("rot","55 Sitze, keine Mehrheit"))}<button class="btn ghost" type="button">UTJ entlassen</button>
<h2>Als Partner</h2><button class="btn off" type="button">Koalition verlassen</button></section></div>'''

def rtabs(an): return '<div class="tabs">' + "".join(f'<a{" class=on" if r==an else ""} href="{"Verteidigung.dc.html" if r=="Verteidigung" else "Ressorts.dc.html" if r=="Außen" else "#"}"><span class="row" style="gap:6px">{ress(r,18)}{r}</span></a>' for r in RESS) + '</div>'
def gz_(n, t, off=False): return z(n, f'<span class="row">{chip("grau" if off else "blau", t)}<a href="Politik.dc.html">Haltung</a></span>')
ressorts = f'''<div class="head"><div><h1>Außen</h1><p>Minister Benjamin Netanyahu</p></div></div>
{rtabs("Außen")}
<div class="grid3">
<section class="card"><h2>Beziehungen</h2>{"".join(z(n, chip(f,t)) for n,f,t in [("USA","gelb","angespannt"),("EU","orange","kühl"),("Russland","gelb","neutral"),("Golfstaaten","gelb","vorsichtig"),("Ägypten","gruen","gut"),("Jordanien","gruen","gut")])}{z("Zusammenarbeit der Autonomiebehörde", chip("orange","eingeschränkt"))}</section>
<section class="card"><h2>USA</h2>{z("Regierung","Demokraten")}{z("Ende der Amtszeit","Januar 2017")}{z("nächste Wahl","November 2016")}</section>
<section class="card"><h2>Gesetze</h2>{gz_("Friedensverhandlungen mit der Autonomiebehörde","nein")}{gz_("Haltung zum Atomabkommen","bekämpfen")}{gz_("Beitritt zum Atomwaffensperrvertrag","nein")}{gz_("Öffentliche Diplomatie und Diaspora","₪ 130 Mio.")}</section></div>'''
verteid = f'''<div class="head"><div><h1>Verteidigung</h1><p>Minister Moshe Ya'alon</p></div></div>
{rtabs("Verteidigung")}
<div class="grid3">
<section class="card"><h2>Bedrohungen</h2>{"".join(z(n, chip(f,t)) for n,f,t in [("Iran","rot","hoch"),("Hisbollah","orange","mittel"),("Hamas","orange","mittel"),("Judäa und Samaria","rot","steigt, Welle von Anschlägen")])}</section>
<section class="card"><h2>Einsatz beginnen</h2>
<label class="field">Ziel<select><option>Hamas</option><option>Hisbollah</option><option>Iran</option><option selected>Judäa und Samaria</option></select></label>
<label class="field">Umfang<select><option>begrenzt</option><option>groß</option><option disabled>Kontrolle, nur Gaza und Libanon</option><option>verdeckt</option></select></label>
{z("Mit den USA", chip("grau","nur gegen den Iran"))}<button class="btn" type="button">Einsatz beginnen</button></section>
<section class="card"><h2>Laufender Einsatz</h2>{z("Ziel","Hamas, begrenzt")}{z("Dauer","2 Wochen")}{z("Bedrohung", chip("gruen","sinkt"))}{z("Beziehung zu Ägypten", chip("orange","sinkt"))}<button class="btn ghost" type="button">Einsatz beenden</button></section>
<section class="card" style="grid-column:span 3"><div class="row" style="justify-content:space-between"><h2>Anschlag in Jerusalem, 1. November, 3 Tote</h2><div class="row"><button class="btn ghost" type="button">Zurückhaltung</button><button class="btn" type="button">Einsatz</button></div></div></section></div>'''

neuwahl = f'''<div class="head"><div><h1>Neuwahl und Vertrauen</h1><p>Regierung 61 von 120 Sitzen, UTJ blockiert</p></div></div>
<div class="grid2">
<section class="card"><h2>Auflösungsgesetz</h2>{z("Stimmen","59 von 61")}<div class="bar"><span style="width:49%"></span></div><button class="btn off" type="button">Einbringen, es fehlen 2 Stimmen</button></section>
<section class="card"><h2>Auflösung durch den Ministerpräsidenten</h2>{z("Mehrheit", chip("orange","wackelt"))}{z("Wahl danach","in 18 Wochen")}<button class="btn" type="button">Knesset auflösen</button></section>
<section class="card"><h2>Misstrauensvotum</h2>{z("Kandidat","Isaac Herzog, Oppositionsführer")}{z("Parteien","Zionistische Union, Yesh Atid, Kulanu, Meretz, Yisrael Beiteinu")}{z("Sitze","56 von 61 nötigen Ja")}{z("Mehrheit", chip("rot","unwahrscheinlich"))}<button class="btn off" type="button">nur für den Oppositionsführer</button></section>
<section class="card"><h2>Bestätigung der Regierung</h2>{z("Termin","14. Mai 2016")}{z("dafür","55")}{z("dagegen","59")}{chip("rot","ohne UTJ keine Mehrheit")}</section></div>'''

# Milieus
mz = "".join(f'<a{" class=on" if m=="Säkulares Zentrum" else ""} href="#">{m}</a>' for m in ['Säkulares Zentrum', 'Säkulare Peripherie', 'Traditionelle', 'Nationalreligiöse', 'Ultraorthodoxe', 'Russischsprachige', 'Arabische Bürger', 'Drusen'])
def spannen():
    rows = [("Wirtschaft", -60, 70), ("Religion und Staat", -100, -40), ("Sicherheit", -70, 40), ("Freiheit und Ordnung", -90, -20), ("Nation", 10, 70)]
    out = ""
    for k, (n, lo, hi) in enumerate(rows):
        pu = "".join(f'<div title="{p} {w[k]:+d}" style="position:absolute;top:6px;left:calc({(w[k]+100)/2}% - 7px);width:14px;height:14px;border-radius:50%;background:{FARBE[p]};border:2px solid #fff"></div>' for p, w in POS.items())
        out += f'''<div style="display:grid;grid-template-columns:170px minmax(0,1fr);gap:12px;align-items:center"><b>{n}</b>
<div style="position:relative;height:26px;background:#F4F7FC;border-radius:6px"><div style="position:absolute;top:4px;bottom:4px;left:{(lo+100)/2}%;width:{(hi-lo)/2}%;background:#C9D7F5;border-radius:4px"></div>{pu}</div></div>'''
    return out
VERH = [("Drusen","gruen","befreundet"),("Säkulare Peripherie","gelb","neutral"),("Traditionelle","gelb","neutral"),("Russischsprachige","gelb","neutral"),("Nationalreligiöse","orange","verfeindet"),("Ultraorthodoxe","orange","verfeindet"),("Arabische Bürger","orange","verfeindet")]
milieus = f'''<div class="head"><h1>Milieus</h1><button class="btn" type="button">Umfrage zum Milieu, ₪ 70.000</button></div>
<div class="tabs">{mz}</div>
<div class="grid3">
<section class="card" style="grid-column:span 2"><h2>Wählerkarte</h2><div class="row">{chip("blau","Spanne des Milieus")}{"".join(f"<span>{pp(p)}</span>" for p in POS)}</div>{spannen()}
<h2>Kerninteressen</h2>{z("Richterwahl und Gerichte, gegen mehr Macht der Politik", chip("gruen","so ist es jetzt"))}{z("Staatliche Aufsicht über öffentliche Medien, dagegen", chip("gruen","so ist es jetzt"))}{z("Öffentlicher Verkehr am Schabbat, dafür", chip("rot","nur alte Ausnahmen"))}</section>
<section class="card">{z("Größe","19 % der Wahlberechtigten")}{z("Kernachse","keine")}{z("Nebenachsen","Religion, Freiheit, Wirtschaft")}
<h2>Verhältnisse</h2>{"".join(z(a, chip(f,t)) for a,f,t in VERH)}
<h2>Flügel</h2>{z("Friedenslager","45 %")}{z("Liberale Mitte","30 %")}{z("Falken","25 %")}
<h2>Kennzahlen</h2>{z("Wohnpreise","hoch")}{z("Armut","niedrig")}{z("Gewalt","niedrig")}</section>
<section class="card" style="grid-column:span 3"><div class="row" style="justify-content:space-between"><h2>Umfrage vom 26. Oktober 2015</h2><span class="muted">2.000 Befragte, Messfehler ± 3 Punkte</span></div>
<div class="grid3" style="gap:28px">
<div style="display:flex;flex-direction:column;gap:8px"><h3>Parteien</h3>{"".join(z(pp(n), v) for n,v in [("Zionistische Union","38 %"),("Yesh Atid","22 %"),("Meretz","12 %"),("Likud","12 %"),("Kulanu","9 %")])}{z("Wahlbeteiligung","76 %")}</div>
<div style="display:flex;flex-direction:column;gap:8px"><h3>Anteile</h3>{"".join(z(n, v) for n,v in [("pragmatisch","42 %"),("prinzipientreu","40 %"),("kompromisslos","18 %"),("davon Boykott","0 %")])}
<h3>Zufriedenheit der Lebenslagen</h3>{"".join(z(n, chip(f,t)) for n,f,t in [("Arbeitnehmer","gelb","mittel"),("Studierende","orange","niedrig"),("Rentner","gelb","mittel"),("Eltern","orange","niedrig")])}</div>
<div style="display:flex;flex-direction:column;gap:8px"><h3>Laune und Empörung</h3>{z("Laune", chip("orange","gedrückt"))}{z("Empörung", chip("gelb","leicht"))}{z("letzter Auslöser","Wohnpreise")}{z("Verdruss", chip("gelb","mittel"))}
<h3>Wichtigkeit und Stimmung der Achsen</h3>{"".join(z(n, t) for n,t in [("Religion","wichtig, eher säkular"),("Freiheit","wichtig, eher liberal"),("Wirtschaft","mittel, ausgeglichen"),("Sicherheit","steigt, eher harte Linie"),("Nation","gering, ausgeglichen")])}</div>
</div></section></div>'''

schreibe([("Milieus", "Milieus", spiel("Milieus", "Milieus", milieus, D2))], "land")
schreibe([("Parlament", "Parlament", spiel("Parlament", "Parlament", parlament, D2)), ("Politik", "Politik", spiel("Politik", "Politik", politik, D2)),
          ("Gesetz", "Gesetzesfenster", spiel("Gesetzesfenster", "Politik", gesetz, D2)), ("Abstimmung", "Abstimmung", spiel("Abstimmung", "Politik", abstimmung, D2)),
          ("Kabinett", "Kabinett", spiel("Kabinett", "Kabinett", kabinett, D2)), ("Ressorts", "Ressort Außen", spiel("Ressorts", "Ressorts", ressorts, D2)),
          ("Neuwahl", "Neuwahl und Vertrauen", spiel("Neuwahl und Vertrauen", "Neuwahl", neuwahl, D2)), ("Verteidigung", "Ressort Verteidigung", spiel("Verteidigung", "Ressorts", verteid, D2))], "knesset")
import json
cj = json.load(open(f"{P}/canvas.json"))
cj["notes"]["t_land"] = {"x": 0, "y": -300, "text": "Land und Wähler", "kind": "title1", "maxW": 1440, "page": "land"}
cj["notes"]["t_knesset"] = {"x": 0, "y": -300, "text": "Knesset und Regierung", "kind": "title1", "maxW": 12080, "page": "knesset"}
json.dump(cj, open(f"{P}/canvas.json", "w"), ensure_ascii=False)
