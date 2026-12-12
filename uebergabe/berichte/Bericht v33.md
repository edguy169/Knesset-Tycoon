# Bericht v33 (11. Dezember 2026, Folgeauftrag zu Bericht v32 mit Nachtrag 1 und 2, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v327, Stand 02f4145 |
| Jetzt | Standard v356 (258 bis 270, Pause Sa'ar), 11 außerhalb des Bands, feste Tests grün (12). Dauer schwankt mit der Maschine, 1039 s (v356) bis 1278 s (v365, gleicher Verlauf). Vorschläge hinter Schaltern gemessen, B kleine Ministerien (v358 bis v360, v364), FT Patt (v362, v368, feste Tests grün, Empfehlung Standard), FU Listen (v363), FH Streit (v366), FJ Levy (v367) |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 273, Fragen ab FV, Problemliste ab 67 |
| Schalter für Vorschläge | KT_AN=ueberlaeufer (FE), amt_entzug (FI), ki_nation_arab (FD), kleine_ministerien (B, dazu klein_kopf FQ, jh_justiz FS), anklage_junior (FT), liste_gleich (FU). KT_PARTNER_GROLL (Standard 0,5), KT_AUS=pause (FL, im Standard). Messung KT_SAAT_VERSATZ verschiebt die Startwerte |

## Entscheidungen aus dem Folgeauftrag, umgesetzt

| Nr | Entscheidung | Umsetzung |
| --- | --- | --- |
| FA (258) | doppelter Verdruss fällt weg | verdruss_einfach im Standard, Schalter KT_AUS=verdruss_einfach |
| EX (259) | Schwelle 205 bleibt 40 %, Bekanntheit von Sa'ar mit Quelle | Sa'ar 80 statt 75. Quelle ist die Regel des Docs selbst (übrige Minister wachsen bis 80, wer über der Grenze seines Postens liegt, verliert 2 im Jahr). Sa'ar war bis November 2014 Innenminister, beim Start im Januar 2015 also etwa 80 |
| Nachtrag 2 | Danon und Regev prinzipientreu | in daten/politiker_2015.json und daten/personen2015.json, Typ und nachtragend unverändert |
| FB (260) | Kennzahl Wohnen prüfen | siehe Punkt A |

## Punkt A, Daten nach dem Doc (47, 50, FB)

### FB, Kennzahl Wohnen (260)

Im Spiel steigen die Wohnpreise von 2015 bis 2019 um knapp 3 %, echt um etwa 14 % (Index der Wohnungspreise nach dem Statistikamt bei der BIS, Q1 2015 136,5, Q3 2017 158,2, Q1 2019 156,2). Grund im Spiel ist der Bestand beim Start, der genau dem Bedarf entspricht. Die Preise folgen dann nur dem Wachstum der Wahlberechtigten (bis 2018 +6 %) mit einem Jahr Halbwertszeit, ab 2018 kommen die ersten Wohnungen aus der Pipeline. Das Doc sieht die Eichung über den privaten Bau vor, der kann die Preise aber nur senken.

Geeicht wird deshalb der Bestand beim Start, ein vorhandener Wert (S, Einwohner durch 3,3). Es fehlten 2015 Wohnungen, die Schätzungen reichen von 30.000 bis 40.000 (Bank of Israel, Braude, nur jüdischer Sektor) bis über 100.000 (Galant und Kahlons Beauftragter Itzchaky 2016). 100.000 sind gut 4 % des Bestands. Mit 0,96 steigen die Preise in Lauf 1 bis Mitte 2017 um 8,8 % und flachen 2018 ab wie echt, der Druck aus Wohnen liegt 2018 bei 0,63 statt 0,41. Die volle Höhe von 14 % erreicht das Modell nicht, weil Zinsen und Anleger fehlen. Unkritisch, markiert, Messwert KT_BESTAND0, im Standard ab v329.

### 47, Likud nimmt Bau statt Inneres

Der Code rechnet die Rangfolge der Ressorts nach der Regel im Doc (Abschnitt Wunschressorts, Stufe der Achse mal gewünschte Verschiebung, Kerninteressen extra, ein Gesetz zählt auch beim Ressort mit Zustimmung). Für den Likud ergibt das Finanzen 18,8, Verteidigung 11,2, Bau 9,0, Justiz 5,1, Inneres 3,0, Außen 0,9. Bau kommt aus Wohnungsbau (Kerninteresse der Peripherie und Traditionellen, 2,1), Außenposten 1,5, Mietrecht 1,4, Abzugsgesetz 1,2, illegales Bauen 1,0, Gasrahmen 0,9 und Baubudget Judäa und Samaria 0,9. Inneres hat für den Likud nur die Zuweisungen an die Städte (3,0).

Das ist kein Widerspruch zwischen Doc und Code, sondern einer im Doc selbst. Die Regel ergibt mit den Daten der Gesetze Bau für den Likud, der Prüffall in Block 2 nennt Inneres, und die Prüfliste der Wunschressorts nennt Außen unter den ersten drei (im Modell Rang 8, das Ressort hat für den Likud nur ein Gesetz mit Gewicht). Echt hielt der Likud 2015 Verkehr (Katz) und Kulanu Wohnen (Galant). Im Spiel sind beide ein Ressort. Frage FC.

### 50, Prioritäten gegen die Prüfliste

Auch hier folgt der Code der Regel im Doc (Abschnitt Prioritäten). Der Unterschied kommt aus den Daten. Beim Likud zählt Gelder der Autonomiebehörde 3,9, weil die Stufen weit auseinander liegen (−60 bis +70, Weg 130, mal Kernachse 3), das Nationalstaatsgesetz nur 1,5 (ja +70, nein +20, Weg 50). Beträge sind bei 30 Punkten gedeckelt, Stufen nicht. Zivildienst für arabische Bürger kommt über die Gegnerschaft auf 3,6, Zuweisungen über das Kerninteresse auf 3,0. Für das Nationalstaatsgesetz gibt es keine Gegnerschaft, weil es im Doc nur Kerninteresse der Drusen ist, und die mögen die Zielmilieus des Likud.

| Partei | Prüfliste | Modell (erste drei) |
| --- | --- | --- |
| Likud | Nationalstaatsgesetz, Baubudget Judäa und Samaria | Gelder der Autonomiebehörde, Zivildienst für arabische Bürger, Zuweisungen an die Städte |
| Jüdisches Heim | Baubudget, Richterwahl | dieselben drei wie der Likud |
| Kulanu | Wohnungsbau, Mehrwertsteuer | Mietrecht, Zuweisungen, Wohnungsbau |
| Awoda | Friedensverhandlungen, Wohnungsbau | Mietrecht, Verkehr am Schabbat, Zuweisungen |
| Yesh Atid | Wehrdienst, Wohnungsbau | Wehrdienst, Verkehr am Schabbat, Kindergeld |
| Shas, UTJ, Ra'am | Kerninteressen | Kerninteressen (stimmt) |
| Yisrael Beiteinu | Zivilehe, Rentenzuschlag, Wehrdienst | Wehrdienst, Konversion, Zivilehe |
| Meretz | Friedensverhandlungen, Zivilehe | Abriegelung von Gaza, Sperrklausel, Richterwahl |
| Hadash | Förderprogramm, Mindestlohn | gemeinsamer Staat, Mietrecht, Zukunft von Judäa und Samaria |
| Balad | Nationalstaatsgesetz verhindern | gemeinsamer Staat, Zukunft von Judäa und Samaria, Rückkehrgesetz |
| Otzma | Todesstrafe, Baubudget | Gelder, Zivildienst, Zukunft von Judäa und Samaria |
| Zehut | Cannabis, Wehrdienstdauer | Kindergeld, Zuweisungen, Cannabis |

Echt brachte die Regierung 2018 beides durch, das Nationalstaatsgesetz und den Abzug der Zahlungen an Häftlinge (Gelder der Autonomiebehörde). Das Modell liegt beim zweiten also nicht falsch, es fehlt das erste. Frage FD.

## Messung v329 (neuer Standard, FA, Sa'ar 80, Fehlbestand 0,96, Danon und Regev prinzipientreu)

| Kennzahl | v327 | v329 |
| --- | --- | --- |
| Dauer s | 1177 | 1153 (kurz fremde Last durch eine Probe der Listen) |
| nicht im Band | 11 | 9 |
| Likud Mitte 2019a, 2020, 2022, 2026 | 27,5, 25, 26, 17 | 27,5, 25, 26,5, 19,3 |
| Likud 10 % 2026 | 5,1 | 0 |
| Regierung ohne Likud | 4 | 10 |
| Rotation | 7 | 3 (NEIN) |
| Regev bleibt | 5 | 22 |
| Danon bleibt | 4 | 20 |
| Sa'ar eigene Partei | 15 | 7 |
| Kulanu bei den Drusen, Peripherie (erste Wahl ab 2019) | 27,9, 10,1 | 25,0, 10,6 |
| Kulanu April 2019 (Mitte der Sitze) | 8 | 8 |

Feste Tests grün. Nachtrag 2 Punkt 1 erfüllt die Gegenprobe zum großen Teil. Danon und Regev bleiben jetzt in mehr als der Hälfte der Läufe. Der Likud liegt 2019a bis 2022 in der Mitte nahe echt, 2019a und 2020 aber außerhalb des Bands (10 % 16,4 und 15,7).

## Punkt B, der Likud verliert seine Leute (v329, 36 Läufe)

Abgänge bekannter Likud-Politiker (Startdaten oder Bekanntheit ab 55) 462 in 36 Läufen, nach Anlass.

| Anlass | Zahl |
| --- | --- |
| Abwerben durch eine andere Partei | 168 |
| ohne eigene Meldung, das sind Anschlüsse des Likud an eine andere Partei (alle Politiker gehen mit) | 178 |
| Austritt wegen Groll | 69 |
| Wechsel wegen Groll mit Alternative | 46 |

Am häufigsten gehen Kara (38), Elkin (35), Erdan (32), Hotovely (27), Sa'ar (22), Barkat (19), Galant (19). Nach Jahren 2015 44, 2016 bis 2019 je 10 bis 14, ab 2023 über 50 im Jahr.

Der größte Posten ist kein Groll, sondern der Untergang des Likud selbst. In 8 Läufen fällt der Likud bis 2026 unter 10 Sitze und schließt sich nach der Regel Bedeutungsverlust einer anderen Partei an (Partei Regev, Partei Gantz, Kulanu, Partei 126). Die Regel selbst stimmt mit dem Doc (Anschluss erst bei Gefahr an der Hürde). Vorher bricht der Likud ein.

Spur Lauf 20 (v329). Netanyahu wird 2020 verurteilt und 7 Jahre gesperrt, Chefin wird Hagit Ben-David (Volkstribunin, im Spiel entstanden). Netanyahu verliert zweimal gegen sie (26 und 35 %). 2023 gründet Regev und holt 16 Sitze, der Likud 6. 2024 holt die Partei Regev 32 Sitze. Zerlegung eine Woche vor der Wahl 2024. Die Partei Regev steht bei 18,8 %, bei den Traditionellen 61,6 %, in der Peripherie 27,3 %. Ihre Wähler kommen ohne sie vor allem zu Kulanu (+7,8 Punkte) und Shas (+5,3). Regev ist dort Regierungschefin, ohne den Bonus für das Amt verliert sie 2,9 Punkte, ohne Ausgangswert 1,2, das Ansehen von Regev zählt fast nichts. Die Partei Regev ersetzt den Likud als Partei der Traditionellen, nachdem der Likud ohne Netanyahu und mit einer unbekannten Chefin keinen Halt mehr hat.

Netanyahu wird in 16 von 36 Läufen verurteilt (Doc, Urteil nach 1 bis 10 Jahren, 70 % Verurteilung, von dir entschieden in 193). Echt gibt es bis heute kein Urteil. Die großen Abspaltungen hängen aber nur zum Teil daran. Größte Liste unter Führung einer Abspaltung des Likud je Lauf (v329), 22 Läufe ohne, 1 Lauf mit 1 bis 6 Sitzen, 13 mit 10 und mehr, davon 4 nach der Verurteilung Netanyahus. Die Fälle sind Regev (5 Läufe), Sa'ar (3, meist 2024 bis 2026, nicht wie echt 2020), Hotovely, Ben-David.

Die Zerlegung der Grollquellen je Austritt lief in v329 mit einem Fehler im Protokoll (die Quelle war die Hilfsfunktion statt der Regel), berichtigt, sie kommt mit der nächsten Messung.

### Nachtrag 2 Punkt 2, Anteil der übrigen Likud-Leute

Maßstab ist, ob jemand je wegen Inhalten gegen die Partei gestimmt, sie verlassen oder ein Amt aus Protest aufgegeben hat. Nicht geändert, nur Vorschlag.

| Politiker | in den Daten | echtes Verhalten | Vorschlag |
| --- | --- | --- | --- |
| Yariv Levin | Loyalist, kompromisslos, nachtragend | blieb immer im Likud, als Fraktionschef in der Opposition stellte er 2022 sechs Likud-Abgeordnete öffentlich bloß, die bei einer Abstimmung fehlten (Israel Hayom, 5. Januar 2022). Er erzwingt die Linie, statt gegen sie zu stimmen | prinzipientreu |
| Tzipi Hotovely | Überzeugte, kompromisslos | blieb im Likud, wurde 2020 Botschafterin in London. Keine Abstimmung gegen die Partei und kein Rücktritt aus Protest gefunden | prinzipientreu (Quelle für ein Nein fehlt, nur Abwesenheit eines Belegs) |
| Danny Danon | jetzt prinzipientreu | stimmte 2023 in der Fraktion gegen den Kompromiss zur Richterwahl (Arutz Sheva), blieb aber in der Partei | bleibt prinzipientreu |
| Ya'alon, Sa'ar, Elkin | prinzipientreu | Ya'alon trat 2016 zurück und ging, Sa'ar und Elkin gingen 2020 | bleiben |
| Shalom, Katz, Kara, Feirberg | pragmatisch | keine Austritte aus Inhalten bekannt, Shalom zog sich 2015 nach Vorwürfen zurück | bleiben |
| Erdan, Steinitz, Glick, Barkat, Netanyahu | prinzipientreu | keine Austritte | bleiben |

Kompromisslos sind danach im Likud nur noch Levin und Hotovely, für beide gibt es keinen Beleg für Austritt oder Abstimmung gegen die Partei. Frage FF.

### Abwerben, der größte Kanal

168 der Abgänge sind Abwerben durch eine andere Partei, 43 davon schon 2015 (echt keiner). Betroffen sind vor allem Karrieristen (167 von 214 abgeworbenen Likud-Politikern jeder Bekanntheit), die nach Doc beim Abwerben nur halb gebunden sind und ein sofortiges Amt mit Ämtergewicht 2 bewerten (Angebot 20 mal 2 = 40). Ziele (alle 214) sind Kulanu (63), Jüdisches Heim (39), Partei Bennett (35), Partei Gantz (22).

Echt verhindert das ein Gesetz, das im Doc fehlt. Wer als Abgeordneter seine Fraktion verlässt, ohne mit mindestens einem Drittel der Fraktion zu gehen, darf in dieser Legislatur nicht Minister werden (Grundgesetz Regierung, Artikel 6) und bei der nächsten Wahl nicht auf der Liste einer Partei antreten, die in der Knesset saß (Grundgesetz Knesset, Paragraph 6A). Das Doc kennt nur die Regel für die Fraktion (Sitze bleiben unter der Mindestgröße bei der alten Partei). Ein Angebot „Amt sofort“ an einen Abgeordneten einer anderen Fraktion ist also echt nicht möglich. Frage FE, neuer Mechanismus, nicht gebaut.

### FD gemessen (v330, v329 plus KT_AN=ki_nation_arab)

| Kennzahl | v329 | v330 |
| --- | --- | --- |
| Nationalstaatsgesetz beschlossen | 11 Läufe, erst ab 2021 | 22 Läufe, 7 davon 2015 bis 2017, sonst ab 2020 |
| Kulanu bei den Drusen (erste Wahl ab 2019) | 25,0 | 25,7 |
| nicht im Band | 9 | 9 |
| Rotation | 3 (NEIN) | 6 |
| Regev bleibt, Danon bleibt | 22, 20 | 25, 26 |

Mit FD wird das Gesetz doppelt so oft beschlossen, aber selten um 2018 und ohne Wirkung bei den Drusen. Der zweite Teil der Kette fehlt also noch. Ob Kulanu bei der Abstimmung in der Regierung sitzt und mit Ja stimmt, prüfe ich mit dem Protokoll der Beschlüsse in der nächsten Runde.

## Punkt C, Auslöser über Sitze (261)

| Kennzahl | v329 | v331 (mit 261) |
| --- | --- | --- |
| Dauer s | 1153 | 935 |
| nicht im Band | 9 | 8 |
| Listen mit Sitzen je Wahl (Mitte, Mittel) | 10, 9,9 | 10, 9,8 |
| Parteien mit Sitzen je Wahl (Mitte) | 14 | 15 |
| erste Liste Gantz mit Yesh Atid | 27 | 31 |
| Rotation | 3 | 7 |

Gegenproben ohne Spiel (Listenbildung 2015, 100 Würfe) Vereinte Liste, Jüdisches Heim mit Tkuma und Zionistische Union in allen Würfen, wie ohne 261. Die Hürde als eigener Auslöser ist weiter nötig. Ohne sie zerfällt die Vereinte Liste schon 2015 in Ra'am mit Ta'al und Balad mit Hadash, weil die Hürde das Gespräch auch bei größerem Abstand der Inhalte erlaubt, die Sitze nicht. Es entstehen keine zusätzlichen Listen. Feste Tests grün, im Standard ab v331.

Die Wiedervereinigung nach einem Bruch lässt sich im Standard nicht prüfen, weil die Vereinte Liste seit 256 nicht mehr bricht. Geprüft wird sie mit der alten Rechnung der Rückfallposition (KT_TEIL_MASS=alt, dort bricht sie), einmal mit und einmal ohne 261 (v333, v334).

## Messung v335 (Standard v331 mit Messprotokoll für die Quelle des Grolls)

Dauer 885 s ohne fremde Last, nicht im Band 8 (2019a arabisch, likud, 2019b arabisch, 2020 likud, 2021 arabisch, 2022 rechts, arabisch, 2026 arabisch), Rotation 7, Regierung ohne Likud 8. Likud Mitte 2019a 27,5, 2020 25, 2026 19,3.

## Messung v341 (neuer Standard, 262, 263, Pause Sa'ar)

| Wert | v335 | v341 |
| --- | --- | --- |
| Dauer | 885 s | 908 s |
| nicht im Band | 8 | 8 |
| Likud Mitte 2019a (10 %) | 27,5 (16,9) | 28,0 (20,0) |
| Likud Mitte 2020 (10 %) | 25,0 (16,4) | 25,0 (16,0) |
| Likud Mitte 2026 (10 %) | 19,3 (6,3) | 26,0 (14,0) |
| Startleute des Likud, die gehen, je Lauf | 6,75 | 6,42 |
| Regev, Danon, Ya'alon, Sa'ar gehen (Läufe) | 12, 13, 10, 20 | 17, 10, 12, 21 |
| Likud-Abspaltung mit 10 und mehr Sitzen | 11 Läufe (eine mit 52) | 7 Läufe |
| Rotation | 7 | 4 |

Außerhalb des Bands 2019a, 2019b, 2021, 2022, 2026 arabisch, 2019b und 2022 haredim, 2020 likud. Likud 2019a und 2026 sind wieder im Band, haredim ist neu außerhalb. Feste Tests grün (12). Dauer ohne fremde Last.

Berichtigung der Zählung. likud_weg zählte Anführer eines Flügels im Likud, die in einer anderen Partei sitzen, jede Woche neu als Abgang (bis zu 454 Einträge für eine Person, Messprotokoll in tests/verlauf/lauf.py, kein Spielfehler). Alle Zahlen zu Abgängen in diesem Bericht sind jetzt je Lauf und Person gezählt, nur die Startleute des Likud (werkzeug likud_kopf.py).

## Nachtrag 1 Punkt 2, Groll an der Quelle (v335, 386 Abgänge bekannter Likud-Leute)

Groll gegen den Likud und seinen Chef bei allen, die gehen, nach Quelle (brutto, vor dem Abbau).

| Quelle | Anteil | heißt |
| --- | --- | --- |
| Zugeständnis in der Verhandlung (Koalitionsgesetz eines Partners, neue Haltung) | 33,2 % | Likud gibt einem Partner nach |
| Abstimmung, Gesetz eines Partners | 24,3 % | Likud stimmt für das Gesetz eines Partners |
| Abstimmung ohne Zuordnung | 12,0 % | Protokoll ohne Kennung (Partei gewechselt) |
| Einbringen | 8,6 % | Likud bringt selbst ein |
| Abstimmung, eigenes Gesetz | 6,1 % | Likud stimmt für das eigene Gesetz |
| gegen den Chef, Entscheidung, Ämter, Herausforderung | 13,3 % | Groll gegen Netanyahu |
| übrige | 2,5 % | |

Gut 57 % kommen aus Zugeständnissen an Partner. Das Doc unterscheidet nicht zwischen eigenem Antrieb und Zugeständnis (Austritt, Zeile Groll, „Abstimmung, Zugeständnis in einer Verhandlung, neue Haltung“ zählen gleich). Der Abbau folgt dem Doc (−5 alle 4 Wochen, im Code 1,25 je Woche), der Faktor 0,5 für die eigene Partei steht im Code (S). Abgänge v335, Regev 14, Danon 14 (echt beide 0), Ya'alon 10 (nie 2016), Sa'ar 21 (2020 in 2 Läufen).

Eichung an dieser Quelle in vorhandenem Mechanismus, markiert (S), Faktor für Groll gegen die eigene Partei, wenn sie einem Partner nachgibt (268).

| Wert | v335 (1,0) | v337 (0,5) | v338 (0,25) |
| --- | --- | --- | --- |
| Startleute des Likud, die gehen, je Lauf | 6,75 | 5,31 | 5,00 |
| Regev, Danon (Läufe) | 12, 13 | 9, 9 | 7, 8 |
| Ya'alon, Sa'ar (Läufe) | 10, 20 | 15, 16 | 16, 8 |
| Likud Mitte 2019a, 2020, 2026 | 27,5, 25,0, 19,3 | 30,5, 28,0, 22,0 | 28,5, 28,0, 23,5 |
| nicht im Band | 8 | 8 | 7 |
| Regierung ohne Likud | 8 | 2 (NEIN) | 3 (NEIN) |

Standard 0,5. Mit 0,25 geht Sa'ar nur noch in 8 Läufen, die Gegenprobe Sa'ar 2020 soll erhalten bleiben. Kritisch, mit beiden Werten gibt es kaum noch Regierungen ohne Likud (echt 2021 eine). Regev und Danon gehen auch mit 0,5 noch in je 9 von 36 Läufen (echt nie), verteilt auf 2015 bis 2025, nur je zwei davon nach einer Verurteilung Netanyahus, wohin meist parteilos oder zum Jüdischen Heim, Zehut und Kulanu. Zerlegt (v337, 15 Abgänge), beim Abgang liegt der Groll vor allem beim Chef (meist 45 bis 100, gegen die Partei meist unter 10). Nach Quelle, Ämter (übergangen) 21 %, Koalitionsgesetze 20 %, Partnergesetze 17 %, Herausforderungen 11 %, Entscheidungen gegen den Chef 10 %. Danon geht in einem Lauf schon im März 2015 mit 74 gegen Netanyahu (übergangen, Problemliste 45). Der nächste Hebel wäre also das Übergangensein, nicht weiter die Zugeständnisse.

## Punkt E b, Ya'alon 2016 (Problemliste 48)

Lauf 0, Spur. Ya'alon verliert die Verteidigung an Yisrael Beiteinu und bekommt keinen Groll. Zwei Widersprüche zwischen Doc und Code, beide berichtigt.

| Nr | Doc | Code vorher | Wirkung |
| --- | --- | --- | --- |
| 262 | Anspruch nach Rang (Politikerwert), der harte Chef schiebt Rivalen bei der Vergabe ans Ende, wer hinter seinem Anspruch landet, ist übergangen | Anspruch nach dem Platz nach der Vergabe, der Rivale war nie übergangen | Ya'alon jetzt 15 Groll gegen Netanyahu (30 mal 0,5 für Überzeugte) |
| 263 | ein Überzeugter fordert heraus statt auszutreten, wenn sein Groll gegen die Partei mindestens 60 ist | Austritt schon gesperrt, wenn Partei und Chef zusammen 60 erreichen, Herausforderung kam trotzdem nicht | sonst blieb er mit 74 Groll gegen den Chef für immer |

Nebenwirkung von 262. Sa'ar ist zum Start Rivale ohne Amt, nach 262 übergangen (+45), mit seinem Startgroll 30 gegen Netanyahu 75, und er geht im März 2015. Echt machte er von September 2014 bis zum 3. April 2017 eine Pause von der Politik (Doc, Personentabelle, Rückkehr laut Ynet und Israel Hayom). Vorschlag FL, die Pause als Sperre bis zur Rückkehr (Daten pause_bis, Schalter KT_AUS=pause), dann kein Amt, kein Anspruch, keine Kandidatur 2015. Spur Lauf 0 damit, Sa'ar bleibt bis Mai 2021 im Likud und geht dann (echt Dezember 2020). Neuer Kandidat für den Standard ist deshalb v341 (262, 263, Pause), v339 abgebrochen.

Auch mit beiden bleibt Ya'alon, 15 Groll reichen nicht für 60. Das Doc nennt Ya'alon in der Nachverhandlung als Beispiel dafür, dass er geht (Zeile Schutz), gibt ihm aber nur die Werte für übergangen. Frage FI mit Vorschlag hinter Schalter KT_AN=amt_entzug, wer sein Ressort in einer Nachverhandlung verliert, bekommt +60 gegen den Chef wie bei einer gebrochenen Zusage, ohne den Faktor des Typs. Spur Lauf 0 damit, Ya'alon verliert die Verteidigung Ende 2015, tritt im Januar 2016 aus (Groll 74) und geht im September 2016 zu Kulanu. Messung v341 (262, 263, Pause) und v340 (dazu FI) laufen.

## FI gemessen (v340, Standard v341 plus KT_AN=amt_entzug)

| Wert | v341 | v340 |
| --- | --- | --- |
| Ya'alon geht 2016 / 2017 | 0 / 0 | 7 / 9 Läufe |
| nicht im Band | 8 | 10 (neu 2019a likud, 2019a haredim, 2022 rechts) |
| Likud Mitte 2020 (10 %) | 25,0 (16,0) | 23,5 (17,0) |
| Likud Mitte 2026 (10 %) | 26,0 (14,0) | 24,0 (10,0) |
| Regev, Danon gehen | 17, 11 | 22, 10 |
| Rotation | 4 | 9 |

Ya'alon geht jetzt in 16 von 36 Läufen 2016 oder 2017 (echt Mai 2016). Der Preis sind mehr Abgänge auch bei anderen, die in Nachverhandlungen ein Ressort verlieren, und zwei Werte mehr außerhalb des Bands. Dauer 1055 s unter fremder Last (feste Tests liefen parallel), nicht entscheidend. Empfehlung FI ja, aber nur zusammen mit der Eichung an der Quelle, damit der Likud nicht wieder Leute verliert.

## Punkt E b, Levy 2016 (Problemliste 48)

Spur Lauf 0 (Stand nach 262 und 263). Yisrael Beiteinu tritt bei und bekommt Verteidigung und Außen (so in 20 von 36 Läufen in v331, in 5 nur Verteidigung). Levy ist dort die Zweite und wird Außenministerin, ihr Groll bleibt bei 0 bis 2. Echt bekam Yisrael Beiteinu Verteidigung und Aliyah (Landver), das Außenamt behielt Netanyahu. Levy ging im Mai 2016, weil die Partei für den Beitritt ihre sozialen Forderungen aufgab (Jerusalem Post, Times of Israel). Im Spiel fehlt der Anlass also an zwei Stellen, Yisrael Beiteinu bekommt ein Ressort zu viel, und Levy ist pragmatisch (Groll aus Entscheidungen mal 0,5). Vorschlag ohne Änderung (Frage FJ), Levy auf prinzipientreu, weil sie aus Inhalt ging und danach eine eigene soziale Partei gründete (Gesher). Das zweite Ressort ist Problemliste 56.

## FE gemessen (v336, Standard v335 plus KT_AN=ueberlaeufer)

Ein Mitglied einer Partei mit Sitzen wird nicht von einer anderen Partei mit Sitzen abgeworben und wechselt nicht zu ihr (Grundgesetz Knesset 6A, genähert).

| Wert | v335 | v336 |
| --- | --- | --- |
| Startleute des Likud, die gehen, je Lauf | 6,75 | 3,94 |
| davon vor 2019 (36 Läufe) | 77 | 8 |
| Abwerben (Ereignisse) | 179 | 0 |
| Likud Mitte 2019a (10 %) | 27,5 (16,9) | 26,0 (21,5) |
| Likud Mitte 2026 (10 %) | 19,3 (6,3) | 23,5 (8,5) |
| nicht im Band | 8 | 10 |
| Rotation | 7 | 11 |
| Regev, Danon gehen (Läufe) | 12, 13 | 13, 12 |

Der Likud verliert deutlich weniger Leute, die schwachen Läufe werden seltener. Neu außerhalb sind 2019b likud, 2020 rechts und 2022 haredim, 2022 rechts ist wieder drin. Regev und Danon gehen kaum seltener, sie verlassen den Likud über Groll, nicht über Abwerben. Dauer 958 s unter fremder Last (Zerlegung lief parallel), nicht entscheidend. Empfehlung FE ja, zusammen mit der Eichung an der Quelle messen.

## Punkt C, Gegenprobe Wiedervereinigung nach einem Bruch (v333, v334)

Weil die Vereinte Liste mit dem Maß 256 nie bricht, mit dem alten Maß gemessen (KT_TEIL_MASS=alt), einmal ohne und einmal mit dem Auslöser über Sitze (261).

| Wert | v333 ohne 261 | v334 mit 261 |
| --- | --- | --- |
| Läufe mit Bruch der Vereinten Liste | 36 | 36 |
| danach wieder vereint | 23 | 22 |
| nicht im Band | 8 | 8 |

Der Auslöser über Sitze ändert an der Wiedervereinigung nichts, sie kommt auch ohne ihn über die übrigen Auslöser (Hürde, Verdruss). 261 bleibt wegen der übrigen Gegenproben (Blau-Weiß, v331), schadet hier nicht.

## Punkt D, Patt über Kulanu (Stand v329)

Kulanu April 2019 Mitte 8 Sitze (echt 4), rechts mit Kulanu ab 61 in 31 von 36 Läufen. Mit 260 steigt der Druck der Kennzahlen der Finanzen in Lauf 1 von 0,052 auf 0,085 statt auf 0,057, Kahlon verliert über die Ministerbilanz 0,7 Punkte statt 0,2. Die Haftung für das Ressort bringt Kulanu im Nutzen etwa 0,03 (Laune bei der Wahl 0,015 mal 15 Punkte je Stufe mal 0,15 Stufen). Wohnen geht nach dem Doc nur zur Hälfte an die Finanzen und wird über alle Kennzahlen und Milieus gemittelt. Der Hebel ist damit klein, wie schon bei EE.

Warum die Wähler von Kulanu nicht zu Gantz gehen (Nutzen Ende 2018, Lauf 1, Peripherie pragmatisch). Gantz liegt in der Nähe vorn (−0,15 gegen Kulanu −0,28), hat aber beim Kerninteresse 0 gegen 0,30. Nach der Regel für neue Parteien (Doc, Haltung neuer Parteien) übernimmt er nur die Kerninteressen seiner Zielmilieus, das ist allein das Säkulare Zentrum. Wohnungsbau und Zuweisungen der Peripherie bleiben bei ihm neutral (Wirtschaft +10, innerhalb der Toleranz von 10). Echt warb Blau-Weiß breit. Das ist kein Fehler im Code. Frage FG.

## Punkt E a, Tibi und Ra'am (Problemliste 51, v331, 36 Läufe)

Anteil an der Stärke der vier arabischen Parteien bei Listenereignissen (Median).

| Jahr | Ta'al | Ra'am | Ereignisse |
| --- | --- | --- | --- |
| 2015 | 15 % | 18 % | 4 |
| 2018 | 23 % | 21 % | 3 |
| 2019 | 26 % | 16 % | 32 |
| 2021 | 25 % | 13 % | 12 |
| 2026 | 28 % | 10 % | 27 |

Echt (Quellen im Netz, Januar 2019). Nach dem Austritt sahen Umfragen Ta'al allein bei etwa sechs Sitzen, rund 43 % der arabischen Stimmen gegen 38 % für den Rest der Liste (Middle East Monitor nach Umfrage), 47 % wollten Tibi an der Spitze, nur 20 % Odeh (Jerusalem Post). Ra'am kam 2021 allein auf 4 Sitze, 2022 auf 5, also etwa 40 % der arabischen Sitze.

Befund. Tibi wächst in die richtige Richtung (15 auf 26 %), bleibt aber bei gut der Hälfte des echten Gewichts. Das reicht im Streit um die Plätze nicht für den Bruch. Ra'am schrumpft im Spiel von 18 auf 10 %, echt stieg es. Ra'am 2021 hängt damit nicht nur am Patt, sondern auch an seiner eigenen Stärke. Zerlegt mit partei_zerlegung.py, Lauf 1, Anteil im Milieu Arabische Bürger (es gibt nur dieses eine arabische Milieu).

| | Ra'am 2015 | Ra'am 2019 | Ta'al 2015 | Ta'al 2019 |
| --- | --- | --- | --- | --- |
| Stand | 22,1 % | 13,1 % | 13,6 % | 24,7 % |
| Ausgangswert der Partei | −0,71 | −0,03 | −1,47 | −0,06 |
| mit Ausgangswert 0 | 38,6 % | 13,6 % | 68,1 % | 27,1 % |

Ursache. Ohne Ausgangswert gäbe das Wählermodell Ta'al schon 2015 rund zwei Drittel der arabischen Bürger. Der Ausgangswert hält Ta'al 2015 auf dem Ergebnis, halbiert sich mit jeder Wahl (Doc), und Ta'al wächst auf Kosten von Ra'am. Ra'am liegt mit Religion +50 am Rand der Spanne des Milieus (Doc −50 bis +50), seine religiös konservativen Wähler sind keine eigene Gruppe. Das Wachstum Tibis ist damit kein Abbild seiner Beliebtheit, sondern das Abklingen des Startwerts, und Ra'ams Schrumpfen folgt daraus. Problemliste 57, Frage FK.

## Punkt E c, Streit kostet Wähler (Problemliste 52)

Doc geprüft. Innerer Streit wirkt nur über den Verdruss, wenn eine gemeinsame Liste zerfällt (Beteiligung des Milieus, Doc Verdruss, Zeile Zerfall). Eine Herausforderung, offener Groll gegen den Chef oder Austritte kosten die Partei selbst keine Wähler. Das ist eine Lücke.

Belege. Lehrer, Stöckle und Juhl 2024 (Experiment in Deutschland) messen offenen Streit auf dem Parteitag mit −14,7 Punkten Wahlwahrscheinlichkeit, uneinheitliches Abstimmen im Parlament mit −5,7, Kritik am Chef aus Flügeln mit −1,8. Zum Vergleich kostet eine Einheit ideologischer Abstand 10,3. Beim Vorbild Statesman habe ich die Regel zur Geschlossenheit nicht gefunden (Devlogs nennen Fraktionen und Disziplin), deshalb kein Wert von dort.

Vorschlag (nicht gebaut, Frage FH). Jede Partei bekommt einen Wert Streit 0 bis 100. Herausforderung +30, Austritt einer bekannten Person (Bekanntheit ab 50) +15, Abspaltung +40, Abbau halbiert in 6 Monaten. Nutzen der Partei bei allen Wählern minus 0,3 mal Streit durch 100, gemessen in Einheiten der Nähe (bei 40 Streit also etwa ein Achtel des Experimentwerts für offenen Streit, weil das Experiment eine einzelne Entscheidung zeigt). Gegenprobe Awoda 2015 bis 2019, Herzog abgewählt 2017, Gabbay bricht im Januar 2019 öffentlich mit Livni, Awoda fällt von 24 auf 6 Sitze. Risiko, der Likud verliert im Spiel schon zu viele Leute, der Streit würde das verstärken, solange 53 und 54 offen sind. Deshalb erst nach B. Nach B gebaut hinter KT_AN=streit (politiker.streit_woche, waehler.STREIT). Austritt zählt nur, wenn die Person allein oder mit weniger als der Hälfte der Fraktion geht und die alte Partei weiterbesteht (keine Fusion). Spur Lauf 1, Awoda 2016 nach der Herausforderung 30, Likud nach Austritten 13 bis 16, Abbau wie vorgeschlagen. Messung v366 eingereiht.

Messung v366 (Standard plus KT_AN=streit) gegen v365 (Standard, gleiche Startwerte)

| Wert | v365 | v366 |
| --- | --- | --- |
| nicht im Band | 11 | 11 |
| Likud Mitte 2019a / 2021 / 2022 / 2026 | 27,5 / 25,5 / 30,0 / 27,0 | 27,0 / 28,0 / 27,0 / 23,0 |
| Likud 10 % 2021 / 2026 | 17,5 / 13,5 | 12,5 / 5,8 |
| Startleute des Likud weg je Lauf | 5,5 | 6,0 |
| Regierung ohne Likud | 8 | 4 |
| Wahlen 2015 bis 2026, Median | 5 | 5,5 |

Befund. Der Streit wirkt vor allem in den Läufen, in denen der Likud zerfällt, dort fällt er tiefer (untere 10 % 2026 bei 5,8 statt 13,5 Sitzen). Im Mittel bleibt das Bild, das Band ändert sich nicht. Empfehlung, nicht in den Standard, solange der Likud zu viele Leute verliert, die Regel verstärkt genau diesen Fehler (wie vorher befürchtet). Die Gegenprobe Awoda 2015 bis 2019 hängt am Zerfall der Zionistischen Union und lässt sich so nicht sauber trennen.

## Punkt E d, Otzma und Ben Gvir (Problemliste 17, v331)

| Wahl | Sitze der Liste mit Otzma, Mittel | ohne Sitz | eigene Stärke Otzma, Median | echt |
| --- | --- | --- | --- | --- |
| 2019a | 3,1 | 18 von 36 | 0,7 % | 0 (Liste mit Jüdischem Heim 5) |
| 2021 | 4,6 | 13 | 1,1 % | Liste Religiöser Zionismus 6, davon Otzma 1 |
| 2022 | 5,8 | 13 | 1,5 % | Liste 14, davon Otzma 6 |
| 2026 | 8,7 | 9 | 1,0 % | Ziel aus dem Auftrag 8 bis 9 |

Besser als v260 (2022 1,7 Sitze), weil Otzma jetzt auf gemeinsamen Listen sitzt. Der eigene Aufstieg Ben Gvirs fehlt weiter (1,5 statt rund 5 %). Ursache wie in 17 (Bekanntheit, Unruhen wirken nicht auf den Volkstribun), Frage EK ist noch offen, deshalb hier nichts gebaut.

## Nachtrag 3 (EK, FK, FG)

| Nr | Was | Stand |
| --- | --- | --- |
| 264 | Otzma Religion +55 nach dem Doc (daten.json und daten_2015.json hatten +80) | Schalter KT_AUS=otzma_r |
| 265 | Gantz Religion −40 nach dem Doc (Daten −50). Berichtigung zu Punkt D, −50 lag nicht außerhalb der Spanne der Peripherie (−60 bis −10), es fehlen Nation (+40 gegen +50 bis +100) und Freiheit (−30 gegen −20 bis +60) | Schalter KT_AUS=gantz_r |
| 266 | dritter arabischer Flügel, Islamisch-Konservative 30 % aus der Hauptströmung, Religion +10 bis +50, Richtung Ordnung, Hauptströmung bei Religion −50 bis +10 | Schalter KT_AUS=arab_konservativ, Messwert KT_ARAB_KONS |
| 267 | Namen neuer Politiker eindeutig (Problemliste 58) | Schalter KT_AUS=namen_eindeutig |
| 268 | Groll aus Zugeständnissen an Partner halb | Messwert KT_PARTNER_GROLL |
| FM | Unruhen zwischen arabischen und jüdischen Milieus wirken wie ein mittlerer Anschlag auf die Stimmung (Sicherheit +15 Richtung harte Linie, Ordnung +5, Wichtigkeit Sicherheit +0,2, ohne Anlass für einen Einsatz) | Vorschlag, KT_AN=unruhen_anschlag |

EK b, Doc geprüft. Unruhen wirken nach dem Doc nur über Diskriminierung beim anderen Milieu, Verhältnis −1, Sicherheitslage +20 in den Regionen und Ärger der Gegner (5). Die Tabelle der Ereignisse für Stimmung und Wichtigkeit kennt Unruhen nicht. Im Code genau so, also kein Widerspruch, sondern eine Lücke, deshalb FM hinter Schalter. Unruhen kommen im Spiel 1,8 mal je Lauf vor (v341, 64 von 67 bei den arabischen Bürgern). Die Bühne für Ben Gvir (tribun_buehne, Frage EK aus v28) wird mit FM zusammen gemessen (v345).

FK, Gegenprobe am Start ohne Versatz der Partner (alle gleich, uebergabe/diag/arab_ohne_versatz.py), Ta'al 38,0 auf 36,4 % der vier, Ra'am 14,9 auf 19,8 %. Ta'al nimmt nicht mehr zwei Drittel (die Zahl in Punkt E a war mit Ausgangswert 0 nur für Ta'al gerechnet, die übrigen behielten ihren negativen Wert).

Messung v342 (v341 plus 264, 265, 266, ohne 267 und 268)

| Wert | v341 | v342 |
| --- | --- | --- |
| nicht im Band | 8 | 11 |
| Ra'am, Anteil an den vier 2019 / 2021 / 2022 | 16 / 13 / 13 % | 22 / 23 / 23 % |
| Ta'al, Anteil an den vier 2019 / 2021 | 26 / 29 % | 25 / 27 % |
| Vereinte Liste bricht | 1 von 36 | 0 |
| Listen mit Otzma 2021 / 2022 / 2026, Sitze (ohne Sitz) | 4,9 / 4,4 / 6,3 (14, 14, 10) | 5,5 / 6,2 / 9,1 (12, 13, 9) |
| Otzma eigene Stärke 2022 | 0,8 % | 1,1 % |
| Likud Mitte 2019b / 2020 (10 %) | 27,0 / 25,0 (17,5 / 16,0) | 27,0 / 26,0 (21,5 / 18,5) |

Neu außerhalb sind 2019a und 2019b likud (10 %-Wert zu hoch oder Mitte zu tief), 2022 rechts (58 statt 64) und haredim. Ra'am bleibt jetzt bei etwa 22 % statt auf 13 zu fallen, Ta'al wird nicht stärker (Ziel um 43 % Anfang 2019), der Bruch kommt nicht von selbst. Otzma wächst über die Listen, die eigene Stärke kaum. Einzelmessungen v343 (ohne 264) und v344 (ohne 266) laufen, ebenso v346 (alles zusammen mit 267, 268) und v345 (dazu FM und Bühne).

Einzelmessung 264 (v343 ist v342 mit dem alten Wert +80)

| Wert | v343 (+80) | v342 (+55) |
| --- | --- | --- |
| Listen mit Otzma 2019a / 2022 / 2026, Sitze (ohne Sitz) | 2,3 / 5,5 / 5,8 (23, 11, 15) | 2,8 / 6,2 / 9,1 (21, 13, 9) |
| Otzma eigene Stärke 2022 / 2026 | 1,7 / 1,2 % | 1,1 / 1,2 % |
| nicht im Band | 9 | 11 |

Nichts Absurdes, 264 bleibt im Standard. Die Listen mit Otzma werden etwas stärker, die eigene Stärke nicht (Unterschied im Rauschen). EK c, die Religion bremst Otzma danach kaum noch, deshalb lege ich die allgemeine Frage dazu nicht vor. Was bremst, ist Sicherheit +100. Die Spanne der Traditionellen reicht bis +90, die der Peripherie bis +80, und das Doc will das so (Abschnitt Positionen, „Otzma liegt mit +100 knapp außerhalb der Spanne der Traditionellen, gewollt, sie erreicht dort nur die Kompromisslosen am Rand“). Wachsen kann Otzma bei jungen Traditionellen und in der Peripherie also nur, wenn sich deren Spanne bei Sicherheit nach außen schiebt (Prägung über die Stimmung, Doc Wahlverhalten, Zeile Prägung). Genau dort setzt FM an.

Einzelmessung 266 (v344 ist v342 ohne den dritten Flügel)

| Anteil an den vier | v344 ohne | v342 mit |
| --- | --- | --- |
| Ra'am 2019 / 2021 / 2022 / 2026 | 15 / 13 / 14 / 9 % | 22 / 23 / 23 / 23 % |
| Ta'al 2019 / 2021 | 29 / 30 % | 25 / 27 % |
| nicht im Band | 9 | 11 |

Ra'am hält mit dem Flügel seinen Anteil bis 2026 (Gegenprobe erfüllt, Start 2015 etwa 20 bis 24 %). Ta'al wird etwas schwächer, weil ein Teil der Hauptströmung jetzt beim neuen Flügel liegt. Gegenprobe Ta'al Anfang 2019 um 43 % nicht erfüllt, und der Bruch der Vereinten Liste kommt nicht von selbst (0 von 36). Ra'am 2021 allein ist damit nicht prüfbar, Ra'am tritt nie allein an. Am Kandidaten liegt es nicht, nachgesehen, bei den Partnern einer gemeinsamen Liste wirkt ihr eigener Chef (kern/modell.py, v337 Lücke 62), Tibi also für Ta'al. Die Ursache ist noch offen.

EK b gemessen (v345 ist v346 plus KT_AN=unruhen_anschlag,tribun_buehne)

| Wert | v346 | v345 |
| --- | --- | --- |
| Otzma eigene Stärke 2021 / 2022 / 2026 | 0,9 / 1,6 / 1,8 % | 0,9 / 1,0 / 1,0 % |
| Listen mit Otzma 2021 / 2022 / 2026 (ohne Sitz) | 4,1 / 6,2 / 6,9 (15, 8, 9) | 5,6 / 5,6 / 6,4 (7, 9, 12) |
| nicht im Band | 9 | 10 |
| Regierung ohne Likud | 1 | 5 |

Keine Wirkung auf Otzma. Spur Lauf 1 (uebergabe/diag/bengvir_spur.py), bis Ende 2022 keine Unruhen, Ben Gvir wird 2020 Chef von Otzma und erreicht Bekanntheit 42, die Stimmung bei Sicherheit kommt aus Anschlägen. Unruhen gibt es 1,8 mal je Lauf, meist in anderen Jahren als 2021, und ein Stoß von 15 auf die Stimmung verschiebt die Spannen der Traditionellen und der Peripherie über die Prägung nur um Bruchteile eines Punkts. Empfehlung FM nein in dieser Form. Der Hebel für Otzma liegt bei Sicherheit +100 jenseits der Spannen (siehe EK c oben), das ist eine Frage an das Doc, kein Wert.

Gegenprobe 188, arabische Stimmen für jüdische Parteien (Lauf 1, uebergabe/diag/arabisch_juedisch.py). Start v341 10,5 %, v346 9,8 % (echt 9,4), erste Wahl 2019 4,2 und 4,5 %. Der neue Flügel ändert hier fast nichts, die Lücke nach 2019 (echt April 2019 20,5 %) bleibt, weil die Vereinte Liste nicht zerfällt.

Messung v346 (neuer Standard, v341 plus 264 bis 268)

| Wert | v341 | v342 | v346 |
| --- | --- | --- | --- |
| Dauer | 908 s | 972 s | 966 s (Last durch Auswertung) |
| nicht im Band | 8 | 11 | 9 |
| Likud Mitte 2019a / 2022 / 2026 | 28,0 / 27,5 / 26,0 | 28,0 / 27,5 / 22,4 | 29,0 / 30,0 / 27,0 |
| Rotation | 4 | 5 | 3 (NEIN) |
| Regierung ohne Likud | 7 | 6 | 1 (NEIN) |
| Startleute des Likud, die gehen, je Lauf | 6,42 | | 5,39 |
| Regev, Danon, Ya'alon, Sa'ar (Läufe) | 17, 10, 12, 21 | | 19, 3, 16, 20 |
| Listen mit Otzma 2022 / 2026 (ohne Sitz) | 4,4 / 6,3 (14, 10) | 6,2 / 9,1 (13, 9) | 6,2 / 6,9 (8, 9) |
| Otzma eigene Stärke 2022 / 2026 | 0,8 / 1,3 % | 1,1 / 1,2 % | 1,6 / 1,8 % |
| Ra'am an den vier 2021 / 2022 | 13 / 13 % | 23 / 23 % | 23 / 20 % |
| Ta'al an den vier 2019 / 2022 | 26 / 28 % | 25 / 26 % | 27 / 33 % |

Feste Tests grün (12). Außerhalb 2019a, 2019b, 2021, 2022, 2026 arabisch, 2019a und 2020 likud, 2019b und 2022 haredim. Kritisch, mit 268 regiert der Likud fast immer (Regierung ohne Likud 1 von 36, echt 2021 eine). Das kam vorher vor allem aus dem Zerfall des Likud, nicht aus einem Patt (Punkt D). Regev geht weiter in 19 Läufen, beim Abgang liegt ihr Groll beim Chef (57 bis 100), 31 % davon aus Ämtern (übergangen). Sie bekommt keines der 10 Ressorts, echt war sie Kulturministerin. Messung mit dem Vorschlag ES a (Minister ohne eines der 10 Ressorts, KT_AN=minister_rest) eingereiht (v347).

## Nachtrag 4, Entscheidungen umgesetzt

| Nr | Entscheidung | Umsetzung |
| --- | --- | --- |
| FN | nein, Otzma bleibt bei Sicherheit +100 | Schalter otzma_s90 bleibt nur zur Diagnose, Messung v349 abgebrochen |
| ES a | ja, als kleine Ministerien mit eigenen Gesetzen (Punkt B) | v347 (alte Form, Minister ohne Ressort) zur Einordnung, Regev geht in 17 statt 19 Läufen, Startleute des Likud vor 2019 54 statt 72, 8 außerhalb des Bands, Regierung ohne Likud 3 |
| Übergangen | bleibt wie im Doc | keine Änderung |

## Nachtrag 4, Punkt A, radikale Flügel (269, 270)

Gebaut wie im Auftrag, mit einer Abweichung (Frage FO). Die Spanne zu erweitern brach die Startwahl, Yachad kam auf 3,6 % und war mit Ausgangswert −10,8 nicht zu eichen, weil mit der Spanne die Lage der Kandidaten („einer von uns“) wandert. Deshalb liegen die radikalen Flügel wie die Gegenflügel aus 173 in Punkten der Achse jenseits der Spanne. Mit Flügeln in Punkten ist die Startwahl genau (feste Prüfungen test_wahl_2015 und test_richtung grün).

| Milieu | Flügel | Anteil | Quelle |
| --- | --- | --- | --- |
| Traditionelle | Radikale Rechte, Sicherheit +84 bis +100, Nation oberes Drittel, Ordnung, Religion Mitte | 8 % aus dem Nationalen Flügel | IDI, Traditionelle für Religiöser Zionismus mit Otzma 2021 4 %, 2022 14 % |
| Säkulare Peripherie | Säkulare Radikale Rechte, gleiche Lage | 3 % | nur 5 % der Wähler von Religiöser Zionismus 2021 säkular, Otzma vor allem junge Männer aus der Peripherie (Jewish Insider) |
| Drusen | Arabisch-Nationale, Sicherheit −70 bis −10, Nation −60 bis −10, Sozialstaat | 12 % | IDI, Vereinte Liste bei den Drusen April 2019 11,4 %, September 2019 21,1 % |
| Ultraorthodoxe | nur geprüft | | getragen von Kompromisslosen (12 %) und Boykott (8 %), Proteste nach dem Doc mit Neigung 1, Vorbild Jerusalem-Fraktion. Kein Vorschlag nötig |

270, eine Regel für alle Flügel. Flügel in Punkten (173, 266, 269) hatten beim Verschieben mit der Stimmung die Lage 0 und wuchsen nie. Jetzt zählt die Mitte ihres Bereichs gegen die Mitte der Spanne, auf −1 bis 1 begrenzt.

Messung v350 (Standard v346 plus 269 und 270)

| Wert | v346 | v350 | echt |
| --- | --- | --- | --- |
| Listen mit Otzma 2019a / 2021 / 2022 / 2026, Sitze (ohne Sitz) | 2,0 / 4,1 / 6,2 / 6,9 (21, 15, 8, 9) | 4,9 / 7,7 / 8,2 / 6,8 (8, 2, 1, 10) | 0 (Liste ohne Otzma-Sitz) / 1 / 6 von 14 / 8 bis 9 |
| Otzma eigene Stärke 2021 / 2022 | 0,9 / 1,6 % | 1,9 / 1,3 % | 2022 um 5 % |
| Liste mit Otzma bei den Traditionellen 2019 / 2021 / 2022 | 0 / 1,6 / 0,8 % | 3,9 / 5,2 / 5,0 % | 2021 4 %, 2022 14 % |
| Drusen für Hadash, Balad, Vereinte Liste 2015 / 2016 / 2019 | 6,8 / 7,2 / 11,6 % | 9,4 / 20,5 / 14,2 % | April 2019 11,4, September 2019 21,1 % |
| Likud Mitte 2019a / 2022 / 2026 | 29,0 / 30,0 / 27,0 | 26,0 / 25,0 / 22,5 | 35 / 32 / 27 |
| nicht im Band | 9 | 12 | |
| Dauer | 966 s | 1097 s (Last durch meine Auswertung) | unter 1200 |

Befund. Otzma kommt jetzt bei den Traditionellen an, aber zu früh und zu gleichmäßig (2019 schon 3,9 %, 2022 nur 5 statt 14 %), und der Likud verliert 2022 zu viel (25 statt Band). Der Flügel startet zu groß und wächst kaum. Messung mit dem Wert von 2021 als Start (Traditionelle 4 %, Peripherie 1,5 %) läuft (v354), danach FM und Bühne darauf (v352).

Messung v354 (Start mit dem Wert von 2021, Traditionelle 4 %, Peripherie 1,5 %)

| Wert | v350 (8 und 3 %) | v354 (4 und 1,5 %) | echt |
| --- | --- | --- | --- |
| Liste mit Otzma bei den Traditionellen 2019 / 2021 / 2022 | 3,9 / 5,2 / 5,0 % | 3,1 / 2,0 / 1,8 % | 0 / 4 / 14 % |
| Listen mit Otzma 2019a / 2021 / 2022, Sitze (ohne Sitz) | 4,9 / 7,7 / 8,2 (8, 2, 1) | 3,1 / 6,7 / 7,0 (16, 8, 10) | 0 / 6 (1 Otzma) / 14 (6 Otzma) |
| Likud Mitte 2022 / 2026 | 25,0 / 22,5 | 30,0 / 27,0 | 32 / 27 |
| Drusen für arabische Listen 2019 / 2020 | 14,2 / 17,4 % | 15,9 / 19,2 % | 11,4 bis 21,1 % |
| nicht im Band | 12 | 11 | |

Befund. Der radikale Flügel wächst mit der Stimmung nicht, er schrumpft sogar (bei den Traditionellen 3,1 auf 1,8 %). Die Regel aus Folgeauftrag zu v7 (0,4 % Fluss je Punkt Stimmung und Jahr, Rückkehr zur Ruhelage in vier Jahren) bewegt in einem Jahr nur Bruchteile eines Prozents. Echt sprang der Anteil der Traditionellen von 2021 auf 2022 von 4 auf 14 %. Mit der vorhandenen Regel ist der Sprung nicht zu erreichen, mit großem Start kommt Otzma zu früh und nimmt dem Likud 2022 zu viel. Frage FP.

Messung v352 (v354 plus FM und Bühne für Ben Gvir). Liste mit Otzma bei den Traditionellen 2021 2,4 %, 2022 2,8 % (ohne 2,0 und 1,8), Otzma eigene Stärke 2022 1,9 %, 2026 2,2 %, Likud 2022 Mitte 28,5, 11 außerhalb des Bands. FM und Bühne helfen jetzt ein wenig, weil es den Flügel gibt, der Sprung bleibt aus (FP).

Standard für A. Start 4 und 1,5 % (Likud bleibt im Band), FM und Bühne bleiben Vorschläge hinter ihren Schaltern.

Messung v356 (neuer Standard, v346 plus 269 mit 4 und 1,5 % und 270), ohne fremde Last. Dauer 1039 s (v346 966 s unter Last), Ergebnisse gleich v354, 11 außerhalb des Bands (2019a, 2019b, 2021, 2022, 2026 arabisch, 2019a, 2019b, 2022 haredim, 2019a, 2019b, 2020 likud), Likud Mitte 2022 30,0, 2026 27,0, Regierung ohne Likud 8, Rotation 5. Die Rechenzeit steigt um etwa 7 %, weil die Traditionellen jetzt vier Flügel haben und das Wählermodell für alle Gruppen mit der größten Zahl rechnet. Gemessen ist das Wählermodell selbst schnell (16 ms je Rechnung), ein Umbau dort brächte wenig, die Dauer liegt unter 1200 s.

## Nachtrag 4, Punkt B, kleine Ministerien (271, Paket hinter KT_AN=kleine_ministerien)

Gebaut, Einzelheiten in doc_aenderungen 271. Gewichte 0,5 für alle kleinen (S), eine Expertenbefragung zur Bedeutung der Ressorts gibt es für Israel nicht, Druckman und Warwick 2005 decken Westeuropa ab.

Erste Messung v353 (v350 plus Paket, Verteilung noch nach Zahl). 6 außerhalb des Bands (v350 12), aber zwei Fehler, beide behoben. Erstens bekamen die Partner fast alle kleinen Ressorts, weil sie ihren Anspruch nach Gewicht mit kleinen auffüllten und der Likud den Rest nach Zahl bekam. Die Regierung 2015 war in 17 von 36 Läufen mit Yisrael Beiteinu statt UTJ. Jetzt wird nach Gewicht verteilt, reihum wählt die Partei mit dem größten offenen Anspruch (Gamson mit gewichteten Ressorts), die Regierung 2015 ist wieder Likud, Kulanu, Jüdisches Heim, Shas, UTJ (30 von 30 Bildungen am Start). Zweitens bewegte sich der Regler der Kulturförderung nie, weil Gesetze ohne Achse kein Gewicht in den Prioritäten haben. Jetzt zählt der halbe Abstand der Werte von Wunschstufe und Stand (S). Spur Lauf 1, Jüdisches Heim hält Kultur, der Regler geht 2016 von 4 auf 3, Wachstum um 4 %, Defizit 1,4 bis 2,6 %, Rating AA.

Verteilung 2015 am Start (Bildung 1). Likud Verteidigung, Außen, Bau, Justiz, Inneres, Tourismus, Kulanu Finanzen, Wissenschaft, Jüdisches Heim Bildung, Energie, Shas Wirtschaft, Religion, Aliyah, UTJ Gesundheit, Kultur, Landwirtschaft. Echt hielt der Likud Kultur, Wissenschaft, Tourismus und Energie, das Jüdische Heim Justiz und Landwirtschaft. Messung v355 mit beiden Berichtigungen eingereiht.

Messung v357 (Standard v356 plus Paket, Verteilung nach Gewicht, Gewicht der Kulturförderung), ohne fremde Last

| Wert | v356 | v357 | Gegenprobe |
| --- | --- | --- | --- |
| Dauer | 1039 s | 1213 s | unter 1200, nicht erfüllt |
| nicht im Band | 11 | 9 | |
| Regierung 2015 Likud, Kulanu, JH, Shas, UTJ | | 32 von 36 | erfüllt |
| kleine Ressorts beim Likud 2015 | | Tourismus 10, Energie 10, Aliyah 10, Kultur 0, Wissenschaft 0 von 36 | echt Kultur, Wissenschaft, Tourismus, Energie, nur teilweise |
| Regev geht (Läufe) | 14 | 14 | deutlich seltener, nicht erfüllt |
| Yisrael Beiteinu beim Eintritt | | Verteidigung und Außen 16, nur Verteidigung 10 | Verteidigung und Aliyah, nicht erfüllt |
| Wahlen 2015 bis 2026 (Median) | 5 | 6,5 | echt 7 |
| Likud Mitte 2022 / 2026 (10 %) | 30,0 / 27,0 (17,5 / 13,5) | 27,5 / 20,9 (13,0 / 5,7) | |

Befund. Kultur und Wissenschaft gehen an Partner, weil der Likud seinen Anspruch (Sitzanteil mal 23) mit großen Ressorts deckt, Justiz und Inneres nimmt er selbst, echt lagen Justiz beim Jüdischen Heim und Bau beim Kulanu. Regev bekommt deshalb weiter kein Amt. Bei der Erweiterung erwartet Yisrael Beiteinu 2,1 (6 von 67 Sitzen mal 23), Verteidigung deckt das, das Gegenangebot nimmt das nächste Ressort aus der Reihenfolge der Abgabe, und dort stand Außen vorn. Berichtigt (S, nur im Paket), der Ministerpräsident gibt zuerst die Ressorts ab, die ihm am wenigsten wert sind (Vorbild 2016, Aliyah ging von Elkin an Landver). Messung v358 läuft. Die Dauer steigt vor allem, weil es im Paket mehr Wahlen gibt (Median 6,5 statt 5, jede Wahl kostet Wählermodell und Regierungsbildung), ein Umbau mit gleichem Ergebnis ist noch offen.

Messung v358 (wie v357, dazu die Reihenfolge der Abgabe), ohne fremde Last. Dauer 1192 s, 11 außerhalb des Bands, feste Tests mit dem Paket grün (12). Yisrael Beiteinu beim Eintritt jetzt Verteidigung allein in 10, mit Aliyah in 5, mit Energie in 4, mit Inneres in 4, mit Tourismus in 3 Läufen, Außen nicht mehr (Problemliste 56 behoben, Aliyah aber nur in 5). Regev geht in 15 Läufen (nicht seltener). Likud bei 10 % schwächer als im Standard (2019a 17,4 gegen 22,0, 2026 4,9 gegen 13,5). Vermutete Ursache, in der Verteilung nach Gewicht fehlte das Amt des Ministerpräsidenten. Gemessen v359 (Frage FQ).

Messung v359 (v358, dazu zählt das Amt mit 4 gegen den Anspruch des Kopfs), ohne fremde Last

| Wert | v356 | v358 | v359 | Gegenprobe |
| --- | --- | --- | --- | --- |
| Dauer | 1039 s | 1192 s | 1199 s | unter 1200, knapp |
| nicht im Band | 11 | 11 | 9 | |
| Regierung 2015 mit UTJ statt Yisrael Beiteinu | 33 | 32 | 15 | nicht erfüllt in v359 |
| Justiz 2015 beim Jüdischen Heim | 34 | 0 | 19 | echt Jüdisches Heim |
| Likud 2015 kleine Ressorts (Läufe) | | Tourismus 10, Energie 10, Aliyah 10 | Energie 23, Landwirtschaft 14, Kultur 8 | echt Kultur, Wissenschaft, Tourismus, Energie, Aliyah |
| Startleute des Likud weg je Lauf | 5,5 (±0,4) | 6,2 (±0,7) | 6,8 (±0,6) | |
| Regev geht (Läufe) | 14 | 15 | 17 | deutlich seltener, nicht erfüllt |
| Groll aus Ämtern bei Regevs Abgang (Mittel) | 47 | | 29 | |
| Yisrael Beiteinu beim Eintritt 2015/16 | | Verteidigung allein 10, mit Aliyah 3 | Verteidigung allein 13, Inneres und Energie 7 | Verteidigung und Aliyah |

Befund. Mit dem Amt gegen den Anspruch bekommen die Partner mehr, Yisrael Beiteinu nimmt das Angebot 2015 an (Inneres und Energie), die Startregierung stimmt nur noch in 15 von 36 Läufen. Verworfen, nur noch hinter KT_AN=klein_kopf. Echt hielt der Likud 2015 nach den Gewichten des Pakets 13 von 23 bei einem Anspruch nach Gamson von 11,3, das Amt als Vorsprung (v358) trifft die Summe. Falsch ist die Zusammensetzung, der Likud nimmt Justiz statt der kleinen Ressorts (Fragen FR, FS). Regevs Groll aus Ämtern sinkt mit Amt beim Abgang (47 auf 29), sie geht aber nicht seltener, der Groll aus Entscheidungen (60) trägt den Abgang. Eine Variante, bei der der Kopf alles nimmt, was die gedeckten Partner übrig lassen (S), änderte an der Regierung 2015 nichts (8 Würfe, 4 mit Yisrael Beiteinu), verworfen ohne Messung.

Rauschen der Abgänge. Je Lauf und Startperson streuen die Abgänge mit etwa ±0,4 bis ±0,7 (Fehler des Mittels über 36 Läufe). Zum Vergleich laufen v360 (Paket mit Amt, Startwerte 100 bis 135) und v361 (Standard, gleiche Startwerte), die Unterschiede von v356 zu v359 liegen bei knapp 2 Fehlern.

Messfehler gefunden und behoben. Der Regler der Kulturförderung stand bisher nicht in den Ergebnissen, jetzt je Halbjahr (kultur_halbjahr, Stufe, Partei des Ressorts, Budget).

Messung v360 (Paket mit Amt gegen den Anspruch, Startwerte 100 bis 135). 10 außerhalb des Bands, Regierung ohne Likud 8, Startleute des Likud weg 5,75 je Lauf (v359 mit Startwerten 0 bis 35 6,75), Regev 14. Die Abgänge streuen also zwischen den Startwerten so stark wie zwischen Paket und Standard, der Unterschied v356 zu v359 ist kein Befund. Vergleich mit dem Standard bei denselben Startwerten (v361, Standard, Startwerte 100 bis 135)

| Wert | Standard, Startwerte 0 bis 35 (v356) | Standard, 100 bis 135 (v361) | Paket mit Amt, 0 bis 35 (v359) | Paket mit Amt, 100 bis 135 (v360) |
| --- | --- | --- | --- | --- |
| Startleute des Likud weg je Lauf | 5,5 (±0,4) | 7,2 (±0,6) | 6,8 (±0,6) | 5,8 (±0,5) |
| Regev geht (Läufe) | 14 | 23 | 17 | 14 |
| nicht im Band | 11 | 10 | 9 | 10 |
| Regierung ohne Likud | 8 | 10 | 7 | 8 |

Befund. Derselbe Standard liegt mit anderen Startwerten 1,7 Abgänge je Lauf und 9 Abgänge Regevs höher. Über beide Sätze zusammen (72 Läufe) Standard 6,35 und Regev 37, Paket mit Amt 6,3 und Regev 31. Ob das Paket Regev hält, lässt sich mit 36 Läufen nicht zeigen, ein Unterschied von unter 10 Läufen ist Rauschen. Für Gegenproben zu einzelnen Personen braucht es beide Sätze (72 Läufe).

Regler der Kulturförderung (v360, Halbjahre ab 2016, Stufe 4 ist der Start)

| Lage | Stufe 2 | Stufe 3 | Stufe 4 | Stufe 5 |
| --- | --- | --- | --- | --- |
| Regierung mit Likud | 14 | 225 | 547 | 1 |
| Regierung ohne Likud | 3 | 4 | 34 | 0 |
| Ressort beim Likud | | 27 | 193 | |
| Ressort bei Kulanu | | 68 | 26 | |

Gegenprobe zum Teil erfüllt. Unter dem Likud geht der Regler in knapp 30 % der Halbjahre auf 3, auf 2 kaum. Hält der Likud das Ressort selbst, bewegt er ihn fast nie, obwohl er Stufe 1 will (Gewicht 1,08), andere Gesetze stehen in seinen Prioritäten vor der Kulturförderung. Kulanu als Inhaber bringt ihn meist auf 3. Ohne Likud bleibt oder kommt er auf 4.

Laufzeit. Je Lauf kostet das Paket etwa 9 s Rechenzeit mehr (64 gegen 55 s, gleich viele Wahlen). Profil Lauf 3, die Gesetze der Kultur rechnen die Größe der Milieus 122.000 mal. Umgebaut mit gleichem Ergebnis (einmal je Wochenrechnung der Haltungen, Lauf 5 bis Juni 2017 gleich). Haushalt, Rating und Wachstum standen nicht in den Ergebnissen, jetzt je Halbjahr (wirtschaft_halbjahr), Vergleich v364 (Paket) gegen v365 (Standard) eingereiht.

Messung v364 (Paket wie v358, mit Umbau und Wirtschaft je Halbjahr) gegen v365 (Standard, gleiche Startwerte, Verlauf genau gleich v356), Mediane über 36 Läufe

| Jahr | Wachstum Standard / Paket | Defizit Standard / Paket | Schuld Standard / Paket |
| --- | --- | --- | --- |
| 2016 | 3,1 / 3,1 | 1,9 / 1,9 | 65,0 / 64,9 |
| 2018 | 3,5 / 3,5 | 1,6 / 2,2 | 64,5 / 65,6 |
| 2020 | 2,6 / 2,4 | 1,9 / 2,3 | 63,7 / 65,3 |
| 2022 | 2,4 / 2,3 | 2,3 / 2,6 | 63,9 / 66,5 |
| 2026 | 2,1 / 1,9 | 3,4 / 3,6 | 70,4 / 72,3 |
| Rating 2026 (häufigste) | AA 26, AA− 14, BBB 10 | AA 28, A+ 12, A 10 | |

Gegenprobe erfüllt, gleiche Größenordnung. Das Paket gibt etwas mehr aus (Defizit 2018 bis 2022 um 0,3 bis 0,6 Punkte höher, Schuld 2026 um 2 Punkte), die neuen Budgets kommen dazu.

Dauer. v364 1190 s (v358 1192 s). v365 ist der Standard mit genau dem Verlauf von v356, brauchte aber 1278 statt 1039 s, die Rechenzeit je Lauf stieg von 55 auf 68 s. Derselbe Code ist nicht langsamer (Lauf 0 bis 2019, alter und neuer Stand je 11,2 bis 11,5 s Rechenzeit, zweimal abwechselnd). Die Maschine schwankt also um etwa 20 %, Dauern verschiedener Zeitpunkte sind nur grob vergleichbar. Für die Grenze von 1200 s heißt das, das Paket liegt bei langsamer Maschine darüber.

B2 geprüft. Mit dem Gasrahmen bei Energie fällt der Wert von Bau für den Likud von 9,0 auf 8,1, Inneres bleibt bei 3,0 (die Eingliederungshilfe ist dem Likud gleich, sie lag schon vorher nicht in seinem Wert). Bau bleibt damit vor Inneres, 47 ändert sich nicht. Die kleinen Ressorts haben für alle Parteien Werte von 0 bis 0,9 aus den neuen Budgets, keines steht vor einem großen Wunschressort. Yisrael Beiteinu bewertet Aliyah nach den Gesetzen mit 0 (die Eingliederungshilfe liegt für sie innerhalb der Toleranz), deshalb die Ausnahme von Pascal als eigene Zeile (gleich hinter ihren zwei ersten Wünschen).

## Punkt C, Listen, warum Ta'al nicht wächst (Problemliste 51, 57)

Zerlegung des Nutzens Anfang Dezember 2018, Lauf 1, Milieu Arabische Bürger (uebergabe/diag/arab_nutzen.py), Auszug Hauptströmung

| Anteil | Partei | Anteil auf der Liste | Nähe | Bindung | Kandidat | Ausgangswert |
| --- | --- | --- | --- | --- | --- | --- |
| pragmatisch | Hadash | 26 | −0,21 | 0,42 | 0,11 | −0,04 |
| pragmatisch | Ta'al | 31 | −0,11 | 0,41 | 0,22 | −0,09 |
| prinzipientreu | Hadash | 35 | −0,14 | 0,69 | 0,05 | −0,04 |
| prinzipientreu | Ta'al | 31 | −0,07 | 0,57 | 0,11 | −0,09 |
| kompromisslos | Balad | 60 | −0,07 | 0,86 | 0,00 | −0,04 |
| kompromisslos | Ta'al | 16 | −0,14 | 0,57 | 0,05 | −0,09 |

Befund. Tibi wirkt als Kandidat (0,11 bis 0,22 über Hadash), Ta'al liegt auch näher. Was Ta'al hält, ist die Bindung, sie liegt bei den Prinzipientreuen und Kompromisslosen 0,12 bis 0,29 unter Hadash und Balad. Die Bindung innerhalb der Liste folgt seit der Entscheidung vom 6. Dezember 2026 dem Partner, den der Wähler auf der Liste nimmt. Ta'al startet mit dem kleinsten Anteil (1,46 % nach Schlüssel 3 zu 2 mit Ra'am aus 2013), bekommt deshalb nach jeder Wahl das kleinste Ziel und bleibt klein. Das Doc sagt zum Start, Partner einer Liste von 2015 haben dieselbe Bindung wie der stärkste von ihnen, im Lauf gilt die Entscheidung. Ein Streit um Plätze entsteht so nie, weil Ta'al in der Umfrage beim alten Schlüssel bleibt.

Vorschlag (Frage FU, gebaut hinter KT_AN=liste_gleich). Nach jeder Wahl bekommen Partner einer gemeinsamen Liste das Ziel ihres stärksten Partners in der Zelle, wie die Startbindung. Das Maß für alle übrigen Parteien bleibt die stärkste Partei, nicht die Liste, die Sorge aus der Entscheidung vom 6. Dezember bleibt also gewahrt. Dann entscheiden auf der Liste Nähe, Kandidat und der abklingende Ausgangswert, Tibi kann Ta'al tragen. Messung v363 eingereiht.

Messung v363 (Standard v356 plus KT_AN=liste_gleich), ohne fremde Last

| Wert | v356 | v363 | echt |
| --- | --- | --- | --- |
| Ta'al an den vier 2019 / 2021 / 2022 / 2026 | 23 / 29 / 28 / 23 % | 32 / 30 / 32 / 29 % | Anfang 2019 um 43 % |
| Ra'am an den vier 2019 / 2021 / 2022 / 2026 | 23 / 20 / 19 / 20 % | 22 / 20 / 21 / 18 % | 2021 37 % |
| Läufe mit Bruch der Vereinten Liste | 1 | 0 | 2019, 2021, 2022 |
| nicht im Band | 11 | 12 | |
| Dauer | 1039 s | 1068 s | unter 1200 |

Befund. Ta'al wächst 2019 um 9 Punkte, bleibt aber unter 43 %, und die Liste bricht weiter nie. Der Schlüssel der Plätze folgt also der Stärke noch nicht so weit, dass Ta'al mehr verlangt, oder der Streit um Plätze reicht für einen Bruch nicht. Ra'am bleibt unverändert, für 2021 fehlt dort ein eigener Grund (Abbas und die Chance zu regieren). Empfehlung, FU in den Standard nur zusammen mit einer Antwort auf den Bruch, allein bringt es eine Zahl näher, aber keinen echten Verlauf.

## Punkt D, Patt 2019 bis 2021 (Problemliste 59)

Was nach der ersten Wahl ab 2019 zuerst entsteht (v356, 36 Läufe), getrennt danach, ob Netanyahu da schon unter angekündigter Anklage stand

| erste Regierung nach der ersten Wahl ab 2019 | ohne Anklage | unter Anklage |
| --- | --- | --- |
| Einheit Likud mit Gantz | 9 | 8 |
| rechts mit Likud | 5 | 8 |
| keine, Neuwahl | 3 | 3 |

Echt keine Regierung nach April und September 2019, Einheit erst im Mai 2020 mit Netanyahu als erstem der Rotation. Wahlen 2019 bis 2021 im Spiel meist 1 bis 2 (echt 4). Kulanu an der ersten Wahl 2019 im Median 5 (echt 4), die Liste mit Gantz 26 (echt 35).

Befund. Die rote Linie unter einem angeklagten Verhandler (218) wirkt, die Einheit unter Anklage entsteht in 7 der 8 Fälle mit Gantz als Ministerpräsident und dem Likud als Juniorpartner, in 5 davon ist Netanyahu weiter Chef des Likud. Spur Lauf 11 (werkzeug einheit_spur.py), Gantz bietet dem Likud 7 von 10 Ressorts, die Summe des Likud liegt bei 98 bis 159 über seiner Grenze −15. Nach dem Doc verliert ein angeklagter Minister sein Amt (Deri-Regel), der Ministerpräsident nicht. Als Juniorpartner hätte Netanyahu also kein Amt, das rechnet die Summe nicht. Echt trat der Likud keiner Regierung Gantz bei, und die Einheit 2020 begann mit Netanyahu.

Vorschlag (Frage FT, gebaut hinter KT_AN=anklage_junior). Ein Egoist unter Anklage geht nicht als Juniorpartner, außer er bekommt die Rotation zuerst. Spur Lauf 11 damit, nach der Wahl im November 2019 keine Regierung, weitere Wahlen im Juni und Dezember 2020. Messung v362 eingereiht.

Messung v362 (Standard v356 plus KT_AN=anklage_junior), ohne fremde Last

| Wert | v356 | v362 | echt |
| --- | --- | --- | --- |
| Dauer | 1039 s | 1182 s | unter 1200 |
| nicht im Band | 11 | 11 | |
| erste Bildung nach der ersten Wahl ab 2019 unter Anklage, Einheit / keine / rechts | 10 / 4 / 9 | 5 / 13 / 5 | keine |
| Läufe mit 4 Wahlen 2019 bis 2021 | 2 | 8 | 4 Wahlen |
| Wahlen 2015 bis 2026, Median | 5 | 6 | 7 |
| Regierung ohne Likud | 8 | 5 | 2021 |
| Rotation | | 6 | |

Befund. Das Patt entsteht jetzt, wenn Netanyahu an der ersten Wahl ab 2019 unter Anklage steht (13 statt 4 Läufe ohne Regierung). Ohne Anklage bleibt es aus, weil die Anklage zufällig kommt (Doc Skandale). Die Dauer steigt mit den Wahlen (mehr Wahlen kosten Wählermodell und Bildung), bleibt unter 1200. Außerhalb des Bands 2019a, 2019b und 2022 haredim, 2019a, 2019b und 2020 likud, arabisch in 5 Wahlen. Gegenprobe mit anderen Startwerten (v368, Startwerte 100 bis 135, gegen v361 Standard mit denselben)

| Wert | v361 | v368 |
| --- | --- | --- |
| erste Bildung unter Anklage, Einheit / keine / rechts | 5 / 4 / 3 | 4 / 7 / 2 |
| Läufe mit 4 Wahlen 2019 bis 2021 | 2 | 4 |
| Wahlen 2015 bis 2026, Median | 5 | 6 |
| nicht im Band | 10 | 10 |
| Regierung ohne Likud | 10 | 6 |
| Dauer, Rechenzeit je Lauf | 1237 s, 67 s | 1444 s, 74 s |

Die vier Einheiten unter Anklage in v368 sind regelgerecht, zweimal ist nicht mehr Netanyahu Chef des Likud (Katz, Ben-David), zweimal ist der Likud Verhandler, dort gilt die rote Linie 218 außer in einer Notlage. Feste Tests mit KT_AN=anklage_junior grün (12). Empfehlung, FT in den Standard. Kritisch, die Dauer. Mit mehr Wahlen steigt die Rechenzeit je Lauf um etwa 10 %, und die Maschine war zu dieser Zeit langsam, schon der Standard v361 brauchte 1237 s. Bei schneller Maschine (v362) 1182 s. Umbau mit gleichem Ergebnis gesucht. Lauf 3 bis 2021 verbringt 41 % der Rechenzeit im Gleichgewicht des Wählermodells (1.912 Aufrufe, je 8 ms), doppelte Aufrufe mit gleichen Eingaben gibt es nicht (304 von 304 verschieden bis 2017), ein Zwischenspeicher bringt also nichts. Ein gemerkter Abstand zur Spanne in Block 3 und kommunal gab dasselbe Ergebnis, aber keine messbare Zeit (39,4 gegen 39,7 s), verworfen. Ein größerer Umbau des Gleichgewichts wäre der Hebel, das ist mehr als ein Schritt dieser Runde.

## Fragen an Pascal

| Nr | Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- | --- |
| FC | Welche Seite des Docs gilt bei den Ressorts des Likud 2015, die Regel oder der Prüffall? | Nach der Regel will der Likud Bau (Siedlungsgesetze und Wohnungsbau) vor Inneres, der Prüffall in Block 2 nennt Inneres. Im Spiel ist Bau, Verkehr und Infrastruktur ein Ressort, echt hielt der Likud Verkehr und Kulanu Wohnen | Regel gilt, Prüffall im Doc berichtigen. Für die Haftung von Kulanu reicht Finanzen (die Hälfte von Wohnen) mit dem Fehlbestand aus 260. Ein eigenes Ressort Wohnen wäre ein Umbau der Ressorts, nicht empfohlen |
| FD | Ist das Nationalstaatsgesetz auch Kerninteresse der arabischen Bürger (dagegen)? | Dann bekommt der Likud dort Gegnerschaft und setzt es auf Platz 2 seiner Prioritäten wie in der Prüfliste. Das Doc nennt den Generalstreik der arabischen Bürger 2018 | Ja, als Datum im Doc ergänzen. Gemessen v330, beschlossen in 22 statt 11 Läufen. Das Wählermodell behält vorerst seine Kerninteressen, das wäre ein zweiter Schritt mit neuer Eichung des Startbilds |
| FE | Soll das Spiel das Gesetz gegen Überläufer kennen? | Wer als Abgeordneter allein seine Fraktion verlässt (nicht mit einem Drittel), darf in der Legislatur nicht Minister werden und bei der nächsten Wahl nicht auf der Liste einer Partei mit Sitzen antreten. Im Spiel werben andere Parteien Likud-Leute mit einem sofortigen Amt ab, 2015 schon 43 mal in 36 Läufen, echt nie | Ja, als neue Regel hinter Schalter. Ein Angebot Amt sofort an ein Mitglied einer anderen Fraktion entfällt, Eintritt in eine Partei mit Sitzen erst nach der nächsten Wahl, Gründung einer eigenen Partei bleibt möglich |
| FI | Soll der Verlust des eigenen Ressorts in einer Nachverhandlung wie eine gebrochene Zusage zählen (+60 gegen den Chef, ohne Faktor des Typs)? | Ya'alon 2016 kann nach den Werten im Doc nicht gehen (15 statt 60), obwohl das Doc ihn als Beispiel nennt | ja, Messung v340 |
| FJ | Levy auf prinzipientreu (Typ Überzeugter und normal bleiben)? | sie ging 2016 aus Inhalt (soziale Forderungen beim Beitritt aufgegeben), im Spiel halbiert pragmatisch ihren Groll | gemessen v367 (Paket, in dem 56 behoben ist, plus KT_AN=levy_prinz) gegen v364, keine Wirkung. Yisrael Beiteinu tritt 2015 bis 2017 in 23 Läufen bei, Levy geht in keinem davon vor 2018 (echt Mai 2016), mit und ohne Schalter gleich. Der Beitritt bringt ihr keinen Groll (Spur Lauf 0, Beitritt 10. Oktober 2016, Groll gegen Yisrael Beiteinu danach 0, aus allen Quellen bis dahin brutto 8,2, davon 2,6 aus Entscheidungen der Partner), sie bleibt ohne Amt. Der Anlass fehlt, nicht die Härte. Echt ging sie, weil die sozialen Forderungen im Abkommen fehlten. Warum der Beitritt im Spiel kein Zugeständnis auf ihrer Achse enthält, ist noch nicht geprüft. Vorschlag offen, kein neuer Bau ohne Entscheidung |
| FK | Wie sollen religiös konservative arabische Wähler (Ra'am) abgebildet werden? | ein arabisches Milieu, Ra'am am Rand der Spanne bei Religion, ohne Startwert nähme Ta'al zwei Drittel | Anteile des Milieus (pragmatisch, prinzipientreu, kompromisslos) und ihre Lage auf Religion mit Umfragen zur Religiosität arabischer Muslime prüfen und nach dem Doc eichen, kein neues Milieu |
| FL | Pause von der Politik als Sperre bis zur Rückkehr (Sa'ar bis 3. April 2017)? | ohne sie geht Sa'ar nach 262 schon 2015, echt war er nicht auf der Liste | ja, im Kandidaten v341, Schalter KT_AUS=pause |
| FM | Sollen Unruhen zwischen arabischen und jüdischen Milieus auf die Stimmung wirken wie ein mittlerer Anschlag? | Doc kennt bei Unruhen keine Wirkung auf Stimmung und Wichtigkeit, Mai 2021 verschob die Rechte | gemessen v345, keine Wirkung auf Otzma, Empfehlung nein |
| FN (entschieden nein) | Soll Otzma bei Sicherheit von +100 abrücken oder die Spanne der Traditionellen bei Sicherheit wachsen können, damit Otzma dort mehr als die Kompromisslosen am Rand erreicht? | Religion bremst nach 264 kaum, Unruhen und Bühne wirken nicht (v345), das Doc hält Otzma mit +100 bewusst knapp außerhalb der Spanne | Gegenprobe zuerst als Messung, Otzma bei Sicherheit +90 hinter Schalter, entscheiden danach |
| FO | Spanne erweitern oder radikale Flügel in Punkten jenseits der Spanne? | erweiterte Spanne bricht die Startwahl (Yachad 3,6 % nicht eichbar), weil die Lage der Kandidaten an der Spanne hängt | Flügel in Punkten wie 173 (gebaut), die Spanne bleibt. Alternative wäre, die Lage der Kandidaten an der Spanne von 2015 zu messen, das wäre eine neue Regel |
| FP | Wie soll der Sprung der Radikalen 2021 auf 2022 entstehen? | der Fluss der Flügel mit der Stimmung ist zu langsam (Bruchteile eines Prozents im Jahr), echt 4 auf 14 % der Traditionellen in einem Jahr | Vorschlag, der Fluss zwischen Flügeln folgt der Stimmung schneller, wenn eine Krise sie trägt (Unruhen, große Anschläge), oder Ben Gvirs Ansehen zieht die Radikale Rechte als Kandidat wie Tibi bei Ta'al. Erst nach der Messung von FM und Bühne (v352) entscheiden |
| FQ (gemessen v359, verworfen) | Soll das Amt des Ministerpräsidenten in der Verteilung nach Gewicht gegen den Anspruch des Kopfs zählen? | die alte Verteilung nach Zahl zählt das Amt als 1, die Erwartung (n_erw) mit 4 | nein. Mit Amt bekommen die Partner mehr, Yisrael Beiteinu tritt 2015 in 16 von 36 Läufen bei (echt nicht), Regev geht nicht seltener. Nur noch hinter KT_AN=klein_kopf |
| FR | Soll der Kopf bei der Verteilung einen Vorsprung über Gamson haben (Formateur-Vorteil)? | echt hielt der Likud 2015 nach den Gewichten des Pakets 13 von 23 (Verteidigung, Außen, Inneres, Verkehr, Energie, Tourismus, Kultur, Wissenschaft, Aliyah), Gamson ergibt 11,3. Das Jüdische Heim hielt 4,5 statt 3,0, Kulanu 3 statt 3,8, Shas 2 statt 2,6, UTJ 1 statt 2,3 | ja, das Amt zählt nicht (so wie v358, Vorsprung 4). Das trifft die Summe des Likud (v358 etwa 12,3), falsch ist nur die Zusammensetzung (Frage FS) |
| FS | Soll Justiz 2015 eine Bedingung des Jüdischen Heims sein? | nach den Gesetzen werten Likud und Jüdisches Heim Justiz gleich (5,1), der Likud wählt als größter Anspruch zuerst und nimmt Justiz in 34 von 36 Läufen (v358). Im Standard bekam das Jüdische Heim Justiz nur, weil die Zahl der Ressorts des Likud gedeckelt war. Echt war Justiz für Shaked die Forderung von Bennett | als Bedingung geprüft (KT_AN=jh_justiz, Quelle Jerusalem Post 5. Mai 2015, Bennett verlangte Justiz für Shaked als Bedingung des Beitritts), verworfen. In 3 von 4 Würfen steht bis 11. Mai 2015 keine Regierung, der Likud gibt Justiz am Start nicht ab. Echt kam die Forderung erst am Ende, als das Jüdische Heim nach dem Nein von Lieberman die 61. Stimme war (zuerst wollte Bennett Außen). Das ist das Gegenangebot des Docs (der Partner verlangt, was ihm fehlt), nur steht Justiz in seiner Rangfolge aus den Gesetzen hinter Verteidigung, Finanzen, Außen, Bildung, Bau und Inneres. Vorschlag, offen lassen, bis die Rangfolge der Ressorts nach FC geklärt ist |
| FG | Woran soll Kulanu bis April 2019 auf 4 Sitze fallen? | Haftung und Ministerbilanz sind nach dem Doc klein, die Wähler finden bei Gantz kein Kerninteresse der Peripherie | beantwortet (Nachtrag 3), siehe 265. Berichtigung, Religion −50 lag nicht außerhalb der Spanne der Peripherie (−60 bis −10), es fehlen Nation und Freiheit |
| FH | Soll innerer Streit Wähler kosten (Problemliste 52)? | Doc kennt nur den Verdruss beim Zerfall einer Liste, Belege zeigen deutliche Verluste geteilter Parteien | Wert Streit je Partei wie in Punkt E c, gebaut hinter KT_AN=streit. v366, Band gleich, Likud fällt in den schwachen Läufen tiefer (10 % 2026 5,8 statt 13,5). Nicht in den Standard, solange der Likud zu viele Leute verliert |
| FU | Sollen Partner einer gemeinsamen Liste nach einer Wahl gleich gebunden werden (Ziel des stärksten Partners)? | die Bindung folgt dem Partner, den der Wähler auf der Liste nimmt, so bleibt jeder Partner auf seinem Startanteil, Ta'al mit dem kleinsten (1,46 %) wächst trotz Tibi nicht, ein Streit um Plätze entsteht nie | ja, wie die Startbindung im Doc (gebaut hinter KT_AN=liste_gleich). v363, Ta'al 2019 32 statt 23 % (echt um 43 %), Bruch weiter nie, Band 12 statt 11 |
| FT | Soll ein Egoist unter Anklage als Juniorpartner eintreten können? | im Spiel geht der Likud mit dem angeklagten Netanyahu als Juniorpartner unter Gantz (7 von 10 Ressorts), dann gibt es kein Patt. Nach der Deri-Regel hätte Netanyahu dort kein Amt | nein, nur mit der Rotation zuerst (gebaut hinter KT_AN=anklage_junior). v362, keine Regierung nach der ersten Wahl unter Anklage in 13 statt 4 Läufen, 4 Wahlen 2019 bis 2021 in 8 statt 2, Band gleich, 1182 s |
| FF | Levin und Hotovely auf prinzipientreu? | Beide sind kompromisslos in den Daten, ohne Beleg für einen Austritt oder eine Abstimmung gegen die Partei | Ja |
