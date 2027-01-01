"""Milieus je Region 2003. Ausgangspunkt sind die Anteile 2015, auf die Größe der Milieus 2003 gebracht, dann an das amtliche
Ergebnis 2003 jeder Region angepasst (EM mit Ausgangswerten). Aufruf: python3 milieus2003.py <Urnen.xls> <Ortsverzeichnis.xlsx> <daten_2015.json> <Ziel.json>"""
import sys,json,collections,numpy as np,xlrd,openpyxl
np.set_printoptions(suppress=True,linewidth=200)
xls,ver,dat,ziel=sys.argv[1:5]
P={'מחל':'Likud','אמת':'Awoda','יש':'Shinui','שס':'Shas','ל':'Nationale Union','מרצ':'Meretz','ג':'UTJ','ב':'Mafdal','ו':'Hadash','ם':'Am Echad','ד':'Balad','כן':'Yisrael BaAliyah','עם':"Ra'am",'קנ':'Ale Yarok','נץ':'Herut','ק':'andere'}
PL=['Likud','Awoda','Shinui','Shas','Nationale Union','Meretz','UTJ','Mafdal','Yisrael BaAliyah','Am Echad','Herut','Arabische Listen','Ale Yarok','andere']
b=xlrd.open_workbook(xls).sheet_by_index(0); H=[str(x).strip() for x in b.row_values(0)]
O=collections.defaultdict(collections.Counter); N={}
for r in range(1,b.nrows):
    v=b.row_values(r)
    if not v[6]: continue
    c=int(v[0]); N[c]=' '.join(str(v[6]).split()); d=O[c]; d['wb']+=v[2]; d['w']+=v[3]; d['g']+=v[5]
    for h,x in zip(H[7:],v[7:]):
        p=P.get(h,'andere'); p='Arabische Listen' if p in('Hadash','Balad',"Ra'am") else p; d[p]+=x or 0
# Umm al-Fahm, die Liste von Mahameed steht unter andere
for c in O:
    if c and O[c]['Arabische Listen']>.5*O[c]['g'] or N[c].startswith('אום אל-פחם'): O[c]['Arabische Listen']+=O[c]['andere']; O[c]['andere']=0
V=list(openpyxl.load_workbook(ver,read_only=True).worksheets[0].iter_rows(values_only=True))[1:]
BZ={int(r[1]):int(r[3]) for r in V if r[1] is not None and r[3]}; REL={int(r[1]):r[11] for r in V if r[1] is not None}
S={3000:"Jerusalem",5000:"Tel Aviv-Jaffa",6100:"Bnei Brak",8300:"Rischon LeZion",7900:"Petach Tikwa",7400:"Netanja",4000:"Haifa",7300:"Nazareth",70:"Aschdod",9000:"Be'er Scheva"}
RZ={1:"Restregion Jerusalem",5:"Restregion Tel Aviv",4:"Restregion Zentrum",3:"Restregion Haifa",2:"Restregion Nord",6:"Restregion Süd",7:"Westjordanland"}
HAND={1273:4,1306:4,1308:4,1062:4,781:4,1049:5,2032:5,883:5,180:5,50:3,1404:2}   # später eingemeindete Orte, Bezirk von Hand
for c in O:
    if c>=3400 and c<3999 and c not in BZ or 5400<=c<5440: HAND[c]=7   # 2005 geräumte oder nicht mehr geführte Gemeinden
BZ.update(HAND)
G=collections.defaultdict(collections.Counter); ohne=[]
for c,d in O.items():
    if not c: continue
    r=S.get(c) or RZ.get(BZ.get(c))
    if not r: ohne.append((N[c],c,int(d['wb']))); r='?'
    G[r].update(d)
assert not ohne, ohne
D=json.load(open(dat)); MIL=D['milieus']; R=list(D['regionen'])
NAT=dict(zip(MIL,[18,7.5,30.5,9,6,16.5,11.5,1])); 
wb=np.array([G[r]['wb'] for r in R]); n=np.array([[G[r][p] for p in PL] for r in R],float); g=n.sum(1)
T0=np.array([.72,.62,.66,.79,.83,.61,.615,.63])   # Beteiligung je Milieu, Grundwerte
# Ausgangswerte je Region, 2015 auf die Landesanteile 2003 gebracht
A=np.array([[D['regionen'][r]['anteile'][m] for m in MIL] for r in R])+1e-5
z=np.array([NAT[m] for m in MIL])/100
for _ in range(300):
    A*=(z/((A*wb[:,None]).sum(0)/wb.sum())); A/=A.sum(1,keepdims=True)
A0=A.copy()
# Ausgangswerte Wahlverhalten je Milieu in % (Nr. 13 der Recherche), Reihenfolge PL
V0=np.array([
 [22,31,25,2,2,12,0,1,0,1,0,0,2,1],        # Säkulares Zentrum
 [38,19,15,6,5,4,0,1,1,8,1,0,1,1],         # Säkulare Peripherie
 [51,10,7,16,4,1,1,2,0,4,1,0,1,1],         # Traditionelle
 [16,2,1,6,20,0,1,46,0,0,7,0,0,1],         # Nationalreligiöse
 [2,0,0,31,1,0,61,2,0,0,3,0,0,0],          # Ultraorthodoxe
 [28,6,24,2,19,2,0,1,14,2,0,0,0,2],        # Russischsprachige
 [2,6,0,2,0,4,0,0,0,5,0,80,0,1],           # Arabische Bürger
 [21,27,2,9,4,3,3,1,2,15,0,11,0,2]],float); V0=(V0+.03)/(V0+.03).sum(1,keepdims=True)
def em(ka,kv,N=4000):
    th=A0*T0; th/=th.sum(1,keepdims=True); pa=th.copy(); V=V0.copy(); cm=(pa*g[:,None]).sum(0)
    for _ in range(N):
        m=th@V; q=(n/np.maximum(m,1e-12))
        nt=th*(q@V.T); nv=V*(th.T@q)
        th=nt+ka*g[:,None]*pa; th/=th.sum(1,keepdims=True)
        a=th/T0; a/=a.sum(1,keepdims=True)   # Landesgrößen bleiben fest (von Pascal bestätigt)
        for _k in range(3): a*=z/((a*wb[:,None]).sum(0)/wb.sum()); a/=a.sum(1,keepdims=True)
        th=a*T0; th/=th.sum(1,keepdims=True)
        V=nv+kv*cm[:,None]*V0; V/=V.sum(1,keepdims=True)
    a=th/T0; a/=a.sum(1,keepdims=True); return a,V,th@V
aus={}
for ka,kv in ((.3,1),(.1,1),(.05,.5),(.03,1)):
    a,V,f=em(ka,kv); e=100*(f-n/g[:,None]); land=(a*wb[:,None]).sum(0)/wb.sum()
    print('ka',ka,'kv',kv,'Fehler je Region und Liste im Schnitt %.2f, vorher %.2f'%(np.abs(e).mean(),100*np.abs((lambda t:t/t.sum(1,keepdims=True))(A0*T0)@V0-n/g[:,None]).mean()),'Land',dict(zip([m[:9] for m in MIL],(100*land).round(1)))); aus[ka]=(a,V)
a,V=aus[.1]
for r,x,y,w in zip(R,a,A0,wb): print('%-20s %7d'%(r,w),(100*x).round(1),' 2015',[round(100*D['regionen'][r]['anteile'][m]) for m in MIL])
print('Wahlverhalten',PL)
for m,v in zip(MIL,V): print('%-18s'%m,(100*v).round(1))
sp=np.array([x[0] for x in aus.values()]); print('Spanne der vier Rechnungen',100*(sp.max(0)-sp.min(0)).max(0).round(3))
json.dump({'milieus':MIL,'listen':PL,'regionen':{r:{'wb':int(w),'waehler':int(G[r]['w']),'anteile':{m:round(float(x),3) for m,x in zip(MIL,y)},'stimmen':{p:int(G[r][p]) for p in PL}} for r,w,y in zip(R,wb,a)},'verhalten':{m:{p:round(float(x),3) for p,x in zip(PL,v)} for m,v in zip(MIL,V)}},open(ziel,'w'),ensure_ascii=False,indent=1)
