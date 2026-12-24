"""Einfache erfundene Porträts, aus dem fiktiven Namen gewürfelt, Kleidung in der Farbe der Partei. Platzhalter bis zu den fertigen Bildern."""
import json, random, hashlib, re
from gen import FARBE
POL = json.load(open("/home/claude/kt_design/pol_namen.json", encoding="utf-8"))
POL.update({"Baruch Marzel": "Binyamin Maor"})
P15 = {p["name"]: p for p in json.load(open("/home/claude/spiel/daten/politiker_2015.json", encoding="utf-8"))}
INFO = {f: P15.get(e) or {} for e, f in POL.items()}
for n in ("Eyal Mizrahi", "Ronit Ben-Ami", "Noam Harel", "Noa Shapira"): INFO[n] = {}
FRAU = {"Yardena","Talia","Avital","Merav","Shira","Malka","Ortal","Zehavit","Tali","Sivan","Maya","Tehila","Hiba","Dana","Ronit","Noa"}
def bild(name, gr=36):
    r = random.Random(int(hashlib.md5(name.encode()).hexdigest(), 16)); i = INFO.get(name, {})
    haut = r.choice(["#F2CDB0","#E8B995","#D9A47C","#C68B62"]); alt = 2015 - i.get("jahrgang", r.randint(1955, 1980)); frau = name.split()[0] in FRAU
    haar = r.choice(["#C9CCD3","#A9ADB7"]) if alt > 60 else r.choice(["#8B8F99","#4A3A2E","#5D4636"]) if alt > 50 else r.choice(["#2B211B","#4A3222","#6B4A2F"])
    kl = FARBE.get(i.get("partei"), "#5A6680")
    s = f'<svg width="{gr}" height="{gr}" viewBox="0 0 100 100" role="img" aria-label="Porträt {name}" style="border-radius:50%;background:#DCE6F7;flex:none;vertical-align:middle">'
    if frau:
        l = r.choice([62, 74, 84]); s += f'<path d="M24 46 Q24 14 50 14 Q76 14 76 46 L78 {l} Q50 {l+8} 22 {l} Z" fill="{haar}"/>'
    s += f'<path d="M12 104 Q14 74 40 71 L60 71 Q86 74 88 104 Z" fill="{kl}"/><path d="M42 58 H58 V73 Q50 82 42 73 Z" fill="{haut}"/>'
    if not frau: s += '<path d="M40 71 L50 86 L60 71 L64 74 L50 98 L36 74 Z" fill="#fff"/>' + (f'<path d="M47 84 H53 L55 104 H45 Z" fill="#0B1B3F"/>' if r.random() < .6 else "")
    b = r.choice([19, 20, 21]); s += f'<ellipse cx="50" cy="43" rx="{b}" ry="24" fill="{haut}"/>'
    if not frau: s += f'<ellipse cx="{50-b}" cy="45" rx="3.5" ry="5" fill="{haut}"/><ellipse cx="{50+b}" cy="45" rx="3.5" ry="5" fill="{haut}"/>'
    if not frau and r.random() < .4: s += f'<path d="M{50-b} 44 Q{50-b} 70 50 69 Q{50+b} 70 {50+b} 44 Q{44+b} 56 50 55 Q{56-b} 56 {50-b} 44 Z" fill="{haar}"/>'
    if frau: s += f'<path d="M{50-b-1} 42 Q30 17 50 17 Q70 17 {51+b} 42 Q{r.choice([38,62])} 34 50 25 Q40 34 {50-b-1} 42 Z" fill="{haar}"/>'
    else: s += r.choice([f'<path d="M{50-b-1} 40 Q26 15 50 15 Q74 15 {51+b} 40 Q64 28 50 28 Q36 28 {50-b-1} 40 Z" fill="{haar}"/>', f'<path d="M{50-b-1} 40 Q24 13 56 13 Q76 17 {51+b} 40 Q66 30 40 25 Q34 30 {50-b-1} 40 Z" fill="{haar}"/>', f'<path d="M{50-b-1} 46 Q{47-b} 30 {53-b} 28 Q{54-b} 38 {50-b+2} 46 Z M{51+b} 46 Q{53+b} 30 {47+b} 28 Q{46+b} 38 {48+b} 46 Z" fill="{haar}"/>'])
    s += f'<circle cx="42" cy="43" r="2.2" fill="#22262F"/><circle cx="58" cy="43" r="2.2" fill="#22262F"/><path d="M37 37.5 Q42 35 46 37.5 M54 37.5 Q58 35 63 37.5" stroke="{haar}" stroke-width="2" fill="none"/><path d="M50 45 L48.5 51 H51" stroke="#0B1B3F" stroke-opacity=".35" stroke-width="1.5" fill="none"/>'
    s += f'<path d="M43 58 Q50 {r.choice([60,62,63])} 57 58" stroke="{"#A8413F" if frau else "#8A4B3E"}" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
    if r.random() < .35: s += '<g fill="none" stroke="#22262F" stroke-width="1.6"><circle cx="42" cy="43" r="6.5"/><circle cx="58" cy="43" r="6.5"/><path d="M48.5 43 H51.5"/></g>'
    return s + "</svg>"
def setze(a, datei):
    zeile = lambda n, g, inh: f'<span style="display:inline-flex;align-items:center;gap:10px">{bild(n, g)}{inh}</span>'
    a = re.sub(r'<a href="Profil\.dc\.html">([^<]+)</a>', lambda m: zeile(m[1], 36, m[0]) if m[1] in INFO else m[0], a)
    a = re.sub(r'<div data-picture-slot[^>]*border-radius:50%[^>]*>Porträt</div>', bild("Yoav Linder", 72), a)
    a = re.sub(r'<div data-picture-slot[^>]*>Porträt</div>', f'<div style="display:flex;justify-content:center">{bild("Yoav Linder", 220)}</div>', a)
    al = "|".join(map(re.escape, sorted(INFO, key=len, reverse=True)))
    if datei in ("Main","MainSpieler","Praesident","Karte","KabinettRotation"): a = re.sub(rf'<b>({al})</b>', lambda m: zeile(m[1], 36, m[0]), a)
    if datei in ("Kommunalwahl","KommunalArcade","ArchivAemter","Karte"): a = re.sub(rf'<td>({al})</td>', lambda m: "<td>" + zeile(m[1], 30, m[1]) + "</td>", a)
    if datei in ("PraesidentWahl",): a = re.sub(rf'<span>({al})</span>', lambda m: zeile(m[1], 56, m[0]), a)
    if datei in ("Ressorts","Verteidigung","VerteidigungOpp"): a = re.sub(rf'<p>Minister ({al})</p>', lambda m: "<p>" + zeile(m[1], 40, "Minister " + m[1]) + "</p>", a)
    if datei == "Spielstart": a = re.sub(rf'<span class="muted">({al}) ·', lambda m: f'<span class="muted" style="display:flex;align-items:center;gap:8px">{bild(m[1], 40)}<span>{m[1]} ·', a); a = re.sub(r'(<span>(?:'+al+r') ·[^<]*)</span>', r'\1</span></span>', a)
    if datei == "EditorPolitiker": a = re.sub(rf'(<a href="#"[^>]*>)({al})</a>', lambda m: m[1] + zeile(m[2], 28, m[2]) + "</a>", a); a = a.replace("<h2>Yoav Linder</h2>", f'<div class="row">{bild("Yoav Linder", 72)}<h2>Yoav Linder</h2></div>')
    return a
