"""Messskript zum Bericht v23 (8. Dezember 2026, Antworten von 20:46 Uhr, Punkt 2). Liest die amtlichen Ergebnisse je Ort (Zentrale
Wahlkommission, Dateien expc der 20. und 21. Knesset, hier aus github.com/tamirgabgab/election-estimation, data/raw) nach uebergabe/daten/wahl_echt
geladen (seit Bericht v24 im Repo). Aufruf: python3 -I uebergabe/diag/echt/wahl_echt_sektoren.py. Die Zuordnung der Stimmzettel ist an den Landesergebnissen geprüft."""
import csv, io, json, sys, os
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'daten', 'wahl_echt')
def lade(f):
    raw = open(f, 'rb').read()
    for enc in ('utf-8-sig', 'cp1255'):
        try: t = raw.decode(enc); break
        except Exception: pass
    r = list(csv.reader(io.StringIO(t))); kopf = [x.strip() for x in r[0]]
    out = {}
    for z in r[1:]:
        if len(z) < 7: continue
        name = z[0].strip(); d = {}
        for k, v in zip(kopf[2:], z[2:]):
            try: d[k] = int(v)
            except Exception: d[k] = 0
        out[name] = d
    return kopf, out
K15 = {'מחל': 'Likud', 'אמת': 'Union', 'ודעם': 'arabisch', 'פה': 'Yesh Atid', 'כ': 'Kulanu', 'טב': 'Jüdisches Heim', 'שס': 'Shas', 'ל': 'Yisrael Beiteinu', 'ג': 'UTJ', 'מרצ': 'Meretz', 'קץ': 'Yachad'}
K19 = {'מחל': 'Likud', 'פה': 'Blau-Weiß', 'אמת': 'Arbeitspartei', 'שס': 'Shas', 'ג': 'UTJ', 'ום': 'arabisch', 'דעם': 'arabisch', 'טב': 'Union der Rechten', 'ל': 'Yisrael Beiteinu', 'כ': 'Kulanu', 'מרצ': 'Meretz', 'נ': 'Neue Rechte', 'ז': 'Zehut', 'נר': 'Gesher'}
def summe(daten, orte, karte):
    tot = 0; s = {}; fehlt = []
    for o in orte:
        d = daten.get(o)
        if d is None:
            kand = [n for n in daten if n.replace('-', ' ').replace('  ', ' ') == o.replace('-', ' ')]
            d = daten.get(kand[0]) if kand else None
        if d is None: fehlt.append(o); continue
        tot += d['כשרים']
        for k, p in karte.items(): s[p] = s.get(p, 0) + d.get(k, 0)
    return tot, s, fehlt
if __name__ == '__main__':
    k15, d15 = lade(os.path.join(_D, 'knesset_20_2015_settlements.csv')); k19, d19 = lade(os.path.join(_D, 'knesset_21_2019_settlements.csv'))
    for n, d, K in (('2015', d15, K15), ('April 2019', d19, K19)):
        tot = sum(x['כשרים'] for x in d.values()); s = {}
        for x in d.values():
            for k, p in K.items(): s[p] = s.get(p, 0) + x.get(k, 0)
        print(n, 'Orte', len(d), 'gültig', tot, {p: round(100 * v / tot, 2) for p, v in sorted(s.items(), key=lambda z: -z[1])})
