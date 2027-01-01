"""Probe, der Rechenkern der Wahl (kern/wahlneu.py, unverändert) mit Parteien, Köpfen und Milieus von 2003. Zum Vergleich dieselbe
vereinfachte Rechnung für 2015 (ohne Ausgangswerte, Wahlkampf und Themen). Aufruf im Spielordner, PYTHONPATH=. python3 probe2003.py"""
import sys,json,copy,types,numpy as np
from kern import spiel, wahlneu as N, sitze as SI
s=spiel.neues_spiel(1); W0=N._W(); mm=W0._mm; W0_LEUTE={k:list(v) for k,v in N.LEUTE.items()}
MIL=list(W0.MIL); GR=list(W0.GRUPPEN); B15=W0.M.R['B'].copy(); D15=copy.deepcopy(W0.M.D); PA15=list(W0.PARTEIEN)
M03=json.load(open('uebergabe/szenario2003/milieus_2003.json'))
def rechnen(W,B):
    N._W=lambda:W; N._SPEICHER.clear(); N.EIGNUNG.clear()
    for L,ps in W.LISTEN.items(): N.EIGNUNG[L]=N.eignung(ps)
    R=N.rechne({'fix_B':B},{}); D=W.M.D; reg=D['regionen']; tw=sum(r['wb'] for r in reg.values())
    g={m:sum(r['wb']*r['anteile'][m] for r in reg.values())/tw for m in MIL}
    je={m:np.zeros(len(W.LN)) for m in MIL}; land=np.zeros(len(W.LN)); pa=np.zeros(len(W.PARTEIEN))
    for i,(m,a) in enumerate(GR):
        w=D['anteile'][m].get(a,0)*D['beteiligung'][m].get(a,1); je[m]+=w*R['share_L'][i]; land+=g[m]*w*R['share_L'][i]; pa+=g[m]*w*R['share_P'][i]
    return 100*land/land.sum(),{m:100*v/v.sum() for m,v in je.items()},100*pa/pa.sum()
def zeig(W,land,echt,sitze,hz):
    v=[float(x) for x in land]; ok=[x if x>=hz else 0 for x in v]; t=sum(ok); q=[x*120/t for x in ok]; st=[int(x) for x in q]
    while sum(st)<120: j=max(range(len(v)),key=lambda j:ok[j]/(st[j]+1)); st[j]+=1   # größter Quotient, ohne Abkommen
    f=0
    for L,x,z in sorted(zip(W.LN,v,st),key=lambda t:-t[1]): print('  %-22s %5.1f  echt %5.1f   Sitze %2d echt %2d'%(L,x,echt[L],z,sitze.get(L,0)))
    print('  Abweichung im Schnitt %.2f Punkte, Sitze falsch %d'%(np.mean([abs(x-echt[L]) for L,x in zip(W.LN,v)]),sum(abs(z-sitze.get(L,0)) for L,z in zip(W.LN,st))//2))
def fake(PA,LISTEN,D,leute,**k):
    W=types.SimpleNamespace(_mm=mm,MIL=MIL,ACH=list(W0.ACH),GRUPPEN=GR,P=W0.P,PARTEIEN=PA,LISTEN=LISTEN,LN=list(LISTEN),CHEF_AKTUELL={},_CHEFS={},AUS_PARTEIEN=set(),SICHT={},NEU_DRANG={},NEU_REST={},NEU_BONUS=2.0,PARTEI_ASC={},TEILUNG_F=[None],AMT_AKTIV=[True],**k)
    W.P_LISTE=[W.LN.index(L) for p in PA for L in LISTEN if p in LISTEN[L]]
    M=W0.M; M.D=D; W.M=M
    mm.PARTEIEN[:]=PA; mm.BIND_FL.clear(); mm.THEMA_WAEHLER.clear(); mm.KI_HALTUNG=None
    N.LEUTE.clear(); N.LEUTE.update(leute); N.radikalisierung=lambda:{}
    return W
# ---- 2015 zum Vergleich ----
L15={L:list(ps) for L,ps in W0.LISTEN.items()}; SZ15=dict(N.SITZE)
W=fake(PA15,L15,D15,W0_LEUTE,AMT_LAGER=dict(W0.AMT_LAGER),AMT_KNAPP=list(W0.AMT_KNAPP),WIRK=dict(W0.WIRK),RETT=dict(W0.RETT))
A=sys.modules['abgeleitet']
l,je,pa=rechnen(W,B15); E=mm.ECHT_STIMMEN; t=sum(E.values())
print('2015, dieselbe vereinfachte Rechnung'); zeig(W,l,{L:100*v/t for L,v in E.items()},mm.ECHT_SITZE,3.25)
# ---- 2003 ----
LI={"Likud":["Likud"],"Awoda":["Awoda","Meimad"],"Shinui":["Shinui"],"Shas":["Shas"],"Nationale Union":["Yisrael Beiteinu","Moledet","Tkuma"],"Meretz":["Meretz","Demokratische Wahl"],
 "UTJ":["UTJ"],"Mafdal":["Mafdal"],"Hadash-Ta'al":["Hadash","Ta'al"],"Am Echad":["Am Echad"],"Balad":["Balad"],"Yisrael BaAliyah":["Yisrael BaAliyah"],"Ra'am":["Ra'am"],"Ale Yarok":["Ale Yarok"],"Herut":["Herut"]}
PA=[p for ps in LI.values() for p in ps]
#              W   R   S   F   N
POS={"Likud":(30,10,55,30,60),"Awoda":(-35,-50,-40,-45,20),"Meimad":(-25,30,-30,-20,30),"Shinui":(45,-90,0,-40,35),"Shas":(-55,80,35,45,55),"UTJ":(-40,95,25,35,50),
 "Yisrael Beiteinu":(25,-55,80,60,80),"Moledet":(30,40,100,65,95),"Tkuma":(10,75,90,65,85),"Mafdal":(15,60,75,45,75),"Meretz":(-50,-85,-75,-80,10),"Demokratische Wahl":(-30,-80,-60,-60,10),
 "Am Echad":(-85,-20,15,0,45),"Yisrael BaAliyah":(30,-30,50,15,60),"Hadash":(-80,-55,-85,-80,-50),"Ta'al":(-50,-20,-80,-75,-55),"Balad":(-55,-35,-95,-85,-70),"Ra'am":(-45,50,-75,-40,-40),
 "Ale Yarok":(0,-70,-30,-95,15),"Herut":(30,40,95,75,95)}
TYP={"Likud":"Programm","Awoda":"Programm","Meimad":"Programm","Shinui":"Personen","Shas":"Klientel","UTJ":"Klientel","Yisrael Beiteinu":"Personen","Moledet":"Programm","Tkuma":"Programm","Mafdal":"Programm",
 "Meretz":"Programm","Demokratische Wahl":"Personen","Am Echad":"Personen","Yisrael BaAliyah":"Personen","Hadash":"Programm","Ta'al":"Personen","Balad":"Programm","Ra'am":"Klientel","Ale Yarok":"Protest","Herut":"Programm"}
Z,P_,T_,NR,UO,RU,AR,DR=MIL
ZIEL={"Likud":[T_,P_],"Awoda":[Z,P_],"Meimad":[NR],"Shinui":[Z],"Shas":[UO,T_],"UTJ":[UO],"Yisrael Beiteinu":[RU],"Moledet":[NR],"Tkuma":[NR],"Mafdal":[NR],"Meretz":[Z],"Demokratische Wahl":[RU],"Am Echad":[P_,T_],
 "Yisrael BaAliyah":[RU],"Hadash":[AR],"Ta'al":[AR],"Balad":[AR],"Ra'am":[AR],"Ale Yarok":[Z],"Herut":[NR]}
# Köpfe (Name, Bekanntheit, Milieu), der erste ist der Chef. Bekanntheit geschätzt
K={"Likud":[("Ariel Sharon",100,P_),("Benjamin Netanyahu",99,P_),("Silvan Shalom",70,T_),("Limor Livnat",65,Z),("Shaul Mofaz",80,T_),("Tzachi Hanegbi",55,P_),("Meir Sheetrit",55,T_),("Ehud Olmert",80,Z),("Uzi Landau",50,Z)],
 "Awoda":[("Amram Mitzna",75,Z),("Shimon Peres",100,Z),("Binyamin Ben-Eliezer",85,T_),("Avraham Burg",65,Z),("Haim Ramon",70,Z),("Dalia Itzik",50,T_),("Matan Vilnai",50,Z),("Isaac Herzog",30,Z)],
 "Meimad":[("Michael Melchior",40,NR)],"Shinui":[("Tommy Lapid",90,Z),("Avraham Poraz",45,Z)],"Shas":[("Eli Yishai",80,UO),("Shlomo Benizri",45,UO),("Nissim Dahan",35,UO)],
 "UTJ":[("Yaakov Litzman",45,UO),("Meir Porush",45,UO),("Avraham Ravitz",45,UO),("Moshe Gafni",35,UO)],"Yisrael Beiteinu":[("Avigdor Lieberman",80,RU),("Yuri Stern",30,RU)],"Moledet":[("Binyamin Elon",45,NR)],"Tkuma":[("Zvi Hendel",35,NR)],
 "Mafdal":[("Effi Eitam",70,NR),("Zevulun Orlev",40,NR),("Yitzhak Levy",45,NR)],"Meretz":[("Yossi Sarid",85,Z),("Zehava Gal-On",30,Z),("Haim Oron",35,Z),("Yossi Beilin",75,Z)],"Demokratische Wahl":[("Roman Bronfman",30,RU)],
 "Am Echad":[("Amir Peretz",70,T_)],"Yisrael BaAliyah":[("Natan Sharansky",80,RU),("Yuli Edelstein",35,RU)],"Hadash":[("Mohammad Barakeh",45,AR)],"Ta'al":[("Ahmad Tibi",65,AR)],"Balad":[("Azmi Bishara",70,AR)],"Ra'am":[("Abdulmalik Dehamshe",40,AR)],
 "Ale Yarok":[("Boaz Wachtel",15,Z)],"Herut":[("Michael Kleiner",30,P_),("Baruch Marzel",35,NR)]}
# Bindung zum Start, Teil der Obergrenze, nach der Wahlgeschichte 1988 bis 1999 geschätzt
BI={Z:{"Awoda":.6,"Meretz":.45,"Likud":.25,"Shinui":.15},P_:{"Likud":.5,"Awoda":.3},T_:{"Likud":.75,"Shas":.35,"Awoda":.35},NR:{"Mafdal":.8,"Likud":.4,"Tkuma":.3,"Moledet":.3},UO:{"UTJ":.98,"Shas":.7},
 RU:{"Yisrael BaAliyah":.35,"Likud":.3,"Awoda":.2,"Yisrael Beiteinu":.2,"Shinui":.05},AR:{"Hadash":.7,"Ra'am":.65,"Balad":.35,"Ta'al":.15,"Awoda":.25,"Meretz":.12},DR:{"Awoda":.5,"Likud":.4,"Hadash":.12}}
ECHT={"Likud":29.39,"Awoda":14.46,"Shinui":12.28,"Shas":8.22,"Nationale Union":5.53,"Meretz":5.21,"UTJ":4.29,"Mafdal":4.20,"Hadash-Ta'al":2.98,"Am Echad":2.76,"Balad":2.26,"Yisrael BaAliyah":2.15,"Ra'am":2.08,"Ale Yarok":1.20,"Herut":1.15}
SE={"Likud":38,"Awoda":19,"Shinui":15,"Shas":11,"Nationale Union":7,"Meretz":6,"UTJ":5,"Mafdal":6,"Hadash-Ta'al":3,"Am Echad":3,"Balad":3,"Yisrael BaAliyah":2,"Ra'am":2}
t_=sum(ECHT.values()); ECHT={k:100*v/t_ for k,v in ECHT.items()}
def start03(bel={},zus=None,lager={},bi=BI,pos={}):
    D=copy.deepcopy(D15); D['positionen']={p:dict(zip("WRSFN",map(float,pos.get(p,POS[p])))) for p in PA}
    D['regionen']={r:{'wb':float(v['wb']),'anteile':v['anteile']} for r,v in M03['regionen'].items()}
    ana={"Likud":"Likud","Awoda":"Awoda","Meimad":"Awoda","Shinui":"Yesh Atid","Mafdal":"Jüdisches Heim","Moledet":"Otzma","Herut":"Otzma","Demokratische Wahl":"Meretz","Ale Yarok":"Meretz","Am Echad":"Awoda","Yisrael BaAliyah":"Yisrael Beiteinu"}
    kz=dict(mm_KURZ); mm.KURZ.clear(); mm.KURZ.update({p:kz.get(ana.get(p,p)) for p in PA})
    mm.ZIELMILIEUS.clear(); mm.ZIELMILIEUS.update(ZIEL); mm.HAUPTZIEL.clear(); mm.HAUPTZIEL.update({p:z[0] for p,z in ZIEL.items()}); A.TYP=TYP
    mm.RAT.clear(); mm.RAT.update({"Shas","UTJ"}); mm.KAND_POS.clear()
    W=fake(PA,LI,D,{},AMT_LAGER={"Likud":"A","Nationale Union":"A","Mafdal":"A","Yisrael BaAliyah":"A","Herut":"A","Awoda":"B","Meretz":"B","Am Echad":"B","Shinui":"B",**lager},AMT_KNAPP=[.5],
      WIRK={"Yisrael BaAliyah":-.05,"Ra'am":-.05,"Balad":-.05,"Ale Yarok":-.25,"Herut":-.25},RETT={"Yisrael BaAliyah":.1,"Ra'am":.1,"Balad":.1,"Ale Yarok":.15,"Herut":.15})
    N._W=lambda:W; N._START.clear(); N._START['\0bel']={}
    for p in PA:
        for n,_,_ in K[p]: N._START[n]={}
    N.LEUTE.update({p:[(n,float(b),mi,{m:max(5,min(95,N.startwert(mi,m,D['positionen'][p],n)+bel.get(n,0))) for m in MIL},i==0) for i,(n,b,mi) in enumerate(K[p])] for p in PA})
    N.SITZE.clear(); N.SITZE.update({"Likud":30,"Awoda":22,"Shinui":15,"Shas":11,"Nationale Union":9,"Meretz":9,"Mafdal":5,"UTJ":5,"Hadash-Ta'al":3,"Am Echad":3,"Balad":3,"Ra'am":3,"Yisrael BaAliyah":3})
    B=np.array([[mm.OBERGRENZE[a]*bi[m].get(p,0) for p in PA] for m,a in GR])
    return W,B
mm_KURZ=dict(mm.KURZ)
def lauf(titel,**k):
    mm.KURZ.clear(); mm.KURZ.update(mm_KURZ); W,B=start03(**k); l,je,pa=rechnen(W,B); print('\n2003,',titel); zeig(W,l,ECHT,SE,1.5); return W,je,pa
if __name__=='__main__':
    W,je,pa=lauf('erster Versuch, nichts nachgestellt')
    print('  je Milieu (gerechnet | Ziel aus den Urnen)'); V=M03['verhalten']
    for m in MIL:
        r=dict(zip(W.LN,je[m])); zi={('Arabisch' if p=='Arabische Listen' else p):100*x for p,x in V[m].items()}
        r['Arabisch']=sum(r.pop(x) for x in ("Hadash-Ta'al","Balad","Ra'am"))
        print('  %-18s'%m,' '.join('%s %d|%d'%(p[:9],round(x),round(zi.get(p,0))) for p,x in sorted(r.items(),key=lambda t:-max(t[1],zi.get(t[0],0))) if max(x,zi.get(p,0))>=2.5))
