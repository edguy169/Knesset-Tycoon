Folgeauftrag Opus zu Bericht v61 v2 (Knesset-Tycoon, Branch fable, 20. Dezember 2026)

Arbeitskopie wie in Bericht v61 (Zweig fable, Standard 366, 367, 370, 371, Code mit 375 bis 402 hinter Schaltern, Commit 7d92baf). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Fragen an Pascal stellen und parallel an allem weiterarbeiten, was nicht an der Frage hängt. Nach jedem Schritt committen und pushen auf fable. Nächste Nummern doc_aenderungen 403, Fragen FDT, Problemliste 196, Bericht v62.

ZIEL

Zwei Punkte vor dem Großlauf, Yesh Atid und der Flügel Nationalliberale. Grundlage ist G9 mit 401 in der zweiten Fassung (G10). Zielrahmen unverändert, die Haredim an den Stimmen. Der Großlauf wartet.

ENTSCHEIDUNGEN PASCAL ZU BERICHT v61

| Frage | Entscheidung |
| --- | --- |
| 402 | ja, Berichtigung nach Doc, in G10 und mit ihm in den Standard |
| 400 mit Berichtigung der Eichung | bleibt in G10 |
| FDP (401) | zweite Fassung ja. Der Bonus für das Amt wächst mit dem Vorsprung im Lager, von 0 bei Gleichstand bis voll bei einem Viertel mehr Sitzen als die zweite Liste des Lagers (S). Folgt dem Doc („Tauschen zwei Bewerber den Platz, springt nichts“). Erste Fassung nein |
| FDQ, FDR | nein, bleiben aus |
| FDS | eine Runde vor dem Großlauf für Yesh Atid (Punkt 1) und zusätzlich für den Flügel Nationalliberale (Punkt 2). Die Haredim an der 2. und 3. Wahl (11,6 statt 13,5 und 13,7 %) nach dem Großlauf |

1. YESH ATID

Befund aus v61, 1a. Yesh Atid steht 2016 bis 2018 bei 10 bis 11 Sitzen (echt 2017 20 bis 27, Anfang 2018 16 bis 25, Ende 2018 11 bis 16) und verliert in der Woche, in der Gantz gründet, die Hälfte, auch ohne Bonus für das Amt (8,8 auf 4,0 %, echt blieb es bei 9 bis 14). Mit so einem schwachen Lapid bringt die Liste Gantz zu wenig, Blau-Weiß bleibt bei 26.
a) Yesh Atid 2015 bis Ende 2018 gegen die Umfragen nach Halbjahr, mit 398, und zerlegen, welcher Teil des Nutzens es hält oder fehlt (Kandidat Lapid, Bindung nach 398, Laune und Themen in der Opposition, Arbeitspartei und Herzog, Gabbay, Bonus für das Amt zwischen den Wahlen, wenn es ihn dort gibt). Echt war Lapid 2017 in den Umfragen der Hauptherausforderer Netanyahus.
b) Die Woche der Gründung von Gantz zerlegen. Woher kommt der Neuheitsbonus von Gantz bei den Wählern von Yesh Atid, je Gruppe, welcher Teil des Nutzens, und warum verliert Yesh Atid auch ohne Bonus die Hälfte. Gegen echt (Januar 2019 Gantz 12 bis 15, Yesh Atid 9 bis 14, die Arbeitspartei verlor stärker).
c) Fehler gegen das Doc beheben, Daten mit Quelle korrigieren, sonst Lösung nach Doc als Frage an Pascal in einfachen Worten.

2. FLÜGEL NATIONALLIBERALE WÄHLT YISRAEL BEITEINU STATT ZEHUT

Pascal: Den Flügel haben wir extra für Zehut gebaut. Wenn Libertäre lieber einen Konservativen wie Lieberman wählen, ergibt es keinen Sinn, den Flügel zu behalten. Befund aus v61, 2c. Nach der Startwahl wählt der Flügel bei den Russischsprachigen zu 53 bis 54 %, bei den Traditionellen zu 60 %, in der Säkularen Peripherie zu 83 % Yisrael Beiteinu, Zehut nur 6 bis 20 %.

Vormessung (Claude, Lauf 0, Stand 7d92baf, nur KT_AN=zehut_fluegel,zehut_abspaltung,aus_ueberall, also nicht G9, 20. April 2015, Säkulare Peripherie kompromisslos, Anteile im Flügel). Nutzen aus den Positionen Zehut −0,02, Yisrael Beiteinu −0,45. Bindung der Zelle (fix_B) an Yisrael Beiteinu 47,2, an Zehut 0,06.

| Gegenprobe | Yisrael Beiteinu | Zehut |
| --- | --- | --- |
| alles an | 95 | 5 |
| ohne Bindung (delta 0) | 74 | 26 |
| ohne Wirksamkeit (wirk, Zehut −0,38) | 85 | 15 |
| ohne Kerninteressen (gamma 0) | 88 | 12 |
| ohne Kandidat | 95 | 5 |
| ohne Bindung, Wirksamkeit und Kerninteressen | 28 | 72 |

Einzeln abgeschaltet bleibt Yisrael Beiteinu überall vorn, deshalb fanden die Gegenproben in zehut_teile60.py keine Ursache. Den größten Teil macht die Bindung. Die Eichung 2015 bindet die Zellen des Flügels an Yisrael Beiteinu, weil Zehut 2015 nicht antrat. 400 gibt Zehut die Hälfte der Bindung an den Likud, die Bindung des Flügels hängt aber nicht am Likud, deshalb kommt bei Zehut nichts an. Echt war Feiglin mit Manhigut Yehudit bis Januar 2015 im Likud. Wirksamkeit und Kerninteressen (Wohnungsbau, Zuweisungen an die Städte gegen das Programm von Zehut) sind normale Regeln und bleiben, wie sie sind. Schwerpunkt ist die Bindung.
a) Die Vormessung in G9 (und G10) wiederholen, je Milieu des Flügels und je Anteil, mit Bindung je Partei in den Zellen des Flügels und den Gegenproben einzeln und zusammen.
b) Zerlegen, wie die Eichung 2015 die Startbindung der Zellen des Flügels setzt (Hauptpartei, Gegenflügel nach 173 und der Berichtigung zu 400, Faktor je Anteil und Flügel BIND_FL, Obergrenze), und warum dort Yisrael Beiteinu und nicht der Likud steht.
c) Gegen Quellen stellen, wen die Wähler von Feiglin und die späteren Wähler von Zehut 2015 gewählt haben (Manhigut Yehudit im Likud, Vorwahl 2012 23 %, Vorwahl 2014, Wähler von Zehut 2019 nach Orten aus 223, Russischsprachige Städte, Umfragen). Mit Quelle die Startbindung des Flügels berichtigen (Daten oder Fehler gegen das Doc), so dass 400 Zehut die Bindung mitgibt, die der Flügel 2015 tatsächlich hatte.
d) Messen, ob Zehut danach auf etwa 2,7 % kommt (April 2019) und antritt, und ob test_richtung grün bleibt.
e) Kommt Zehut auch mit richtiger Bindung nicht in die Nähe, den Flügel 223 samt 400 mit Zahlen zur Entscheidung vorlegen (behalten oder entfernen). Pascal will ihn nicht behalten, wenn er nicht für Zehut wirkt.

3. GESAMTLAUF, STANDARD, GROSSLAUF

a) G10 = G9 mit 401 in der zweiten Fassung, 402 und den Berichtigungen aus 1 und 2, 72 Läufe, eigene Eichung, vollständiger Zielrahmen wie in v61, dazu Yesh Atid 2016 bis 2018 und in der Woche der Gründung von Gantz, Liste Gantz mit Yesh Atid, Zehut und der Flügel je Partei.
b) Hält G10 Likud und Blau-Weiß im Rahmen, die Haredim an der ersten Wahl bei den Stimmen, alle 12 festen Tests grün und nichts Absurdes, alles in den Standard (375 mit 364 und 386, 353, 378, 381, 382, 384, 385 mit 2,0, 387, 388, 391, 392, 393, 396, 397, 398, 399, 400 und 223 nach Punkt 2 mit der Berichtigung der Startbindung, 401 zweite Fassung, 402 und die Berichtigungen), mit Einträgen in doc_aenderungen, und „Stand für den Großlauf“ mit Commit melden.
c) Hält er es nicht, die beste Fassung mit Lücke zeigen und als Frage an Pascal mit Lösungsvorschlag.
d) Ein Gesamtlauf der festen Tests am Ende, sonst nur betroffene Testdateien. Feste Tests nie lockern.
e) Problemliste für die Runde nach dem Großlauf wie in v61, 4e, dazu die Haredim an der 2. und 3. Wahl.
f) Bericht v62 mit Zieltabelle oben, Abschnitten zu 1 bis 3.
