import sys, datetime, json; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
from kern import spiel
sd=int(sys.argv[1]); s=spiel.neues_spiel(sd); snaps={}; n=0
ziele=["2015-02-15","2016-12-15"]
while s.datum<datetime.date(2017,1,1):
    spiel.woche(s)
    if len(s.umfragen)>n:
        n=len(s.umfragen)
        for z in ziele:
            if z not in snaps and s.datum.isoformat()>=z: snaps[z]={L:dict(d) for L,d in s.wahl_milieu.items()}
lap=[q for q in s.politiker if q["name"]=="Yair Lapid"]
json.dump({"snaps":snaps,"lapid":lap[0]["bel"] if lap else None},open(f"/tmp/diag/fluss_{sd}.json","w"),ensure_ascii=False)
