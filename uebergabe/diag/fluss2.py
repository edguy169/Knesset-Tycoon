import sys, datetime, json; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
from kern import spiel
sd=int(sys.argv[1]); a,b=sys.argv[2],sys.argv[3]; P=sys.argv[4]
s=spiel.neues_spiel(sd); snaps={}; n=0; ev=[]
end=datetime.date.fromisoformat(b)+datetime.timedelta(days=40); nch=0
while s.datum<end:
    spiel.woche(s)
    ev+=[(s.datum.isoformat(),x[1][:120]) for x in s.chronik[nch:] if P in x[1] and any(k in x[1] for k in ("schließt","verzicht","Liste","aufl","Knessetwahl","Chef","Ermittlung","Anklage","tritt aus"))]; nch=len(s.chronik)
    if len(s.umfragen)>n:
        n=len(s.umfragen)
        for z in (a,b):
            if z not in snaps and s.datum.isoformat()>=z: snaps[z]={L:dict(d) for L,d in s.wahl_milieu.items()}
json.dump({"snaps":snaps,"ev":ev},open(f"/tmp/diag/fl2_{P}_{sd}.json","w"),ensure_ascii=False)
