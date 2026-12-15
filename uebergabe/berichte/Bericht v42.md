# Bericht v42 (15. Dezember 2026, Folgeauftrag zu Bericht v41)

**Stand für den Großlauf.** Commit c0a2c92 (Code), Zweig fable, ohne Schalter. Spätere Commits ändern nur Berichte, der neueste Stand von fable kann also genommen werden. Im Standard neu FAV (Lieberman Volkstribun in den Startdaten), FAT, FAR, FAS, 315 mit Konto (FBC und FBA), 314 mit 4 % (FBD, FAY) und Verhindern neu gefasst (326). FAU, FAX, FAZ aus, FAW aus dem Code entfernt. Feste Tests alle 12 grün (Gesamtlauf). Etwa 64 s je Lauf (62,6 und 65,4 s im Mittel, Linux, zwei Prozesse), 36 Läufe rund 20 Minuten. Band 12 und 12 (alter Stand v482, v483 8 und 8), Prüfpunkte ok, YB in 35 und 36 von 36 Läufen eigene Partei bis Ende 2022.

| Für den Nachfolger | |
| --- | --- |
| Auftrag | Folgeauftrag zu Bericht v41 (15. Dezember 2026, 10:38) |
| Arbeitskopie | /home/claude/knesset-tycoon, Zweig fable |
| Messungen | /tmp/erg_v484 und v485 (neu), v482 und v483 (alt), Auswertung uebergabe/berichte/verlauf_vNNN_*.txt |
| Werkzeuge | /home/claude/werkzeug (fortsetz.py für Messungen, die einen Neustart der Umgebung überstehen, vergleich41.sh, zeile41.sh, verh.py, verh_tab.py, gegen41.py, likud_milieu.py), nicht im Repo |
| Nächste Nummer | doc_aenderungen 327, Fragen ab FBG, Problemliste ab 101 |

## Abschnitt 1, Entscheidungen in den Standard

| Frage | Gebaut | Eintrag | Messschalter |
| --- | --- | --- | --- |
| FAV | Lieberman Volkstribun in daten.json (CHEFS), personen2015.json, politiker_2015.json, Schalter lieberman_volkstribun entfernt | 319 | keiner |
| FAT | Bedeutungsverlust ab 20 % | 320 | KT_AUS=not_20 |
| FAU | aus | 320 | KT_AN=not_bindung |
| FAR | eigene Kernachse beim Anschluss, bei der Fusion beider | 321 | KT_AUS=anschluss_eigenkern |
| FAS | Spitze kostet den Chef der kleineren Partei −20 mal Ämtergewicht, Egoist dreifach | 322 | KT_AUS=spitze_preis |
| FAX | aus | 325 | KT_AN=prio_gegen |
| FBC und 315 | in der Personenpartei nur der Wunsch des Chefs, über das Konto mit dem Druck für sein Milieu (Mitglieder aus dem Milieu und sein Zug), ohne Gegendruck, damit doppelt wie bei klarer Mehrheit | 323 | KT_AUS=personen_chef |
| FBA | erst nach der Startwahl | 323 | keiner |
| FBD, FAY | antiklerikaler Flügel 4 % | 324 | KT_AUS=sek_antiklerikal, KT_SEK_ANTI |
| FAZ | nein | 325 | keiner |
| FAW | personen_not und richtung_toleranz aus dem Code entfernt | 325 | keiner |

Berichtigung. Im Bericht v41 stand bei FBC „ein Wechsel dauert etwa ein Jahr“, das war nicht gerechnet. Gemessen nimmt YB die Säkulare Peripherie in allen 72 Läufen, frühestens 419, im Median 503, spätestens 1847 Tage nach der Startwahl (Lieberman zieht mit 0,19 im Jahr, dazu die Mitglieder aus der Peripherie, ohne Gegendruck doppelt).

## Abschnitt 2, Verhindern neu gefasst (326)

| Bedingung | Umsetzung |
| --- | --- |
| a versucht | Bildung, nur Optionen, die verhandelt wurden (vtest.VERSUCHE in formation und formation_tol), und die gebildete Regierung, die an der Neuwahl scheiterte. Kabinett, das blockierte Vorhaben lag vor dem, was die Partei dann einbrachte. Abstimmung, eingebrachtes Gesetz. Austritt und Neuwahl, die bestehende Regierung |
| b aktiv | Nein auf die eigene Anfrage (Partner oder Tolerierer), Stimme, Blockade im Kabinett, Austritt, Auslösen der Neuwahl |
| c entscheidend | alle anderen Angesprochenen sagten ja, sonst Mehrheit, nach dem Austritt keine Mehrheit der übrigen, einzige Blockade im Kabinett |
| nicht eigens gebaut | Tolerierung oder Unterstützung einer anderen Regierung. Ihr Nein zur versuchten Option zählt beim Versuch, eine Unterstützung ohne eigenes Nein hat kein Gegenstück, das sonst gekommen wäre (Ü) |

Gutschriften je Messung (Summe über 36 Läufe), alt v482 und v483, neu v484 und v485.

| Partei | Anlass | alt, Startwerte 0 | neu, Startwerte 0 | alt, Startwerte 100 | neu, Startwerte 100 |
| --- | --- | --- | --- | --- | --- |
| alle | Regierung abgelehnt | 231 | 134 | 332 | 128 |
| alle | Austritt oder Neuwahl | 147 | 126 | 109 | 133 |
| alle | Abstimmung | 0 | 3 | 11 | 3 |
| alle | Kabinett | 4 | 3 | 7 | 2 |
| Vereinte Liste | Regierung abgelehnt | 37 | 0 | 46 | 0 |
| Vereinte Liste | andere Anlässe | 0 | 0 | 0 | 0 |
| Jüdisches Heim | Regierung abgelehnt | 5 | 3 | 4 | 1 |
| Jüdisches Heim | Austritt oder Neuwahl | 3 | 4 | 6 | 7 |
| Jüdisches Heim | Abstimmung und Kabinett | 0 | 0 | 0 | 0 |

Meisten Gutschriften neu (v484) Shas 28, Partei Bennett 27, Partei Gantz+Yesh Atid 21, Likud 19, Yesh Atid 18. YB 7 (Regierung abgelehnt und Austritt, etwa Lauf 3 im Dezember 2023 gegen Likud, Shas, UTJ, Yachad). Austritt und Neuwahl bleiben häufig, sie erfüllen a bis c (bestehende Regierung, eigener Schritt, danach keine Mehrheit).

Bildschirme (Eintrag 326, ersetzt in 317 den Knopf). „Öffentlich machen“ erscheint nur, wenn a bis c erfüllt sind.

## Abschnitt 3, Gegenproben und Problemliste

| Prüfung | alt v482, v483 | neu v484, v485 | Befund |
| --- | --- | --- | --- |
| 97 gemeinsame Liste Likud mit YB (Läufe) | 9, 8 | 12, 17 | häufiger, Fall zerlegt (unten) |
| 98 Likud unter 10 vor 2019 | 0, 0 | 0, 0 | kommt nicht vor |
| Kulanu zum Likud (Fälle) | 8, 4 | 3, 3 | bleibt möglich |
| Likud zur Mitte-links, YB in religiöse Partei | 0 | 0 | ok (Prüfpunkte) |
| erste Regierung 2015 ohne YB | 32, 35 | 36, 35 | ok |
| YB Beitritt 2016 | 1, 3 | 0, 0 | fehlt jetzt ganz (Problemliste 94) |
| YB Austritt 2018 | 0, 0 | 0, 0 | fehlt weiter (Problemliste 94) |
| nach der ersten Wahl ab 2019 Regierung mit Likud und YB | 12, 8 | 10, 13 | echt nein (Mai 2019) |
| Personenpartei nimmt Milieu des Likud (Läufe) | 9 (v482) | 36, 34 | binnen eines Jahres nach Gründung nur noch 1 (vorher mit 315 sofort 25), Median 756 und 882 Tage |
| davon Partei Bennett die Traditionellen, Partei Gantz die Russischsprachigen | 5 und 0 | 32 und 32, 30 und 30 | siehe Frage FBF |

Zerlegung 97 (v484 Lauf 15, Wahl November 2019, Liste Likud+YB mit 29 Sitzen). Grund der Liste YB „Sitze“, Likud „Nähe“. Summe von YB für die Fraktion mit dem Likud (KT_DBG_LISTE), Sitze +43,7, Kandidat −0,1, Spitze −0,1, Inhalte 0, Beziehung, Groll und Lager −14,4, Gruppen −0,1, zusammen +29,0. Der Likud bietet 37,3. YB rechnet allein mit zu wenigen Sitzen, die Liste bringt ihm viel. Doc-gemäß (Abwägung Listen). In Lauf 8 (2020) derselbe Grund (YB Sitze, Likud Nähe), in Lauf 33 (2021) YB Hürde. Warum der Fall häufiger ist als im alten Stand, ist nicht zerlegt (die Läufe gehen schon 2015 auseinander). In allen Fällen bleibt YB eigene Partei.

## Abschnitt 4, Abschlussmessung

| Messung | Stand | nicht im Band | Wahlen 2019 bis 2022 | Prüfpunkte | YB geht auf (Läufe) | YB eigene Partei bis Ende 2022 | YB in der Peripherie 2015, 2019b, 2022 | Anschlüsse | erste Regierung 2015 ohne YB, Beitritt 2016, Austritt 2018, nach 2019 mit Likud und YB | Dauer s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v482 | Standard mit 316 (314 aus) | 8 | NEIN | ok | 22 | 20 | 17,0, 10,3, 1,1 | 65 | 32, 1, 0, 12 | 1244 |
| v484 | Standard neu (Folgeauftrag zu v41) | 12 | ok | ok | 1 | 35 | 19,7, 17,0, 13,7 | 17 | 36, 0, 0, 10 | 1162 |
| v483 | Standard mit 316 (314 aus), Startwerte 100 | 8 | NEIN | ok | 14 | 24 | 17,1, 9,5, 7,6 | 57 | 35, 3, 0, 8 | 1322 |
| v485 | Standard neu, Startwerte 100 | 12 | ok | ok | 2 | 36 | 20,1, 17,0, 16,6 | 21 | 35, 0, 0, 13 | 1228 |

Band neu 12 und 12 gegen 8 und 8. Neu rot gegen alt (Startwerte 0) haredim 2019a, 2019b und 2022, rechts 2020. Mit Startwerten 100 likud 2021, 2022 und 2026 (Mitte 2022 21,6 gegen echt 32, 2026 13,6 gegen 27) und haredim 2019a. Wahlen 2019 bis 2022 jetzt ok. Nach dem Auftrag fällt die Entscheidung über das Band im Großlauf.

Woher der Likud in den späten Jahren verliert. Mit 323 nehmen Partei Bennett (pragmatisch, Nationalreligiöse) die Traditionellen und Partei Gantz (pragmatisch, Säkulares Zentrum) die Russischsprachigen, jetzt nicht mehr gleich, aber im Median gut zwei Jahre nach der Gründung. Doc-gemäß, die Tabelle „Anteil des Chefs“ erlaubt beim Pragmatischen jedes Milieu ab Verhältnis 0, in dessen Spannen er liegt. Frage FBF.

Auskünfte YB, alt und neu (Startwerte 0, dann 100). Geht auf 22 und 14, neu 1 und 2. Eigene Partei bis Ende 2022 20 und 24, neu 35 und 36. Eigene Liste 2019a 24 und 21, neu 27 und 25, 2022 9 und 10, neu 19 und 18. Peripherie 2022 1,1 und 7,6 %, neu 13,7 und 16,6 %.

## Fragen

| Nr | Frage | Worum es im Spiel geht | Vorschlag | Schalter |
| --- | --- | --- | --- | --- |
| FBE | Gilt die Tabelle „Anteil des Chefs“ (Doc Parteitypen, Personenparteien, prinzipientreu nur Milieus mit +1 und +2) auch für die Entscheidung des Chefs nach 323? | Der Code prüft beim Wunsch nur Verhältnis ab 0 und die Spannen. Lieberman ist prinzipientreu, Russischsprachige und Säkulare Peripherie stehen bei 0. Nach der Tabelle dürfte er die Peripherie nicht nehmen, das Doc nennt bei YB „höchstens die Drusen“. Das widerspricht der Absicht von 314 und 323. Dasselbe trifft Sa'ar und Regev (prinzipientreu, nehmen in einigen Läufen die Russischsprachigen) | die Tabelle anwenden und das Verhältnis Russischsprachige zu Säkularer Peripherie auf +1 setzen (beide säkular, gegen die Macht der Ultraorthodoxen). Dann bleibt Lieberman möglich, Sa'ar und Regev nicht | keiner, nicht gebaut |
| FBF | Dürfen neue Personenparteien zwei Jahre nach der Gründung regelmäßig Milieus des Likud nehmen (Partei Bennett die Traditionellen, Partei Gantz die Russischsprachigen, je rund 30 von 36 Läufen)? | Der Likud verliert dadurch in den späten Jahren (Startwerte 100, 2022 21,6 statt 32 Sitze). Echt blieb Gantz bei der Mitte, Bennett bei den Religiösen und der säkularen Rechten | erst im Großlauf entscheiden. Falls zu häufig, nimmt ein Chef ein Milieu nur, wenn seine Partei dort schon Wähler hat (wie stark nach der letzten Wahl) | keiner |
| FBB | ersetzt durch 326 | | | |
