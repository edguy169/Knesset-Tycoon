"""Einfache erfundene Porträts, aus dem fiktiven Namen gewürfelt, Kleidung in der Farbe der Partei. Platzhalter bis zu den fertigen Bildern."""
import json, random, hashlib, re
from gen import FARBE
POL = json.load(open("/home/claude/kt_design/pol_namen.json", encoding="utf-8"))
POL.update({"Baruch Marzel": "Binyamin Maor"})
import chronik_daten as _C
P15 = {p["name"]: p for p in json.load(open("/home/claude/spiel/daten/politiker_2015.json", encoding="utf-8"))}
INFO = {f: P15.get(e) or {} for e, f in POL.items()}
for n in ("Eyal Mizrahi", "Ronit Ben-Ami", "Noam Harel", "Noa Shapira"): INFO[n] = {}
for _e, _f in _C.PERS: INFO[_f] = {"jahrgang": 1945, "partei": {"Mendel Barkai":"Likud","Yechezkel Shachar":"Likud","Amnon Shoresh":"Likud","Elad Ornan":"Yesh Atid","Chanan Weissberg":"","Menashe Karmon":"Likud"}.get(_f, "Awoda")}
INFO["Shmuel Perlman"] = {"jahrgang": 1923, "partei": "Awoda"}; INFO["Dana Peretz"] = {"jahrgang": 1969}
INFO.update({"Moriya Weinberg": {"milieu":"Nationalreligiöse","anteil":"kompromisslos","partei":"Otzma","jahrgang":1974}, "Hodaya Amitai": {"milieu":"Nationalreligiöse","anteil":"prinzipientreu","partei":"Tkuma","jahrgang":1970}, "Samah Hamdan": {"milieu":"Arabische Bürger","anteil":"prinzipientreu","partei":"Ra'am","jahrgang":1972}})
FRAU = {"Orit","Yifat","Chana","Moriya","Hodaya","Emuna","Naama","Tzofia","Shlomit","Elisheva","Ayala","Racheli","Hallel","Samah","Rania","Aida","Gila","Yardena","Talia","Avital","Merav","Shira","Malka","Ortal","Zehavit","Tali","Sivan","Maya","Tehila","Hiba","Dana","Ronit","Noa"}
HAUT = ["#F2CDB0","#E8B995","#D9A47C","#C68B62","#9A6540"]
HAAR = ["#2B211B","#4A3222","#6B4A2F","#B07A3C","#D9B36A","#9B4A2A","#8B8F99","#C9CCD3"]
def aussehen(name):
    """Aussehen eines Politikers, immer gleich aus dem Namen gewürfelt. Milieu, Alter und Partei zählen mit."""
    r = random.Random(int(hashlib.md5(name.encode()).hexdigest(), 16)); i = INFO.get(name, {}); alt = 2015 - (i.get("jahrgang") or r.randint(1955, 1980))
    frau = name.split()[0] in FRAU; mil = i.get("milieu"); haredi = mil == "Ultraorthodoxe" and not frau
    a = dict(frau=frau, haut=r.choice(HAUT[:4]), haar=r.choice(["#C9CCD3","#A9ADB7"] if alt > 60 else ["#8B8F99","#4A3A2E","#5D4636"] if alt > 50 else HAAR[:3]), frisur=r.randint(0, 2), brille=r.random() < .35, krawatte=r.random() < .6, kopf="", mund=r.choice([60, 62, 63]), breite=r.choice([19, 20, 21]))
    a["bart"] = "lang" if haredi else "kurz" if not frau and r.random() < .4 else ""
    if haredi: a.update(kopf="hut", krawatte=False)
    elif mil == "Nationalreligiöse" and not frau: a["kopf"] = "kippa"
    elif mil == "Nationalreligiöse": a["kopf"] = {"kompromisslos": "gebunden", "prinzipientreu": "band"}.get(i.get("anteil"), "")
    elif mil == "Arabische Bürger" and frau and i.get("partei") == "Ra'am": a["kopf"] = "tuch"
    if a["kopf"] in ("gebunden", "band"): a["tuch"] = r.choice(["#7A2E3A","#3C5A8A","#6A4C93","#2F6F6A","#B5651D"])
    a["kleid"] = "#1A1D26" if haredi else FARBE.get(i.get("partei"), "#5A6680"); return a
def bild(name, gr=36, **ov):
    a = {**aussehen(name), **ov}; haut, haar, kl, b, frau = a["haut"], a["haar"], a["kleid"], a["breite"], a["frau"]
    s = f'<svg width="{gr}" height="{gr}" viewBox="0 0 100 100" role="img" aria-label="Porträt {name}" style="border-radius:50%;background:#DCE6F7;flex:none;vertical-align:middle">'
    if a["kopf"] == "gebunden": a["frisur"] = 2
    if frau and a["frisur"] < 2 and a["kopf"] != "tuch":
        l = [62, 82][a["frisur"]]; s += f'<path d="M24 46 Q24 14 50 14 Q76 14 76 46 L78 {l} Q50 {l+8} 22 {l} Z" fill="{haar}"/>'
    if frau and a["frisur"] == 2 and a["kopf"] not in ("gebunden", "tuch"): s += f'<circle cx="50" cy="13" r="9" fill="{haar}"/>'
    s += f'<path d="M12 104 Q14 74 40 71 L60 71 Q86 74 88 104 Z" fill="{kl}"/><path d="M42 58 H58 V73 Q50 82 42 73 Z" fill="{haut}"/>'
    if not frau: s += '<path d="M40 71 L50 86 L60 71 L64 74 L50 98 L36 74 Z" fill="#fff"/>' + ('<path d="M47 84 H53 L55 104 H45 Z" fill="#0B1B3F"/>' if a["krawatte"] else "")
    s += f'<ellipse cx="50" cy="43" rx="{b}" ry="24" fill="{haut}"/>'
    if not frau or a["frisur"] == 2: s += f'<ellipse cx="{50-b}" cy="45" rx="3.5" ry="5" fill="{haut}"/><ellipse cx="{50+b}" cy="45" rx="3.5" ry="5" fill="{haut}"/>'
    if a["bart"] == "lang": s += f'<path d="M{50-b} 43 Q{49-b} 76 50 91 Q{51+b} 76 {50+b} 43 Q{44+b} 56 50 54 Q{56-b} 56 {50-b} 43 Z" fill="{haar}"/>'
    if a["bart"] == "kurz": s += f'<path d="M{50-b} 44 Q{50-b} 70 50 69 Q{50+b} 70 {50+b} 44 Q{44+b} 56 50 55 Q{56-b} 56 {50-b} 44 Z" fill="{haar}"/>'
    if frau and a["kopf"] == "tuch": pass
    elif frau: s += f'<path d="M{49-b} 42 Q30 17 50 17 Q70 17 {51+b} 42 Q{62 if a["frisur"] else 38} 34 50 25 Q40 34 {49-b} 42 Z" fill="{haar}"/>'
    else: s += [f'<path d="M{49-b} 40 Q26 15 50 15 Q74 15 {51+b} 40 Q64 28 50 28 Q36 28 {49-b} 40 Z" fill="{haar}"/>', f'<path d="M{49-b} 40 Q24 13 56 13 Q76 17 {51+b} 40 Q66 30 40 25 Q34 30 {49-b} 40 Z" fill="{haar}"/>', f'<path d="M{49-b} 46 Q{47-b} 30 {53-b} 28 Q{54-b} 38 {52-b} 46 Z M{51+b} 46 Q{53+b} 30 {47+b} 28 Q{46+b} 38 {48+b} 46 Z" fill="{haar}"/>'][a["frisur"]]
    s += f'<circle cx="42" cy="43" r="2.2" fill="#22262F"/><circle cx="58" cy="43" r="2.2" fill="#22262F"/><path d="M37 37.5 Q42 35 46 37.5 M54 37.5 Q58 35 63 37.5" stroke="{haar}" stroke-width="2" fill="none"/><path d="M50 45 L48.5 51 H51" stroke="#0B1B3F" stroke-opacity=".35" stroke-width="1.5" fill="none"/>'
    s += f'<path d="M43 58 Q50 {a["mund"]} 57 58" stroke="{"#A8413F" if frau else "#8A4B3E"}" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
    if a["brille"]: s += '<g fill="none" stroke="#22262F" stroke-width="1.6"><circle cx="42" cy="43" r="6.5"/><circle cx="58" cy="43" r="6.5"/><path d="M48.5 43 H51.5"/></g>'
    if a["kopf"] == "hut":
        s += f'<path d="M{51-b} 34 Q{46-b} 44 {50-b} 52 Q{46-b} 58 {49-b} 64 M{49+b} 34 Q{54+b} 44 {50+b} 52 Q{54+b} 58 {51+b} 64" stroke="{haar}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
        s += '<ellipse cx="50" cy="29" rx="33" ry="5.5" fill="#12141B"/><path d="M31 28 Q30 7 40 7 Q50 10 60 7 Q70 7 69 28 Z" fill="#1A1D26"/><path d="M31 23 Q50 28 69 23 L69 28 Q50 32 31 28 Z" fill="#2F3442"/>'
    if a["kopf"] == "kippa": s += f'<path d="M34 21 Q50 6 66 21 Q50 27 34 21 Z" fill="{kl}"/><path d="M37 20.5 Q50 25 63 20.5" stroke="#fff" stroke-width="1.5" stroke-dasharray="2 2" fill="none"/>'
    t = a.get("tuch", "#7A2E3A")
    if a["kopf"] == "band": s += f'<path d="M28 34 Q29 21 50 20 Q71 21 72 34 Q62 26 50 26 Q38 26 28 34 Z" fill="{t}"/><path d="M31 29 Q50 19 69 29" stroke="#fff" stroke-opacity=".5" stroke-width="1.4" fill="none"/>'
    if a["kopf"] == "gebunden":
        s += f'<path d="M73 30 Q84 38 80 56 Q86 66 79 78 Q74 66 75 56 Q70 44 70 34 Z" fill="{t}"/><path d="M27 38 Q22 8 50 6 Q78 8 73 38 Q64 25 50 25 Q36 25 27 38 Z" fill="{t}"/>'
        s += '<path d="M27 32 Q38 12 66 12 M28 36 Q42 18 73 24 M34 16 Q56 12 73 34" stroke="#fff" stroke-opacity=".45" stroke-width="1.6" fill="none"/>' + f'<circle cx="74" cy="32" r="5" fill="{t}" stroke="#0B1B3F" stroke-opacity=".25"/>'
    if a["kopf"] == "tuch": s += f'<path fill-rule="evenodd" d="M50 10 Q78 10 77 46 Q78 76 64 82 Q50 88 36 82 Q22 76 23 46 Q22 10 50 10 Z M50 25 Q33 26 33 44 Q33 65 50 66 Q67 65 67 44 Q67 26 50 25 Z" fill="{kl}" stroke="#0B1B3F" stroke-opacity=".15"/>'
    return s + "</svg>"
def setze(a, datei):
    zeile = lambda n, g, inh: f'<span style="display:inline-flex;align-items:center;gap:10px;white-space:nowrap">{bild(n, g)}{inh}</span>'
    a = re.sub(r'<a href="Profil\.dc\.html">([^<]+)</a>', lambda m: zeile(m[1], 36, m[0]) if m[1] in INFO else m[0], a)
    a = re.sub(r'<div data-picture-slot[^>]*border-radius:50%[^>]*>Porträt</div>', bild("Yoav Linder", 72), a)
    a = re.sub(r'<div data-picture-slot[^>]*>Porträt</div>', f'<div style="display:flex;justify-content:center">{bild("Yoav Linder", 220)}</div>', a)
    al = "|".join(map(re.escape, sorted(INFO, key=len, reverse=True)))
    if datei in ("Main","MainSpieler","Praesident","Karte","KabinettRotation","ArchivRegierungen","ArchivAemter"): a = re.sub(rf'<b>({al})</b>', lambda m: zeile(m[1], 36, m[0]), a)
    if datei in ("Kommunalwahl","KommunalArcade","ArchivAemter","Karte"): a = re.sub(rf'<td>({al})</td>', lambda m: "<td>" + zeile(m[1], 30, m[1]) + "</td>", a)
    if datei in ("PraesidentWahl",): a = re.sub(rf'<span>({al})</span>', lambda m: zeile(m[1], 56, m[0]), a)
    if datei in ("Ressorts","Verteidigung","VerteidigungOpp"): a = re.sub(rf'<p>Minister ({al})</p>', lambda m: "<p>" + zeile(m[1], 40, "Minister " + m[1]) + "</p>", a)
    if datei == "Spielstart": a = re.sub(rf'<span class="muted">({al}) ·', lambda m: f'<span class="muted" style="display:flex;align-items:center;gap:8px">{bild(m[1], 40)}<span>{m[1]} ·', a); a = re.sub(r'(<span>(?:'+al+r') ·[^<]*)</span>', r'\1</span></span>', a)
    if datei == "EditorPolitiker": a = re.sub(rf'(<a href="#"[^>]*>)({al})</a>', lambda m: m[1] + zeile(m[2], 28, m[2]) + "</a>", a); a = a.replace("<h2>Yoav Linder</h2>", f'<div class="row">{bild("Yoav Linder", 72)}<h2>Yoav Linder</h2><a class="btn ghost" href="Aussehen.dc.html">Aussehen ändern</a></div>')
    return a
