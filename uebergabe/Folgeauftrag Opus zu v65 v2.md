Folgeauftrag Opus zu Bericht v65 v2 (Knesset-Tycoon, Branch fable, 24. Dezember 2026)

Ersetzt v1, die nicht abgeschickt wurde.

Arbeitskopie wie in Bericht v65 v1 (Zweig fable, Standard G12 ab e90e83d, Stand 7b84c89). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Fragen an Pascal stellen und parallel an allem weiterarbeiten, was nicht an der Frage hängt. Nach jedem Schritt committen und pushen auf fable. Keine GitHub Actions. Hier nur Messungen auf 72 Läufen (0 bis 35, 100 bis 135) und einzelne Läufe zum Zerlegen, Großläufe macht Pascal auf seinem Rechner. Nächste Nummern doc_aenderungen 414, Fragen FEE, Problemliste 224, Bericht v66.

ZIEL

Das ist die letzte Runde der Eichung. Pascal: Das Spiel ist nicht 100 % realistisch, aber gut genug, und es war nicht als Großprojekt gedacht. Danach geht es an UI und Fertigmachen. Diese Runde behebt nur noch Fehler gegen das Doc und Daten mit Quelle, keine neuen Regeln. Am Ende steht ein Standard G13, ein letzter Großlauf auf Pascals Rechner und der Strich. Was dann nicht im Rahmen liegt, wird bekannte Abweichung mit Grund.

ENTSCHEIDUNGEN PASCAL ZU BERICHT v65

| Frage | Entscheidung |
| --- | --- |
| 412 (Herzog Ruhewert 45 aus der Personentabelle) | ja, in G13 |
| FEB | keine neue Regel (Bindung nach Eignung der Spitze nein). Erst Punkt 1, danach bekannte Abweichung, wenn sich nichts nach dem Doc findet |
| FED | nicht bauen |
| FEC | Pascal: dass rechts zu wenig an der Hürde scheitert, ist doof. Nur Punkt 2, sonst bekannte Abweichung |
| FEA | 343 nur, wenn Punkt 3 erklärt, warum Gantz schwächer wird, und der Anker hält. Sonst bekannte Abweichung |
| Großlauf | G12 ist gelaufen (unten), danach nur noch einer auf G13 |

GROSSLAUF G12 (schon gelaufen)

Auf main unter uebergabe/grosslauf/„Ergebnis Grosslauf G12 (2026-12-24).zip“. 300 Läufe, Startwerte 0 bis 299, fable 7b84c89 ohne Schalter, Pascals Rechner (11 Prozesse, 8950 s), keine Fehler. Ausgewertet von Claude mit tests/verlauf/zielrahmen.py.

| Wert | G12 (300) | Ziel | G11 (300) |
| --- | --- | --- | --- |
| Likud 1. / 2. / 3. Wahl ab 2019 (Mitte) | 35 / 34 / 32 | ab 29 | 34,5 / 35 / 32 |
| Likud unter 12 | 25 (8 %) | 0 | 19 |
| zwei größte 1. / 2. / 3. Wahl | 60 / 55 / 52 | 70 / 65 / 69 | 60 / 55 / 52 |
| Blau-Weiß | 26 (139 von 228 unter 30) | ab 30 | 26 |
| Haredim Stimmen 1. / 2. / 3. Wahl | 11,69 / 11,76 / 11,85 | 11,8 / 13,5 / 13,7 | 11,51 / 11,50 / 11,44 |
| Traditionelle Likud / Blau-Weiß | 54 / 15,1 | 47 bis 55 / 22 bis 39 | 54,2 / 15,6 |
| Gantz erste Umfrage / Höchstwert allein | 13 / 19 (Höchstwert in 246 von 296 außerhalb 19 bis 24) | 12 bis 15 / 19 bis 24 | 13 / 20 |
| Yesh Atid 2016 H1 bis 2018 H2 | 12,8 / 13 / 13 / 12,4 / 12,2 / 11,9 | 16 bis 29 | wie G12 |
| Zehut an der ersten Wahl nach 2015 | Auflösung 261, Verzicht 20, Sitz 18, scheitert 1 | tritt an, scheitert | Auflösung 221 |
| Otzma ohne Sitz 2019a (Verzicht als Liste) | 105 (35 %) | höchstens ein Viertel | 34 % |
| Absurdes | 0 von 300 | 0 | 2 |
| Startwahl Block / jede Liste auf einen Sitz | 299 / 296 von 300 | 60 bis 62 | 299 / 296 |
| Regierung ohne Likud | 48 | ab ein Zehntel | 28 |
| Liste Gantz mit Yesh Atid | 227 von 296 | Auskunft | 218 |
| Wahlen 2019 bis 2022 je Lauf | 0: 3, 1: 140, 2: 71, 3: 44, 4: 24, 5: 11, 6: 5, 7: 2, Mitte 2 | 5 | Mitte 1 |
| arabische Sitze 2019a / 2019b / 2021 / 2022 / 2026 (Mitte) | 14 / 15 / 14 / 14 / 15 | 10 / 13 / 10 / 10 / 19 | ähnlich |

Auffällig gegen G11. Likud unter 12 steigt von 19 auf 25 (mit 413), Haredim an der 1. Wahl fast im Ziel, Absurdes 0, Zehut löst sich noch öfter auf (FEC).

1. VERHASSTE PARTEI, GESPRÄCHE UND EINTRITT DER UNION (FEB)
a) Doc, Gegenreaktion. „Verhasst ist eine Partei, die für die Prinzipientreuen gar nicht in Frage kommt“, also über die Schmerzgrenze (Vorauswahl), nicht über das Verhältnis der Milieus. Bericht v65 1c prüft „verhasst“ über das Verhältnis (Zentrum zu Peripherie und Traditionellen 0, verhasst −2). Im Code für alle Stellen prüfen, wo „verhasst“ gebraucht wird (Gegenreaktion beim Eintritt, Beliebtheit des Chefs −10 bei Koalition mit verhasster Partei, Groll +30, Ärger der Wähler über Koalitionen, Gespräche nach 95, Unmut über die alte Regierung). Weicht der Code vom Doc ab, nach dem Doc berichtigen.
b) Prüfen, ob der Likud für die Prinzipientreuen des Friedenslagers (Zentrum) außerhalb der Schmerzgrenze liegt, und was mit a für die Union heißt, auf 72 Läufen (Union und Yesh Atid je Halbjahr 2015 bis 2018, Herzog, Blau-Weiß, Likud, Absurdes).
c) Union gleich nach der Startwahl mit dem Likud in der Regierung (G11 86 von 300, echt nie). Zerlegen (Summen der Union beim Beitritt, Abzüge, Gegenreaktion), Fehler gegen das Doc berichtigen. Bleibt es nach dem Doc so, mit Grund berichten.

2. VERFALLENE STIMMEN RECHTS (FEC)
Echt verfielen 2019a rechts rund 6 % (Neue Rechte 3,22 %, Zehut 2,74 %), im Spiel 1,2 %. Prüfen, ob die Neue Rechte (Abspaltung Bennett und Shaked Dezember 2018) im Spiel entsteht und wann, und warum sie selten allein an der Hürde scheitert. Prüfen, ob Zehut und die Neue Rechte beim Ereignis Listen nach dem Doc richtig abwägen (Chance zu scheitern aus den Umfragen, 413 gilt nur ohne Sitz). Nur Fehler gegen das Doc oder Daten mit Quelle beheben, sonst bekannte Abweichung mit Grund.

3. 343 UND GANTZ (FEA)
Erklären, warum Gantz mit 343 schwächer wird (Höchstwert 16,5 statt 19), obwohl er vorher in keiner Partei war (Liste mit Ya'alon, Telem, Yesh Atid, Bonus für das Amt, Lager). Ist das ein Fehler in 343 (trifft jemanden, den es nach dem Wortlaut nicht treffen soll), berichtigen und auf 72 Läufen messen. Hält dann der Anker von Gantz (19 bis 24) und Likud unter 12 wird nicht schlechter, 343 in G13. Dazu Likud unter 12 in G12 (25 statt 19 in G11) zerlegen, ob es an 413 hängt (gleiche Muster wie 215 oder neue), mit Läufen aus den 72 hier. Sonst 343 aus und FEA bekannte Abweichung.

4. G13 UND GROSSLAUF
a) G13 = G12 mit 412 und dem, was aus 1 bis 3 nach dem Doc berichtigt ist. Auf fable als Standard committen, Standard ohne Schalter gleich G13 mit Schaltern auf 72 von 72.
b) Ein Gesamtlauf der festen Tests auf diesem Commit. Feste Tests nie lockern.
c) Kurzbericht im Chat „bereit für den Großlauf“ mit Commit und Inhalt von G13. Pascal startet „Grosslauf starten v4.bat“ (main, dfdd187) mit Enter bei den Schaltern und lädt die ZIP hoch.
d) Bis die ZIP kommt, Liste der bekannten Abweichungen als eigene Datei vorbereiten (uebergabe/bekannte_abweichungen.md), je Punkt Wert, Ziel, Grund in einfachen Worten, Problemliste. Sie geht in die UI-Phase mit.
e) ZIP unter uebergabe/grosslauf/ auf main ablegen und mit zielrahmen.py auswerten. Läufe auf Pascals Rechner sind nicht bitgleich, auffällige Läufe hier mit demselben Startwert nachrechnen oder ähnliche Fälle in den 72 suchen.
f) Liste für den Strich wie v65 6e mit den Werten des Großlaufs. Was nicht im Rahmen liegt, in bekannte_abweichungen.md. Nur wenn etwas Absurdes neu auftritt (außer FDY), als Blocker an Pascal mit Vorschlag.
g) Bericht v66 mit Zieltabelle oben, Abschnitten zu 1 bis 4, „Stand für den Strich“ mit Commit, Problemliste v66. Kurz am Ende, was für die UI-Phase offen ist (nur Liste, nichts bauen).
