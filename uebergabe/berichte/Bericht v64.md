# Bericht v64 (21. Dezember 2026, Folgeauftrag Opus zu Bericht v63 v1)

**Kurz.** Die Fehler gegen das Doc sind behoben (gesperrte Chefs, gemeinsamer Staat, Eichung der Startbindung), FDT und FDW sind gebaut, G11 lief über 300 Läufe und ist jetzt Standard (411). Likud, Gantz, Startwahl und Traditionelle beim Likud liegen im Rahmen, gesperrte Chefs und gemeinsamer Staat kommen nicht mehr vor. Nicht im Rahmen sind Blau-Weiß (26) und Absurdes (2 Läufe von 300). Die Lücke bei Blau-Weiß ist ehrlich, der alte Wert 30 in G10 kam aus dem Fehler der Eichung (Yesh Atid stieg ohne Grund). Kein Commit „Stand für den Strich“, die Lücken stehen als Fragen FDY, FDZ und FEA unten.

| | |
| --- | --- |
| Zweig | fable, Standard G11 ab Commit 5ed4839 |
| G11 | G10 mit 406, 407, 408 (FDW), 409 (neue Eichung), 410 (FDT), 300 Läufe hier, Startwerte 0 bis 299, ein Rechenfaden je Lauf, Lauf 0 auf dem Standard-Commit bitgleich |
| Messungen je Punkt (72 Läufe, 0 bis 35 und 100 bis 135) | P1 406 und 407 mit alter Eichung, P2 dazu neue Eichung, P3 dazu ziele_toleranz, P4 P2 mit FDT und FDW, FDX auf G11 |
| Proben | staat_probe64, bindung_halbjahr64, bindung_zerl64, asc_ya64, hadash_probe64 (uebergabe/diag) |
| Auswertung | Prüfpunkte Absurdes neu (gesperrter Chef, gemeinsamer Staat, arabische Listen über 20, Likud ohne Sitz mit Anteil), ohne Sitz nur in Jahren mit Wahl (410) |
| Feste Tests | 12 von 12 grün auf dem Standard-Commit (sauberer Stand, ein Gesamtlauf am Ende) |
| Nächste Nummer | Änderung 412, Frage FEB, Problemliste 221, Bericht v65 |

## Zieltabelle

Likud an den Tagen 2019a / 2019b / 2020 / 2021 / 2022 und nach Reihenfolge an der 1. / 2. / 3. Wahl ab 2019, Mitte. Haredim als Stimmen. Yesh Atid in Sitzen je Halbjahr 2016 H1 bis 2018 H2.

| Wert | Ziel und echt | G11 (300) | Großlauf 3 (300) | G10 (72) |
| --- | --- | --- | --- | --- |
| Likud an den Tagen | ab 29 (35 / 32 / 36 / 30 / 32) | 34 / 33 / 31 / 33 / 32 | 32 / 30 / 29 / 30,8 / 31 | 32,5 / 31 / 30 / 31 / 31 |
| Likud nach Reihenfolge | ab 29 | 34,5 / 35 / 32 | 33 / 33 / 32 | 32 / 33 / 33 |
| Likud unter 12 (Läufe) | 0 | 19 (6 %) | 18 (6 %) | 4 |
| zwei größte | 70 / 65 / 69 | 60 / 55 / 52 | 60 / 55 / 53 | 56,5 / 55 / 51,5 |
| Blau-Weiß | ab 30 (35) | **26** | 30 | 30 |
| Haredim Stimmen | 11,8 / 13,5 / 13,7 | 11,51 / 11,50 / 11,44 | 11,58 / 11,66 / 11,68 | 11,64 / 11,72 / 11,61 |
| Traditionelle Likud / Blau-Weiß | 47 bis 55 / 22 bis 39 | 54,2 / 15,6 | 54,1 / 18,3 | 53,7 / 16,9 |
| Gantz erste Umfrage / Höchstwert allein | 12 bis 15 / 19 bis 24 | **13 / 20** | 10 / 28 | 11 / 24,5 |
| Yesh Atid 2016 bis 2018 | 16 bis 24 / 21 bis 27 / 22 bis 29 / 14 bis 27 / 16 bis 27 / 11 bis 20 | 12,8 / 13 / 13 / 12,4 / 12 / 11,9 | 15,5 / 17,7 / 18,8 / 19,1 / 18,8 / 18 | 15,4 / 17,4 / 18,3 / 18,6 / 18,7 / 17,7 |
| Zehut an der ersten Wahl nach 2015 | tritt an, 2,73 %, scheitert | Auflösung 221, scheitert 37, Sitz 22, Verzicht 20 | Auflösung 251, scheitert 26, Sitz 13, Verzicht 10 | Auflösung 54, scheitert 10, Sitz 6 |
| Otzma ohne Sitz 2019a, berichtigt | höchstens ein Viertel | 102 (34 %) | 83 (28 %) | 18 (25 %) |
| Absurdes (Läufe) | 0 | **2** (Lauf 31, 107) | 3 | 0 |
| Startwahl, Block / jede Liste auf einen Sitz | 60 bis 62 / 30 von 36 | 299 von 300 / 296 von 300 | ok / 295 | ok / 72 |
| Regierung ohne Likud | ab ein Zehntel | 28 (9,3 %) | 31 | 7 |
| Liste Gantz mit Yesh Atid | Auskunft | 218 von 291 | 176 von 286 | 42 von 68 |
| Wahlen 2019 bis 2022 | 5 | Mitte 1, eine in 129, zwei in 93, ab fünf in 23 | Mitte 2, eine in 131 | |
| arabische Sitze 2019a (Mitte, Band 10 bis 90 %) | 10 | 14 (11,9 bis 15) | 14 | |

Absurdes je Prüfpunkt in G11, alle 14 Prüfpunkte 0 außer arabische Liste als Partner von Likud, JH, Bennett oder YB (Lauf 107, 2025 und 2026) und Likud ohne Sitz (Lauf 31, Wahl 27.05.2024, angetreten mit 1,9 %). Gesperrter Chef, gemeinsamer Staat, arabische Listen über 20 je 0.

Arabische Sitze je Stichtag (Mitte, echt). 2015 13 (13), 2019a 14 (10), 2019b 15 (13), 2020 14 (15), 2021 14 (10), 2022 15 (10), 2026 15 (19).

## 1 Fehler gegen das Doc

### 1a Gesperrte Chefs (406)

Sperre jetzt auf jedem Weg (Flügelanführer, Spaltung, Gründung aus Protest, Herausforderung, Angebot der Spitze, Fusion, Nachfolge). Nachtrag, die Nachfolge ließ einen gesperrten Chef im Amt, wenn sonst niemand da war (4 Fälle Yishai bei Yachad). Jetzt wird ein Politiker aus dem Bedarf aus dem Milieu des alten Chefs Chef. Die Messung zählt nur Sperren über ein Jahr (3 Fälle waren der Ausschluss nach §7a von wenigen Wochen). Prüfpunkt Absurdes „gesperrter Politiker als Chef“.

| Lauf | gesperrter Chef |
| --- | --- |
| P1 (406, 407, alte Eichung, 72) | 7, davon 4 Nachfolge Yishai, 3 §7a |
| P2 (neue Eichung, ohne Nachtrag, 72) | 6 |
| G11 (300, mit Nachtrag) | 0 |

### 1b Gemeinsamer Staat (407)

Lauf 271 zerlegt (staat_probe64.py). Sa'ar, Jüdisches Heim und Yisrael Beiteinu brachten am 26.02.2024 den gemeinsamen Staat mit Richtung −1 ein (Option ja), angenommen 74 zu 0. Ursache, das Gesetz fehlte in KI_UMGEDREHT, die Richtung des Kerninteresses war verdreht (dafür steht dort auf dem kleineren Index). Berichtigt nach dem Doc (ja −100, nein +20). Lauf 271 danach bis Ende 2025, alle Parteien dagegen, kein Einbringen. Prüfpunkte „gemeinsamer Staat angenommen“ und „arabische Listen zusammen über 20 Sitze“.

### 1c Yachad (FDX)

Eintrag 47 (Entscheidung vom 5. Dezember) hat den Satz „löst sie sich auf, statt anzutreten“ im Abschnitt Ebenen der Listen durch die Abwägung mit der Eigenständigkeit ersetzt. Das Konzept v338 vom 4. Dezember hat noch den alten Satz. Das Doc widerspricht sich also nicht, das Konzept ist älter als 47. Frage FDX bleibt (schon gestellt). Schalter huerde_aufloesen (alter Satz) auf G11 gemessen, siehe 5f.

### 1d Likud ohne Sitz

In den 300 Läufen hier auf 3ca92ba kein Fall. In den Messungen dieser Runde zwei Fälle, beide Male trat der Likud an und scheiterte (Lauf 127 in P3 2024 mit 0,7 %, Lauf 31 in P4 2024 mit 1,9 %). Beide nach einer großen Abspaltung, Regev (Oktober 2023) bzw. Sa'ar (Juli 2023) nehmen die Traditionellen und die Peripherie mit (Sa'ar 35 Sitze 2024). Der Prüfpunkt zeigt jetzt, ob der Likud angetreten ist. G11 1 Fall, derselbe Lauf 31 wie in P4 (Sa'ar, angetreten mit 1,9 %).

### 1e Hadash als Partner des Likud (Frage FDY)

hadash_probe64.py auf Lauf 110 aus P3. Die Regel 312 greift, Hadash rechnet als Mitglied der Liste mit Ra'am mit eigenen Daten.

| Wahl | Chef von Hadash | Typ | Hadash in Likud, Kulanu, Shas, UTJ, Ra'am+Hadash | Grenze | Ergebnis |
| --- | --- | --- | --- | --- | --- |
| 2021 | Ayman Odeh | Überzeugter, pragmatisch | −117 | −25 | blockiert |
| 2023 | Politiker aus dem Bedarf (stürzt Odeh im Juli 2022) | Karrierist, prinzipientreu | −14,0 | −15 | tritt ein |
| 2023, Probe | derselbe als Überzeugter | | −109,8 | | blockiert |

Beziehungswert zum Likud −94, kein Groll. Der Karrierist zählt Inhalte mal 0,5 und Ämter mal 2 (Doc Was die Typen tun), die Programmpartei zählt Minus doppelt. Nach dem Doc zulässig, als Prüfpunkt Absurdes nicht. G11 1 Fall (Lauf 107, 2025 und 2026).

## 2 Eichung der Startbindung (U3, 409)

eich_bindung.py berichtigt. Start in den Grenzen, Startfehler wird ausgegeben, Rechnung in bis zu 8 Runden, solange der Fehler fällt, sonst bleibt der Start.

| Größe | alt (s582) | neu (s602) |
| --- | --- | --- |
| Fehler vor den Grenzen / in den Grenzen / Ende | 0,30 / (nicht geprüft) / 0,72 | 0,455 / 0,720 / 0,317 |
| test_richtung | grün | grün (Meretz 3,55 %) |
| Yesh Atid Zentrum | 0,25 (außerhalb) | 0,51 |
| Shas Traditionelle | 0,65 | 0,25 |
| Likud Nationalreligiöse | 0,41 | 0,58 |
| Yisrael Beiteinu Drusen | 1,00 | 0,48 |

Grenzen gegen das Doc geprüft. Yesh Atid Zentrum 0,35 bis 0,68 (398, Wahlgeschichte 0,6 und Alter), Yachad Traditionelle 0 (Alter), Meretz Zentrum 0,90 bis 0,95 (Untergrenze des Werkzeugs seit v23, im Viertel).

Gefunden. Der Anstieg von Yesh Atid 2016 bis 2018 in G10 kam aus dem Fehler der alten Eichung (asc_ya64.py, Lauf 0). Die Bindung von Yesh Atid lag zu hoch, der Ausgangswert glich am Start aus (−0,45) und klang mit einem Jahr Halbwertszeit ab. Yesh Atid stieg so ohne Ereignis von 9,0 auf 15,6 %. Mit der neuen Eichung bleibt Yesh Atid bei 9,5 bis 10,4 % (Ausgangswert +0,35). Damit fehlt Yesh Atid 2016 bis 2018 (11 statt 16 bis 29 Sitze) und Blau-Weiß (24 statt ab 30). Frage FDZ.

Bindung je Halbjahr (bindung_halbjahr64.py, bindung_zerl64.py, Lauf 0). Sie sinkt weiter von selbst.

| Bindung | 2015 | 2019 | 2022 | davon Jahresschritt (Erstwähler) | davon um die Wahlen (Bilanz 392) |
| --- | --- | --- | --- | --- | --- |
| Likud Traditionelle | 0,84 | 0,78 | 0,76 | −0,059 | −0,018 |
| Likud Russischsprachige | 0,45 | | 0,38 | 0 | −0,068 |
| Arbeitspartei Zentrum | 0,50 | | 0,44 | −0,037 | −0,028 |
| Likud Peripherie | 0,33 | | 0,33 | −0,028 | +0,029 |

Der Jahresschritt ist das Doc (Erstwähler bringen die halbe Bindung mit, Abweichung 71), der Teil um die Wahlen ist 392. Vorschlag keine neue Regel.

## 3 Gantz (U1)

Lage gegen Quellen geprüft (Times of Israel, Jerusalem Post, Ynet, Jewish Virtual Library, Israel Hayom). Gantz versprach, das Nationalstaatsgesetz um Gleichheit zu ergänzen. Programm von Blau-Weiß 2019 Jordantal als Sicherheitsgrenze, Jerusalem ungeteilt, Siedlungsblöcke, kein einseitiger Abzug, regionale Konferenz und Trennung, jüdische Identität mit Freiheit des Lebensstils. Keine Quelle verlangt eine andere Lage, Nation 40 und Sicherheit 30 bleiben.

Zielmilieus gemessen (ziele_aus_chef). Gantz liegt in Zentrum und Russischsprachigen innerhalb der Spannen, die Peripherie fällt nur auf Nation heraus (40 gegen Spanne ab 50), die Traditionellen auf Religion und Nation. In P2 nahm die Partei Gantz in 41 von 47 Gründungen nur das Zentrum, in 4 Zentrum und Russischsprachige. Neuheitsbonus in der Woche der Gründung (gruendung62, Lauf 0) nur im Zentrum, Yesh Atid im Zentrum 26,5 auf 10,2 %, Gantz 31,3 %. Lauf 12 (Zentrum und Russischsprachige), Gantz bei den Russischsprachigen 52,9 %, Yesh Atid dort 15,4 auf 4,5 %.

| Messung (72) | Gantz erste Umfrage / Höchstwert | Blau-Weiß | Liste Gantz mit Yesh Atid |
| --- | --- | --- | --- |
| Anker | 12 bis 15 / 19 bis 24 | ab 30 | |
| P2 neue Eichung | 12 / 20 | 24 | 48 von 67 |
| P3 dazu ziele_toleranz (EG) | 17 / 35 | 19 | 0 von 67 |

Die Toleranz macht Gantz zu stark und verhindert die gemeinsame Liste, sie bleibt aus. Gantz allein liegt mit der neuen Eichung im Anker. Was Blau-Weiß fehlt, ist Yesh Atid (2, FDZ).

## 4 FDT und FDW

| Messung (72) | P2 ohne | P4 mit FDT und FDW |
| --- | --- | --- |
| Likud an den Tagen | 31,8 / 31,5 / 31 / 32 / 32 | 34 / 33 / 31,5 / 33 / 33 |
| Likud unter 12 | 5 | 4 |
| Yesh Atid 2016 bis 2018 | 10,6 bis 11,5 | 11,8 bis 13,2 |
| Blau-Weiß | 24 | 27 |
| Wahlen 2019 bis 2022 je Lauf | 1: 31, 2: 24, 3: 10, 4: 1, 5: 4, 6: 2 | 1: 34, 2: 18, 3: 6, 4: 4, 5: 3, 6: 7 |
| Ermittlung läuft, Regierung nach der 1. Wahl mit Gantz oder Yesh Atid | 12 von 15 | 9 von 20 |
| Anklage, mit Gantz oder Yesh Atid (Eintritt nach mehreren Wahlen) | | 6 von 27, im Mittel 2,4 Wahlen |
| Regierung ohne Likud | 9 | 7 |

FDW wirkt, wo es soll (Ermittlung). Die Zahl der Wahlen steigt nur am Rand, die meisten Läufe haben eine Wahl, weil die erste Regierung ab 2019 meist ohne Gantz und Yesh Atid zustande kommt (rechter Block ab 61 in 29 von 49).

## 5 G11

### 5a Zusammensetzung und Lauf

G11 = G10 + 406 (mit Nachtrag Nachfolge) + 407 + 409 (Eichung s602) + 408 (FDW) + 410 (FDT). Punkt 3 ohne Änderung, weil keine Quelle eine andere Lage für Gantz verlangt und die Toleranz (EG) Gantz über den Anker hebt. 300 Läufe hier, Startwerte 0 bis 299, ein Rechenfaden je Lauf, Auswertung mit zielrahmen.py. Werte in der Zieltabelle oben.

### 5b Was G11 gegen Großlauf 3 ändert

| Wert | Großlauf 3 | G11 | woher |
| --- | --- | --- | --- |
| Gantz Höchstwert | 28 | 20 | neue Eichung, Yesh Atid und Likud binden im Zentrum stärker (0,51 und 0,44) |
| Likud an den Tagen | 29 bis 32 | 31 bis 34 | FDT (Yesh Atid gewinnt 2016 bis 2018 einen Sitz, der Likud verliert ihn in den Umfragen, aber nicht an den Wahlen) und neue Eichung (Likud Nationalreligiöse 0,58) |
| Blau-Weiß | 30 | 26 | Yesh Atid ohne den falschen Anstieg 2016 bis 2018 (409) |
| Yesh Atid 2016 bis 2018 | 15,5 bis 19 | 12 bis 13 | 409 |
| gesperrter Chef, gemeinsamer Staat | 11 Fälle, 1 Lauf | 0, 0 | 406, 407 |
| Otzma ohne Sitz 2019a | 28 % | 34 % | neue Eichung, nicht zerlegt |
| Wahlen 2019 bis 2022 | Mitte 2 | Mitte 1 | FDW wirkt nur bei laufender Ermittlung, die erste Regierung ab 2019 kommt meist mit rechtem Block ab 61 oder YB zustande (135 von 198) |

Regierung nach der ersten Wahl ab 2019 nach Stand des Verfahrens gegen Netanyahu (G11, 300).

| Stand | Läufe | Wahlen 2019 bis 2022 im Mittel | Regierung nach der ersten Wahl |
| --- | --- | --- | --- |
| Anklage | 102 | 2,43 | keine 62, ohne Gantz und Yesh Atid 26, mit 14 |
| Ermittlung läuft | 79 | 1,81 | mit Gantz oder Yesh Atid 37, ohne 31, keine 11 |
| Ermittlung eingestellt | 38 | 1,89 | mit 17, ohne 14, keine 7 |
| Ankündigung | 34 | 2,12 | keine 16, ohne 15, mit 3 |
| keine Ermittlung | 29 | 1,93 | mit 19, ohne 6, keine 4 |
| verurteilt | 10 | 1,40 | mit 5, ohne 5 |
| Freispruch oder Vergleich | 8 | 1,88 | ohne 4, mit 2, keine 2 |

Bei laufender Ermittlung regieren Gantz oder Yesh Atid noch in 37 von 79. Die liberalen Chefs ziehen jetzt 60 ab, der Abzug bleibt brechbar (Entscheidung zu FDW), Ressorts und das Amt gleichen ihn oft aus. Unter Anklage bleibt der Eintritt nach mehreren Wahlen möglich (14 von 102).

### 5c Standard

G11 ist Standard (411), weil jeder Teil eine Entscheidung von Pascal oder eine Berichtigung nach dem Doc ist. Den Rahmen hält G11 nicht ganz (Blau-Weiß, Absurdes), deshalb kein Commit „Stand für den Strich“. Lauf 0 auf dem Standard-Commit ist bitgleich mit G11.

### 5d Feste Tests

Ein Gesamtlauf am Ende auf einer sauberen Kopie des Standard-Commits 5ed4839 (fest2.sh). 12 von 12 grün (test_abspaltung, test_groll_quelle, test_land, test_listen_2015, test_listen_frei, test_neue_rechte, test_regierung_2015, test_richtung, test_spiel_2015, test_verlauf_kurz, test_versagen, test_wahl_2015).

### 5e Liste für den Strich

Abstand bei Werten mit Rahmen in Sitzen oder Punkten zur nächsten Grenze. Bekannte Abweichungen aus v63 2e nur neu gemessen.

| Punkt | G11 | Ziel | Abstand | Einordnung | Grund |
| --- | --- | --- | --- | --- | --- |
| Likud an den Tagen | 34 / 33 / 31 / 33 / 32 | ab 29 | 0 | im Rahmen | |
| Likud nach Reihenfolge | 34,5 / 35 / 32 | ab 29 | 0 | im Rahmen | |
| Gantz erste Umfrage / Höchstwert | 13 / 20 | 12 bis 15 / 19 bis 24 | 0 | im Rahmen | |
| Traditionelle Likud | 54,2 | 47 bis 55 | 0 | im Rahmen | |
| Startwahl | 299 / 296 von 300 | Block 60 bis 62, jede Liste auf einen Sitz | 0 | im Rahmen | |
| Haredim 1. Wahl (Stimmen) | 11,51 | 11,8 | 0,3 Punkte | im Rahmen wie bisher | |
| gesperrter Chef, gemeinsamer Staat, arabische Listen über 20 | 0 | 0 | 0 | im Rahmen | 406, 407 |
| Blau-Weiß | 26 | ab 30 | 4 | Blocker oder bekannte Abweichung, Frage FDZ | Yesh Atid fehlt ein Grund für den Anstieg 2016 bis 2018 |
| Traditionelle Blau-Weiß | 15,6 | 22 bis 39 | 6,4 | mit FDZ | wie G10 (16,9) |
| Yesh Atid 2016 bis 2018 | 12 bis 13 | 16 bis 29 | 3 bis 9 | mit FDZ | der Fit in G10 war ein Fehler der Eichung |
| Absurdes, Hadash beim Likud | 1 von 300 | 0 | 1 | Blocker, Frage FDY | Karrierist an der Spitze von Hadash, nach dem Doc zulässig |
| Absurdes, Likud scheitert nach Abspaltung | 1 von 300 | 0 | 1 | Blocker, Frage FEA | Sa'ar nimmt Traditionelle und Peripherie mit |
| Likud unter 12 | 19 (6 %) | 0 | 19 Läufe | Entscheidung Pascal, mit FEA | Abspaltungen 2022 bis 2026 (215) |
| Wahlen 2019 bis 2022 | Mitte 1 | 5 | 4 | Entscheidung Pascal (209) | rechter Block ab 61 oder YB trägt die erste Regierung |
| Regierung ohne Likud | 28 (9,3 %) | ab ein Zehntel | 2 Läufe | knapp darunter, Vorschlag im Rahmen (Streuung) | |
| zwei größte | 60 / 55 / 52 | 70 / 65 / 69 | 10 bis 17 | bekannte Abweichung | Duell (172, 69) |
| Haredim 2. und 3. Wahl | 11,50 / 11,44 | 13,5 / 13,7 | 2 | bekannte Abweichung | 177 |
| Otzma ohne Sitz 2019a | 34 % | höchstens 25 % | 9 Punkte | bekannte Abweichung | 178, mit der neuen Eichung 6 Punkte mehr |
| Zehut | Auflösung 221 von 300 | tritt an, scheitert | | bekannte Abweichung | 199 |
| Russischsprachige, Liste mit Gantz | 31,6 % (YB 29,6) an der 1. Wahl ab 2019 | YB vorn | | bekannte Abweichung | 176 |
| arabische Sitze | 14 / 15 / 14 / 14 / 15 | 10 / 13 / 15 / 10 / 10 | 1 bis 4 | bekannte Abweichung | 211 |
| Yachad allein | 235 mal 2016 bis 2026 | 2019 nicht allein | | bekannte Abweichung, Frage FDX | 210 |

### 5f FDX gemessen

FDX gemessen auf G11 (huerde_aufloesen, alter Satz „löst sich auf, statt anzutreten“), 72 Läufe gegen G11 auf denselben Startwerten.

| Wert | G11 (72) | G11 mit altem Satz (72) |
| --- | --- | --- |
| Yachad tritt allein an (2016 bis 2026) | 66 | 15 |
| Zehut an der ersten Wahl nach 2015 | Auflösung 54, scheitert 8, Sitz 7, Verzicht 3 | Auflösung 61, Sitz 7, Verzicht 4, scheitert 0 |
| Haredim Stimmen 1. / 2. / 3. Wahl | 11,48 / 11,47 / 11,49 | 11,80 / 11,73 / 11,79 |
| Likud an den Tagen | 34 / 33 / 31,5 / 33 / 33 | 34 / 33 / 31 / 32 / 32 |
| Likud unter 12 | 4 | 11 |
| Blau-Weiß | 27 | 25 |
| Regierung ohne Likud | 7 | 13 |
| Absurdes | 2 | 2 (dieselben Läufe) |

Der alte Satz hilft den Haredim an der 1. Wahl (Ziel 11,8 erreicht) und nimmt Yachad fast ganz das Scheitern allein. Er kostet aber Zehut (scheitert nie mehr, tritt nur noch an, wenn es einen Sitz holt) und der Likud fällt öfter unter 12 (11 statt 4, nicht zerlegt). Vorschlag bleibt wie in v63, 47 behalten, Yachad allein als bekannte Abweichung.

## Fragen

```
FDY  Hadash als Partner des Likud (1 von 300, Prüfpunkt Absurdes)
Worum es geht. Stürzt ein unbekannter Politiker Odeh und führt Hadash, kann er ein Karrierist sein. Der zählt Inhalte halb und Ämter doppelt, so wie das Doc es für jeden Karrieristen will. Hadash liegt dann in einer Regierung Likud, Kulanu, Shas, UTJ bei −14 statt −117 und tritt ein (Grenze −15).
Vorschlag. Bekannte Abweichung, weil es nach dem Doc so geht und nur in 1 von 300 Läufen vorkommt. Der Prüfpunkt bleibt in der Auswertung.
Gegenvorschlag, wenn es 0 sein muss. In einer Programmpartei zählt der Inhalt nie unter einfach, auch beim Karrieristen und Egoisten (der Typ wirkt dann nur bei Ämtern und Stimmen). Das trifft aber auch den Likud und jede andere Programmpartei mit einem Karrieristen an der Spitze, ich würde es erst auf 72 Läufen messen.

FDZ  Yesh Atid 2016 bis 2018 und Blau-Weiß nach der berichtigten Eichung
Worum es geht. In G10 stieg Yesh Atid nach 2015 von 9 auf 15,6 % und Blau-Weiß kam auf 30. Das lag am Fehler der Eichung, die Bindung war zu hoch und ein negativer Ausgangswert klang ab. Berichtigt bleibt Yesh Atid bei 12 bis 13 Sitzen (echt 16 bis 29) und Blau-Weiß bei 26 (ab 30). Im Spiel fehlt ein Grund, warum die Opposition 2016 bis 2018 von der Arbeitspartei zu Yesh Atid wandert.
Vorschlag. Bekannte Abweichung für Yesh Atid 2016 bis 2018, Blau-Weiß und Traditionelle bei Blau-Weiß, mit diesem Grund. Eine neue Regel für den Wechsel in der Opposition wäre neu und nicht im Doc.
Alternative. Ziel für Blau-Weiß auf ab 26 senken, wenn dir der echte Wert 35 als Anker reicht und 30 nur der Rand war.

FEA  Likud scheitert nach großer Abspaltung (1 von 300, Prüfpunkt Absurdes) und Likud unter 12 (19 von 300)
Worum es geht. Gründet Sa'ar oder Regev eine Partei und nimmt die Traditionellen und die Peripherie mit, fällt der Likud stark, in Lauf 31 bis unter die Hürde (2024, 1,9 %, Sa'ar 35 Sitze). Das läuft über die Regeln zu Abspaltung und Gründung, ein Fehler ist nicht zu sehen.
Vorschlag. Bekannte Abweichung für beides, Grund Abspaltungen 2022 bis 2026 (215). Prüfpunkt bleibt.
```

FDX (Yachad) ist aus v63 offen, Messung in 5f.

Quellen. Times of Israel, Jerusalem Post, Ynet, Jewish Virtual Library und Israel Hayom zum Programm von Blau-Weiß 2019 und zu Gantz und dem Nationalstaatsgesetz (Links in doc_aenderungen, Punkt 3).
