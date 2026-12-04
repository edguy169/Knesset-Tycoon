import sys,os; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
from kern import spiel, waehler as W, politiker as PO
s=spiel.neues_spiel(3)
y=PO.person(s,"Eli Yishai"); import kern.modell as MM
print("start", y["rabbiner"], y["rabbiner_bei"], y["rabbiner_vg"], sorted(MM.RAT), sorted(s.rat))
for i in range(20): spiel.woche(s)
print("20w", y["rabbiner_bei"], {m:round(W.bindung_menge(m,"Yachad"),3) for m in y["rabbiner_vg"]})
y["partei"]="Likud"; PO.rabbiner(s)
print("wechsel", y["rabbiner_bei"], {m:(round(W.bindung_menge(m,"Yachad"),3),round(W.bindung_menge(m,"Likud"),3)) for m in y["rabbiner_vg"]}, sorted(MM.RAT))
y["status"]="ruhestand"; PO.rabbiner(s)
print("weg", y["rabbiner"], {m:round(W.bindung_menge(m,"Likud"),3) for m in ("Ultraorthodoxe","Traditionelle")}, sorted(MM.RAT))
