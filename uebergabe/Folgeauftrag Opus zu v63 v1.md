Folgeauftrag Opus zu Bericht v63 v1 (Knesset-Tycoon, Branch fable, 21. Dezember 2026)

Arbeitskopie wie in Bericht v63 v2 (Zweig fable, Standard G10, Commit a568496). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Fragen an Pascal stellen und parallel an allem weiterarbeiten, was nicht an der Frage hängt. Nach jedem Schritt committen und pushen auf fable. Keine GitHub Actions. Nächste Nummern doc_aenderungen 406, Fragen FDX, Problemliste 217, Bericht v64.

ZIEL

Die eine Runde nach dem Großlauf. Fehler gegen das Doc aus Großlauf 3 beheben, dann die drei Ursachen U1 bis U3 und FDW, alles zusammen als G11 über 300 Läufe hier messen. Danach zieht Pascal den Strich. Zielrahmen unverändert, dazu Absurdes 0.

ENTSCHEIDUNGEN PASCAL ZU BERICHT v63

| Frage | Entscheidung |
| --- | --- |
| FDV | nein zur neuen Regel (zweites Zielmilieu nach kleinstem Abstand). Die Regel steht schon im Doc (Personenparteien, Zielmilieus aus dem Chef, kern/politiker.py ziele_aus_chef). Gantz pragmatisch, Verhältnis 0 zu Peripherie, Traditionellen und Russischsprachigen. Er fällt bei der Peripherie nur an Nation heraus (40, Spanne ab 50), bei den Russischsprachigen nur um Bruchteile am Rand (Frage EG, Schalter ziele_toleranz). Stattdessen Punkt 3 |
| FDW | Abzug in der Regierungsbildung (178, 60) für liberale Chefs (364) gegen den amtierenden Ministerpräsidenten schon ab der Ermittlung, wie die Sperre aus 386. Das ändert die Entscheidung zu 386 („der Abzug bleibt bei der Ankündigung“). Keine feste Sperre in der Regierungsbildung, der Abzug bleibt brechbar, wie Gantz 2020 unter Anklage doch eintrat |
| FDT | 0 zwischen den Wahlen nach dem Doc (wie entschieden zu v62) |
| Messung ohne Sitz an Stichtagen ohne Wahl | nur an Jahren mit Wahl zählen (Vorschlag v63, 2d) |
| Liste nach dem Strich | entscheidet Pascal nach G11 |

1. FEHLER GEGEN DAS DOC (zuerst, sie ändern die Grundlage)
a) Gesperrte Politiker werden Chef (2c a, 11 Fälle, Absurdes Lauf 81). Sperre prüfen bei Flügelanführer (fluegel_anfuehrer), Gründung, Herausforderung und Nachfolge, auch bei Shas (Deri eine Woche nach dem Urteil). Neuer Prüfpunkt Absurdes, gesperrter Politiker als Chef.
b) Gemeinsamer Staat angenommen, eingebracht von rechten Parteien (2c j). Lauf 271 hier nachrechnen, Einbringen (Wert, Druck, Richtung) und Abstimmung zerlegen, wo die Richtung kippt, nach Doc berichtigen (Kerninteressen ja −100, nein +20). Prüfpunkte Absurdes, gemeinsamer Staat angenommen, und arabische Listen über 20 Sitze.
c) Yachad tritt allein an und scheitert (2c d, 229 mal). Doc, Antreten oder verzichten (Abschnitt Wahlen, Knesset). „Liegt eine Computerpartei dagegen klar unter der Hürde (Chance zu scheitern ab 80 %, S) und hat nach den 3 Runden weder Liste noch Anschluss, Fusion oder Verzicht gegen Zusage, löst sie sich auf, statt anzutreten.“ Das gilt beim Ereignis Listen unabhängig vom Wert der Eigenständigkeit (Regel vom 5. Dezember, die gilt zwischen den Wahlen). Prüfen, warum es bei Yachad (Probe Lauf 1, 16.09.2019) nicht greift, und berichtigen. Wenn das Doc an dieser Stelle zwei Regeln hat, die sich widersprechen, als Frage an Pascal mit Zahlen.
d) Likud tritt nicht an (2c g, Lauf 220). Prüfpunkt Absurdes, Wahl ohne Liste mit dem Likud. Tritt es hier auf, zerlegen und beheben.
e) Hadash als Partner des Likud (2c b). Probe auf die Summen der Mitglieder einer Fraktion (312). Fehler gegen das Doc beheben, sonst als Frage an Pascal.

2. U3, EICHUNG DER STARTBINDUNG
Fehler in eich_bindung.py beheben (Startwerte vor der Rechnung in die Grenzen und den Startfehler danach ausgeben, so lange rechnen, bis der Fehler wirklich fällt, sonst den Start behalten). Grenzen von Yesh Atid (nach 398), Meretz und Yachad bei den Traditionellen gegen das Doc prüfen. Neu eichen, Startwahl muss treffen. Dann die Bindung je Halbjahr 2015 bis 2022 in einer Probe ansehen (179). Erst wenn sie dann noch von selbst sinkt, die Ursache zerlegen und als Frage an Pascal.

3. U1, GANTZ (statt FDV)
a) Position von Gantz auf allen Achsen gegen Quellen prüfen, vor allem Nation (heute 40). Blau-Weiß 2019 Programm und Aussagen von Gantz (Jordantal, ungeteiltes Jerusalem, kein einseitiger Rückzug, Siedlungsblöcke, Gaza). Mit Quelle berichtigen, nicht nach dem Ergebnis.
b) Messen, welche Zielmilieus Gantz nach ziele_aus_chef bei der Gründung bekommt, mit der berichtigten Position, und was der Schalter ziele_toleranz (Frage EG) bewirkt. Dazu der Neuheitsbonus je Milieu in der Woche der Gründung, Yesh Atid und Arbeitspartei je Milieu, Blau-Weiß bei den Traditionellen und Russischsprachigen (2c h, Blau-Weiß dort schon zu stark).
c) Bleibt Gantz trotzdem bei einem Zielmilieu und Yesh Atid bricht weiter ein, das Ergebnis als Frage an Pascal in einfachen Worten mit Vorschlag nach dem Doc.

4. U2 UND FDW
a) FDT, Bonus für das Amt zwischen den Wahlen 0.
b) FDW wie oben. Messen Zahl der Wahlen 2019 bis 2022, Regierung nach der ersten Wahl mit Gantz oder Yesh Atid je Stand der Verfahren, Eintritt unter Anklage nach mehreren Wahlen weiter möglich (2020), Likud, Regierung ohne Likud, Absurdes.

5. G11, GESAMTLAUF UND BERICHT
a) G11 = G10 mit 1 bis 4 (und 3 nur mit Quelle). Erst je Punkt auf den 72 Läufen (0 bis 35, 100 bis 135), dann G11 über 300 Läufe hier (Startwerte 0 bis 299, mit grosslauf.py oder tests/verlauf, ein Rechenfaden je Lauf), eigene Eichung. Auswertung mit zielrahmen.py.
b) Zieltabelle wie v63 für G11 (300) neben Großlauf 3 und G10, dazu Zahl der Wahlen 2019 bis 2022, Absurdes je Prüfpunkt, arabische Sitze.
c) Hält G11 den Zielrahmen, Absurdes 0 und alle 12 festen Tests grün, in den Standard mit Einträgen in doc_aenderungen und „Stand für den Strich“ mit Commit melden. Sonst beste Fassung mit Lücke als Frage an Pascal.
d) Ein Gesamtlauf der festen Tests am Ende, sonst nur betroffene Testdateien. Feste Tests nie lockern.
e) Liste für den Strich, je Punkt mit G11-Wert, Ziel, Abstand. Spalten im Rahmen, bekannte Abweichung (Vorschlag mit Begründung), Blocker. Bekannte Abweichungen nach v63 2e (Haredim 2. und 3. Wahl, Otzma, Zehut, Russischsprachige, Yesh Atid 2016 H2 und 2017 H1, arabische Listen) nur neu messen, nicht bearbeiten.
f) Bericht v64 mit Zieltabelle oben, Abschnitten zu 1 bis 5, Problemliste v64.
