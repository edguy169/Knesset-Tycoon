import json, sys, os
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from wahl_echt_lesen import lade, summe, K15, K19, _D
k15, d15 = lade(os.path.join(_D, 'knesset_20_2015_settlements.csv')); k19, d19 = lade(os.path.join(_D, 'knesset_21_2019_settlements.csv'))
sek = json.load(open('/home/claude/knesset-tycoon/daten/sektoren_2015.json', encoding='utf-8'))
G = {k: v['orte'] for k, v in sek.items()}
G['Säkulares Zentrum (Ramat HaSharon, Hod HaSharon, Givatayim, Kiryat Tivon)'] = ['רמת השרון', 'הוד השרון', 'גבעתיים', 'קרית טבעון']
G['Tel Aviv-Jaffa'] = ['תל אביב - יפו']; G['Jerusalem'] = ['ירושלים']; G["Be'er Scheva"] = ['באר שבע']; G['Aschdod'] = ['אשדוד']; G['Haifa'] = ['חיפה']
G['Rischon LeZion, Petach Tikwa, Netanja'] = ['ראשון לציון', 'פתח תקווה', 'נתניה']
G['viele Russischsprachige (Nazareth Illit, Karmiel, Ariel, Katzrin)'] = ['נצרת עילית', 'כרמיאל', 'אריאל', 'קצרין']
for g, orte in G.items():
    t15, s15, f15 = summe(d15, orte, K15); t19, s19, f19 = summe(d19, orte, K19)
    if not t15 or not t19: print(g, 'fehlt', f15, f19); continue
    a = {p: 100 * v / t15 for p, v in s15.items()}; b = {p: 100 * v / t19 for p, v in s19.items()}
    print(g, '| fehlt', f15, f19)
    print('   2015       gültig %7d' % t15, ' '.join('%s %.1f' % (p, a[p]) for p in ('Likud', 'Kulanu', 'Jüdisches Heim', 'Yachad', 'Shas', 'UTJ', 'Yisrael Beiteinu', 'Yesh Atid', 'Union', 'Meretz', 'arabisch')))
    print('   April 2019 gültig %7d' % t19, ' '.join('%s %.1f' % (p, b[p]) for p in ('Likud', 'Kulanu', 'Union der Rechten', 'Neue Rechte', 'Zehut', 'Shas', 'UTJ', 'Yisrael Beiteinu', 'Blau-Weiß', 'Arbeitspartei', 'Meretz', 'Gesher', 'arabisch')))
    r15 = a['Likud'] + a['Kulanu'] + a['Jüdisches Heim'] + a['Yachad'] + a['Shas'] + a['UTJ'] + a['Yisrael Beiteinu']
    r19 = b['Likud'] + b['Kulanu'] + b['Union der Rechten'] + b['Neue Rechte'] + b['Zehut'] + b['Shas'] + b['UTJ'] + b['Yisrael Beiteinu']
    print('   Likud %+.1f | Kulanu %+.1f | Nationalreligiöse (Heim, Yachad gegen Union der Rechten, Neue Rechte, Zehut) %+.1f | Shas %+.1f | Yisrael Beiteinu %+.1f | Mitte-links %+.1f | rechts und religiös zusammen %.1f -> %.1f' % (
        b['Likud'] - a['Likud'], b['Kulanu'] - a['Kulanu'], b['Union der Rechten'] + b['Neue Rechte'] + b['Zehut'] - a['Jüdisches Heim'] - a['Yachad'], b['Shas'] - a['Shas'], b['Yisrael Beiteinu'] - a['Yisrael Beiteinu'],
        b['Blau-Weiß'] + b['Arbeitspartei'] + b['Meretz'] + b['Gesher'] - a['Yesh Atid'] - a['Union'] - a['Meretz'], r15, r19))
