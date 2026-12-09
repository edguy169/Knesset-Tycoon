# Bericht v24 (9. Dezember 2026, Übernahme von Fable, Auftrag vom 8. Dezember mit der Entscheidung DM, Zwischenbericht, wird nach jedem Schritt fortgeschrieben)

## Das Kritische zuerst

| Nr | Befund | Zahl |
| --- | --- | --- |
| 1 | Die Dauer ist auf dieser Maschine rot, schon beim alten Standard. Derselbe Code wie v200 (alle 36 Läufe gleich bis aufs Bit) braucht hier 1460 statt 1225 Sekunden. Die Maschine hat 2 Kerne wie vorher, ein Lauf ist etwa 20 % langsamer | 1460 s (Grenze 1200) |
| 2 | 213 kostet Rechenzeit. Die Parteien rechnen jede gemeinsame Liste im Wählermodell durch, auch bei jeder Prüfung von Anschluss und Fusion (alle 4 Wochen). Rechenzeit aller Läufe v205 3012 s statt 2843 s | plus 6 % |
| 3 | Umbau auf schnellere Rechnung mit gleichem Ergebnis begonnen. Lauf 9 bis aufs Bit gleich, Rechenzeit 82 auf 67 s. Ein ganzer Verlauf zur Prüfung folgt | minus 18 % in Lauf 9 |
| 4 | Die Abschlussbedingung ist nicht erreicht | Problemliste v24 |

Die Dauer ist eine feste Prüfung und wird nicht gelockert. Bis der Umbau reicht, gilt die Dauer der Zwischenläufe nicht, ihre Ergebnisse schon.

## Stand je Punkt des Auftrags

| Punkt | Stand |
| --- | --- |
| 1 Standard neu (v204) | erledigt. Ergebnis gleich v200, 1460 s. Rohdaten uebergabe/daten/verlauf_v204, Text uebergabe/berichte/verlauf_v204.txt, amtliche Wahldaten uebergabe/daten/wahl_echt |
| 2 211, 212, 213 im Standard | erledigt (v205), Gegenproben unten. Gemeinsame Listen des Likud gemessen, Frage DO |
| 3 DL (216) | erledigt, im Standard, frühe Wahlen bis Mitte 2018 jetzt 7 von 28 (grün) |
| 4 214, 215 | Eichungen für den neuen Standard geprüft (eine Runde mit 36 Läufen, Startwahl je Liste auf höchstens 0,1 Punkte am echten Ergebnis, die Eichungen von Fable gelten). Verläufe folgen |
| 5 Kulanu | Ortsdaten im Repo, Hebel offen |
| 6 Patt | gemessen an v204, Vorschlag DN gebaut hinter Schalter (aus), Messung folgt |
| 7 alles zusammen, Stärke 1,5 | offen |

## Punkt 2, 211 bis 213 (v205 gegen v204)

| Größe | v204 | v205 |
| --- | --- | --- |
| Werte außerhalb des Bands | 14 | 14 |
| UTJ oder Shas mit einer Partei ohne Rat | 7 Listen in 6 Läufen | 0 |
| Listen ab 4 Parteien | 89 | 70 |
| Likud auf einer gemeinsamen Liste (alle Wahlen ab 2016) | 61 | 54 |
| Regierung ohne Likud | 9 | 15 |
| frühe Wahl bis Mitte 2018 | 8 von 28 | 9 von 28 |
| Likud erste Wahl 2019, Mitte | 23 | 22,4 |
| Ra'am ohne Sitz 2026 | 26 | 12 |
| Rechtsblock erste Wahl 2019, Mitte | 53 | 55 |

Gegenproben DM. UTJ tritt nie mit einer Partei ohne Rat an (0). Ra'am und Balad stehen in allen 41 Wahlen bis 2019 auf einer gemeinsamen Liste, die Vereinte Liste bleibt möglich. Abbas wird bis 2018 Chef von Ra'am in 26 von 36 Läufen (davon 15 im Jahr 2018), in 10 Läufen nie. Ra'am 2021 und 2022 meist mit 6 bis 8 Sitzen auf einer Liste, ohne Sitz 2022 in 2 Läufen. Der Doc-Text zum Rat steht in doc_aenderungen 211 und 212.

### Warum der Likud auf gemeinsamen Listen landet

Gemessen mit uebergabe/diag/likud_listen.py (alle Wahlen) und uebergabe/diag/likud_liste_teile.py (Zerlegung der Summe des Likud Zeile für Zeile beim Ereignis Listen, Läufe 1, 2 und 3).

| Größe | Wert |
| --- | --- |
| Listen mit dem Likud (v205) | 54 in 157 Wahlen, davon 46 ab 2021 |
| Partner | Yisrael Beiteinu 20, neue Parteien 17 (oft Abspaltungen vom Likud), Jüdisches Heim 14, Yachad 11, Tkuma 11, Kulanu 8, Otzma 2 |
| Auslöser | beim Likud Nähe (30 von 54), bei den Partnern meist Hürde |
| Summe des Likud, Beispiele | Likud mit Jüdischem Heim und Bennett 2017 +76 (Wert der Fraktion +51, Chance auf das Amt +20, Groll −6). Likud mit Sa'ar und Regev 2019 +62 (Fraktion +56, Amt +16, Groll −21). Likud mit Tkuma, Otzma und Yachad 2021 +101 (Amt +58, Fraktion +42) |

Der Likud verliert nichts, wenn er Partner an der Hürde aufnimmt. Er gewinnt über den Wert der Fraktion (der Chef zählt die erwarteten Sitze der Partner halb, Doc Block 3, Wert S) und über die Chance auf das Amt (sonst verlorene Stimmen rechts zählen). Echt trat der Likud nach 2015 nur einmal gemeinsam an, mit Kulanu im September 2019 nach der Fusion vom Mai 2019 (Quelle unten). Netanyahu drängte stattdessen die kleinen rechten Parteien, sich untereinander zu verbinden (2019 Union der Rechten mit Otzma, Yamina).

## Punkt 3, DL (216)

Gemessen mit uebergabe/diag/zufriedenheit_quellen.py über 36 Läufe bis Mitte 2018 oder bis zur ersten vorgezogenen Wahl, ausgewertet mit uebergabe/diag/dl_auswertung.py. Rohdaten uebergabe/daten/dl.

| Größe | ohne 216 | mit 216 |
| --- | --- | --- |
| Partner auf Stufe 3 oder schlechter | 32 (in 22 Läufen) | 25 (in 16 Läufen) |
| Austritte und Rauswürfe | 24 | 21 |
| Läufe mit Wahl vor Juli 2018 | 14 | 12 |
| Abzug aus Verfahren je Lauf | 110 Punkte (447 Fälle) | 17 Punkte (60 Fälle) |

Im Verlauf (v206 gegen v205, 36 Läufe). Frühe Wahl bis Mitte 2018 bei Block ab 61 von 9 auf 7 von 28 (grün), Likud an der ersten Wahl 2019 Mitte 21 auf 23,1, Mittepartei über 30 in 5 Läufen, Liste Gantz mit Yesh Atid in 10 Läufen, Regierung ohne Likud 14, Werte außerhalb des Bands 14 wie vorher. Text uebergabe/berichte/verlauf_v206_mit_216.txt, Rohdaten uebergabe/daten/verlauf_v206.

Gegenprobe. Mit 216 kostet eine Ermittlung die Partner nichts mehr, die Koalition 2015 hält bei den Ermittlungen gegen Deri, Bitan und Netanyahu. Echt kam die Anklage gegen Netanyahu erst im November 2019, da war die Regierung schon geschäftsführend. Der größte Abzug bis Mitte 2018 sind jetzt Proteste (89 Punkte je Lauf) und Abstimmungen in der Koalition.

## Punkt 6, Patt (Ausgangsmessung an v204)

uebergabe/diag/bildung_2019.py, erste Regierung nach der ersten Wahl 2019 oder 2020, 30 Läufe mit Wahl.

| Regierung | ohne Anklage | Anklage angekündigt oder erhoben |
| --- | --- | --- |
| Likud mit Mitte-links | 5 | 6 |
| rechts mit Yisrael Beiteinu | 2 | 6 |
| rechts ohne Yisrael Beiteinu | 6 | 2 |
| Mitte-links ohne Likud | 0 | 1 |
| keine Regierung | 1 | 1 |

Im Doc gibt es keinen Zustand Notlage. Es gibt die Einheitsregierung im Krieg (ab Anlass 50 treten Oppositionsparteien ohne Forderungen ein) und Corona als festes Ereignis ab Februar 2020, das nur die Weltwirtschaft trifft (Wert welt minus 4, halbiert sich in einem Jahr).

## Fragen an dich (ich arbeite weiter)

**DN, rote Linie im Patt (kritisch, gebaut hinter Schalter, aus).** Worum es geht: Parteien außerhalb des Lagers des Ministerpräsidenten treten heute unter einer Anklage in seine Regierung ein, wenn Ressorts und Zugeständnisse den Abzug von 60 überwiegen. Vorschlag: Unter einem Verhandler mit angekündigter oder erhobener Anklage regieren sie gar nicht (wie eine fehlende Bedingung). Nur in einer Notlage gilt wieder der Abzug von 60. Notlage ist neu im Doc und soll aus zwei vorhandenen Dingen bestehen, dem Anlass für die Einheitsregierung im Krieg (Anlass ab 50 in den letzten 4 Wochen oder eine Einheitsregierung im Amt) und einer Krise der Weltwirtschaft (Wert welt höchstens minus 2, also etwa ein Jahr nach dem Ereignis Weltwirtschaft Krise, Corona eingeschlossen). Die öffentliche Schätzung, ob eine Partei unter ihm regiert, ist dann 0. Text in doc_aenderungen unter Vorschlag DN. Messung folgt.

**DO, Likud auf gemeinsamen Listen.** Worum es geht: Der Likud geht im Spiel oft gemeinsame Listen mit kleinen Parteien an der Hürde ein, echt nach 2015 nur einmal (Kulanu). Für ihn kostet eine Liste nichts, er gewinnt über den Wert der Fraktion und über die Chance auf das Amt. Echt kostet ein Platz für einen Partner die eigenen Leute, die in der Vorwahl gewählt wurden, und der große Partner holt die Stimmen lieber über einen Zusammenschluss der Kleinen untereinander. Vorschlag: zuerst als Messung den Wert der Fraktion halbieren (0,25 statt 0,5, ein Wert in einem vorhandenen Mechanismus) und zählen, wie oft Likud, Gantz mit Yesh Atid und die anderen Listen danach entstehen. Gegenvorschlag mit neuem Mechanismus: jeder sichere Platz für einen Partner kostet den Chef der Liste Ärger seiner Mitglieder. Ich messe zuerst die Halbierung und lege die Zahlen vor.

## Ablage

| Was | Wo |
| --- | --- |
| amtliche Ergebnisse je Ort 2015 und April 2019 | uebergabe/daten/wahl_echt (LIESMICH.md), gelesen mit uebergabe/diag/echt/wahl_echt_lesen.py (Pfade auf das Repo umgestellt, Landessummen geprüft) |
| Rohdaten der Läufe | uebergabe/daten/verlauf_vNNN (je Lauf eine JSON-Datei, dazu dauer.txt) |
| Zufriedenheit für DL | uebergabe/daten/dl |

## Quellen

- Likud und Kulanu, gemeinsame Liste beschlossen am 28. und 29. Mai 2019, Kulanu am 31. Juli 2019 im Likud aufgegangen (Wikipedia, September 2019 Israeli legislative election; Jerusalem Post, 28. Mai 2019). Im Februar 2019 hatte Kahlon eine gemeinsame Liste noch abgelehnt (Times of Israel, Liveblog 21. Februar 2019).
