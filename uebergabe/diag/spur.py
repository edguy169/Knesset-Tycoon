import sys, os, datetime, json; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
exec(open("/tmp/diag/kipatch.py").read())
exec(open("/tmp/diag/erwpatch.py").read())
exec(open("/tmp/diag/sichtpatch.py").read())
exec(open("/tmp/diag/zuspatch.py").read())
from kern import spiel, waehler as W
seed=int(sys.argv[1]); bis=datetime.date(*map(int,sys.argv[2].split("-")))
PS=["Shas","Likud","Kulanu","Yesh Atid","UTJ"]; NM=["Yair Lapid","Aryeh Deri","Benjamin Netanyahu","Moshe Kahlon"]
s=spiel.neues_spiel(seed); n=0; nch=0; out=[]
def zeile():
    wm=s.wahl_milieu; mil=sorted({m for d in wm.values() for m in d}); tot={m:sum(d.get(m,0) for d in wm.values()) for m in mil}
    alle=sum(tot.values()); r={"d":s.datum.isoformat()}
    for p in PS:
        L=next((L for L in wm if p in L.split("+") or L==p),None)
        if L is None: continue
        d=wm[L]; r[p]={"ges":round(100*sum(d.values())/alle,1), **{{"Traditionelle":"T","Ultraorthodoxe":"U","Säkulares Zentrum":"Z","Säkulare Peripherie":"P","Russischsprachige":"R"}[m]:round(100*d.get(m,0)/tot[m],1) for m in ("Traditionelle","Ultraorthodoxe","Säkulares Zentrum","Säkulare Peripherie","Russischsprachige")}}
        r[p]["L"]=L
    for q in s.politiker:
        if q["name"] in NM: r[q["name"].split()[-1]]=(round(q["bel"]),round(q.get("ruhe",0)),q["bek"],q.get("partei"),q.get("status"))
    return r
while s.datum<bis:
    spiel.woche(s)
    ev=[x for x in s.chronik[nch:] if any(k in x[1] for k in ("Lapid","Deri","Yesh Atid","Shas")) and not any(k in x[1] for k in ("Kommunal","PR-Aktion","Stimmteilung"))]; nch=len(s.chronik)
    for e in ev: out.append({"d":s.datum.isoformat(),"ev":e[1][:140]})
    if len(s.umfragen)>n:
        n=len(s.umfragen)
        if n%3==0: out.append(zeile())
json.dump(out,open(f"/tmp/diag/spur_{os.environ.get('TAG','')}{seed}.json","w"),ensure_ascii=False)
