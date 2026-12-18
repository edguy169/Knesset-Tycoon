Folgeauftrag Opus zu Bericht v53 v1 (Knesset-Tycoon, Branch fable, 18. Dezember 2026)

Arbeitskopie wie in Bericht v53 (Zweig fable, Standard mit 366, 367, 370, 371, 373 und 374 hinter Schaltern, Commit a9111e6). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Fragen an Pascal stellen und parallel an allem weiterarbeiten, was nicht an der Frage hängt. Nach jedem Schritt committen und pushen auf fable. Nächste Nummern doc_aenderungen 375, Fragen FCU, Problemliste 155, Bericht v54.

ZIEL

v53 hat das Duell zum ersten Mal erzeugt (Q3, zwei größte 69 und 65 wie echt, Blau-Weiß 30). Zwei Probleme bleiben, und Q3 kommt so nicht in den Standard. Zielrahmen aus Nachtrag 1 zu v46 unverändert. Der Großlauf wartet.

ENTSCHEIDUNGEN PASCAL ZU BERICHT v53

| Frage | Entscheidung |
| --- | --- |
| FCT (374) | nein. Mit 374 bleibt test_richtung nur grün, weil der Test genau an der Startwahl prüft, wo der Bonus noch 1,0 ist. Das ist faktisch eine Lockerung des festen Tests. Der Test hat recht, 2015 war das Rennen auch knapp und Likud und Zionistische Union hatten zusammen nur 54 Sitze. Ein fester Bonus 2,67 macht jede Wahl zum Duell (Q3 2021 61, echt 47). Ersatz siehe Punkt 1 |
| FCS (373) | nein |
| Neuheitsbonus 2,67 (372) | bleibt im Paket |

1. BONUS FÜR DAS AMT NACH DER ABSTIMMUNG ÜBER DEN AMTSINHABER (Vorschlag, Entscheidung Pascal zum Test, gilt für alle Parteien)

Befund. Echt war 2019 bis 2020 die Wahl eine Abstimmung über Netanyahu (Gantz, Lapid und ab September 2019 Lieberman wollten nicht mit ihm regieren, Anklage angekündigt im Februar 2019). 2015 waren fast alle Parteien für eine Koalition mit ihm offen. Der Baustein ist die Koalitionssperre (Groll ab 60, wie 362).

Regel. Die Stärke des Bonus für das Amt hängt davon ab, wie sehr die Wahl eine Abstimmung über den amtierenden Ministerpräsidenten ist, gemessen am Anteil der Sitze (Wahlabsicht ohne Bonus, wie bei den Führenden), die Parteien mit einer Koalitionssperre gegen ihn halten. Kaum Sperren, Bonus 1,0. Viele Sperren, bis 2,67. Dazwischen stetig, kein Sprung (S, Form und Bezugsgröße so wählen und begründen, dass 2015 nahe 1,0 und 2019a bis 2020 nahe 2,67 liegt, mit den Sperren im Spiel zu diesen Zeitpunkten belegt). Klären und begründen, wie Parteien zählen, die nie mit ihm regieren (Vereinte Liste, Klientelparteien), damit 2015 nicht schon hoch liegt. Knappheit (342) und 370 bleiben.

a) Bauen hinter Schalter, eigene Eichung (nur Daten), mit Neuheitsbonus 2,67.
b) Zeigen, wie stark der Bonus an der Startwahl und an jeder Wahl 2019a bis 2022 ist, mit den Parteien, die gerade eine Sperre halten.
c) test_richtung muss ohne Ausnahme grün sein, die Startwahl muss sich ohne 373 eichen lassen.

2. WARUM DIE TRADITIONELLEN ALS BLOCK WÄHLEN (zuerst zerlegen)

Befund aus dem Code. Die 243 Wählerpunkte einer Gruppe unterscheiden sich nur in den Positionen. Bindung, Bonus für das Amt, Neuheitsbonus und Kandidat sind für alle Punkte einer Gruppe gleich. Seit 358 wirken Bindung (und im Paket der Bonus für das Amt und der Neuheitsbonus) mal 2,67, die Positionen nicht. Damit sind die Unterschiede innerhalb einer Gruppe im Verhältnis auf ein Drittel geschrumpft. Vermutung von Pascals Assistenz. Auch ein Traditioneller aus der Mitte hängt so fest am Likud wie einer von rechts, die Gruppe wählt als Block (Likud 73 % in Q3, echt 47 bis 55 %).

a) Für die Traditionellen (und zum Vergleich Säkulare Peripherie und Russischsprachige) die Wahl je Wählerpunkt nach Lage auf den Achsen zeigen, an der ersten Wahl ab 2019, im Standard und in Q3. Wählt die Mitte der Traditionellen Likud oder Blau-Weiß?
b) Gegen die Quellen stellen. Selbsteinstufung der nicht religiösen Traditionellen Januar 2019 rechts 46, Mitte-rechts 23, Mitte 17, Mitte-links 7, links 3 %, der religiösen Traditionellen rechts 71, Mitte-rechts 14, Mitte 8,5 % (IDI 1/2019). Wahl 2020 nicht religiöse Traditionelle Likud 47, Blau-Weiß 39 %, religiöse Likud 55, Blau-Weiß 22 % (INES März 2021 nach JPPI).
c) Messen, wie viel es ändert, wenn die Positionen dasselbe Verhältnis zu den gleichen Teilen zurückbekommen wie vor 358 (Gewicht der Positionen im Nutzen mal 2,67, oder gleichwertig, mit eigener Eichung, nur Werte S). Zeigen, ob die Gruppen dann nach Lage wählen statt als Block, und was das mit Likud-Rahmen, Startwahl, Band und test_richtung macht.

3. ZIELMILIEU DER PARTEI GANTZ (Datenkorrektur mit Quelle, erst nach 2)

Echt hatte Blau-Weiß bei den nicht religiösen Traditionellen 39 %, bei den religiösen 22 % (JPPI, INES). Die Partei Gantz hat im Spiel nur das Säkulare Zentrum als Zielmilieu. Die Traditionellen als weiteres Zielmilieu der Partei Gantz messen (v50, 1c brachte allein +3,3 bei den Traditionellen), allein und zusammen mit dem Besten aus 2. Mit Quelle in doc_aenderungen eintragen, wenn es in den Standard kommt.

4. STANDARD UND ABSCHLUSS

a) Was beide Teile des Zielrahmens hält, test_richtung ohne Ausnahme grün lässt und nur Werte S oder Daten mit Quelle ändert, in den Standard. Neue Regeln (Punkt 1) bleiben Vorschlag hinter Schalter bis zur Freigabe.
b) Zu jeder Variante zeigen. Zielrahmen vollständig, zwei größte an jeder Wahl 2019a bis 2022 gegen echt (70, 65, 69, 47, 56), Blau-Weiß und Likud bei den Traditionellen, Start der Partei Gantz gegen die Quellen aus v52, Liste gegen beide getrennt, kleine Parteien an der Hürde, Otzma, zweite Wahl 2015, Band.
c) Ein Gesamtlauf der festen Tests am Ende, sonst nur betroffene Testdateien. Feste Tests nie lockern, auch nicht über den Zeitpunkt, an dem eine Regel wirkt.
d) „Stand für den Großlauf“ erst, wenn Likud und Blau-Weiß im Zielrahmen sind und alle 12 festen Tests grün sind.
e) Bericht v54 mit Zieltabelle oben, Abschnitten zu 1 bis 4.
