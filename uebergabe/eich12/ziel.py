import sys,os,json;sys.path.insert(0,'/home/claude/spiel');sys.path.insert(0,'/home/claude/spiel/uebergabe/diag')
import richtung_pruefung as RP
z,f,land=RP.pruefen()
from kern import waehler as W
asc={p:round(x,3) for p,x in W.PARTEI_ASC.items() if x>-40}
import re
# wie weit das Modell ohne Ausgangswert vom echten Ergebnis je Liste weg ist
import kern.modell as MM
print('ERG'+json.dumps({'fehler':[list(map(str,x)) for x in f],'asc':asc,'land':{k:round(float(v),2) for k,v in land.items()}}))
