"""Einfache eigene Parteilogos und Zeichen der Ressorts, je Zeichen weiße Formen auf 24 x 24."""
from gen import FARBE
S = 'fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
Z = {"Likud":f'<path d="M6 20V9h2V6h2v3h4V6h2v3h2v11Z" fill="#fff"/><path d="M11 20v-4h2v4Z" fill="FF"/>',
"Awoda":f'<circle cx="12" cy="12" r="4" {S}/><path d="M12 4v3M12 17v3M4 12h3M17 12h3M6.3 6.3l2.1 2.1M15.6 15.6l2.1 2.1M17.7 6.3l-2.1 2.1M8.4 15.6l-2.1 2.1" {S}/>',
"Hatnua":f'<path d="M8 20 11 4M16 20 13 4M12 7v2M12 12v2M12 17v2" {S}/>',"Yesh Atid":f'<path d="M4 17h16M7 17a5 5 0 0 1 10 0M12 5v3M5.5 9l2 2M18.500 9l-2 2" {S}/>'.replace("18.500","18.5"),
"Kulanu":f'<circle cx="12" cy="8" r="3" fill="#fff"/><path d="M6 19a6 6 0 0 1 12 0Z" fill="#fff"/>',"Jüdisches Heim":f'<path d="M4 12 12 5l8 7M6.5 11v8h11v-8" {S}/>',
"Tkuma":f'<path d="M12 20v-8M12 13C7 13 6 9 6 6c4 0 6 3 6 7ZM12 11c0-3 2-5 6-5 0 3-2 6-6 6" {S}/>',"Shas":'<path d="M4 18V8l4 4 4-7 4 7 4-4v10Z" fill="#fff"/>',
"UTJ":f'<path d="M7 5v14M17 5v14M7 7h10v10H7M10 10h4M10 13h4" {S}/>',"Yisrael Beiteinu":'<path d="M3 19 9 8l4 6 2-3 6 8Z" fill="#fff"/>',"Meretz":'<path d="M13 3 6 13h5l-1 8 8-11h-5Z" fill="#fff"/>',
"Hadash":f'<path d="M12 20V9M12 12c-3 0-5-2-5-5 3 0 5 2 5 5ZM12 12c3 0 5-2 5-5-3 0-5 2-5 5M12 18c-3 0-4-1-5-3M12 18c3 0 4-1 5-3" {S}/>',"Ra'am":f'<path d="M4 6h16v9h-8l-4 4v-4H4Z" {S}/>',
"Balad":f'<path d="M12 21v-7" {S}/><circle cx="12" cy="9" r="5.5" fill="#fff"/>',"Ta'al":f'<path d="M5 10v4h3l8 4V6l-8 4Z" fill="#fff"/><path d="M19 10v4" {S}/>',"Otzma":'<path d="M12 3 5 6v6c0 5 3 7 7 9 4-2 7-4 7-9V6Z" fill="#fff"/>',
"Yachad":f'<path d="M4 19 12 5l8 14ZM12 5v14" {S}/>',"Zehut":f'<path d="M7 21V4h11l-3 4 3 4H7" {S}/>',"Zionistische Union":f'<circle cx="9" cy="12" r="5" {S}/><circle cx="15" cy="12" r="5" {S}/>',"Vereinte Liste":'<circle cx="8" cy="8" r="3" fill="#fff"/><circle cx="16" cy="8" r="3" fill="#fff"/><circle cx="8" cy="16" r="3" fill="#fff"/><circle cx="16" cy="16" r="3" fill="#fff"/>'}
def logo(p, g=40):
    f = FARBE.get(p, "#5A6680"); return f'<svg width="{g}" height="{g}" viewBox="0 0 24 24" role="img" aria-label="Logo {p}" style="flex:none;border-radius:22%;background:{f}">{Z[p].replace("FF", f, 1) if p=="Likud" else Z[p]}</svg>'
R = {"Religionsangelegenheiten":'<path d="M6 4h9l3 3v13H6ZM9 11h6M9 15h6"/>',"Bildung":'<path d="M3 9l9-4 9 4-9 4ZM7 11v5c3 2 7 2 10 0v-5"/>',"Verteidigung":'<path d="M12 3 5 6v6c0 5 3 7 7 9 4-2 7-4 7-9V6Z"/>',"Gesundheit":'<path d="M10 4h4v6h6v4h-6v6h-4v-6H4v-4h6Z"/>',"Inneres":'<path d="M4 20V9l8-5 8 5v11ZM10 20v-6h4v6"/>',"Finanzen":'<path d="M4 7h16v10H4ZM12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4"/>',
"Außen":'<path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',"Bau, Verkehr und Infrastruktur":'<path d="M5 20V8h8v12M13 12h6v8M3 20h18M8 11h2M8 15h2"/>',"Justiz":'<path d="M12 4v16M7 20h10M5 7h14M5 7l-2 6h4ZM19 7l-2 6h4Z"/>',"Wirtschaft und Soziales":'<path d="M4 20V4M4 20h16M8 16l4-5 3 3 5-7"/>',"Amt des Ministerpräsidenten":'<path d="M4 9l8-5 8 5M4 20h16M6 9v9M10 9v9M14 9v9M18 9v9"/>'}
def ress(r, g=22): return f'<svg width="{g}" height="{g}" viewBox="0 0 24 24" aria-hidden="true" style="flex:none" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{R[r]}</svg>'
