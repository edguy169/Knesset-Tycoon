from gen import *
from logos import logo
from portraet import bild, HAUT, HAAR
DANA = dict(frau=True, haut=HAUT[1], haar=HAAR[2], frisur=1, brille=False, kopf="", kleid="#0099CC", mund=62, breite=20)

STRIPE = '<div style="height:28px;background:#fff;border-top:14px solid #0038B8"></div>'
STRIPE2 = '<div style="height:28px;background:#fff;border-bottom:14px solid #0038B8"></div>'

menue = frei("Hauptmenü", f'''<div style="min-height:900px;display:flex;flex-direction:column;background:#fff">
{STRIPE}
<div class="row" style="justify-content:flex-end;padding:16px 24px 0" role="group" aria-label="Sprache"><button class="btn" type="button">Deutsch</button><button class="btn ghost" type="button">English</button></div>
<div style="flex:1;display:flex;flex-wrap:wrap;gap:48px;align-items:center;justify-content:center;padding:48px 24px">
<div style="flex:0 1 420px;display:flex;flex-direction:column;gap:16px">
<svg width="200" height="200" viewBox="0 0 26 26" aria-hidden="true"><path d="M13 2 L23 19 L3 19 Z M13 24 L3 7 L23 7 Z" fill="none" stroke="#0038B8" stroke-width="1.4"/></svg>
<h1 style="font-size:52px;color:#0038B8;font-weight:800">Knesset-Tycoon</h1>
</div>
<nav aria-label="Hauptmenü" style="flex:0 1 380px;display:flex;flex-direction:column;gap:12px">
<label class="field">Szenario<select><option>2015, Wahl zur 20. Knesset</option></select></label>
<a class="btn" style="min-height:56px;font-size:17px" href="Spielstart.dc.html">Neues Spiel</a>
<a class="btn ghost" style="min-height:56px;font-size:17px" href="Speichern.dc.html">Spielstand laden</a>
<a class="btn ghost" style="min-height:56px;font-size:17px" href="Speichern.dc.html">Spiel speichern</a>
<a class="btn ghost" style="min-height:56px;font-size:17px" href="Optionen.dc.html">Optionen</a>
<a class="btn ghost" style="min-height:56px;font-size:17px" href="Editor.dc.html">Editor</a>
<a class="btn ghost" style="min-height:56px;font-size:17px" href="Main.dc.html">Zurück ins Spiel</a>
<button class="btn ghost" style="min-height:56px;font-size:17px" type="button">Beenden</button>
</nav>
</div>
{STRIPE2}
</div>''')

PARTEIEN = [("Likud", "Programm", "Benjamin Netanyahu"), ("Awoda", "Programm", "Isaac Herzog"), ("Hatnua", "Personen", "Tzipi Livni"),
            ("Yesh Atid", "Personen", "Yair Lapid"), ("Kulanu", "Personen", "Moshe Kahlon"), ("Jüdisches Heim", "Programm", "Naftali Bennett"),
            ("Tkuma", "Klientel", "Uri Ariel"), ("Shas", "Klientel", "Aryeh Deri"), ("Yisrael Beiteinu", "Personen", "Avigdor Lieberman"),
            ("UTJ", "Klientel", "Yaakov Litzman"), ("Meretz", "Programm", "Zehava Gal-On"), ("Hadash", "Programm", "Ayman Odeh"),
            ("Ra'am", "Klientel", "Masud Ghnaim"), ("Balad", "Programm", "Jamal Zahalka"), ("Ta'al", "Personen", "Ahmad Tibi"),
            ("Otzma", "Programm", "Baruch Marzel"), ("Yachad", "Klientel", "Eli Yishai")]
karten = ""
for i, (n, t, c) in enumerate(PARTEIEN):
    on = n == "Yesh Atid"
    karten += f'''<button type="button" style="text-align:left;background:{"#E8EEFB" if on else "#fff"};border:{"2px solid #0038B8" if on else "1px solid #D6DEEC"};border-radius:10px;padding:12px 14px;font:inherit;color:inherit;cursor:pointer;min-height:44px;display:flex;flex-direction:column;gap:2px">
<span class="row" style="font-weight:700;gap:10px;flex-wrap:nowrap">{logo(n,30)}{n}</span><span class="muted">{c} · {t}partei</span>{chip("blau","Spieler 1") if on else ""}</button>'''
karten += '''<button type="button" style="text-align:left;background:#fff;border:1px dashed #C5D0E4;border-radius:10px;padding:12px 14px;font:inherit;color:inherit;cursor:pointer;min-height:44px;display:flex;flex-direction:column;gap:2px"><span class="row" style="font-weight:700;gap:10px;flex-wrap:nowrap">''' + logo("Zehut",30) + '''Zehut</span><span class="muted">Moshe Feiglin · tritt 2015 nur an, wenn ein Spieler sie übernimmt</span></button>'''
start = frei("Spielstart", f'''<div style="min-height:900px;background:#F4F7FC;display:flex;flex-direction:column">
{STRIPE}
<div style="max-width:1200px;width:100%;margin:0 auto;padding:32px 24px;display:flex;flex-direction:column;gap:20px">
<div class="head"><div><h1>Neues Spiel, Januar 2015</h1><p>Wahl zur 20. Knesset am 17. März 2015. Übernimm eine der Parteien oder gründe eine eigene.</p></div>
<div class="row"><label class="field" style="flex-direction:row;align-items:center;gap:10px">Spieler an diesem Rechner<select><option>1</option><option>2</option><option>3</option><option>4</option></select></label></div></div>
<section class="card"><div class="row" style="justify-content:space-between"><h2>Partei übernehmen</h2><span class="muted">jede Partei höchstens ein Spieler</span></div>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px">{karten}</div></section>
<section class="card"><div class="row" style="justify-content:space-between"><div><h2>Eigene Partei gründen</h2></div><a class="btn ghost" href="Gruendung.dc.html">Neue Partei</a></div></section>
<div class="grid2"><section class="card"><h2>Kommunalwahlen</h2><div class="row"><button class="btn" type="button">Realistisch</button><button class="btn ghost" type="button">Arcade</button></div>
<table class="tbl"><tbody><tr><td><b>Realistisch</b></td><td>die 10 Großstädte wählen am selben Tag, zuerst am 30. Oktober 2018</td></tr><tr><td><b>Arcade</b></td><td>gestaffelt nach Bezirk, dazu Regionalräte in den übrigen Regionen</td></tr></tbody></table></section>
<section class="card"><h2>Spieler</h2><div class="row" style="justify-content:space-between"><span>Spieler 1</span><b>{pp("Yesh Atid")}</b></div>
<label class="field">Spieler 2<select><option>kein Spieler</option><option>Likud</option><option>Kulanu</option></select></label></section></div>
<div class="row" style="justify-content:space-between"><a class="btn ghost" href="Menue.dc.html">Zurück</a><a class="btn" href="Main.dc.html">Spiel beginnen mit Yesh Atid</a></div>
</div></div>''')

def achse(name, lo, hi, wert, stufe, text=""):
    pos = (wert + 100) / 2
    st = "".join(f'<option{" selected" if s == stufe else ""}>{s}</option>' for s in ("Kernachse", "Nebenachse", "Randachse"))
    return f'''<div style="display:grid;grid-template-columns:160px minmax(0,1fr) 150px;gap:14px;align-items:center">
<b>{name}</b>
<div><input type="range" min="-100" max="100" value="{wert}" aria-label="{name}" style="width:100%;accent-color:#0038B8"><div class="row muted" style="justify-content:space-between"><span>{lo}</span><b>{wert:+d}, {text}</b><span>{hi}</span></div></div>
<select aria-label="Stufe {name}" style="min-height:44px;border:1px solid #C5D0E4;border-radius:8px;padding:0 10px;font:inherit;background:#fff">{st}</select></div>'''

ziel = "".join(f'<label class="row" style="gap:8px;min-height:36px"><input type="checkbox" disabled{" checked" if m in ("Säkulares Zentrum","Säkulare Peripherie","Russischsprachige") else ""}> {m}</label>' for m in ['Säkulares Zentrum', 'Säkulare Peripherie', 'Traditionelle', 'Nationalreligiöse', 'Ultraorthodoxe', 'Russischsprachige', 'Arabische Bürger', 'Drusen'])
gruend = frei("Gründungsfenster", f'''<div style="min-height:900px;background:#F4F7FC;display:flex;flex-direction:column">
{STRIPE}
<div style="max-width:1200px;width:100%;margin:0 auto;padding:32px 24px;display:flex;flex-direction:column;gap:20px">
<div class="head"><div><h1>Eigene Partei gründen</h1></div></div>
<div class="grid2">
<section class="card"><h2>Partei</h2>
<div class="grid2" style="gap:12px"><label class="field">Name<input value="Neue Mitte"></label><label class="field">Kurzname<input value="NM"></label></div>
<div class="grid2" style="gap:12px"><label class="field">Farbe<input type="color" value="#0099CC" style="padding:4px"></label>
<div class="field">Logo<div data-picture-slot="contain" style="width:100%;height:44px;border:1px dashed #C5D0E4;border-radius:8px;background:#F4F7FC;display:flex;align-items:center;justify-content:center;font-weight:500">Logo ablegen</div></div></div>
<label class="field">Parteityp<select><option>Programmpartei</option><option selected>Personenpartei</option><option>Klientelpartei</option><option>Brückenpartei</option></select></label>
<div class="field">Zielmilieus<div class="grid2" style="gap:0 12px;font-weight:400;color:#0B1B3F">{ziel}</div><div style="font-weight:400;color:#0B1B3F;background:#F4F7FC;border-radius:8px;padding:10px 12px;display:flex;flex-direction:column;gap:4px"><b>Was Zielmilieus sind</b><span>Auf diese Milieus richtet die Partei ihre Positionen und ihren Wahlkampf aus. Wähler außerhalb gewinnt sie nur über Positionen, Kandidat und breiten Wahlkampf. Die Zahl hängt vom Parteityp ab und ist eine Obergrenze.</span>
<table class="tbl" style="font-size:13px"><tbody><tr><td>Klientel</td><td>1 bis 2, kämpft für die Kerninteressen ihrer Milieus</td></tr><tr><td>Programm</td><td>1 bis 2, kämpft für ihre Positionen</td></tr><tr><td>Personen</td><td>bis 4, folgen aus dem Chef</td></tr><tr><td>Brücke</td><td>bis 4, nur Milieus, die zueinander neutral stehen</td></tr></tbody></table></div></div>
</section>
<section class="card"><h2>Chefin oder Chef</h2>
<div class="row" style="gap:18px">{bild("Dana Peretz",120,**DANA)}<a class="btn" href="Aussehen.dc.html">Aussehen einstellen</a></div>
<div class="grid2" style="gap:12px"><label class="field">Name<input value="Dana Peretz"></label><label class="field">Alter<input type="number" min="30" max="70" value="46"></label></div>
<div class="grid2" style="gap:12px"><label class="field">Milieu<select><option>Säkulares Zentrum</option><option>Säkulare Peripherie</option><option>Traditionelle</option></select></label>
<label class="field">Anteil<select><option>pragmatisch</option><option>prinzipientreu</option><option>kompromisslos</option></select></label></div>
<div class="grid2" style="gap:12px"><label class="field">Heimatregion<select><option>Tel Aviv-Jaffa</option><option>Haifa</option><option>Be'er Scheva</option></select></label>
<label class="field">Typ<select><option>Überzeugter</option><option>Loyalist</option><option>Karrierist</option><option>Egoist</option><option>Volkstribun</option><option>Strippenzieher</option></select></label></div>
<div class="field">Bekanntheit, zugleich die Schwierigkeit<div class="row"><button class="btn ghost" type="button">30 schwer</button><button class="btn" type="button">50 mittel</button><button class="btn ghost" type="button">70 leicht</button></div></div>
</section>
</div>
<section class="card"><h2>Position und Stufen der Achsen</h2>
<div style="background:#F4F7FC;border-radius:8px;padding:10px 12px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;font-size:14px">
<div><b>Kernachse, 1 bis 2 je Partei</b><br>Zugeständnisse sind sehr teuer, hier scheitern Verhandlungen am ehesten. Zählt dreifach für die Beziehung zu anderen Parteien</div>
<div><b>Nebenachse</b><br>Zugeständnis nur gegen Ausgleich, etwa ein Ressort oder ein Kerninteresse. Zählt doppelt</div>
<div><b>Randachse</b><br>Tauschware, hier gibt die Partei fast umsonst nach. Zählt einfach</div></div>
<span>Die Stufen bleiben ab der Gründung fest. Die Position kann sich im Spiel über die Haltungen verschieben.</span>
{achse("Wirtschaft","Sozialstaat","freier Markt",20,"Nebenachse","Markt mit Sicherheitsnetz")}
{achse("Religion und Staat","säkular","religiös",-60,"Kernachse","Zivilehe für alle, Verkehr am Schabbat")}
{achse("Sicherheit und Konflikt","Verhandlungslösung","harte Linie",15,"Randachse","Status quo verwalten")}
{achse("Freiheit und Ordnung","liberal","Ordnung",-25,"Nebenachse","Gewaltenteilung mit Einschränkungen für die Sicherheit")}
{achse("Nation","antizionistisch","jüdischer Nationalstaat",55,"Kernachse","jüdischer Nationalstaat, Vorrang bei Symbolen")}
</section>
<section class="card"><div class="row" style="justify-content:space-between"><h2>Start</h2><div class="row"><span class="chip c-grau">100 Gründer</span><span class="chip c-grau">Startgeld ₪ 13,7 Mio.</span><span class="chip c-grau">Parteizentrale Stufe 1</span></div></div></section>
<div class="row" style="justify-content:space-between"><a class="btn ghost" href="Spielstart.dc.html">Zurück</a><a class="btn" href="Main.dc.html">Partei gründen</a></div>
</div></div>''')

opt = frei("Optionen", f'''<div style="min-height:900px;background:#F4F7FC;display:flex;flex-direction:column">
{STRIPE}
<div style="max-width:900px;width:100%;margin:0 auto;padding:32px 24px;display:flex;flex-direction:column;gap:20px">
<h1>Optionen</h1>
<section class="card"><h2>Sprache</h2><div class="row"><button class="btn" type="button">Deutsch</button><button class="btn ghost" type="button">English</button></div></section>
<section class="card"><h2>Historische Ereignisse</h2>
<div class="row"><button class="btn" type="button">historisch</button><button class="btn ghost" type="button">locker</button><button class="btn ghost" type="button">aus</button></div>
<span>Ereignisse von außen, die nicht an Israel hängen, etwa das Atomabkommen mit dem Iran 2015 oder der Eingriff Russlands in Syrien. Die Innenpolitik ist nicht vorgegeben, sie entsteht im Spiel.</span>
<table class="tbl" style="font-size:14px"><tbody><tr><td><b>historisch</b></td><td>kommen zum echten Termin</td></tr><tr><td><b>locker</b></td><td>kommen in einem Zeitfenster um den echten Termin</td></tr><tr><td><b>aus</b></td><td>keine historischen Ereignisse, nur zufällige</td></tr></tbody></table></section>
<section class="card"><h2>Verhandlungen ohne dich</h2>
<label class="field">Geschwindigkeit<input type="range" min="1" max="3" value="2" style="accent-color:#0038B8"></label>
<div class="row muted" style="justify-content:space-between"><span>jeden Schritt zeigen</span><span>nur das Ergebnis</span></div></section>
<div class="row" style="justify-content:flex-end"><a class="btn ghost" href="Menue.dc.html">Zurück</a><a class="btn" href="Menue.dc.html">Übernehmen</a></div>
</div></div>''')

stand = [("Yesh Atid, nach der Wahl", "4. Mai 2015", "24.12.2026 18:10"), ("Yesh Atid, Wahlkampf", "26. Januar 2015", "24.12.2026 17:42"),
         ("Kulanu, erster Versuch", "9. März 2015", "22.12.2026 21:05"), ("Automatisch", "19. Januar 2015", "24.12.2026 18:31")]
zeilen = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="muted">{c}</td><td><div class="row"><button class="btn ghost" type="button">Laden</button><button class="btn ghost" type="button" aria-label="Spielstand {a} löschen">Löschen</button></div></td></tr>' for a, b, c in stand)
speich = frei("Laden und Speichern", f'''<div style="min-height:900px;background:#F4F7FC;display:flex;flex-direction:column">
{STRIPE}
<div style="max-width:1000px;width:100%;margin:0 auto;padding:32px 24px;display:flex;flex-direction:column;gap:20px">
<h1>Laden und Speichern</h1>
<section class="card"><h2>Speichern</h2><div class="row"><label class="field" style="flex:1">Name des Spielstands<input value="Yesh Atid, Wahlkampf 2015"></label><button class="btn" type="button" style="align-self:flex-end">Speichern</button></div></section>
<section class="card"><h2>Spielstände</h2><div class="scroll"><table class="tbl"><thead><tr><th scope="col">Name</th><th scope="col">Datum im Spiel</th><th scope="col">gespeichert</th><th scope="col"></th></tr></thead><tbody>{zeilen}</tbody></table></div></section>
<div class="row" style="justify-content:flex-end"><a class="btn ghost" href="Menue.dc.html">Zurück</a></div>
</div></div>''')

def wahlreihe(t, felder): return f'<div class="field">{t}<div class="row" style="gap:10px">{"".join(felder)}</div></div>'
def feld(inh, an, l): return f'<button type="button" aria-label="{l}" aria-pressed="{"true" if an else "false"}" style="padding:4px;background:#fff;border:{"3px solid #0038B8" if an else "1px solid #C5D0E4"};border-radius:12px;cursor:pointer;line-height:0">{inh}</button>'
def farbe(c, an, l): return feld(f'<span style="display:block;width:40px;height:40px;border-radius:8px;background:{c}"></span>', an, l)
def var(**k): return bild("Dana Peretz", 74, **{**DANA, **k})
def text(t, an): return f'<button class="btn{"" if an else " ghost"}" type="button">{t}</button>'
auss = frei("Aussehen einstellen", f'''<div style="min-height:900px;background:#F4F7FC">{STRIPE}
<div style="max-width:1200px;margin:0 auto;padding:32px 24px;display:flex;flex-direction:column;gap:20px"><div class="head"><h1>Aussehen einstellen</h1><button class="btn ghost" type="button">Zufällig</button></div>
<div class="grid3"><section class="card" style="align-items:center;justify-content:center">{bild("Dana Peretz", 300, **DANA)}<h2>Dana Peretz</h2></section>
<section class="card" style="grid-column:span 2;gap:18px">
{wahlreihe("Geschlecht", [text("weiblich",1), text("männlich",0)])}
{wahlreihe("Hautfarbe", [farbe(c, i==1, f"Hautfarbe {i+1}") for i,c in enumerate(HAUT)])}
{wahlreihe("Frisur", [feld(var(frisur=i), i==1, f"Frisur {i+1}") for i in range(3)])}
{wahlreihe("Haarfarbe", [farbe(c, i==2, f"Haarfarbe {i+1}") for i,c in enumerate(HAAR)])}
{wahlreihe("Brille", [text("ohne",1), text("mit",0)])}
{wahlreihe("Kopfbedeckung", [feld(var(kopf=k), k=="", l) for k,l in (("","keine"),("band","Haarband"),("gebunden","gebundenes Tuch"),("tuch","Hidschab"))])}
{wahlreihe("Kleidung", [farbe(c, i==0, f"Kleidung {i+1}") for i,c in enumerate(["#0099CC","#1A1D26","#5A6680","#0038B8","#7A2E3A","#2A6B3F"])])}
</section>
<section class="card" style="grid-column:span 3"><h2>Zusätzlich bei Männern</h2><div class="row" style="gap:40px">
{wahlreihe("Frisur", [feld(var(frau=False, frisur=i, bart="", krawatte=True), i==0, f"Frisur {i+1}") for i in range(3)])}
{wahlreihe("Bart", [feld(var(frau=False, frisur=0, bart=b, krawatte=True), b=="", l) for b,l in (("","ohne"),("kurz","kurz"),("lang","lang"))])}
{wahlreihe("Kopfbedeckung", [feld(var(frau=False, frisur=0, bart="lang" if k=="hut" else "", krawatte=k!="hut", kopf=k), k=="", l) for k,l in (("","keine"),("kippa","Kippa"),("hut","Hut mit Schläfenlocken"))])}
</div></section></div>
<div class="row" style="justify-content:space-between"><a class="btn ghost" href="Gruendung.dc.html">Zurück</a><a class="btn" href="Gruendung.dc.html">Übernehmen</a></div></div></div>''')
schreibe([("Menue", "Hauptmenü", menue), ("Spielstart", "Spielstart", start), ("Gruendung", "Gründungsfenster", gruend),
          ("Optionen", "Optionen", opt), ("Speichern", "Laden und Speichern", speich), ("Aussehen", "Aussehen einstellen", auss)], "rahmen")
import json
cj = json.load(open(f"{P}/canvas.json")); cj["boards"]["Gruendung.dc.html"]["h"] = 1300
cj["notes"]["t_rahmen"] = {"x": 0, "y": -300, "text": "Rahmen", "kind": "title1", "maxW": 9040, "page": "rahmen"}
json.dump(cj, open(f"{P}/canvas.json", "w"), ensure_ascii=False)
