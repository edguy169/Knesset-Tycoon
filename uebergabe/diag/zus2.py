import sys, datetime; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
from kern import spiel
s=spiel.neues_spiel(int(sys.argv[1])); b=datetime.date.fromisoformat(sys.argv[2])
while s.datum<b: spiel.woche(s)
spiel.umfrage(s)
wm=s.wahl_milieu; mil=sorted({m for d in wm.values() for m in d}); tot={m:sum(d.get(m,0) for d in wm.values()) for m in mil}; alle=sum(tot.values())
for L,d in wm.items():
    if any(k in L for k in sys.argv[3].split(",")):
        t=sum(d.values()) or 1
        print(L, round(100*t/alle,2), {m[:10]:round(100*v/tot[m],1) for m,v in d.items() if v/t>0.03})
print([x[1][:110] for x in s.chronik if "Marzel" in x[1]][:6])
