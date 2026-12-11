import json,glob,sys
from collections import Counter
start={p['name'] for p in json.load(open('/home/claude/knesset-tycoon/daten/politiker_2015.json')) if p.get('partei')=='Likud'}
for v in sys.argv[1:]:
    runs=Counter(); paare=set(); fr=Counter()
    for f in glob.glob(f'/tmp/erg_{v}/*.json'):
        d=json.load(open(f)); seen=set()
        for w in d['likud_weg']:
            if w[1] in start and w[1] not in seen:
                seen.add(w[1]); runs[w[1]]+=1
                if w[0][:4] in ('2015','2016','2017','2018'): fr[w[1]]+=1
    print(v,'Startleute je Lauf weg',round(sum(runs.values())/36,2),{k:runs[k] for k in ("Miri Regev","Danny Danon","Moshe Ya'alon","Gideon Sa'ar","Tzipi Hotovely","Gilad Erdan","Yariv Levin")}, 'vor 2019', sum(fr.values()))
