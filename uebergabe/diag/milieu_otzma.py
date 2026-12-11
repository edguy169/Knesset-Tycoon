import json,glob,sys,statistics as st
from collections import defaultdict
for v in sys.argv[1:]:
    O=defaultdict(list); D=defaultdict(list)
    for f in glob.glob(f'/tmp/erg_{v}/*.json'):
        d=json.load(open(f))
        for dat,mw in d['milieu_wahl']:
            y=dat[:4]
            for m in ('Traditionelle','Säkulare Peripherie','Nationalreligiöse'):
                x=mw.get(m,{}); O[(y,m)].append(sum(val for L,val in x.items() if 'Otzma' in L.split('+')))
            x=mw.get('Drusen',{}); D[y].append(sum(val for L,val in x.items() if any(p in L.split('+') for p in ('Hadash','Balad','Vereinte Liste')) or L=='Vereinte Liste'))
    print(v,'Liste mit Otzma je Milieu (Median %)',{f"{y} {m[:6]}":round(st.median(O[(y,m)]),1) for (y,m) in sorted(O) if y in ('2015','2019','2021','2022')})
    print('   Drusen Hadash/Balad/Vereinte Liste',{y:round(st.median(D[y]),1) for y in sorted(D)})
