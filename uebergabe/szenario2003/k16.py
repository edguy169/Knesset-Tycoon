import xlrd,json,re,collections
b=xlrd.open_workbook('/home/claude/k16/e16.xls').sheet_by_index(0)
H=[str(x).strip() for x in b.row_values(0)]
P={'מחל':'Likud','אמת':'Awoda','יש':'Shinui','שס':'Shas','ל':'Nationale Union','מרצ':'Meretz','ג':'UTJ','ב':'Mafdal','ו':'Hadash','ם':'Am Echad','ד':'Balad','כן':'Yisrael BaAliyah','עם':"Ra'am",'קנ':'Ale Yarok','נץ':'Herut'}
O=collections.defaultdict(lambda:collections.Counter()); N={}
B=[]
for r in range(1,b.nrows):
    v=b.row_values(r)
    if not v[6] or not isinstance(v[2],float): print('übersprungen',r,v[:8]); continue
    c=int(v[0]); n=re.sub(r'\s+',' ',str(v[6])).strip(); N[c]=n
    d={'wb':v[2],'waehler':v[3],'gueltig':v[5]}
    for h,x in zip(H[7:],v[7:]): d[P.get(h,'andere')]=d.get(P.get(h,'andere'),0)+(x or 0)
    O[c].update(d); B.append((c,d))
T=collections.Counter()
for c in O: T.update(O[c])
print({k:int(x) for k,x in T.items()})
def z(cs):
    t=collections.Counter()
    for c in cs: t.update(O[c])
    return t
def zeige(n,t):
    g=t['gueltig']; print(n,'wb',int(t['wb']),'bet %.1f'%(100*t['waehler']/t['wb']),' '.join('%s %.1f'%(p,100*t[p]/g) for p in sorted(list(P.values())+['andere'],key=lambda p:-t[p]) if t[p]/g>.004))
S={"Jerusalem":3000,"Tel Aviv-Jaffa":5000,"Bnei Brak":6100,"Rischon LeZion":8300,"Petach Tikwa":7900,"Netanja":7400,"Haifa":4000,"Nazareth":7300,"Aschdod":70,"Be'er Scheva":9000}
ST={}
for n,c in S.items(): zeige(n+' ['+N.get(c,'?')+']',O[c]); ST[n]={k:int(x) for k,x in O[c].items()}
nrm=lambda s:re.sub(r'[^א-ת]','',s).replace('קרית','קריית').replace('יי','י').replace('וו','ו')
I=collections.defaultdict(list)
for c,n in N.items(): I[nrm(n)].append(c)
SK=json.load(open('/home/claude/spiel/daten/sektoren_2015.json')); SE={}
for m,d in SK.items():
    cs=[];f=[]
    for o in d['orte']:
        k=nrm(o.split('(')[0]); h=I.get(k)
        if h: cs+=h
        else: f.append(o)
    zeige(m,z(cs)); print('   fehlt',f); SE[m]={k:int(x) for k,x in z(cs).items()}; SE[m]['orte']=[N[c] for c in cs]
# arabische und drusische Orte
AR=[c for c in O if c and O[c]['gueltig'] and (O[c]['Hadash']+O[c]['Balad']+O[c]["Ra'am"])/O[c]['gueltig']>.33]
dr=[c for m in ['Drusen'] for o in SK[m]['orte'] for c in I.get(nrm(o.split('(')[0]),[])]
ar=[c for c in AR if c not in dr]
zeige('ARAB Orte %d'%len(ar),z(ar)); print('Anteil wb',z(ar)['wb']/T['wb'],z(dr)['wb']/T['wb'])
print('mögliche weitere Drusen/Beduinen:',[ (N[c],int(O[c]['wb'])) for c in O if c and c not in ar and c not in dr and (O[c]['Hadash']+O[c]['Balad']+O[c]["Ra'am"])/max(1,O[c]['gueltig'])>.08 and O[c]['wb']>1500])
zeige('doppelte Umschläge',O[0])
# Umland der Siedlungen Judäa/Samaria: bekannte Orte
js=['אריאל','מעלה אדומים','קרית ארבע','אפרת','בית אל','עפרה','קדומים','עלי','שילה','אלון מורה','אלקנה','קרני שומרון','גבעת זאב','אורנית','אלפי מנשה']
for o in js:
    for c in I.get(nrm(o),[]): zeige(N[c],O[c])
g=['נוה דקלים','גני טל','נצר חזני','נצרים','כפר דרום','קטיף','עצמונה','גדיד','נסנית','אלי סיני','דוגית','רפיח ים','מורג','בדולח','גן אור','בני עצמון','שליו','פאת שדה','כרם עצמונה']
gc=[c for o in g for c in I.get(nrm(o),[])]; zeige('GAZA '+str([N[c] for c in gc]),z(gc))
# Kibbuzim/Moschawim grob: Orte <1200 wb mit Awoda+Meretz>60
k=[c for c in O if c and 50<O[c]['wb']<1200 and (O[c]['Awoda']+O[c]['Meretz'])/max(1,O[c]['gueltig'])>.6]; zeige('linke Dörfer %d'%len(k),z(k))
# Urnen mit klarer Mehrheit
h=collections.Counter(); 
for c,d in B:
    if d['gueltig']>100 and (d['UTJ']+d['Shas'])/d['gueltig']>.8: h.update(d)
zeige('haredische Urnen',h); print('Anteil wb',h['wb']/T['wb'])
json.dump({'staedte':ST,'sektoren':SE},open('/home/claude/merk/wahl2003_orte.json','w'),ensure_ascii=False,indent=1)
D=json.load(open('/home/claude/spiel/daten/daten_2015.json')); w=sum(r['wb'] for r in D['regionen'].values())
print('2015 Milieuanteile',{m:round(100*sum(r['wb']*r['anteile'][m] for r in D['regionen'].values())/w,1) for m in D['milieus']},w)
for m,d in SK.items():
    g=d['gueltig']; print('2015',m,'bet %.1f'%(100*d['waehler']/d['wb']),' '.join('%s %.1f'%(p,100*x/g) for p,x in d.items() if p not in('orte','wb','waehler','gueltig')))
