# Bericht v44 (15. Dezember 2026, Folgeauftrag zu Bericht v43 mit Nachtrag 1 und 2)

**Stand für den Großlauf.** Commit c25ab4b (Code), Zweig fable, ohne Schalter. Neu gegen v43 sind 329 (Enthaltung trägt), 330 (Gesperrte gründen nicht), 332 (verhasste Partei nach der Vorauswahl der Prinzipientreuen), 333 (Sitze des Chefs nach Fraktion). Spätere Commits bis a9b5128 bringen nur Schalter (331 FBG, 334 und 335 Nachtrag) und Aufzeichnungen, mit Schaltern aus gleich (Lauf 5 bis 2021 verglichen). Feste Tests alle 12 grün (Gesamtlauf auf c25ab4b). Etwa 60 bis 67 s je Lauf (Linux, zwei Prozesse), 36 Läufe rund 21 Minuten. Band 12 und 15 außerhalb (v43 12 und 13), Startwahl mit Startwerten 0 weiter NEIN (Block 63 in 4 Läufen), mit 100 ok. Netanyahu verlässt den Likud 7 und 7 (v43 6 und 14). Pascal entscheidet über den Nachtrag (Abschnitt 6), FBG, die Startwahl und offene Fragen.

| Für den Nachfolger | |
| --- | --- |
| Auftrag | Folgeauftrag zu Bericht v43 (15. Dezember 2026, 13:46), Nachtrag 1 (17:28) und Nachtrag 2 (20:04) |
| Messungen | /tmp/erg_v490 bis v499, v503, v505, v506, v509 bis v516, Kurzmessungen k501, k502 (12 Läufe), Startwahl /tmp/sw_* |
| Werkzeuge | /home/claude/werkzeug, neu netanyahu.py, likud_zerleg.py, emp.py, fbg.py, nachtrag.py, yb_milieu.py, zeile_n.sh, kurz.sh |
| Nächste Nummer | doc_aenderungen 336, Fragen ab FBP, Problemliste ab 111 |

## Abschnitt 1, Entscheidungen

| Punkt | Umsetzung |
| --- | --- |
| a FAO 2 neu | Enthaltung trägt jetzt im Standard (kern/vt/vtest.py ENTH_TRAEGT, Messschalter KT_AUS=enthaltung_traegt). 119 (V b) zurück auf Doc v338, Eintrag 329 |
| b FBH | nichts zu bauen, Sa'ar darf die Russischsprachigen nehmen (Verhältnis +1 seit 327) |
| c FBG eingeschränkt | gebaut hinter KT_AN=nein_groll (331, kern/verhindern.py _nein_groll). Bedingungen wie 326, nur Optionen, die verhandelt wurden und allein am Nein dieser Partei scheiterten. Groll 15 mal Ämtergewicht gegen die eigene Partei für Karrieristen (2), Egoisten und Strippenzieher (1,5), nicht für den Chef. Austritt und Wechsel über die vorhandenen Schwellen. Messung in Abschnitt 5. Gebaut ist „über 1“, Loyalisten haben genau 1 und sind nicht dabei (Frage FBK) |

## Abschnitt 2, Likud und Netanyahu (FBI)

### 2a Prüfpunkt

Neu unter Absurdes, „Netanyahu verlässt den Likud“, Grenze 0, mit Datum und Weg (Auskunft „Weg von Netanyahu aus dem Likud“ mit Meldung und neuer Partei). Gezählt bis Ende 2026.

| Messung | Stand | Startwerte 0 | Startwerte 100 |
| --- | --- | --- | --- |
| v479, v480 | v41 | 5 | 6 |
| v482, v483 | v42 Zwischenstand | 3 | 6 |
| v484, v485 | v42 | 7 | 8 |
| v486, v487 | v43 | 6 | 14 |

Die Zahlen im Bericht v43 (6 und 9, v42 5 und 6) zählten nur den Weg über den Streit um die Richtung, nachgezählt v486 6, v487 9, v484 5, v485 6. Der neue Prüfpunkt zählt jeden Weg, auch Austritt aus Groll und Gründung.

### 2b Fälle

| Fall | Weg | Was dahin führte |
| --- | --- | --- |
| v487 Lauf 24, Januar 2022 | Streit um die Richtung (Russischsprachige) | Netanyahu wünscht seit 2015 die Russischsprachigen (Druck 0,73 bis 0,79 gegen Gegendruck 2,4 bis 3,0), Groll aus der Blockade wächst auf 60 bis 66. Likud 2020 nur 13 und 14 Sitze, unter 20 darf der Chef nach dem Doc gehen. Probeumfrage 16,2 Sitze (doppelt, Egoist) gegen 7,3 für den Likud im Schnitt der letzten 3 Umfragen. Doc-gemäß |
| v487 Lauf 0 (August 2022) und 34 (August 2019) | tritt aus, um zu gründen | Verurteilung, 7 Jahre gesperrt, damit nicht mehr Chef. Als Mitglied mit großem Groll aus der Richtung (297 bis 336) tritt er eine Woche später aus und gründet die Partei Netanyahu. Abweichung, das Doc verbietet dem Gesperrten, Chef einer Partei zu sein. Berichtigt (330) |
| v495 Lauf 6, Juni 2024 | Streit um die Richtung | Likud mit Yachad und Tkuma 36 Sitze, Umfrage 30. Der Code suchte die Sitze unter dem Namen der Wahlliste, sie stehen nach Fraktionen, er fand 0. Abweichung, berichtigt (333) |
| v486 Lauf 27, März 2021 | Streit um die Richtung | 2019 Likud mit YB 33, 2020 trennt sich YB, Likud allein 9 Sitze. Netanyahu geht, die Partei Netanyahu holt im Mai 2021 35 Sitze. Doc-gemäß, die Ursache ist der Einbruch 2020 |

Nach der Verurteilung gingen in v487 5 der 14 (Lauf 0, 10, 16, 22, 34). Drei gründeten (jetzt verboten), zwei treten als Mitglied aus Groll aus (Lauf 10 und 16). Das erlaubt das Doc (gesperrt „darf Mitglied bleiben“, Austritt ist nicht verboten) und bleibt.

### 2c Was den Anstieg bringt

Gegenproben mit Startwerten 100 auf dem Stand v43, je ein Schalter aus. Likud Mitte der Sitze je Wahl.

| Messung | Abgänge | Likud unter 20 an einer Wahl (Läufe) | 2019a | 2020 | 2022 | 2026 | Band außerhalb |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v487 Standard v43 | 14 | 23 | 24,5 | 19,5 | 18,5 | 11,9 | 13 |
| v490 315 aus | 8 | 26 | 24,5 | 18,9 | 19,0 | 19,8 | 14 |
| v495 327 aus | 8 | 27 | 26,5 | 20,0 | 21,6 | 13,6 | 12 |
| v491 FAS aus | 16 | 24 | 24,5 | 19,5 | 17,0 | 15,0 | 15 |
| v492 FAR aus | 11 | 24 | 25,0 | 19,5 | 18,0 | 14,7 | 16 |
| v493 FAT aus | 13 | 24 | 24,5 | 19,5 | 17,0 | 14,3 | 15 |
| v494 Verhindern aus | 11 | 24 | 25,5 | 21,0 | 20,5 | 14,7 | 15 |

v495 mit dem berichtigten Messschalter (fbe_327 setzte die Kandidaten nicht zurück, s446b). Der Abstand zwischen Messungen liegt bei etwa ±3 Abgängen im Rauschen. Klar sind zwei Wirkungen. 315 nimmt dem Likud 2026 rund 8 Sitze. Mit 315 nehmen Gantz die Russischsprachigen in 31 von 36 Läufen und Bennett die Traditionellen in 29 (ohne 315 nie und 6). 327 kostet den Likud 2019 bis 2022 etwa 2 Sitze, über den Kandidaten Lieberman bei der Säkularen Peripherie.

Die Wege der Abgänge sind doc-gemäß bis auf 330 und 333. Der Chef darf nach dem Doc unter 20 Sitzen gehen („außer in einer Personenpartei und ab 20 Sitzen (S)“, Vorbild Bennett 2018). Eine Regel, die Netanyahu hält, ohne ihn zu sperren, braucht eine Entscheidung, die 20 Sitze sind ein S-Wert (Frage FBL).

### 2d Likud 2026 zerlegt

Verlust der Liste mit dem Likud von der Startwahl bis zur letzten Wahl vor Ende 2026, Punkte der Stimmen im Land (likud_zerleg.py).

| Milieu | v486 | v487 | wohin vor allem |
| --- | --- | --- | --- |
| Traditionelle | −2,4 | −4,4 | Kulanu und YB, Partei Gantz, in v487 Partei Regev und Partei Netanyahu |
| Russischsprachige | −2,0 | −2,1 | Partei Gantz (mit Yesh Atid), Kulanu und YB, Partei Netanyahu |
| Säkulare Peripherie | +1,1 | +0,8 | |

Likud 2026 Mitte nach dem Weg von Netanyahu.

| Messung | ohne Abgang | mit Abgang | Partei Netanyahu dort |
| --- | --- | --- | --- |
| v486 | 17,8 (30 Läufe) | 12,3 (6) | 11,5 |
| v487 | 20,2 (22) | 7,4 (14) | 10,5 |
| v490 (315 aus) | 19,0 (28) | 11,9 (8) | 13,0 |

Befund. Mit 330 und 333 fallen in v487 vier Abgänge weg (drei Gründungen nach der Verurteilung, Lauf 6 in v495 als Muster für die Zählung der Sitze). Der Rest des Verlusts kommt aus 315 (Personenparteien nehmen Likud-Milieus) und aus dem Abgang unter 20 Sitzen. Ohne Abgang liegt der Likud 2026 bei 18 bis 20 (echt 27). Vorschlag FBL.

## Abschnitt 3, Startwahl 2015

Nur die Startwahl, 36 Läufe bis April 2015 (startwahl.sh).

| Messung | Block in Läufen | Listen mehr als 1 Sitz daneben | Anspruch Block |
| --- | --- | --- | --- |
| Stand nach 330 ohne 327 (Messschalter, s447) | 58 in 1, 60 in 8, 61 in 17, 62 in 8, 63 in 2 | 11 | ok |
| Stand nach 330 (s447) | 58 in 1, 60 in 5, 61 in 14, 62 in 12, 63 in 4 | 11 | NEIN (63 in 4) |
| Stand v43, Startwerte 100 (v487) | 58 in 1, 59 in 1, 60 in 3, 61 in 11, 62 in 18, 63 in 1, 64 in 1 | 11 | ok |
| Eichung des Wahltags neu (180), Startwerte 0 | 58 in 1, 60 in 8, 61 in 14, 62 in 10, 63 in 3 | 15 | ok |
| dasselbe, Startwerte 100 | 58 in 1, 59 in 1, 60 in 2, 61 in 13, 62 in 17, 63 in 2 | 19 | ok |

Zerlegung. 327 wirkt in der Startwahl nur über die Kandidaten (Ansehen 10 mal Verhältnis zum Milieu des Kandidaten). Der Messschalter fbe_327 setzte genau diesen Teil nicht zurück (waehler._rel_setzen lädt die Tabelle eigens), berichtigt. Mit 327 mögen die Russischsprachigen Kahlon (Peripherie) und die Peripherie Lieberman (Russischsprachige, Volkstribun anderthalbfach). Die Eichung hält die Anteile im Land fest, im Mittel ändern sie sich um unter 0,05 Punkte. YB holt in der Peripherie 23,0 statt 19,7 % und bei den Russischsprachigen 25,2 statt 27,6 %, der Likud bei den Russischsprachigen 35,9 statt 30,9 %. Der Block steigt in Lauf 3 und 27, weil im Stimmteilungsabkommen YB mit Kulanu ein Restsitz von YB (4,76 statt 4,80 %) zu Kulanu (7,33 statt 7,34 %) wandert. Das ist Rundung an der Kante, keine Verschiebung der Mitte.

Die neue Eichung des Wahltags (Werkzeug aus 180, 36 Läufe, auf die Mitte) bringt den Block in den Anspruch, aber Likud liegt dann öfter 2 über echt, und die Läufe mit einer Liste mehr als 1 Sitz daneben steigen von 11 auf 15 und 19. Verworfen. YB in der Peripherie bleibt unberührt, weil die Eichung je Liste im Land wirkt.

Seit vielen Runden treffen 25 bis 28 von 36 Läufen jede Liste auf einen Sitz (Abschlussbedingung 30), die Ausreißer sind vor allem Likud und ZU (gute Tat im Wahlkampf, Ermittlung). Das ist nicht neu (Problemliste 107). Frage FBJ.

## Abschnitt 4, Empörung der Säkularen Mitte (Problemliste 103)

Aufzeichnung der Auslöser neu (emp_quelle je Milieu, Art und Gesetz, Empörung je Halbjahr, Werkzeug emp.py). Kurzmessung 12 Läufe Startwerte 0, k501 Stand vor 332, k502 mit 332.

| Säkulares Zentrum | k501 | k502 (332) |
| --- | --- | --- |
| Halbjahre über 50 | 0 von 288 | 23 von 288, nur 2023 bis 2026 |
| Höchstwert je Lauf, Mitte (max) | 18 (36) | 57 (99) |
| größte Auslöser je Lauf | Beschluss Kernfächer 5,4, Wehrdienst 3,8, Drohung Richterwahl 3,4, Strafmaß 3,3, Drohung Medienaufsicht 3,1 | verhasste Partei in der Regierung 68,2, Medienaufsicht Beschluss 12,5 und Drohung 9,6 |

Gegen das Doc (Gegenreaktion). Auslöser sind verhasste Gesetze, Diskriminierung, Drohung gegen ein Kerninteresse und eine verhasste Partei in der Regierung. Proteste heben die Empörung nicht selbst, sie machen das Gesetz zum Thema und laufen so über die Drohung (Doc Proteste, Wirkung). Die Drohung gegen Richterwahl und Medienaufsicht trägt im Code nur 3 Punkte je Lauf, weil die Gesetze selten Thema sind. Die fehlende Verbindung ist die verhasste Partei. Das Doc sagt „Verhasst ist eine Partei, die für die Prinzipientreuen gar nicht in Frage kommt. Beides steht schon in den Daten“, und Prinzipientreue wählen nach dem Doc nur im eigenen Lager (Vorauswahl, in den Daten Verhältnis unter −0,01). Der Code nahm die Grenze der Pragmatischen (ein Zielmilieu mit −2). Das Säkulare Zentrum sieht kein Milieu mit −2, für die Mitte gab es nie eine verhasste Partei. Berichtigt (332, Messschalter KT_AUS=verhasst_prinz), die Stärke nach dem Abstand zur Spanne bleibt.

Nebenwirkung. Auch die Ultraorthodoxen hassen jetzt Yesh Atid, Hatnua, Awoda, Meretz und YB (Stärke 22 bis 30), Halbjahre über 50 von 38 auf 124 (von 288). Ihre Beteiligung steigt, Haredim 2022 Mitte 14 auf 16 Sitze (echt 18). Band in der Kurzmessung 16 auf 11 außerhalb, rechter Block 2022 Mitte 52,5 auf 58 (echt 64). Ergebnis mit 36 Läufen in Abschnitt 5.

## Abschnitt 5, Abschlussmessung

Neuer Standard (329, 330, 332, 333), Commit c25ab4b, je 36 Läufe. v499 mit FBG (KT_AN=nein_groll), v503 ohne 332 (KT_AUS=verhasst_prinz). Vergleich v486 und v487 (Stand v43).

| Wert | v486 (v43, 0) | v487 (v43, 100) | v497 (neu, 0) | v498 (neu, 100) | v499 FBG (0) | v503 ohne 332 (0) |
| --- | --- | --- | --- | --- | --- | --- |
| Band außerhalb | 12 | 13 | 12 | 15 | 12 | 13 |
| Prüfpunkte Absurdes | 1 von 9 | 1 von 9 | 2 von 9 | 1 von 9 | 2 von 9 | 1 von 9 |
| Netanyahu verlässt den Likud | 6 | 14 | 7 | 7 | 8 | 6 |
| Startwahl Block | NEIN (63 in 4) | ok | NEIN (63 in 4) | ok | NEIN | NEIN |
| Likud 2019a (10 %/Mitte) | 17,2/24,0 | 18,6/24,5 | 17,5/24,5 | 19,5/25,0 | 17,5/24,5 | 17,2/24,0 |
| Likud 2020 | 15,0/21,0 | 14,5/19,5 | 13,5/19,8 | 15,7/20,0 | 13,5/19,8 | 15,0/21,0 |
| Likud 2022 | 10,5/20,0 | 12,9/18,5 | 11,4/18,6 | 11,5/21,9 | 11,9/18,6 | 10,5/20,0 |
| Likud 2026 | 5,8/16,9 | 4,9/11,9 | 9,1/16,0 | 5,5/15,3 | 9,0/15,0 | 5,2/16,9 |
| YB eigene Liste 2022 (Läufe) | 15 | 14 | 21 | 17 | 21 | 15 |
| Bildungen mit Empörung Säkulares Zentrum über 50 | 3 von 271 (3 Läufe) | 1 von 250 | 10 von 264 (8 Läufe) | 12 von 260 (9 Läufe) | 10 von 267 (8 Läufe) | 3 von 270 (3 Läufe) |
| davon nach harter rechter Regierung (Bildungen danach) | 2 (32) | 0 (21) | 1 (25) | 3 (34) | 1 (25) | 2 (40) |
| Minderheiten, Zahl, Dauer Mitte, längste | 74, 142, 1099 Tage | 93, 175, 2170 | 79, 175, 1239 | 81, 189, 2796 | 68, 200, 1239 | 78, 142, 1099 |
| Rechenzeit je Lauf Mitte | 68 s | 72 s | 67 s | 62 s | 66 s | 67 s |

Netanyahu im neuen Standard nur noch über die Richtung (Likud unter 20 Sitzen) und als Mitglied nach der Verurteilung (v498 Lauf 3, 21, 28, Austritt aus Groll, Beitritt zu YB, Zehut, Partei Galant). Das Doc erlaubt dem Gesperrten, Mitglied zu bleiben, verbietet den Austritt aber nicht (Frage FBM). Längste Minderheit v498 2796 Tage (Lauf 22, ab Mai 2019, Likud, Kulanu, Shas, UTJ), schon in v487 2170 Tage, kommt mit Enthaltung trägt häufiger lang vor (über 2 Jahre 16 %).

FBG (v499 gegen v497). Ablehnungen mit Groll 3,4 je Lauf, Austritte 17,4 statt 15,9 je Lauf, Wechsel 5,5 statt 5,6, Abspaltungen 2,61 statt 2,72. Band und Prüfpunkte gleich. Wirkung klein, kein Schaden. Pascal entscheidet.
## Abschnitt 6, Nachtrag 1 (Netanyahu als Chef)

### 6.1 Gebaut

| Punkt | Umsetzung | Werte (S) |
| --- | --- | --- |
| 1 Zustimmung im Streit um die Richtung (KT_AN=richtung_zustimmung, 334) | kern/parteien.py _chef_mehrheit. Hat der Chef einen Wunsch, stimmen die Gruppen (je Anteil an den Mitgliedern) wie bei der Herausforderung ohne Zufall, der Chef mit Groll der Gruppe, Wahl- und Umfragebilanz, Bonus des Ministerpräsidenten und Treue, gegen den stärksten Politiker der Gegenseite (aus den bisherigen Zielmilieus oder mit anderem Wunsch). Nach Nachtrag 2 setzt er sich durch, wenn der Anteil hinter ihm mal Treue durch 100 über der Hälfte liegt (ohne chef_treue der Anteil allein). Dann zählt für seinen Wunsch kein Gegendruck (Konto mit dem Druck allein wie bei 315), kein Groll daraus, kein Abgang. Sonst Machtkampf wie bisher. Personenparteien bleiben bei 315. Erst nach der Startwahl wie 315 (FBA) | keine neuen |
| 2 Treue zum Chef (KT_AN=chef_treue, 335, Fassung Nachtrag 2) | kern/treue.py. Personenpartei 100. Sonst Normalfall 30, laufende Bilanz, nach jeder Knessetwahl ein Viertel des Abstands zum Ziel. Ziel 30 plus 2,5 je Sitz über dem Stand bei Amtsantritt (Mittel aus Sitzen der letzten Wahl und Umfrageschnitt, höchstens +45, darunter −2,5 je Sitz bis −20), +15 Ministerpräsident heute und bei Amtsantritt nicht, +5 Regierung ebenso. Regierung und Ministerpräsident zählen nach dem Stand bei der Wahl, also für die abgelaufene Legislatur. Neuer Chef 30. Wirkung, Gewicht der Mehrheit in 1 und (Treue − 30) durch 3,5 auf die Zustimmung aller Gruppen bei Herausforderung, Aussicht des Herausforderers und Wahl des Vorsitzes mit Amtsinhaber. Parteien mit Rat haben keine Herausforderung, nichts gebaut | Likud Start 85, Bezug 12 Sitze (2006) ohne Amt, alle übrigen 30 mit dem Stand Januar 2015 |
| Entfernt | Schwelle Treue ab 70 (Variante aus meinem Zwischenstand 18:35), KT_AN=personen_waehler (Vorschlag zu 315, Nachtrag 2 Punkt 3) | |

Die erste Fassung der Treue (Nachtrag 1, Normalfall 50, je Wahl +25 Ministerpräsident, +10 Partner, −10 Opposition, Start Shas, JH, UTJ 60) ist mit v509 bis v514 gemessen und durch die Fassung aus Nachtrag 2 ersetzt.

### 6.2 Messung

Je 36 Läufe, Startwerte 0 und 100. Neu gegen Standard v497 und v498.

| Wert | Standard | 1 allein (v505, 0) | 1+2 alt (v509, v510) | Treue ab 70 (v513, v514) | 1+2 neu (v515, v516) |
| --- | --- | --- | --- | --- | --- |
| Netanyahu verlässt den Likud | 7 / 7 | 1 | 1 / 0 | 4 / 4 | 2 / 2 |
| davon nach Verurteilung | 1 / 3 | 1 | 1 / 0 | 2 / 3 | 1 / 1 |
| Herausforderungen gegen Netanyahu, gewonnen | | | 4, 0 / 8, 0 | 6, 0 / 3, 1 | 3, 0 / 1, 0 |
| Bennett verlässt das Jüdische Heim | 36 / 35 | 0 | 1 / 1 | 34 / 35 | 34 / 35 |
| Jüdisches Heim nimmt die Russischsprachigen | 0 / 0 | 34 | 35 / 35 | 0 / 0 | 0 / 0 |
| Likud nimmt die Russischsprachigen | 0 / 0 | 36 | 36 / 36 | 36 / 36 | 36 / 36 |
| Chefwechsel Awoda je Lauf (echt 4) | 1,7 / 1,6 | 1,6 | 2,0 / 2,1 | 1,9 / 2,4 | 1,5 / 1,6 |
| Likud 2019a (10 %/Mitte) | 17,5/24,5 / 19,5/25,0 | 21,5/29,0 | 23,0/29,0 / 24,0/29,0 | 17,5/25,0 / 17,5/23,4 | 17,5/25,0 / 17,5/23,4 |
| Likud 2020 | 13,5/19,8 / 15,7/20,0 | 17,0/23,0 | 17,5/23,0 / 16,9/22,0 | 14,5/21,4 / 14,0/19,8 | 15,0/21,0 / 15,0/19,8 |
| Likud 2022 | 11,4/18,6 / 11,5/21,9 | 13,5/21,0 | 15,5/22,5 / 9,0/22,7 | 11,2/18,5 / 11,0/19,6 | 10,0/20,0 / 11,5/18,2 |
| Likud 2026 | 9,1/16,0 / 5,5/15,3 | 8,0/17,5 | 7,7/17,5 / 6,7/18,2 | 7,0/12,6 / 7,3/16,7 | 7,0/18,6 / 7,0/20,0 |
| Band außerhalb | 12 / 15 | 14 | 12 / 12 | 13 / 11 | 12 / 11 |
| Prüfpunkte Absurdes | 2 / 1 von 9 | 2 von 9 | 2 von 9 / ok | 1 / 1 von 9 | 1 / 1 von 9 |
| Bildungen mit Empörung Säkulares Zentrum über 50 | 10 / 12 | 12 | | | 11 / 7 |
| Rechenzeit je Lauf Mitte | 67 / 62 s | 59 s | | | 60 / 60 s |

Einzellauf 2 allein ist nach Nachtrag 2 entfallen (die Treue wirkt vor allem über 1), 1 allein mit Startwerten 100 (v506) Netanyahu geht 2 (beide als Mitglied aus Groll), Bennett verlässt das Jüdische Heim 2, das Jüdische Heim nimmt die Russischsprachigen 34, Likud Mitte 2019a 27,0, 2022 17,2, 2026 16,0, Band 14, Absurdes 1 von 9.

Befund. 1 allein und 1+2 alt halten Netanyahu, nehmen aber Bennett den Abgang (das Jüdische Heim geht zu den Russischsprachigen). Ein guter Teil des Likud-Gewinns 2019 bis 2022 (Mitte 29 statt 25) kam daher, dass es keine Partei Bennett gab. 1+2 neu hält Bennett, Netanyahu geht nur noch in 2 und 2 Läufen, davon je einer nach der Verurteilung. Die anderen beiden (v515 Lauf 6, v516 Lauf 32) kommen nach mehreren Niederlagen, der Likud fiel auf 13 bis 19 Sitze, die Treue sank von 87 auf 30. Das ist der Fall „ein Chef, der seine Mitglieder verloren hat, kann gehen“. Der Likud nimmt mit 1 in allen Läufen die Russischsprachigen als Zielmilieu, weil Netanyahus Wunsch sich durchsetzt.

### 6.4 Zu Nachtrag 2, Punkt 4

a. Prüfpunkte Absurdes mit 1 und 2, Startwerte 0. In v509 (Fassung Nachtrag 1) „Likud unter 10 Sitzen bei einer Wahl vor 2019“ (Lauf 32, November 2017, kommt in v497 als Lauf 7 im Juli 2018 ebenso vor) und „Netanyahu verlässt den Likud“ (Lauf 10, September 2025, nach der Verurteilung 2019 als Mitglied zu Tkuma). In v515 (Fassung Nachtrag 2) nur „Netanyahu verlässt den Likud“ (Lauf 6, August 2024, Richtung nach Niederlagen, Lauf 21, September 2024, verurteilt im März 2023, am selben Tag begnadigt, eine Woche später stürzt er Barkat und ist wieder Chef, die Treue beginnt dabei neu bei 30, im September 2024 geht er über die Richtung).

b. YB. Eigene Partei bis Ende 2022 in 36 und 35 von 36 Läufen (v497 und v498 35 und 35). Anteil der Liste mit YB, Mitte über die Läufe, letzte Wahl im Zeitraum.

| Messung | 2015 Ru / SP | 2016 bis 2020 | 2021 bis 2022 | 2023 bis 2026 |
| --- | --- | --- | --- | --- |
| v497 | 25,4 / 23,0 | 32,5 / 19,3 | 32,5 / 14,3 | 37,8 / 24,6 |
| v498 | 25,6 / 23,2 | 31,4 / 18,6 | 34,9 / 17,7 | 31,7 / 20,7 |
| v515 | 25,4 / 23,0 | 39,3 / 22,6 | 40,5 / 24,5 | 46,4 / 25,2 |
| v516 | 25,6 / 23,2 | 34,5 / 19,4 | 40,8 / 21,9 | 44,2 / 33,1 |

YB verliert nichts, obwohl der Likud die Russischsprachigen nimmt. Vorsicht, gezählt ist die Liste mit YB, gemeinsame Listen mit dem Likud heben die Werte (v516 2023 bis 2026 in der Peripherie). Eigene Liste im Parlament 2022 in 16 und 17 Läufen (v497 21, v498 17).

c. Gegenproben. Netanyahu verlässt den Likud außer nach Verurteilung, 1 und 1 (Ziel 0). Beide nach Niederlagen, v515 Lauf 6 Likud 16, 19, 13 Sitze, Treue 87 auf 30, v516 Lauf 32 Likud 8, 12, 10, 9 Sitze, Treue 87 auf 28. Nach Pascals Regel „ein Chef, der seine Mitglieder verloren hat, kann weiter gehen“ gewollt. Bennett verlässt das Jüdische Heim 34 und 35, das Jüdische Heim nimmt die Russischsprachigen 0 und 0. Chefwechsel Awoda 1,5 und 1,6 je Lauf (echt 4, im Standard 1,7 und 1,6, die Treue ändert daran nichts, Awoda bleibt beim Normalfall 30). Herausforderungen gegen Netanyahu 3 und 1, alle verloren.

d. Likud 2026 bleibt bei 18,6 und 20,0 (echt 27). Zerlegung v515, Änderung von der Startwahl bis zur letzten Wahl vor Ende 2026, Punkte der Stimmen im Land. Traditionelle −3,9 (Gewinner Partei Gantz +2,2, Partei Bennett +1,9, Awoda +1,8 als Teil der früheren Zionistischen Union, Shas +1,0, Otzma +0,7), Russischsprachige −1,1 (Partei Gantz +1,3, Partei Bennett +0,6), Säkulare Peripherie +0,9. Mit Netanyahu im Likud gehen die Stimmen an die Personenparteien Gantz und Bennett, die seit 315 die Milieus des Likud als Ziel nehmen. Eine Abweichung vom Doc steht dahinter nicht, nach Pascals Regel darf jeder es versuchen. Kein Vorschlag, Befund (Problemliste 110).

### 6.3 Über welchen Weg 315 den Likud kostet (Punkt 3)

Startwerte 100, Stand v43, v487 mit 315 gegen v490 ohne. Stimmen im Land in Punkten, Änderung von der letzten Wahl vor Mitte 2021 bis zur letzten Wahl vor Ende 2026, Mittel über 36 Läufe.

| Milieu | Likud mit / ohne 315 | wohin mit 315 mehr als ohne |
| --- | --- | --- |
| Traditionelle | −3,6 / −1,3 | Partei Bennett +0,8 (ohne +0,2), Partei Netanyahu +0,6 (+0,2), Partei Regev +0,6 (+0,3), Otzma +0,6 (+0,2), Awoda +0,8 (+0,4) |
| Russischsprachige | −1,0 / −0,4 | Partei Netanyahu +0,7 (+0,4), Partei Barkat +0,2 (+0,1) |
| Säkulare Peripherie | −0,4 / +0,3 | Partei Netanyahu +0,4 (+0,2), Partei Regev, Bennett, Barkat je etwa +0,1 |

Zusammen verliert der Likud mit 315 in diesen Jahren rund 3,5 Punkte mehr. Etwa 1,6 davon gehen an Abspaltungen aus dem Likud (Partei Netanyahu, Regev, Barkat). Abgänge über die Richtung mit 315 und ohne, Netanyahu 10 und 6, Barkat 5 und 0, Regev 2 und 0, Sa'ar 2 und 0. Etwa 0,7 gehen an Bennett, vor allem bei den Traditionellen, der Rest an Awoda und Otzma. Gantz holt bei den Russischsprachigen fast nichts (wie in v43 gezeigt). Kanal ist also vor allem der Abgang von Likud-Politikern über die Richtung, nicht die Ernte der Personenparteien. Warum 315 diese Abgänge häufiger macht, ist nicht isoliert. Geprüft und verworfen ist, dass der Likud öfter seine Stellung als stärkste Liste in den Traditionellen oder der Peripherie verliert (28 und 29 von 36 Läufen, gleich).

Wie viel 1 und 2 auffangen. Likud Mitte 2026 mit Startwerten 100, Stand v43 ohne 315 19,8, neuer Standard 15,3, mit 1+2 18,2, mit 1+2 und dem Vorschlag zu 315 16,5. Mit 1+2 bleibt Netanyahu, damit fehlt der größte Kanal. Der Vorschlag zu 315 bringt danach nichts mehr dazu.

## Fragen

| Nr. | Frage | Lage | Vorschlag | Folge ohne Entscheidung |
| --- | --- | --- | --- | --- |
| FBJ | Startwahl mit Startwerten 0, Block 63 in 4 Läufen | Ursache 327 über die Kandidaten, Rundung an der Kante zwischen YB und Kulanu. Neue Eichung des Wahltags verschlechtert die Listen (11 auf 15 und 19 daneben) | Anspruch über beide Startwerte zusammen prüfen (72 Läufe, Block 63 und 64 in 6, also 8 %, ok), 327 und Eichung bleiben | Startwahl bleibt mit 0 knapp NEIN |
| FBK | FBG in den Standard? Gebaut ist Ämtergewicht über 1 (Karrieristen, Egoisten, Strippenzieher), Loyalisten haben genau 1 | 3,4 Ablehnungen mit Groll je Lauf, Austritte 17,4 statt 15,9, Band gleich | ja, wie gebaut, ohne Loyalisten | bleibt hinter KT_AN=nein_groll |
| FBL | Nachtrag in den Standard (334 und 335, Fassung Nachtrag 2)? | v515 und v516 gegen v497 und v498, Netanyahu geht 2 und 2 statt 7 und 7 (je einer nach Verurteilung, je einer nach Niederlagen mit Treue 30), Bennett geht weiter (34 und 35), Band 12 und 11 statt 12 und 15, Likud 2026 Mitte 18,6 und 20,0 statt 16,0 und 15,3. Der Likud nimmt in allen Läufen die Russischsprachigen | ja, beide Schalter zusammen. Kritik dazu, 1 allein ohne Treue nimmt Bennett den Abgang, also nur zusammen | Netanyahu geht weiter über die Richtung |
| FBM | Darf Netanyahu nach der Verurteilung als Mitglied austreten und zu einer anderen Partei gehen? | Doc Sperre „darf Mitglied bleiben“, Austritt nicht verboten. In v498 3 Fälle (zu YB, Zehut, Partei Galant), mit 1+2 neu je 1 | Ein Gesperrter tritt nicht aus Groll aus, er bleibt Mitglied, bis die Sperre endet (S) | Prüfpunkt bleibt bei 1 bis 3 |
| FBN | Likud schließt sich YB an | 1 bis 2 von 36 Läufen in allen Messungen (Problemliste 109), Netanyahu wechselt dabei mit | Fälle im nächsten Auftrag zerlegen | bleibt selten |
