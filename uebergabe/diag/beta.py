import sys, math; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
import numpy as np
from kern import waehler as W, modell as MM, wahl
ziel,_=W.anteile_land(asc=W.ASC_START)
W.P["beta"]=float(sys.argv[1])
if len(sys.argv)>2: MM.INNEN.clear()
W.V=W.vorb(W.P)
for _ in range(15):
    j,_b=W.anteile_land(asc=W.ASC_START)
    for L in W.LN: W.ASC_START[L]+=0.7*math.log(max(float(ziel[L]),1e-9)/max(float(j[L]),1e-9))
sp=np.array(W.M.R["share_P"])
for g,(m,a) in enumerate(MM.GRUPPEN):
    if m in ("Nationalreligiöse",): print(a,{p[:6]:round(float(sp[g,MM.PARTEIEN.index(p)])*100,1) for p in ("Jüdisches Heim","Tkuma","Otzma","Likud","Kulanu")})
print({L:round(float(v),2) for L,v in W.ASC_START.items()})
