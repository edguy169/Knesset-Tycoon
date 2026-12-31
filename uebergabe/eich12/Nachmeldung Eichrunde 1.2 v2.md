NACHMELDUNG 2 ZUR EICHRUNDE 1.2, ZWEIKAMPF (01.01.2027). Auftrag Fassung 4, Folgeauftrag v2 und die erste Nachmeldung gelten weiter.

Hol den neuesten Stand von fable. Neu gebaut, die Zahlen sind noch nicht geeicht:
- 283, kern/waehler.py neuheitsbonus. Der Bonus für neue Gesichter zählt nach der Beliebtheit im eigenen Milieu (null bei 50, voll ab 75), nicht nach dem Landesschnitt. Wer schon in einer Partei war, bekommt ihn halb.
- 284, kern/wahlneu.py eignung und kern/waehler.py amt_setzen. Regel von Pascal: Das Milieu sucht sich seinen Kandidaten (echt Herzog, Lapid, Gantz, Eisenkot). Parteistärke mal Eignung des Chefs. Eine klar stärkere Partei führt das Lager, bei ähnlich starken oder lauter schwachen entscheidet, wem man das Amt zutraut. Die Knappheit gilt wieder zwischen den Lagern, sonst gibt es ohne Zweikampf keinen Sog und ohne Sog keinen Zweikampf. Der Sog mp steht auf 1,2 statt 0,6.
- 285, kern/beliebtheit.py. Beliebtheit verblasst (Hälfte in 3 Jahren), Chefs in der Opposition nutzen sich im eigenen Milieu ab (3 Punkte im Jahr, höchstens 15).

NEUES ZIEL, GLEICHRANGIG MIT DEM LIKUD
Zweikampf. Maßstab ist der Großlauf G13 vom 24. Dezember (uebergabe/berichte/Bericht v66 v1.md, uebergabe/bekannte_abweichungen.md). Zwei größte Listen zusammen dort 61, 55 und 53 Sitze an der ersten, zweiten und dritten Wahl ab 2019, echt 70, 65 und 69. Mindestens so gut wie G13, gern näher an echt. Stand jetzt in sieben Läufen an der ersten Wahl nach 2015 im Schnitt Likud 34 und Herausforderer 22, in fünf davon 21 bis 28, in zwei zersplittert die Mitte (14).

BITTE MESSEN
1. mp zwischen 0,8 und 1,8 (Varianten sog_0.8 und sog_1.8). Bei 2,0 lief der Likud auf bis zu 41 davon.
2. Likud nach 2021 nicht mehr dauerhaft unter 20, aber auch nicht dauerhaft über 38. Durch 284 und 285 dürfte er sich deutlich verändert haben, frühere Messungen dazu wiederholen.
3. Der Herausforderer soll über die Jahre wechseln. 2015 fast immer Herzog, danach oft Gantz oder Lapid, später auch ein neues Gesicht. Ein Unbekannter mit kleiner Partei darf ein Lager nicht führen.
4. Abspaltungen wie die von Sa'ar eher 5 bis 10 Sitze.

AM ENDE
Der Großlauf wird mit denselben Zielen ausgewertet wie G13, beide Werte nebeneinander in der Tabelle.
