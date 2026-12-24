# Bericht v66 v1 (Strich auf G13, 24. Dezember 2026, Folgeaufträge Opus zu Bericht v65 v2 und zu Zwischenbericht v66 v1)

**Stand für den Strich. fable 9f9f2ee (Spielcode wie a28ad97, Standard G13).** Die Eichung ist erstmal abgeschlossen (Entscheidung Pascal). Großlauf G13 mit 300 Läufen auf Pascals Rechner, keine Fehler. Kein Wert ist mehr Blocker, was nicht im Rahmen liegt, steht mit Grund in bekannte_abweichungen.md.

| | |
| --- | --- |
| G13 | G12 mit 412 (Ruhewert der Beliebtheit aus der Personentabelle) und 414 (verhasste Partei nach der Schmerzgrenze, für Wähler und Beliebtheit) |
| Geprüft | Standard ohne Schalter gleich G13 mit Schaltern auf 72 von 72 Läufen, feste Tests 12 von 12 grün auf a28ad97 (ein Gesamtlauf), danach nur Dateien in uebergabe und zielrahmen.py geändert |
| Großlauf | main, uebergabe/grosslauf/Ergebnis Grosslauf G13 (2026-12-24).zip, stand.txt fable 9f9f2ee, 300 Läufe |
| Doc | 412, 414, 415 und die Entscheidungen in doc_aenderungen.md |
| Nächste Nummer | Änderung 416, Frage FEF, Problemliste 226, Bericht v67 |

## Zieltabelle

| Wert | Ziel und echt | G13 (300) | G12 (300) | G11 (300) |
| --- | --- | --- | --- | --- |
| Likud an den Tagen | ab 29 (35 / 32 / 36 / 30 / 32) | 33 / 32 / 31 / 33 / 32 | 34 / 32 / 32 / 32 / 32 | 34 / 33 / 31 / 33 / 32 |
| Likud 1. / 2. / 3. Wahl ab 2019 | ab 29 | 34 / 35 / 33 | 35 / 34 / 32 | 34,5 / 35 / 32 |
| Likud unter 12 (Läufe) | 0 | 19 | 25 | 19 |
| zwei größte 1. / 2. / 3. Wahl | 70 / 65 / 69 | 61 / 55 / 53 | 60 / 55 / 52 | 60 / 55 / 52 |
| Blau-Weiß | ab 30 (35) | 27 | 26 | 26 |
| Haredim Stimmen 1. / 2. / 3. Wahl | 11,8 / 13,5 / 13,7 | 11,65 / 11,72 / 11,88 | 11,69 / 11,76 / 11,85 | 11,51 / 11,50 / 11,44 |
| Traditionelle Likud / Blau-Weiß | 47 bis 55 / 22 bis 39 | 53,6 / 17,3 | 54 / 15,1 | 54,2 / 15,6 |
| Gantz erste Umfrage / Höchstwert | 12 bis 15 / 19 bis 24 | 13 / 21,5 | 13 / 19 | 13 / 20 |
| Yesh Atid 2016 bis 2018 je Halbjahr | 16 bis 29 | 13 / 13,3 / 13,3 / 12,9 / 12,5 / 11,9 | 12,8 / 13 / 13 / 12,4 / 12,2 / 11,9 | 12,8 / 13 / 13 / 12,4 / 12 / 11,9 |
| Zehut an der ersten Wahl | tritt an, scheitert | Auflösung 275, Verzicht 16, Sitz 8, scheitert 1 | 261, 20, 18, 1 | 221, 20, 22, 37 |
| Otzma ohne Sitz 2019a (Verzicht als Liste) | höchstens ein Viertel | 100 (33 %) | 105 (35 %) | 102 (34 %) |
| Startwahl Block / jede Liste auf einen Sitz | 60 bis 62 / 30 von 36 | 295 / 292 | 299 / 296 | 299 / 296 |
| Regierung ohne Likud | ab ein Zehntel | 35 (12 %) | 48 (16 %) | 28 (9 %) |
| Wahlen 2019 bis 2022 | 5 | Mitte 2, eine in 133 | Mitte 2, eine in 140 | Mitte 2, eine in 129 |
| Union in der ersten Regierung 2015 mit dem Likud | nie | 54 | 82 | 83 |
| Absurdes (Läufe) | 0 | 1 (Lauf 40) | 0 | 2 (davon Hadash 1) |

Der Wert „Mitte 1“ für die Zahl der Wahlen in G11 in Bericht v65 stimmt nicht, nachgerechnet sind es 2.

## 1 Verhasste Partei und die Zionistische Union (FEB)

### 1a Prüfung aller Stellen

| Stelle | Doc | Code bis G12 | Ergebnis |
| --- | --- | --- | --- |
| Gegenreaktion beim Eintritt | verhasst ist, was für die Prinzipientreuen gar nicht in Frage kommt (Zeile Schmerzgrenze) | nur das Verhältnis der Milieus (332) | weicht ab |
| Beliebtheit des Chefs −10 | siehe Gegenreaktion | ein Zielmilieu mit −2 (233) | weicht ab |
| Groll der Politiker +30 | siehe Gegenreaktion | ein Zielmilieu mit −2 | weicht ab |
| Ärger über Koalitionen, Gespräche (95) | eigene Formel aus Identität und Sache | wie im Doc | kein Fehler |
| Unmut über die alte Regierung | aus der Empörung | wie im Doc | kein Fehler |

### 1b Likud und Friedenslager

Für die Prinzipientreuen des Friedenslagers und der Liberalen Mitte liegt der Likud jenseits der Schmerzgrenze, für die Falken nicht. Zusammen kommt er für drei Viertel der Prinzipientreuen im Säkularen Zentrum nicht in Frage. Die Empörung bleibt trotzdem 0, weil der Likud mit Abstand 60 unter der Schwelle von 100 liegt.

### 1a Berichtigung (414) und Messung, je 72 Läufe auf denselben Startwerten

| Wert | G12 mit 412 | alle drei Stellen nach dem Doc-Satz | G13, Wähler und Beliebtheit |
| --- | --- | --- | --- |
| Union 2016 bis 2018 | 15,2 / 14,6 / 14,2 / 14,1 / 13,8 / 13,9 | wie links (bis 0,5) | 15,2 / 14,7 / 14,2 / 14,2 / 14,0 / 13,8 |
| Yesh Atid 2016 bis 2018 | 12,8 / 13,0 / 13,1 / 12,9 / 12,3 / 11,7 | 13,2 / 13,1 / 13,3 / 12,9 / 12,6 / 12,1 | 12,8 / 13,1 / 13,1 / 12,8 / 12,2 / 11,7 |
| Herzog Anfang 2017 | 44,8 | 44,7 | 44,8 |
| Blau-Weiß | 25 | 29 | 26 |
| Likud 1. / 2. / 3. Wahl | 35 / 36 / 34 | 33 / 35 / 33 | 35 / 35 / 32 |
| Likud unter 12 | 3 | 5 | 3 |
| Austritte aus dem Likud | 371 | 798, Barkat im März 2015 in 49 von 72 | 333 |
| Regierung ohne Likud | 6 | 9 | 6 |
| Absurdes | 1 (Likud 1,1 %, Lauf 110) | 1 (Netanyahu verlässt den Likud 2026, Lauf 32) | 0 |

Der Groll der Politiker bleibt deshalb beim alten Auslöser (FEE, von Pascal entschieden, 415). Für Yesh Atid und die Union bringt die Berichtigung nichts, FEB ist damit bekannte Abweichung.

### 1c Union gleich nach der Startwahl mit dem Likud

In G12 82 von 300 Läufen. Es hängt nur an den Sitzen. Mit Kulanu 10, Jüdisches Heim 8 und Union 24 wie echt kommt immer die echte Koalition (125 von 125). Hat der Block 60 oder bringen Likud, Union und Yisrael Beiteinu genau 61, gewinnt die Union knapp (Nutzen für den Likud 144,9 gegen 137,1). Summe der Union mit allen Abzügen aus dem Doc +9,6 und +2,3 bei einer Grenze von −25. Das Doc verlangt die echte Koalition in der Mehrheit der Läufe, das sind 73 %. Kein Fehler, bekannte Abweichung.

## 2 Verfallene Stimmen rechts (FEC)

| | Spiel (G12, 300) | echt |
| --- | --- | --- |
| Bennett gründet | 276 Läufe, 182 im Jahr 2019, meist drei bis vier Monate vor der Wahl | Dezember 2018, gut drei Monate vorher |
| Bennett an der ersten Wahl | allein unter der Hürde 80 (Mitte 2,7 %), allein mit Sitz 29, gemeinsame Liste 92, Auflösung 37, Verzicht 6, Anschluss 7 | allein, 3,22 % |
| Zehut | Auflösung 254, allein unter der Hürde 16, gemeinsame Liste 17, Verzicht 13 | allein, 2,74 % |
| verfallen rechts | Schnitt 1,1 %, ab 3 % in 38 Läufen | rund 6 % |

Die Abwägung beim Ereignis Listen folgt dem Doc (47 und 413). 413 gilt für Bennett, weil er nach der Regel für Abspaltungen keinen Sitz mitnimmt. Es fehlt vor allem Zehut, die in den Umfragen bei 1 bis 2 % liegt. Kein Fehler, bekannte Abweichung.

## 3 Halber Neuheitsbonus, Gantz und Likud unter 12 (FEA)

Warum Gantz schwächer wird. In 64 von 72 Läufen war er vor der Gründung in keiner Partei, dort bleibt er gleich (erste Umfrage 13 und 13, Höchstwert vor dem Ereignis Listen 16,5 ohne und 17 mit 343). In 8 Läufen holt ihn vorher eine Partei mit einem Amt, meist Kulanu Ende 2018, danach gründet er in 6 davon selbst. Nur dort halbiert 343 den Bonus (erste Umfrage 16 auf 7, Höchstwert 29 auf 9). 343 rechnet richtig. Der Anker 19 bis 24 hält damit nicht (16,5) und Likud unter 12 wird nicht besser (6 statt 4), 343 bleibt aus.

Likud unter 12 in G12 gegen G11 (nur Wahlen, 300 Startwerte). 21 gegen 16 Läufe, in beiden 7, nur in G12 14, nur in G11 9, das ist Streuung. Bis Ende 2022 in beiden 4, der Unterschied liegt danach. In 19 von 21 Läufen ging ein Wechsel im Vorsitz oder eine Gründung aus dem Likud voraus (Muster 215). 413 löst in diesen Läufen dieselben Parteien auf wie in den übrigen. Bekannte Abweichung.

## 4 Großlauf G13

### Lauf 40, der einzige neue absurde Fall

| Zeit | Ereignis |
| --- | --- |
| November 2019 | Netanyahu wird verurteilt und gesperrt, Yisrael Katz führt den Likud |
| Januar 2024 | Gideon Sa'ar gründet seine Partei |
| Oktober 2024 | die Regierung mit Awoda, UTJ, Jüdischem Heim und Kulanu bricht, Neuwahl im Februar 2025 |
| 24. Februar 2025 | der Likud fällt von 27 auf 10 Sitze (21,6 auf 8,0 %), Sa'ar steigt von 5 auf 10, Yisrael Beiteinu hat ebenfalls 10 |
| 31. März 2025 | der Likud steht bei 7,4 % und schließt sich Yisrael Beiteinu an, 21 Politiker gehen mit |
| danach | drei Knessetwahlen ohne Liste mit dem Likud (22. September 2025, 20. April und 16. November 2026) |

Grund. Eine Partei sucht den Anschluss, wenn sie mindestens die Hälfte ihrer Sitze verloren hat und mit mindestens 20 % Chance an der Hürde scheitert. Die Chance hängt auch daran, wie stark die Partei zuletzt schwankte. Beim Nachrechnen hier mit demselben Startwert steht der Likud Ende März 2025 bei 8,05 %, die Chance liegt bei 10 %, und er bleibt eigenständig. Der Lauf ist hier nicht genau gleich (ab der Wahl 2023 weicht er ab), die Schwelle wird also nur in seltenen Verläufen erreicht. Nicht behoben (Entscheidung Pascal), Problemliste 225.

### Auswertung berichtigt

zielrahmen.py zählte Absurdes beim Aufruf einzeln immer 0, weil nur auswertung.py die Läufe übergab. Jetzt nimmt es denselben Abschnitt der Prüfpunkte aus auswertung.py. Nachgerechnet G13 1, G12 0, G11 2, gleich wie die Prüfpunkte. Am Spiel nichts geändert.

## 5 Liste für den Strich

| Punkt | G13 (300) | Ziel | Einordnung |
| --- | --- | --- | --- |
| Likud an den Tagen und nach Reihenfolge | 31 bis 35 | ab 29 | im Rahmen |
| Gantz erste Umfrage / Höchstwert | 13 / 21,5 | 12 bis 15 / 19 bis 24 | im Rahmen |
| Traditionelle Likud | 53,6 % | 47 bis 55 % | im Rahmen |
| Startwahl | 295 / 292 von 300 | Block 60 bis 62, jede Liste auf einen Sitz | im Rahmen |
| Regierung ohne Likud | 35 (12 %) | ab ein Zehntel | im Rahmen |
| Haredim 1. Wahl | 11,65 % | 11,8 % | knapp am Rahmen |
| Yesh Atid 2016 bis 2018, Blau-Weiß, Traditionelle Blau-Weiß | 12 bis 13, 27, 17 % | 16 bis 29, ab 30, 22 bis 39 % | bekannte Abweichung (FEB) |
| Wahlen 2019 bis 2022, verfallene Stimmen rechts, Zehut | Mitte 2, rund 1 %, Auflösung 275 | 5, rund 6 %, tritt an | bekannte Abweichung (FEC) |
| Likud unter 12 | 19 von 300 | 0 | bekannte Abweichung (FEA) |
| zwei größte | 61 / 55 / 53 | 70 / 65 / 69 | bekannte Abweichung (69, 172) |
| Haredim 2. und 3. Wahl | 11,72 / 11,88 % | 13,5 / 13,7 % | bekannte Abweichung (177) |
| Otzma ohne Sitz | 33 % | höchstens 25 % | bekannte Abweichung (178, 220) |
| Russischsprachige | Liste mit Gantz 33,5 %, YB 29,5 % | YB vorn | bekannte Abweichung (176) |
| arabische Listen | 14 / 15 / 14 / 14 / 15 | 10 / 13 / 10 / 10 / 19 | bekannte Abweichung (211) |
| Union 2015 mit dem Likud | 54 von 300 | nie | bekannte Abweichung (222) |
| Likud geht in einer anderen Partei auf | 1 von 300 | nie | bekannte Abweichung (225) |
| Hadash beim Likud | 0 von 300 | nie | bekannte Abweichung (217), bleibt Prüfpunkt |

**Stand für den Strich, fable 9f9f2ee.**

## 6 Offen für die UI-Phase (nur Liste)

Grundlage ist der Abschnitt UI-To-do im Konzept v338 mit 60 offenen Punkten, dazu ein Blick in den Code auf fable.

| Bereich | Offen |
| --- | --- |
| Gerüst | Programmfenster mit HTML und CSS (pywebview) und Verpackung zum Doppelklicken (PyInstaller), im Repo gibt es davon noch nichts |
| Spielstände | speichern und laden. Im Code fehlt beides, ein Teil des Zustands liegt außerhalb des Spielstands in den Modulen (kern/reset.py) und muss mit gespeichert werden |
| Spieler | eigene Partei übernehmen oder gründen und statt des Computers entscheiden. Im Code kommt der Spieler bisher fast nur bei den Stimmteilungsabkommen vor (spieler_partei) |
| Start | Hauptmenü mit Szenario, Gründungsfenster, Option historische Ereignisse, Option Kommunalwahlen |
| Karte und Bilder | Israel-Karte mit Städten, Flaggen, Logos, Porträts, Ressortbilder |
| Wahlen | Ereignis Listen, Stimmteilung, gemeinsame Listen, Bürgermeister und Stichwahl, Ergebnisse, Präsidentenwahl |
| Regierung | Auftrag und Fristen, Sondierung, Verhandlungsfenster, Rotation, Kabinett mit Rauswurf, Zufriedenheit der Partner, Auflösung und Misstrauen |
| Gesetze | Politikbildschirm mit Haltungen, Gesetz vormerken, Runden und Passen, Reaktion der Milieus |
| Partei | Flügel und Listenaufstellung, Mitglieder, Gebäude, Finanzen, Anwerben, Anschluss und Fusion |
| Wahlkampf und Umfragen | Werbung nach Region und Milieu, Kampagnenagentur, Umfragemenü mit Messfehler und Verlauf |
| Wähler | Milieubildschirm, Wählerkarte, Beteiligung, Empörung |
| Außen und Sicherheit | Beziehungen, Bedrohungen, Militäreinsatz, Regierung in den USA |
| Meldungen und Archiv | Zeitung, Proteste, Lebensläufe, Chroniken |
| Editor | Startstufen, Milieus, Parteien, Politiker, Gesetze |
| Mitnehmen | bekannte_abweichungen.md und nach_veroeffentlichung.md |
