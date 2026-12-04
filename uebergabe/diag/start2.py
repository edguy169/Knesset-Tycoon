import sys; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
import numpy as np
from kern import spiel, waehler as W, modell as MM
s=spiel.neues_spiel(0); spiel.umfrage(s)
sp=np.array(W.M.R["share_P"])
for m,ps in (("Nationalreligiöse",("Jüdisches Heim","Tkuma","Otzma","Likud","Kulanu")),("Ultraorthodoxe",("UTJ","Shas","Yachad")),("Säkulares Zentrum",("Awoda","Hatnua","Yesh Atid","Meretz")),("Arabische Bürger",("Hadash","Ra'am","Balad","Ta'al"))):
    for g,(mm,a) in enumerate(MM.GRUPPEN):
        if mm==m: print(m[:8],a,{p[:6]:round(float(sp[g,MM.PARTEIEN.index(p)])*100,1) for p in ps})
wm=s.wahl_milieu; mil=sorted({m for d in wm.values() for m in d}); tot={m:sum(d.get(m,0) for d in wm.values()) for m in mil}; alle=sum(tot.values())
for L in ("Yachad","Shas","Jüdisches Heim"):
    d=wm[L]; t=sum(d.values()); print(L, round(100*t/alle,2), {m[:8]:round(100*v/t) for m,v in d.items() if v/t>.03})
