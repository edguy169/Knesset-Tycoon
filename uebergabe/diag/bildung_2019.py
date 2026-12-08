"""Messskript zum Bericht v23 (8. Dezember 2026). Aufruf: python3 uebergabe/diag/bildung_2019.py ORDNER [ORDNER ...]
Je Verlauf die erste Regierung nach der ersten Wahl 2019 oder 2020, eingeteilt nach Zusammensetzung, getrennt danach, ob gegen
Netanyahu zu dem Zeitpunkt eine Anklage angekündigt oder erhoben ist. Dazu die Sitze rechts mit und ohne Yisrael Beiteinu."""
import json, glob, sys, collections
def fam(L):
    p = L.split('+')
    if 'Likud' in p: return 'Likud'
    if p[0] in ('Shas', 'UTJ'): return 'Haredim'
    if p[0] in ('Jüdisches Heim', 'Tkuma', 'Yachad', 'Otzma', 'Partei Bennett', 'Zehut'): return 'NatRel'
    if p[0] == 'Kulanu': return 'Kulanu'
    if p[0] == 'Yisrael Beiteinu': return 'YB'
    if p[0] in ('Hadash', 'Balad', "Ra'am", "Ta'al", 'Vereinte Liste'): return 'arabisch'
    if p[0].startswith('Partei ') and p[0] not in ('Partei Gantz', 'Partei Barak'): return 'aus dem Likud'
    return 'Mitte-links'
for o in sys.argv[1:]:
    c = collections.Counter(); rb = []; n = 0
    for f in glob.glob(o + '/*.json'):
        d = json.load(open(f))
        we = [x for x in d['wahl_ergebnisse'] if '2019-01' <= x[:7] <= '2020-12']
        if not we: continue
        n += 1; e = we[0]; tag = e[:10]; fz = collections.Counter()
        for t in e.split('Knessetwahl ')[1].split(','):
            L, k = t.strip().rsplit(' ', 1); fz[fam(L)] += int(k)
        rechts = fz['Likud'] + fz['Haredim'] + fz['NatRel'] + fz['Kulanu'] + fz['aus dem Likud']; rb.append((rechts, rechts + fz['YB']))
        reg = [x for x in d['regierungen'] if x[:10] >= tag]; r = reg[0][11:] if reg else 'keine'
        ank = any('Netanyahu' in x and x[:10] <= tag for x in (d.get('ankuendigungen') or []) + (d.get('anklagen') or []))
        frei = any('Netanyahu' in x and ('Freispruch' in x or 'eingestellt' in x) and x[:10] <= tag for x in (d.get('urteile') or []) + (d.get('verfahren') or []))
        teile = r.split(' (')[0].replace('Regierung ', '').split('+')
        ml = any(k in teile for k in ('Partei Gantz', 'Yesh Atid', 'YA', 'ZU', 'Awoda', 'Meretz', 'Partei Barak'))
        art = 'keine Regierung' if r.startswith('Regierung keine') or r == 'keine' else ('Likud mit Mitte-links' if ml and 'Likud' in teile else ('Mitte-links ohne Likud' if ml else ('rechts mit Yisrael Beiteinu' if ('YB' in teile or 'Yisrael Beiteinu' in teile) else 'rechts ohne Yisrael Beiteinu')))
        c[(art, 'Anklage angekündigt oder erhoben' if (ank and not frei) else 'ohne')] += 1
    print(o, n, 'Läufe | rechts ohne Yisrael Beiteinu unter 61 in', sum(1 for a, b in rb if a < 61), '| mit unter 61 in', sum(1 for a, b in rb if b < 61))
    for k, v in sorted(c.items(), key=lambda z: -z[1]): print('   %2d  %-30s %s' % (v, k[0], k[1]))
