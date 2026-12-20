Folgeauftrag Opus zu Bericht v62 v1 (Knesset-Tycoon, Branch fable, 20. Dezember 2026)

Arbeitskopie wie in Bericht v62 (Zweig fable, Standard G10, Commit 4585aa2, Stand 3ca92ba). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Fragen an Pascal stellen und parallel an allem weiterarbeiten, was nicht an der Frage hängt. Nach jedem Schritt committen und pushen (Spiel auf fable, Starter auf main). Keine GitHub Actions. Nächste Nummern doc_aenderungen 405, Fragen FDV, Problemliste 206, Bericht v63.

ZIEL

Großlauf 3 über 300 Läufe auf dem Standard G10, danach Auswertung nach Ursachen. Danach folgt nur noch eine Runde für die drei großen Ursachen unten, dann zieht Pascal einen Strich. Was dann im Zielrahmen liegt, ist fertig, was knapp daneben liegt, entscheidet Pascal einmal als Blocker oder bekannte Abweichung.

ENTSCHEIDUNGEN PASCAL ZU BERICHT v62

| Frage | Entscheidung |
| --- | --- |
| Stand für den Großlauf | ja, G10 bleibt Standard |
| FDT | 0 zwischen den Wahlen nach dem Doc, aber erst in der Runde nach dem Großlauf, zusammen mit dem Höchstwert von Gantz (170) und 196 |
| FDU | Flügel Nationalliberale bleibt wie im Standard (223 Größen, 400, 403), 404 bleibt aus. Zehut nach dem Großlauf NICHT über die Regel zum Antreten (393 bleibt, keine Ausnahme für eine Partei), sondern prüfen, ob das Thema der Partei (Cannabis, 172 und CL) bis zum Ereignis Listen wirken kann. Zehut setzt es 8 Wochen vor der Wahl, das Ereignis Listen liegt 7 Wochen davor, das Thema wirkt also nur eine Woche vor der Entscheidung. Echt kam der Aufstieg von Zehut im Februar 2019, um die Frist der Listen |

TEIL A, GROSSLAUF VORBEREITEN (sofort)

1. Starter auf main (werkzeug/grosslauf), neue Fassung „Grosslauf starten v3.bat“, v2 bleibt liegen.
a) Ohne veraltete Schalter. v2 setzt KT_AN=aufgedeckt_ja und nennt „Standard mit FAO 1“. 308 ist längst Standard. v3 läuft ohne KT_AN und KT_AUS, Titel „Standard G10“.
b) Die Zahl der Läufe beim Start abfragen, mit 300 als Vorgabe bei Enter (für einen späteren Lauf über Nacht mit 1000 oder mehr). Die Startwerte ab 0 wie bisher, damit die Sätze 0 bis 35 und 100 bis 135 enthalten sind.
c) Prüfen, dass holen.ps1 alles holt, was der Standard braucht. holen.ps1 lässt uebergabe weg. Wenn das Spiel im Standard etwas aus uebergabe lädt (Eichungen, zum Beispiel uebergabe/daten/eich), ist der Großlauf falsch. Probe auf einer Kopie von fable 3ca92ba ohne uebergabe, Lauf 0 und Lauf 100 müssen gleich den Läufen 0 und 100 aus G10 (v797/v800) sein. Wenn nicht, beheben (Daten an den richtigen Ort oder holen.ps1), dann Probe wiederholen.
d) tests/verlauf/auswertung.py so, dass die Auswertung des Großlaufs den vollständigen Zielrahmen wie die Zieltabelle in v62 ausgibt (Likud je Wahl als Mitte, an den Tagen und nach Reihenfolge, Likud unter 12, zwei größte 1. / 2. / 3. Wahl, Blau-Weiß, Haredim als Stimmen 1. / 2. / 3. Wahl, Traditionelle Likud / Blau-Weiß, Gantz erste Umfrage und Höchstwert allein, Yesh Atid je Halbjahr 2016 bis 2018, Zehut an der ersten Wahl ab 2019, Otzma ohne Sitz, Absurdes, Startwahl, Regierung ohne Likud, Liste Gantz mit Yesh Atid), dazu die Verteilung (Anteil der Läufe außerhalb des Rahmens je Wert) und je Lauf eine Zeile, damit sich Ausreißer finden lassen. Probe auf den 72 Läufen von G10, Werte müssen gleich v62 sein.
e) Kurzbericht im Chat „Großlauf bereit“ mit Commit auf main und fable, Laufzeit je Lauf auf dem Arbeitsrechner, und was Pascal tun muss (v3 starten, ZIP hochladen).

TEIL B, AUSWERTUNG (sobald Pascal meldet, dass die ZIP hochgeladen ist)

2. ZIP unter uebergabe/grosslauf/ auf main ablegen, mit auswertung.py auswerten.
a) Zieltabelle wie v62 für Großlauf 3 (300), daneben G10 (72), Großlauf 1 und 2. Erst prüfen, dass die Läufe 0 bis 35 und 100 bis 135 gleich G10 sind, sonst stimmt der Stand nicht.
b) Jede Abweichung vom Zielrahmen und jeden Ausreißer einer der drei Ursachen zuordnen, mit Spur aus den Läufen, nicht geraten.

| Ursache | Problemliste |
| --- | --- |
| U1 Neuheitsbonus von Gantz wirkt nur im Säkularen Zentrum, frisst Yesh Atid statt der Zionistischen Union | 196, 170, Blau-Weiß bei den Traditionellen, Teil von 172 |
| U2 Bonus für das Amt zwischen den Wahlen 0,5 statt 0 nach dem Doc (FDT) | 172, Likud in den Umfragen, 170 |
| U3 Eichung der Startbindung wird schlechter statt besser, Bindung sinkt von selbst | 201, 179, 175, 182, 174 |

c) Was keiner der drei zuzuordnen ist, eigens auflisten, mit Häufigkeit und Spur. Das ist der wichtigste Teil des Großlaufs, er soll zeigen, ob noch etwas Großes fehlt.
d) Für die Runde danach je Ursache einen Lösungsweg nach dem Doc vorschlagen (bei U1 die Lücke im Doc, wie sich der Neuheitsbonus einer Partei mit einem Zielmilieu verteilt, als Frage an Pascal in einfachen Worten mit Vorschlag; bei U3 zuerst nach einem Fehler in der Eichung suchen). Noch nichts bauen.
e) Vorschlag für die Liste nach dem Strich. Was nach der Runde zu U1 bis U3 voraussichtlich im Rahmen liegt, was knapp daneben bleibt (Kandidaten für bekannte Abweichung, mit Begründung), was Blocker wäre. Kleine Punkte (Otzma 178, Haredim an der 2. und 3. Wahl 177, Zehut 199, Russischsprachige 176) einordnen.
f) Bericht v63 mit Zieltabelle oben, Abschnitten zu Teil A und 2a bis 2e, Problemliste v63.
