Folgeauftrag Opus zu Bericht v62 v2 (Knesset-Tycoon, Branch fable, 20. Dezember 2026)

Ersetzt v1, die nicht abgeschickt wurde. Arbeitskopie wie in Bericht v62 (Zweig fable, Standard G10, Commit 4585aa2, Stand 3ca92ba). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Fragen an Pascal stellen und parallel an allem weiterarbeiten, was nicht an der Frage hängt. Nach jedem Schritt committen und pushen. Keine GitHub Actions. Nächste Nummern doc_aenderungen 405, Fragen FDV, Problemliste 206, Bericht v63.

ZIEL

Auswertung von Großlauf 3 nach Ursachen. Danach folgt nur noch eine Runde für die drei großen Ursachen unten, dann zieht Pascal einen Strich. Was dann im Zielrahmen liegt, ist fertig, was knapp daneben liegt, entscheidet Pascal einmal als Blocker oder bekannte Abweichung.

ENTSCHEIDUNGEN PASCAL ZU BERICHT v62

| Frage | Entscheidung |
| --- | --- |
| Stand für den Großlauf | ja, G10 bleibt Standard |
| FDT | 0 zwischen den Wahlen nach dem Doc, aber erst in der Runde nach dem Großlauf, zusammen mit dem Höchstwert von Gantz (170) und 196 |
| FDU | Flügel Nationalliberale bleibt wie im Standard (223 Größen, 400, 403), 404 bleibt aus. Zehut nach dem Großlauf NICHT über die Regel zum Antreten (393 bleibt, keine Ausnahme für eine Partei), sondern prüfen, ob das Thema der Partei (Cannabis, 172 und CL) bis zum Ereignis Listen wirken kann. Zehut setzt es 8 Wochen vor der Wahl, das Ereignis Listen liegt 7 Wochen davor, das Thema wirkt also nur eine Woche vor der Entscheidung. Echt kam der Aufstieg von Zehut im Februar 2019, um die Frist der Listen |

GROSSLAUF 3 (schon gelaufen)

Auf main unter uebergabe/grosslauf/„Ergebnis Grosslauf 3 (2026-12-20).zip“ (Commit 3106ac6). 300 Läufe, Startwerte 0 bis 299, Standard ohne Schalter, fable 3ca92ba, Pascals Rechner (12 Kerne, Python 3.14.6, Windows), keine Fehler. Darin laeufe/*.json, auswertung.txt (alte Auswertung) und stand.txt. Claude hat Lauf 0 gegen einen eigenen Lauf auf 3ca92ba geprüft, gleich bis auf die Rechenzeit. Starter v3 und grosslauf.py (ein Rechenfaden je Lauf, Ergebnis geprüft gleich) liegen auf main, daran nichts ändern.

Aus auswertung.txt, zur Einordnung in 2b und 2c:

| Wert | Großlauf 3 |
| --- | --- |
| Absurdes | NEIN, 2 von 10. Arabische Liste als Partner von Likud, JH, Bennett oder YB in Lauf 76 (2022 bis 2025) und 117 (2026). Netanyahu verlässt den Likud in Lauf 81 (2026-08-17, Partei Netanyahu) |
| Otzma ohne Sitz | 2019a 128 von 300, 2022 147, 2026 155 (Grenze ein Viertel) |
| Meretz ohne Sitz 2026 | 97 von 300 |
| allein an der Hürde gescheitert 2016 bis 2026 | Yachad 229, Zehut 95, Meretz 91, Partei Bennett 90, Kulanu 61, Ra'am 50, Otzma 48, JH 33 |
| Sitze nicht im Band | arabisch 2019a 14 (echt 10), 2019b, 2021, 2022, 2026; Haredim 2019a 14 (16), 2019b, 2022; Likud 2020 29 (36) |
| Wahlen 2019 bis 2022 | in vielen Läufen nur eine (echt 5), als ok gewertet |
| Regierung ohne Likud | 31 von 300 |

AUFTRAG

1. Auswertung erweitern (tests/verlauf/auswertung.py, auf fable). Sie soll den vollständigen Zielrahmen wie die Zieltabelle in v62 ausgeben (Likud je Wahl als Mitte, an den Tagen und nach Reihenfolge, Likud unter 12, zwei größte 1. / 2. / 3. Wahl, Blau-Weiß, Haredim als Stimmen 1. / 2. / 3. Wahl, Traditionelle Likud / Blau-Weiß, Gantz erste Umfrage und Höchstwert allein, Yesh Atid je Halbjahr 2016 bis 2018, Zehut an der ersten Wahl ab 2019, Otzma ohne Sitz, Absurdes, Startwahl, Regierung ohne Likud, Liste Gantz mit Yesh Atid), dazu den Anteil der Läufe außerhalb des Rahmens je Wert und je Lauf eine Zeile, damit sich Ausreißer finden lassen. Probe auf den 72 Läufen von G10, Werte müssen gleich v62 sein.

2. Großlauf 3 auswerten.
a) Prüfen, dass die Läufe 0 bis 35 und 100 bis 135 gleich G10 sind (bis auf die Rechenzeit), sonst stimmt der Stand nicht. Dann Zieltabelle wie v62 für Großlauf 3 (300), daneben G10 (72), Großlauf 1 und 2.
b) Jede Abweichung vom Zielrahmen und jeden Ausreißer einer der drei Ursachen zuordnen, mit Spur aus den Läufen, nicht geraten.

| Ursache | Problemliste |
| --- | --- |
| U1 Neuheitsbonus von Gantz wirkt nur im Säkularen Zentrum, frisst Yesh Atid statt der Zionistischen Union | 196, 170, Blau-Weiß bei den Traditionellen, Teil von 172 |
| U2 Bonus für das Amt zwischen den Wahlen 0,5 statt 0 nach dem Doc (FDT) | 172, Likud in den Umfragen, 170 |
| U3 Eichung der Startbindung wird schlechter statt besser, Bindung sinkt von selbst | 201, 179, 175, 182, 174 |

c) Was keiner der drei zuzuordnen ist, eigens auflisten, mit Häufigkeit und Spur. Das ist der wichtigste Teil des Großlaufs, er soll zeigen, ob noch etwas Großes fehlt. Mindestens zerlegen: die beiden Fälle Absurdes (Lauf 76, 117, 81), Yachad 229 mal allein gescheitert (Yachad war Blocker, nach 393 sollte es sich auflösen), Otzma ohne Sitz, die arabischen Listen über dem Band, die Zahl der Wahlen 2019 bis 2022.
d) Für die Runde danach je Ursache einen Lösungsweg nach dem Doc vorschlagen (bei U1 die Lücke im Doc, wie sich der Neuheitsbonus einer Partei mit einem Zielmilieu verteilt, als Frage an Pascal in einfachen Worten mit Vorschlag; bei U3 zuerst nach einem Fehler in der Eichung suchen). Für Punkte aus 2c, die ein Fehler gegen das Doc sind, ebenfalls den Weg. Noch nichts bauen.
e) Vorschlag für die Liste nach dem Strich. Was nach der Runde zu U1 bis U3 voraussichtlich im Rahmen liegt, was knapp daneben bleibt (Kandidaten für bekannte Abweichung, mit Begründung), was Blocker wäre. Kleine Punkte (Otzma 178, Haredim an der 2. und 3. Wahl 177, Zehut 199, Russischsprachige 176) einordnen.
f) Bericht v63 mit Zieltabelle oben, Abschnitten zu 1 und 2a bis 2e, Problemliste v63.
