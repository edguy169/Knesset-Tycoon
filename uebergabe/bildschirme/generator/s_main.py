from gen import *
import json
POS = {'Likud': (30, 20, 65, 40, 65), 'Zionistische Union': (-40, -60, -30, -50, 20), 'Yesh Atid': (20, -65, 5, -30, 35), 'Vereinte Liste': (-80, -55, -85, -80, -50),
       'Jüdisches Heim': (40, 55, 80, 55, 75), 'Kulanu': (-15, -10, 30, -20, 50), 'Shas': (-55, 70, 40, 45, 55), 'UTJ': (-40, 95, 30, 35, 50),
       'Yisrael Beiteinu': (25, -70, 75, 60, 80), 'Meretz': (-55, -85, -70, -80, 10)}
JETZT = {'Likud': 18, 'Zionistische Union': 21, 'Yesh Atid': 19, 'Vereinte Liste': 11, 'Jüdisches Heim': 12, 'Kulanu': 0, 'Shas': 11, 'UTJ': 7, 'Yisrael Beiteinu': 13, 'Meretz': 6}
UMF = [('Likud', 24), ('Zionistische Union', 24), ('Yesh Atid', 12), ('Vereinte Liste', 12), ('Jüdisches Heim', 13), ('Kulanu', 9), ('Shas', 8), ('UTJ', 7), ('Yisrael Beiteinu', 6), ('Meretz', 5)]
ACH = ["Wirtschaft", "Religion", "Sicherheit", "Freiheit", "Nation"]

def ideo(werte):
    """fünf kleine Spuren, Punkt zeigt die Position von −100 bis +100"""
    out = '<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;min-width:330px">'
    for a, w in zip(ACH, werte):
        out += f'<div title="{a} {w:+d}" aria-label="{a} {w:+d}" style="position:relative;height:14px;background:#EEF2F8;border-radius:7px"><div style="position:absolute;top:2px;left:calc({(w+100)/2}% - 5px);width:10px;height:10px;border-radius:50%;background:#0038B8"></div></div>'
    return out + '</div>'
kopf = '<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;min-width:330px">' + "".join(f'<span style="font-size:13px">{a}</span>' for a in ACH) + '</div>'

uz = "".join(f'<tr{" class=me" if n=="Yesh Atid" else ""}><td>{pp(n)}</td><td><b>{s}</b></td><td>{JETZT[n]}</td><td>{ideo(POS[n])}</td></tr>' for n, s in UMF)
body = f'''<div class="head"><div><h1>Übersicht</h1></div>
<div class="row">{chip("gelb","Wahlkampf läuft, noch 8 Wochen")}</div></div>
<div class="grid3">
<section class="card" style="grid-column:span 2">
<div class="row" style="justify-content:space-between"><h2>Öffentliche Umfrage</h2><span class="muted">16. Januar 2015</span></div>
<div class="scroll"><table class="tbl">
<thead><tr><th scope="col">Liste</th><th scope="col">Umfrage</th><th scope="col">Sitze jetzt</th><th scope="col">{kopf}<span style="display:block;font-weight:400;margin-top:2px">links −100, rechts +100</span></th></tr></thead>
<tbody>{uz}</tbody></table></div>
<div class="row"><a class="btn ghost" href="Umfragen.dc.html">Alle Umfragen</a></div>
</section>
<section class="card">
<h2>{pp("Yesh Atid")}</h2>
<div class="row" style="justify-content:space-between"><span>Chef</span><b>Yair Lapid</b></div>
<div class="row" style="justify-content:space-between"><span>Sitze jetzt</span><b>19</b></div>
<div class="row" style="justify-content:space-between"><span>Umfrage</span><b>12</b></div>
<div class="row" style="justify-content:space-between"><span>Parteityp</span><b>Personenpartei</b></div>
<div style="display:flex;flex-direction:column;gap:8px">{"".join(f'<div style="display:grid;grid-template-columns:90px minmax(0,1fr) 40px;gap:8px;align-items:center;font-size:13px"><span>{a}</span><div style="position:relative;height:14px;background:#EEF2F8;border-radius:7px"><div style="position:absolute;top:2px;left:calc({(w+100)/2}% - 5px);width:10px;height:10px;border-radius:50%;background:#0038B8"></div></div><span>{w:+d}</span></div>' for a, w in zip(ACH, POS["Yesh Atid"]))}</div>
<div class="row" style="justify-content:space-between"><span>Mitglieder</span><b>3.750</b></div>
<div class="row" style="justify-content:space-between"><span>Wahlkampf frei</span><b>₪ 41,5 Mio.</b></div>
<a class="btn ghost" href="Parteizentrale.dc.html">Parteizentrale</a>
</section>
<section class="card" style="grid-column:span 2">
<div class="row" style="justify-content:space-between"><h2>Neue Meldungen</h2><a href="Nachrichten.dc.html">Alle Nachrichten</a></div>
<div class="row" style="justify-content:space-between"><h3>Neue öffentliche Umfrage, Yesh Atid bei 12 Sitzen</h3><a class="btn" href="Umfragen.dc.html">Öffnen</a></div>
<div class="row" style="justify-content:space-between"><h3>Protest der Säkularen Peripherie in Be'er Scheva</h3><a class="btn ghost" href="Nachrichten.dc.html">Lesen</a></div>
<div class="row" style="justify-content:space-between"><h3>Anschlag in Tel Aviv vereitelt</h3><a class="btn ghost" href="Nachrichten.dc.html">Lesen</a></div>
</section>
<section class="card">
<h2>Termine</h2>
<table class="tbl"><tbody>
<tr><td>3. März</td><td><a href="Stimmteilung.dc.html">Stimmteilungsabkommen</a></td></tr>
<tr><td>17. März</td><td><a href="Wahlabend.dc.html">Knessetwahl</a></td></tr>
</tbody></table>
</section>
</div>'''
open(f"{P}/Main.dc.html", "w", encoding="utf-8").write(spiel("Hauptansicht", "Main", body))
print("Main")
