import json,glob,sys,statistics as st
from collections import defaultdict
K=("Ta'al",'Hadash',"Ra'am",'Balad')
for v in sys.argv[1:]:
    Z=defaultdict(list); O=defaultdict(list); S=defaultdict(list); B=0; W=0
    for f in glob.glob(f'/tmp/erg_{v}/*.json'):
        d=json.load(open(f)); seq=''
        for k in ('2019a','2021','2022','2026'):
            x=d.get(k)
            if isinstance(x,dict): Z[k].append(sum(n for p,n in x['listen'].items() if 'Otzma' in p.split('+')))
        for k in ('2019a','2019b','2020','2021','2022','2026'):
            x=d.get(k)
            if not isinstance(x,dict): continue
            L=[p for p in x['listen'] if set(p.split('+'))&set(K+('Vereinte Liste',))]
            voll=any(p=='Vereinte Liste' or len(set(p.split('+'))&set(K))==4 for p in L); seq+='V' if voll else 'b'
        B+='b' in seq; W+='bV' in seq
        for dat,s in d['staerke_voll']:
            if 'Otzma' in s: O[dat[:4]].append(s['Otzma'])
            if s and all(k in s for k in K):
                t=sum(s[k] for k in K); S[dat[:4]].append((s["Ta'al"]/t, s["Ra'am"]/t))
    print(v,'Otzma-Listen Sitze',{k:(round(st.mean(x),1),sum(1 for y in x if y==0)) for k,x in Z.items()},'Otzma eigene %',{y:round(st.median(O[y]),1) for y in ('2019','2021','2022','2026') if O[y]})
    print('  Anteil Ta\'al/Ra\'am an den vier',{y:(round(100*st.median(a for a,b in S[y])),round(100*st.median(b for a,b in S[y]))) for y in ('2015','2019','2021','2022','2026') if S[y]},'Läufe mit Bruch',B,'wieder vereint',W)
