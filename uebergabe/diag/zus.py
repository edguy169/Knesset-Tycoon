import sys; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
from kern import spiel
s=spiel.neues_spiel(0); spiel.umfrage(s)
wm=s.wahl_milieu
mil=sorted({m for d in wm.values() for m in d})
tot={m:sum(d.get(m,0) for d in wm.values()) for m in mil}
alle=sum(tot.values())
print("Milieu-Größen", {m[:10]:round(100*tot[m]/alle,1) for m in mil})
for L in sys.argv[1].split(","):
    d=wm.get(L,{}); t=sum(d.values()) or 1
    print(L, "Stimmen %", round(100*t/alle,2), "| Zusammensetzung", {m[:10]:round(100*v/t) for m,v in d.items() if v/t>.02}, "| Anteil im Milieu", {m[:10]:round(100*v/tot[m],1) for m,v in d.items() if v/t>.02})
