import json, os, sys, importlib.util
P = "/home/claude/kt_design/project"
CSS = "/_blob/1f77b6b0cd9f765560f7ac3805ecb52b"
NAV = [("Main", "Übersicht"), ("Nachrichten", "Nachrichten"), ("Karte", "Karte"), ("Kalender", "Kalender"), "Eigene Partei",
       ("Parteizentrale", "Parteizentrale"), ("Politiker", "Politiker"), ("Anwerben", "Anwerben"), ("Mitglieder", "Mitglieder"),
       ("Gebaeude", "Gebäude"), ("Finanzen", "Finanzen"), ("Wahlkampf", "Wahlkampf"), ("Umfragen", "Umfragen"),
       "Land und Wähler", ("Lage", "Lage des Landes"), ("Milieus", "Milieus"), "Knesset und Regierung", ("Parlament", "Parlament"), ("Politik", "Politik"),
       ("Kabinett", "Kabinett"), ("Ressorts", "Ressorts"), ("Neuwahl", "Neuwahl und Vertrauen"), "Archiv", ("Archiv", "Statistik und Chroniken")]
DATUM = ("Mo 19. Januar 2015, Woche 4", "17. März 2015, in 8 Wochen", "₪ 48,6 Mio.")
REGIERT = ("Mo 2. November 2015, Woche 45", "regulär November 2019", "₪ 21,4 Mio.", "Likud")

def top(datum=DATUM):
    d, w, k = datum[:3]
    wer = datum[3] if len(datum) > 3 else 'Yesh Atid'
    return f'''<header class="top">
<div class="brand"><svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true"><path d="M13 2 L23 19 L3 19 Z M13 24 L3 7 L23 7 Z" fill="none" stroke="#fff" stroke-width="2"/></svg>Knesset-Tycoon</div>
<div class="meta">
<div><b>Datum</b>{d}</div>
<div><b>Knessetwahl</b>{w}</div>
<div><b>Konto {wer}</b>{k}</div>
</div>
<div class="spacer"></div>
<a class="btn white" href="Menue.dc.html">Menü</a>
<button class="btn white" type="button">Woche beenden</button>
</header>'''

def nav(on):
    out = ['<nav class="nav" aria-label="Bereiche">']
    for n in NAV:
        if isinstance(n, str): out.append(f'<div class="grp">{n}</div>')
        else:
            f, t = n
            out.append(f'<a{" class=\"on\"" if f == on else ""} href="{f}.dc.html">{t}</a>')
    out.append('</nav>')
    return "\n".join(out)

def page(title, inner):
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="{CSS}">
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>body{{margin:0}}</style>
</helmet>
{inner}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":900}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

def spiel(title, on, body, datum=DATUM):
    """Bildschirm im Spielfenster mit Leiste"""
    return page(title, f'<div class="kt">\n{top(datum)}\n<div class="body">\n{nav(on)}\n<main class="main">\n{body}\n</main>\n</div>\n</div>')

def ereignis(title, body, datum=DATUM):
    """Ereignisbildschirm, öffnet sich über dem Spielfenster"""
    return page(title, f'<div class="kt">\n{top(datum)}\n<div class="dim">\n<div class="modal" role="dialog" aria-label="{title}">\n{body}\n</div>\n</div>\n</div>')

def frei(title, body):
    return page(title, body)

def schreibe(screens, page_id, y=0):
    """screens: Liste (datei, titel, html). Schreibt Dateien und trägt sie in canvas.json ein."""
    cj = json.load(open(f"{P}/canvas.json", encoding="utf-8"))
    for i, (f, t, html) in enumerate(screens):
        open(f"{P}/{f}.dc.html", "w", encoding="utf-8").write(html)
        key = f"{f}.dc.html"
        if key not in cj["boards"]:
            cj["boards"][key] = {"x": i * 1520, "y": y, "w": 1440, "h": 900, "title": t, "page": page_id, "expand": "fill", "is_interactive": True}
            cj["order"].append(key)
    json.dump(cj, open(f"{P}/canvas.json", "w", encoding="utf-8"), ensure_ascii=False)
    print([s[0] for s in screens])

def p(party, color):
    return f'<span class="dot" style="background:{color}"></span>{party}'
FARBE = {"Likud": "#1F4FA3", "Zionistische Union": "#2E86DE", "Yesh Atid": "#14A3C7", "Vereinte Liste": "#3BA55C", "Jüdisches Heim": "#2A6B3F",
         "Kulanu": "#7BB3E8", "Shas": "#1B2A4A", "Yisrael Beiteinu": "#5B7DB1", "UTJ": "#3D3D3D", "Meretz": "#B5C334", "Yachad": "#8A6D3B", "Magen Yehudi": "#E0A100", "Otzma": "#E0A100", "Awoda": "#C62828", "Hatnua": "#8E5BB5", "Tkuma": "#7A4A1E", "Hadash": "#E05A47", "Ra'am": "#1E7B6B", "Balad": "#F08A24", "Ta'al": "#8BC5A0", "Zehut": "#D9488B"}
def pp(n): return p(n, FARBE.get(n, "#5A6680"))
def chip(farbe, text): return f'<span class="chip c-{farbe}">{text}</span>'
