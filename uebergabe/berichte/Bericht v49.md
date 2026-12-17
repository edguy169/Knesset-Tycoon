# Bericht v49 (17. Dezember 2026, Folgeauftrag zu Bericht v48)

**Stand für den Großlauf.** Nein. Der Likud ist im Zielrahmen, Blau-Weiß nicht (18 an den Wahlen statt ab 30), die zwei größten auch nicht. Feste Tests 12 grün. Offen Fragen FCH, FCI, FCJ, FCK.

| | |
| --- | --- |
| Zweig | fable |
| Standard | Commit 773b230, 363 neu im Standard (Berichtigung nach dem Doc), Schlussmessung v672/v673 gleich v664/v665 |
| Messungen | v660 bis v673, je 36 Läufe mit Startwert 0 und 100 (Standard mit Spur, 362, 363, 362+364, 365 mit 2/3 und 1, Schluss) |
| Nächste Nummer | Änderung 366, Frage FCL, Problemliste 143, Bericht v50 |

## Zieltabelle

| Punkt | Ziel | Standard vorher v660/v661 | Standard jetzt v672/v673 (363) | 362+364 v666/v667 | 365 Anteil 2/3 v668/v669 | im Rahmen |
| --- | --- | --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | ab 29 | 33 / 30 / 29 / 31,5 / 31 | 33,5 / 30 / 31 / 30,5 / 30,5 | 33,5 / 31 / 31 / 31,5 / 32 | 35 / 32 / 33,5 / 34,5 / 33,5 | ja |
| Likud Mitte (Startwert 100) | ab 29 | 33 / 31 / 31 / 31,5 / 30,5 | 33 / 30,5 / 31 / 31,5 / 30,5 | 33,5 / 31 / 31 / 31,5 / 31 | 35 / 32 / 31 / 34,5 / 35 | ja |
| Likud unter 12 (72 Läufe) | 0 | 1 (2026) | 1 (2023) | 0 | 4 | knapp nein |
| Netanyahu verliert oder geht | nie | nie | nie | nie | nie | ja |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 | ab 62 | 51 / 48 / 48 | 50 / 48 / 46 | 50 / 48 / 47 | 55 / 48 / 50,5 | nein |
| Blau-Weiß an den Wahlen 2019 bis 2022 | ab 30 | 20 in 92 von 172 | 18 in 99 von 175 | 17 in 82 von 168 | 22 in 116 von 166 | nein |
| Startwahl, Likud und Kulanu 2015 | wie v590/v591 | 69 von 72, 23,81 / 7,63 | gleich | 69 von 72, 23,79 / 7,59 | 68 von 72, 23,77 / 7,61 | ja |
| nicht im Band | wie v590/v591 | 11 / 11 | 11 / 12 | 14 / 12 | 11 / 10 | ja (Standard) |
| Absurdes | ok | ok | ok | ok | zweite Wahl 2015 bei Block 60 in 4 von 8 | ja (Standard) |
| feste Tests | 12 grün | 12 grün | 12 grün (Schlusslauf s516) | nicht gelaufen | test_richtung rot | ja (Standard) |

## 1. Lager auch über die Koalitionssperre (362)

### 1a Bau

| Teil | Umsetzung |
| --- | --- |
| Regel | nach 203 (wer mit genau einem Führenden regiert) gehört, wer eine Koalitionssperre (Groll seines Chefs ab 60) gegen den Chef genau eines der beiden Führenden hat, zum anderen Lager, wer Sperren gegen beide hat, zu keinem, sonst die Positionen (198). Bei einer Liste zählt der Chef der Partei an der Spitze, wie bei den Positionen |
| Orte | kern/waehler.py amt_setzen (Bonus für das Amt, koal_sperre), kern/vt/block3.py pol_lager (Ereignis Listen), kern/vt/vtest.py lager_pol (Regierungsbildung), alle hinter KT_AN=lager_sperre |
| Groll | aus D["GROLL"], jede Woche aus dem laufenden Spiel übernommen (politiker.groll_in_verhandlungen) |
| Eichung | nur Versatz am Wahltag, 8 Runden in eigener Kopie (s511) |
| Messspur | lauf.py schreibt an jeder Wahl die Lager (lager_wahl) und den Groll der Chefs gegeneinander ab 30 mit Quellen (groll_wahl) |

### 1b Messung (v662 Startwert 0, v663 Startwert 100, s511, gegen den Standard mit Spur v660/v661)

| Punkt | Standard v660 / v661 | 362 v662 / v663 | Ziel | echt |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | 33 / 30 / 29 / 31,5 / 31 | 34 / 31 / 32 / 32,5 / 32 | ab 29 | 35 / 32 / 36 / 30 / 32 |
| Likud unter 12 (72 Läufe) | 1 (2026) | 3 (2024, 2024, 2026) | 0 | 0 |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 | 51 / 48 / 48 | 52 / 48 / 49 | ab 62 | 70 / 65 / 69 |
| Blau-Weiß (Gantz mit Yesh Atid) an den Wahlen | 20 in 92 von 172 | 19 in 87 von 167 | ab 30 | 35 |
| Startwahl Block 60 bis 62, jede Liste auf einen Sitz | 69 von 72, 66 von 72 | 69 von 72, 66 von 72 | | |
| nicht im Band | 11 / 11 | 11 / 14 (rechter Block 2021 und 2026 zu groß) | wie Standard | |
| Absurdes | ok / ok | ok / ok | ok | |

Lager an den Wahlen 2019 bis 2022 (lager_partei.py)

| Partei | Standard v660 / v661 | 362 v662 / v663 |
| --- | --- | --- |
| Partei Gantz | führt ein Lager 63, anderes Lager 54, Lager des Likud 31, ohne 23 | führt 62, anderes 48, Lager des Likud 20, ohne 37 |
| Yisrael Beiteinu | Lager des Likud 149, führt das andere 17, anderes 4 | Lager des Likud 154, führt das andere 10, anderes 3 |
| Partei Sa'ar | angetreten nur 3 mal | 1 mal |
| Partei Bennett | Lager des Likud 125, anderes 4 | Lager des Likud 114, anderes 3 |
| wer das andere Lager führt | Gantz 63, Arbeitspartei 38, Yesh Atid 37, Yisrael Beiteinu 16, Meretz 11, JH 4 | Gantz 62, Yesh Atid 44, Arbeitspartei 38, Yisrael Beiteinu 10, Meretz 9, JH 4 |

Befund. Die Lager werden gerader (Gantz seltener im Lager des Likud, 12 statt 18 % der Wahlen, Yisrael Beiteinu führt seltener das andere Lager). Blau-Weiß ändert sich nicht, weil Gantz keinen Groll gegen Netanyahu hat (1c). Der Likud bleibt im Rahmen bis 2022, danach 3 statt 1 Absturz, und das Band wird bei Startwert 100 schlechter. Nach Punkt 1 d bleibt 362 damit Vorschlag hinter dem Schalter (Frage FCJ).

### 1c Hat Gantz eine Sperre gegen Netanyahu (Standard v660, 36 Läufe)

| Punkt | Ergebnis |
| --- | --- |
| Wahlen 2019 bis 2022 mit der Partei Gantz und dem Likud | 71 |
| Groll Gantz gegen Netanyahu ab 60 | 0, auch ab 30 an keiner Wahl, keine Quelle |
| Liste mit Gantz im Lager des Likud | 16, davon 9 mit angeklagtem Netanyahu |
| Gantz führt das andere Lager / steht im anderen Lager | 32 / 20 |

Die Lücke liegt beim Groll. Das Doc kennt bei der Anklage nur Beliebtheit −10 und Zufriedenheit der Partner −10 (Skandale) und in der Regierungsbildung den Abzug 60 für Parteien außerhalb des Lagers des Angeklagten (Punkt 21, 178). Die Quellen des Grolls gegen Personen (übergangen, gebrochene Zusage, Herausforderung, Abspaltung, Entscheidung gegen eine Kernachse aus dem eigenen Lager, Koalition mit Verhassten) treffen Gantz' Absage 2019 nicht. Sie war eine Haltung, keine Kränkung. Gantz ist zudem Egoist, pragmatisch und versöhnlich, Groll wirkt bei ihm nur zu 0,75.

Frage FCH (gestellt 16:45, mit Nachtrag). Vorschlag, wer auf Freiheit und Ordnung klar liberal steht (−25 oder weniger, S), zählt gegen einen angeklagten Chef (ab der Ankündigung) als außerhalb seines Lagers, beim Abzug 178 und bei der Lagerregel 362. 2015 träfe das Gantz (−30), Lapid (−30), Herzog (−50) und Gal-On (−80), nicht Kahlon und Ya'alon (−20), nicht Lieberman (+60, Groll 42 aus den Startdaten) und nicht Sa'ar (+40). Gebaut als 364 hinter KT_AN=anklage_liberal, Messung v666/v667.

### 1d Messung 364 zusammen mit 362 und 363 (v666 Startwert 0, v667 Startwert 100, s513, KT_AN=lager_sperre,anklage_liberal)

| Punkt | Standard v660 / v661 | 362 v662 / v663 | 362+364 (mit 363) v666 / v667 | Ziel |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | 33 / 30 / 29 / 31,5 / 31 | 34 / 31 / 32 / 32,5 / 32 | 33,5 / 31 / 31 / 31,5 / 32 | ab 29 |
| Likud unter 12 (72 Läufe) | 1 | 3 | 0 | 0 |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 | 51 / 48 / 48 | 52 / 48 / 49 | 50 / 48 / 47 | ab 62 |
| Blau-Weiß an den Wahlen | 20 in 92 von 172 | 19 in 87 von 167 | 17 in 82 von 168 | ab 30 |
| Yesh Atid ohne Gantz | 8 in 80 | | 11 in 86 | |
| Startwahl, Likud und Kulanu 2015 | 69 von 72, 23,81 / 7,63 | gleich | 69 von 72, 23,79 / 7,59 | |
| nicht im Band | 11 / 11 | 11 / 14 | 14 / 12 (neu arabisch 2019a, Likud 2020 knapp unter 90 %, rechts 2026) | wie Standard |
| Absurdes | ok | ok | ok | ok |

| Partei an den Wahlen 2019 bis 2022 | Standard v660 / v661 | 362+364 v666 / v667 |
| --- | --- | --- |
| Partei Gantz | führt 63, anderes Lager 54, Lager des Likud 31, ohne 23 | führt 51, anderes Lager 81, Lager des Likud 10, ohne 26 |
| Yisrael Beiteinu | Lager des Likud 149, führt 17 | Lager des Likud 156, führt 11 |
| Partei Bennett | Lager des Likud 125, anderes 4 | Lager des Likud 121, anderes 7 |
| wer das andere Lager führt | Gantz 63, Arbeitspartei 38, Yesh Atid 37 | Arbeitspartei 56, Gantz 51, Yesh Atid 38 |

Befund. Mit 364 steht Gantz fast nie mehr im Lager des Likud (10 von 168 statt 31 von 171), und der Absturz des Likud verschwindet (0 von 72). Blau-Weiß wird aber kleiner (17 statt 20), weil die Arbeitspartei jetzt öfter das andere Lager führt und den Bonus für das Amt bekommt. Damit ist bestätigt, dass die Lagerzuordnung nicht der Hebel für Blau-Weiß ist. 362 und 364 bleiben Vorschläge hinter Schaltern (Fragen FCJ und FCH), weil das Band um 1 bis 3 Werte schlechter wird und Blau-Weiß sinkt. Für den Likud wären sie ein Gewinn.

## 2. Listenverhandlung von Gantz' Seite (Problemliste 138)

### 2a Woran die Liste scheitert (Standard v660, Spur des Ereignisses Listen, KT_SPUR_LISTE, gantz_liste2.py)

| Grund | Ereignisse Listen 2019 bis 2022 | Einzelheiten |
| --- | --- | --- |
| gemeinsame Liste steht | 43 von 77 | |
| alte Liste der letzten Wahl zerbricht | 21 | geht Yesh Atid 14, geht Gantz 7. Danach ist die Liste in dieser Verhandlung verbraucht (177) |
| Partei Gantz gibt es beim Ereignis Listen noch nicht | 5 | gegründet zwischen Ereignis Listen und Wahl |
| Angebot abgelehnt | 2 | je einmal von jeder Seite |
| kein Auslöser | 2 | Gantz hat keinen Grund |
| Angebot angenommen, aber in der Versteigerung an einen anderen vergeben | 1 | Zehut bot mehr um Gantz |
| sonst (Gantz schon mit Zehut auf einer Liste) | 3 | |

Zerlegung der alten Liste (Läufe nachgerechnet mit KT_DBG_LISTE). Beispiel v660 Lauf 7, Februar 2021. Yesh Atid liegt in den Umfragen vor Gantz und ist damit Kopf der alten Liste. Mit dem alten Schlüssel (Gantz war bei der letzten Wahl stärker) bekäme Yesh Atid weniger Plätze als allein, Sitze −24,4, mit der Spitze +17,2 ergibt das −7,2. Der Kopf sagte sofort nein.

### 2b Fehler im Code gegen das Doc, behoben (363)

Das Doc (Ablauf beim Ereignis Listen, Runde 1, in der Fassung von 32) und 285 lassen jedes Mitglied der alten Liste, ausdrücklich auch die stärkste Partei, zuerst die fehlenden Plätze verlangen. Nein heißt erst, wenn das Gegenangebot die Lücke nicht schließt. Der Code ließ die stärkste Partei gehen, sobald ihre Summe mit dem alten Schlüssel unter 0 lag, bevor sie verlangen konnte. Behoben in kern/vt/block3.py (KOPF_ERST), alte Rechnung mit KT_AUS=kopf_nein_alt. Messung v664/v665 (s512, sonst Standard mit Spur), gegen v660/v661.

| Punkt | Standard v660/v661 | 363 v664/v665 |
|---|---|---|
| Ereignisse Listen 2019 bis 2022 | 171 | 175 |
| gemeinsame Liste Gantz und Yesh Atid | 91 (53 %) | 99 (57 %) |
| alte Liste zerbricht | 41 (Yesh Atid geht 25, Gantz geht 16) | 35 (22, 13) |
| Partei Gantz gibt es noch nicht | 16 | 15 |
| Angebot abgelehnt | 7 | 8 |
| kein Auslöser | 4 | 4 |
| Versteigerung | 2 | 1 |
| sonst | 10 | 13 |
| Blau-Weiß an den Wahlen, gemeinsame Liste, Mitte | 20 (16 bis 23) | 18 (15 bis 23) |
| zwei größte an den Wahlen | 52 (45 bis 58) | 51 (45 bis 57) |
| zwei größte 2019a/2019b/2020 an festen Tagen | 51/48/48 | 50/48/46 |
| Likud Mitte 2019a/2019b/2020/2021/2022 (Startwert 0, 100) | 33/30/29/31.5/31 bzw. 33/31/31/31.5/30.5 | 33.5/30/31/30.5/30.5 bzw. 33/30.5/31/31.5/30.5 |
| Likud unter 12 | 1 von 72 (2026) | 1 von 72 (2023) |
| Startwahl, nicht im Band, Absurdes | 69/72, 11 / 11, ok | 69/72, 11 / 12, ok |

Befund 363. Die gemeinsame Liste kommt öfter zustande (+8), Blau-Weiß wird dadurch aber nicht größer (Mitte 18 statt 20), weil die zusätzlichen Listen in Läufen mit schwachem Gantz entstehen, in denen Yesh Atid vorher allein antrat. Likud bleibt im Rahmen. 363 ist eine Korrektur gegen das Doc und bleibt Standard, kein Hebel für Blau-Weiß.

Was nach 363 bleibt, ist Regel. Wer als Mitglied (nicht Kopf) mit dem alten Schlüssel unter 0 liegt, verlangt Plätze, und wenn der Geber selbst unter 0 liegt, bleibt die Lücke und er geht (32). Gegenprobe Lauf 7 mit 363, Yesh Atid verlangt 2 Plätze, Gantz liegt selbst bei −17,3 (Spitze verloren) und kann nichts geben.

## 3. Wo die Sitze von Blau-Weiß stecken (Standard v660/v661)

### 3a Sitze je Gruppe an der ersten, zweiten und dritten Wahl ab 2019 (bis Ende 2020), Mitte, gegen echt 2019a, 2019b, 2020 (sitze_vgl.py)

| Gruppe | Wahl 1 Spiel / echt | Wahl 2 Spiel / echt | Wahl 3 Spiel / echt (4 Läufe) |
| --- | --- | --- | --- |
| Blau-Weiß (Gantz, Yesh Atid) | 18 / 35 | 17 / 33 | 22 / 33 |
| Arbeitspartei (mit Hatnua, Meretz mit Hatnua zählt hier) | 16 / 6 | 16 / 6 | 16 / 7 |
| Meretz allein | 0 / 4 | 4 / 5 | 0 / 0 |
| Kulanu | 6 / 4 | 5 / 0 | 4 / 0 |
| Likud | 32 / 35 | 32 / 32 | 32 / 36 |
| rechts (JH, Tkuma, Otzma, Yachad, Bennett, Zehut) | 12 / 5 | 11 / 7 | 8 / 6 |
| Yisrael Beiteinu | 7 / 5 | 8 / 8 | 8 / 7 |
| Haredim | 13 / 16 | 14 / 16 | 14 / 16 |
| arabisch | 14 / 10 | 15 / 13 | 15 / 15 |

Blau-Weiß fehlen an der ersten Wahl 17 Sitze. Im eigenen Lager stecken davon rund 6 (Arbeitspartei und Meretz zusammen 16 statt 10), außerhalb rund 11 (rechte Listen +7, arabische Listen +4, Yisrael Beiteinu +2, Kulanu +2), dagegen hat das Spiel beim Likud 3 und bei den Haredim 3 Sitze weniger als echt. Echt fiel 2019a die Neue Rechte mit 3,22 % unter die Hürde (Times of Israel) und die Beteiligung in arabischen und drusischen Orten lag bei 49,2 % (IDI nach dem Wahlausschuss), beides trägt zu den echten Sitzen der zwei größten bei.

### 3b Nach Milieu, erste Wahl ab 2019 (milieu_bw.py, v660)

| Milieu | Blau-Weiß | Arbeitspartei | Meretz | Kulanu | Likud | rechts | YB | Haredim | Sitze von Blau-Weiß aus dem Milieu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Säkulares Zentrum | 50,4 % | 10,6 % | 28,2 % | 1,5 % | 2,9 % | 0 | 0 | 0 | 13,8 (Meretz 7,6, Arbeitspartei 2,9) |
| Säkulare Peripherie | 6,7 % | 12,3 % | 0 | 6,2 % | 43,7 % | 5,1 % | 22,4 % | 0 | 0,6 |
| Traditionelle | 5,5 % | 10,8 % | 0 | 6,4 % | 62,7 % | 3,8 % | 0 | 8,6 % | 1,7 (Arbeitspartei 3,5) |
| Russischsprachige | 17,9 % | 3,3 % | 0 | 5,0 % | 23,1 % | 5,8 % | 37,3 % | 0 | 2,1 |

Vergleich echt April 2019. Tel Aviv, das dem Säkularen Zentrum am nächsten kommt, gab Blau-Weiß etwa 46 %, dem Likud 19 %, Meretz 9 % und der Arbeitspartei 8,5 % (Jerusalem Post, Times of Israel). Beersheba gab dem Likud 43 % und Blau-Weiß 18 %, Sderot dem Likud 43,5 %. Im Säkularen Zentrum stimmt Blau-Weiß damit, zu groß ist dort Meretz (28 statt etwa 9 bis 13 %). Die fehlenden Sitze von Blau-Weiß liegen vor allem außerhalb des Säkularen Zentrums, in der Säkularen Peripherie (6,7 statt etwa 18 %) und bei den Traditionellen (5,5 %), wo die Arbeitspartei noch 11 bis 12 % hält.

### 3c Welcher Teil des Nutzens diese Wähler hält (Probe am Wahltag, Standard, s510, Läufe 0, 3 und 8, lager_probe.py)

| Lauf, Wahl | Milieu | gerechnet | ohne Bonus für das Amt | ohne Bindung |
| --- | --- | --- | --- | --- |
| 0, Nov. 2019 | Land, Blau-Weiß / Likud | 15,3 / 26,9 | 14,5 / 22,3 | 20,1 / 15,5 |
| | Säkulares Zentrum, Blau-Weiß / Union / Meretz | 45,9 / 24,6 / 21,9 | 45,4 / 24,6 / 23,4 | 55,3 / 20,3 / 18,0 |
| | Traditionelle, Blau-Weiß / Union / Likud | 8,2 / 11,4 / 62,6 | 7,1 / 12,3 / 55,0 | 14,8 / 9,7 / 32,3 |
| 3, Nov. 2019 | Land, Blau-Weiß / Likud | 14,5 / 26,7 | 14,0 / 22,7 | 20,9 / 16,0 |
| | Säkulares Zentrum, Blau-Weiß / Union / Meretz | 48,9 / 23,5 / 21,6 | 46,3 / 23,9 / 23,3 | 61,8 / 16,3 / 16,7 |
| | Traditionelle, Blau-Weiß / Union / Likud | 4,9 / 11,5 / 64,2 | 5,5 / 11,7 / 56,9 | 12,2 / 10,0 / 35,7 |

Befund
- Die Bindung hält im Säkularen Zentrum 10 bis 13 Punkte bei Union und Meretz und bei den Traditionellen gut 25 Punkte beim Likud. Ohne jede Bindung käme Blau-Weiß im Land auf 20 bis 21 % (rund 25 Sitze), also auch dann nicht auf 33 bis 35.
- Der Bonus für das Amt bringt Blau-Weiß im Land nur 0,5 bis 0,8 Punkte, dem Likud 4 bis 4,6. Er sammelt also vor allem rechts.
- Was bleibt, liegt bei den Inhalten und dem Kandidaten. Bei den Traditionellen und in der Peripherie steht Blau-Weiß auch ohne Bindung nur bei 12 bis 15 %. Echt holte Blau-Weiß dort deutlich mehr (Beersheba 18 %).

## 4. Mechanismus für Blau-Weiß

### 4a Vorschlag 365, Lageranteil nur für die führende Liste (Frage FCI)

Herleitung aus 3. Die Lücke von Blau-Weiß liegt im eigenen Lager (Arbeitspartei-Gruppe 16 statt 6), gehalten von der Bindung im Säkularen Zentrum. Das Doc beschreibt die Bindung als Bindung an das Lager (Parteiidentifikation, Ablauf) und die Koordination im Lager (176). 361 gab den Lageranteil jeder Partei des Lagers, dadurch erbten auch Kulanu und kleine rechte Parteien die Bindung des Likud (Bericht v48). 365 gibt ihn nur der Liste, die das Lager führt (die Liste des Kandidaten für das Amt, 206). Keine Regel für eine bestimmte Partei. Schalter KT_AN=lagerbindung,lager_fuehrend, KT_LAGER_ANTEIL, eigene Eichung (Startbindung und 8 Runden Wahltag) je Anteil.

### 4b Messung (s514 Anteil 2/3 v668/v669, s515 Anteil 1 v670/v671, gegen Standard v660/v661)

| Punkt | Standard v660 / v661 | 365 Anteil 2/3 v668 / v669 | 365 Anteil 1 v670 / v671 | Ziel |
| --- | --- | --- | --- | --- |
| Likud Mitte 2019a / 2019b / 2020 / 2021 / 2022 (Startwert 0) | 33 / 30 / 29 / 31,5 / 31 | 35 / 32 / 33,5 / 34,5 / 33,5 | 36,5 / 34 / 35 / 37 / 33,5 | ab 29 |
| Likud Mitte (Startwert 100) | 33 / 31 / 31 / 31,5 / 30,5 | 35 / 32 / 31 / 34,5 / 35 | 37 / 34 / 35 / 35 / 35 | ab 29 |
| Likud unter 12 (72 Läufe) | 1 (2026) | 4 (2025, 2026 dreimal) | 3 (ab 2024) | 0 |
| zwei größte an den festen Tagen 2019a / 2019b / 2020 | 51 / 48 / 48 | 55 / 48 / 50,5 | 55,5 / 53 / 53 | ab 62 |
| zwei größte an den Wahlen 2019 bis 2022 | 52 | 56 (49 bis 62) | 58 (51 bis 66), aber nur 124 Wahlen | ab 62 |
| Blau-Weiß an den Wahlen (gemeinsame Liste) | 20 in 92 von 172 | 22 in 116 von 166 | 17 in 60 von 124 | ab 30 |
| Arbeitspartei-Gruppe erste Wahl ab 2019 | 16 | 10 bis 11 | 13 bis 14 | echt 6 |
| Startwahl, Likud und Kulanu 2015 | 69 von 72, 23,81 / 7,63 | 68 von 72, 23,77 / 7,61 | 69 von 72, 23,72 / 7,59 | |
| Absurdes, zweite Wahl 2015 bei Block 60 | 0 von 6 | 4 von 8 (Grenze ein Drittel, v668 NEIN) | 4 von 12 (v670 NEIN) | wie Standard |
| nicht im Band | 11 / 11 | 11 / 10 | 12 / 12 (neu rechts 2019a, Likud 2021 zu groß) | wie Standard |
| test_richtung | grün | rot (Nationalreligiöse kompromisslos, Jüdisches Heim 41,3 vor Tkuma 35,2) | rot (Nationalreligiöse prinzipientreu und kompromisslos, Meretz 3,14 unter 3,25) | grün |

Befund Anteil 2/3. Blau-Weiß wächst um 2 Sitze, die gemeinsame Liste steht an 70 % der Wahlen (Standard 53 %), Gantz führt das andere Lager an 96 von 166 Wahlen (Standard 63 von 171), die Arbeitspartei-Gruppe schrumpft auf 10 bis 11. Der Likud gewinnt mit (er führt sein Lager fast immer). Dagegen stehen 4 statt 1 Absturz, eine zweite Wahl 2015 in der Hälfte der Läufe mit Block 60 und ein roter fester Test. Damit nicht Standard.

Befund Anteil 1. Schlechter in allem außer den zwei größten. Wer zum Zeitpunkt der Wahl das andere Lager führt, sammelt die ganze Bindung und hält die Führung (Arbeitspartei 45, Yesh Atid 34, Gantz nur 32 von 124). Gantz kommt als neue Partei nicht mehr nach vorn, Blau-Weiß fällt auf 17, der Likud wächst über das Band, es gibt weniger vorgezogene Wahlen (124 statt 172) und test_richtung ist doppelt rot. Verworfen.

### 4c Kandidat Gantz (Probe am Wahltag, s510, Läufe 0 und 3, chef_probe.py)

| Wahl | Gantz Bekanntheit / Ansehen | Lapid | Netanyahu | Arbeitspartei |
| --- | --- | --- | --- | --- |
| Lauf 0, Nov. 2019 | 90 / 68 | 95 / 86 (geeicht) | 99 / 68 | Herzog 95 / 73 |
| Lauf 3, Nov. 2019 | 90 / 69 | 95 / 82 | 99 / 44 | Herzog 95 / 58 |

Gantz steht als Kandidat voll bekannt und angesehen da, hier liegt kein Fehler und kein Hebel. Nach 3c bringt auch das Weglassen jeder Bindung Blau-Weiß nur auf rund 25 Sitze. Der Rest der Lücke liegt bei den Inhalten (Abstand auf den Achsen bei Traditionellen und in der Peripherie).

### 4d Ergebnis und Frage FCK

Kein Mechanismus nach dem Doc bringt Blau-Weiß in den Zielrahmen, ohne anderes schlechter zu machen. Über Bindung und Lager ist 30 nicht erreichbar (ohne jede Bindung rund 25, 3c), 365 bringt mit 2/3 plus 2 Sitze und kostet Abstürze, Absurdes und einen festen Test, mit 1 verliert Blau-Weiß sogar. Der Rest liegt bei den Inhalten, Blau-Weiß holt bei den Traditionellen und in der Peripherie auch ohne Bindung nur 12 bis 15 %.

Frage FCK. Worum es geht. Blau-Weiß ist im Spiel eine Partei nur für das Säkulare Zentrum. Echt holte Gantz auch in der Peripherie (Beersheba 18 %). Ob das an den Positionen von Gantz (S 30, N 40, R −40, W 10, F −30) gegenüber diesen Milieus liegt oder an den Milieu-Verhältnissen, ist noch nicht gegen Quellen geprüft. Vorschlag. Großlauf wartet weiter. Nächster Auftrag eine Inhaltsprüfung von Blau-Weiß nach Milieu mit Quellen (Stimmen nach Religiosität und Wohnort 2019, IDI), danach nur Daten korrigieren, wo die Quelle es trägt, keine neue Regel. 362, 364 und 365 bleiben hinter ihren Schaltern.

## 5. Abschluss

### 5a Feste Tests

Ein Gesamtlauf auf dem Standard (Kopie s516 von Commit 773b230, fest2.sh). Alle 12 grün (test_abspaltung, test_groll_quelle, test_land, test_listen_2015, test_listen_frei, test_neue_rechte, test_regierung_2015, test_richtung, test_spiel_2015, test_verlauf_kurz, test_versagen, test_wahl_2015). Unter 365 einzeln geprüft, test_richtung rot (4b). Kein Test gelockert.

### 5b Schlussmessung des Standards

v672/v673 (s516, Commit 773b230) sind Lauf für Lauf gleich v664/v665. Die Berichtigung der Spur (kein verdeckter Wert mehr in der Spur der alten Liste) ändert mit 363 nichts.

### 5c Stand für den Großlauf

Nicht erreicht. Der Likud ist im Rahmen (ein Absturz 2023 in 72 Läufen wie vorher einer 2026), Blau-Weiß und die zwei größten nicht. Nach 4d gibt es keinen Hebel über Bindung und Lager, der Rest liegt bei den Inhalten (Frage FCK). Der Großlauf wartet.

### 5d Fragen

| Frage | Worum es geht | Vorschlag |
| --- | --- | --- |
| FCH (gestellt 16:45) | Zählen liberale Chefs gegen einen angeklagten Chef als außerhalb seines Lagers (364) | hinter dem Schalter lassen bis FCK |
| FCI | Lageranteil nur für die führende Liste (365) | nein |
| FCJ | 362 als Standard | noch nicht, entscheiden nach FCK, weil Blau-Weiß damit sinkt |
| FCK | Wie weiter mit Blau-Weiß | Inhaltsprüfung von Blau-Weiß nach Milieu mit Quellen, danach nur Daten korrigieren, Großlauf wartet |
