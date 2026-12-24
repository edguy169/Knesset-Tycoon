from gen import *
D = ("Mo 1. Juni 2015, Woche 23", "regulär November 2019", "₪ 2,9 Mio.")
archiv = f'''<div class="head"><div><h1>Statistik und Chroniken</h1></div></div>
<div class="tabs"><a class="on" href="#">Parteien</a><a href="#">Regierungen</a><a href="#">Ämter</a><a href="#">Wahlen</a><a href="#">Umfragen</a></div>
<div class="grid3">
<section class="card" style="grid-column:span 2"><div class="row" style="justify-content:space-between"><h2>Chronik {pp("Yesh Atid")}</h2><label class="field" style="flex-direction:row;align-items:center;gap:10px">Partei<select><option>Yesh Atid</option><option>Likud</option></select></label></div>
<table class="tbl"><thead><tr><th scope="col">Datum</th><th scope="col">Ereignis</th></tr></thead><tbody>
<tr><td>2012</td><td>Gründung durch Yair Lapid</td></tr>
<tr><td>Januar 2013</td><td>Wahl zur 19. Knesset, 19 Sitze</td></tr>
<tr><td>März 2013</td><td>Eintritt in die Regierung Netanyahu</td></tr>
<tr><td>Dezember 2014</td><td>Yair Lapid wird entlassen, die Regierung bricht</td></tr>
<tr><td>17. März 2015</td><td>Wahl zur 20. Knesset, 11 Sitze</td></tr>
</tbody></table></section>
<section class="card"><h2>Ämter</h2>
<div class="row" style="justify-content:space-between"><span>Präsident</span><b>Reuven Rivlin</b></div>
<div class="row" style="justify-content:space-between"><span>Ministerpräsident</span><b>Benjamin Netanyahu</b></div>
<div class="row" style="justify-content:space-between"><span>Bürgermeister Jerusalem</span><b>Nir Barkat</b></div>
<div class="row" style="justify-content:space-between"><span>Bürgermeister Tel Aviv-Jaffa</span><b>Ron Huldai</b></div>
<a href="#">alle Ämterlisten</a></section>
<section class="card" style="grid-column:span 3"><h2>Regierungen</h2><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Regierung</th><th scope="col">Ministerpräsident</th><th scope="col">Parteien</th><th scope="col">Dauer</th><th scope="col">Ende</th></tr></thead><tbody>
<tr><td>34.</td><td>Benjamin Netanyahu</td><td>Likud, Kulanu, Jüdisches Heim, Shas, UTJ</td><td>seit 14. Mai 2015</td><td>–</td></tr>
<tr><td>33.</td><td>Benjamin Netanyahu</td><td>Likud, Yisrael Beiteinu, Yesh Atid, Jüdisches Heim, Hatnua</td><td>März 2013 bis Mai 2015</td><td>Neuwahl</td></tr>
</tbody></table></div></section></div>'''

editor = frei("Editor", f'''<div style="min-height:900px;background:#F4F7FC;display:flex;flex-direction:column">
<div style="height:28px;background:#fff;border-top:14px solid #0038B8"></div>
<div style="max-width:1300px;width:100%;margin:0 auto;padding:32px 24px;display:flex;flex-direction:column;gap:20px">
<div class="head"><h1>Editor, Szenario 2015</h1><div class="row"><a class="btn ghost" href="Menue.dc.html">Zurück</a><button class="btn" type="button">Speichern</button></div></div>
<div class="tabs"><a class="on" href="#">Parteien</a><a href="#">Politiker</a><a href="#">Milieus</a><a href="#">Gesetze</a><a href="#">Beziehungen</a><a href="#">Sperrklausel</a></div>
<div class="grid3">
<section class="card"><h2>Parteien</h2>{"".join(f'<a href="#" style="display:flex;min-height:36px;align-items:center;text-decoration:none;color:#0B1B3F">{pp(n)}</a>' for n in ["Likud","Awoda","Yesh Atid","Kulanu","Jüdisches Heim","Shas","UTJ","Yisrael Beiteinu","Meretz","Hatnua","Tkuma","Hadash","Ra'am","Balad","Ta'al","Otzma","Yachad","Zehut"])}</section>
<section class="card" style="grid-column:span 2"><h2>{pp("Yesh Atid")}</h2>
<div class="grid2" style="gap:12px"><label class="field">Parteityp<select><option>Personenpartei</option></select></label><label class="field">Heimatstadt des Chefs<select><option>Tel Aviv-Jaffa</option></select></label></div>
<div class="grid2" style="gap:12px"><label class="field">Wunschressorts<input value="Finanzen, Bildung"></label><label class="field">Zielmilieus<input value="Säkulares Zentrum"></label></div>
<h3>Wählergruppen</h3><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Milieu</th><th scope="col">pragmatisch</th><th scope="col">prinzipientreu</th><th scope="col">kompromisslos</th></tr></thead><tbody>
<tr><td>Säkulares Zentrum</td><td><input aria-label="Anteil pragmatisch" value="18 %" style="width:80px;min-height:36px"></td><td><input aria-label="Anteil prinzipientreu" value="9 %" style="width:80px;min-height:36px"></td><td><input aria-label="Anteil kompromisslos" value="2 %" style="width:80px;min-height:36px"></td></tr>
</tbody></table></div>
<h3>Kerninteressen des Milieus Säkulares Zentrum</h3><div class="row"><span class="chip c-blau">Richterwahl und Gerichte</span><span class="chip c-blau">Staatliche Aufsicht über öffentliche Medien</span><span class="chip c-blau">Öffentlicher Verkehr am Schabbat</span><button class="btn ghost" type="button">Ändern</button></div>
<div class="grid2" style="gap:12px"><label class="field">Sperrklausel beim Start<select><option>3,25 %</option></select></label><label class="field">Verhältnis Säkulares Zentrum zu Ultraorthodoxe<select><option>−1</option><option>0</option></select></label></div>
<h3>Beziehungen</h3><div class="row"><span>{pp("Likud")}</span><input aria-label="Beziehung zu Likud" value="−10" style="width:80px;min-height:36px"><span>{pp("Kulanu")}</span><input aria-label="Beziehung zu Kulanu" value="+20" style="width:80px;min-height:36px"></div></section>
</div></div></div>''')

schreibe([("Archiv", "Statistik und Chroniken", spiel("Statistik und Chroniken", "Archiv", archiv, D)), ("Editor", "Editor", editor)], "archiv")
import json
cj = json.load(open(f"{P}/canvas.json")); cj["notes"]["t_archiv"] = {"x": 0, "y": -300, "text": "Archiv und Editor", "kind": "title1", "maxW": 2960, "page": "archiv"}
json.dump(cj, open(f"{P}/canvas.json", "w"), ensure_ascii=False)
