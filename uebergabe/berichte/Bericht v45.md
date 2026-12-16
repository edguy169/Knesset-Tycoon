# Bericht v45 (15. und 16. Dezember 2026, Folgeauftrag zu Bericht v44)

**Stand für den Großlauf.** Commit bc676aa auf fable (Code und Daten, Snapshot s465), ohne Schalter. 36 Läufe etwa 23 Minuten bei 2 Prozessen, Rechenzeit je Lauf 69 bis 74 s. Feste Tests alle 12 grün. Neu im Standard 331, 334, 335, 336, 337, 338, 342, 344, 345. Hinter Schalter 339, 341, 343, 346.

| Für den Nachfolger | |
| --- | --- |
| Auftrag | Folgeauftrag zu Bericht v44 (15. Dezember 2026, 21:33), Nachtrag 1 v2 (23:00), Nachtrag 2 (16. Dezember, 01:54) |
| Messungen | /tmp/erg_v520, v521 (Schritt 1), v530, v531 (Standard vor Nachtrag 2), v538, v539 (ohne 203 und 206), v540, v541 (ohne Eignung), v542, v543 (ohne 342), v550, v551 (neuer Standard), v552 (346), v554, v555 (343), v556, v557 (339), v558, v559 (341). Kanäle /tmp/kanal_s0, s100 (vorher), n0, n100 (nach 342), a0, a100 und k0, k100 (Zerlegung Amt), p0, p100 (neuer Standard), Spuren /tmp/amtspur, Startwahl /tmp/sw_ruhig0, ruhig100, n463, n463s100, a465 |
| Werkzeuge | /home/claude/werkzeug und uebergabe/diag, neu likud_kanal.py (Kanäle am Wahltag, mit Zerlegung Amt), kanal_auswert.py, amt_zerl.py, likud_luecke.py, likud_milieu_fen.py, milieu_empf.py, knapp_lager.py, lager_zuord.py, amt_chance.py, amt_spur.py, bel_spur.py, bel_stoss.py, eignung_start.py, gk_probe.py, kleine_rechts.py, startwahl72.py |
| Nächste Nummer | doc_aenderungen 347, Fragen ab FBU, Problemliste ab 121 |

## Abschnitt 1, Entscheidungen

| Punkt | Umsetzung |
| --- | --- |
| a FBL | 334 und 335 (Fassung Nachtrag 2) im Standard, Messschalter KT_AUS=richtung_zustimmung und KT_AUS=chef_treue |
| b FBK | 331 im Standard wie gebaut (Ämtergewicht über 1, ohne Loyalisten), Messschalter KT_AUS=nein_groll |
| c FBJ | Anspruch an den Block der Startwahl über 72 Läufe (Werkzeug startwahl72.py), 327 und Eichung bleiben |
| d FBM | 336 im Standard, für alle. Aus Groll tritt nur aus, wer anderswo mehr erwartet (Wechsel nach der vorhandenen Rechnung mit Aufstieg, oder Gründung). Ohne Alternative nur mit der Aussicht, selbst zu gründen. Ein Gesperrter kann nirgends Chef, Kandidat oder Minister werden und bleibt. Sein Groll bleibt nach Typ (nachtragend, die Hälfte des Höchstwerts gegen diesen Chef), nach der Sperre kann er herausfordern (gesperrte fordern nicht heraus, Lücke 187). Messschalter KT_AUS=austritt_aussicht |
| e | 337 im Standard. Ein Chef, der zurückkehrt, bekommt seine alte Treue samt Stand bei Amtsantritt zurück. Messschalter KT_AUS=treue_rueckkehr |

Wirkung von 336 (v515 gegen v520, Startwerte 0, je 36 Läufe, v520 enthält dazu 331).

| Wert | v515 | v520 |
| --- | --- | --- |
| Austritte aus Groll je Lauf | 15,6 | 8,2 |
| davon ohne Alternative (zusammen) | 351 | 24 |
| davon Wechsel zu einer anderen Partei | 189 | 246 |
| davon Gründung | 22 | 25 |
| Abspaltungen je Lauf | 2,31 | 1,88 |
| Netanyahu verlässt den Likud | 2 | 1 |
| Band außerhalb | 12 | 12 |

Der Austritt aus Kränkung ohne Alternative fällt fast ganz weg, ein Teil der Politiker wechselt stattdessen. Abspaltungen gehen leicht zurück.

## Abschnitt 2, wo sind die 10 Sitze des Likud (Problemliste 110)

### 2a, Lücke je Wahl nach Empfängern

Sitze je Gruppe von Listen am Stichtag, Mitte über 72 Läufe (Startwerte 0 und 100), gegen echt. Eine gemeinsame Liste zählt ganz zur ersten Gruppe in dieser Rangfolge (Likud, Likud-Abspaltungen, Kulanu, YB, Lager JH, Haredim, Links, Mitte, Arabisch). Vorher v520 und v521 (Stand nach Schritt 1), nachher v530 und v531 (neuer Standard mit 338 und 342).

| Wahl | Likud echt | vorher | nachher | Kulanu | YB | Lager JH | Haredim | Links | Mitte | Arabisch |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2015 | 30 | 30 | 30 | −1 | 0 | +1 | 0 | 0 | 0 | 0 |
| 2019a | 35 | 25 (−10) | 27,5 (−7,5) | +2 | 0 | +10 | −2 | +5,5 | −10 | +4 |
| 2019b | 32 | 23 (−9) | 22,5 (−9,5) | +6 | −2 | +6 | −2 | +6 | −8,5 | +3 |
| 2020 | 36 | 20,5 (−15,5) | 21 (−15) | +8 | −1 | +10 | −1 | +10 | −12 | −1 |
| 2021 | 30 | 20 (−10) | 20,5 (−9,5) | +11 | −7 | +3 | −1 | +7 | −9 | +4 |
| 2022 | 32 | 18 (−14) | 21,5 (−10,5) | +11,5 | −6 | +1 | −2 | +15 | −15 | +5 |
| 2026 | 27 | 18,5 (−8,5) | 21 (−6) | | | | | | | |

Die Spalten rechts sind nachher, Abstand zu echt. YB fällt 2021 und 2022 auf 0, weil YB nachher öfter auf einer Liste mit dem Likud oder Kulanu steht (Likud+YB 2021 in 22 von 72 Läufen, vorher 13, nicht von 342, Problemliste 114), diese Sitze stecken dann im Likud. Das rechte Lager als Ganzes liegt nah an echt (2019a Likud, Kulanu, YB, Lager JH, Haredim 67,5 gegen 65 echt). Die Lücke des Likud liegt also im eigenen Lager, bei Kulanu (bleibt bestehen, echt 2019 aufgegangen) und beim Lager JH (Partei Bennett). Im anderen Lager fehlt der Mitte (Blau-Weiß) dasselbe, Links hat zu viel.

Wohin der Likud je Milieu verliert (Punkte der Stimmen im Land, Startwahl bis letzte Wahl im Zeitraum, nachher, Mittel). Werkzeug milieu_empf.py, likud_milieu_fen.py.

| Zeitraum | Likud Traditionelle | Likud Russischsprachige | Likud säkulares Zentrum | Likud säkulare Peripherie | Gewinner bei den Traditionellen | Gewinner bei den Russischsprachigen |
| --- | --- | --- | --- | --- | --- | --- |
| 2019 | −0,4 (vorher −0,4) | −1,4 (−1,7) | −1,2 (−1,2) | +1,4 (+1,3) | Mitte +1,1, Haredim +0,5 (Kulanu −1,3) | Lager JH +1,0, Mitte +0,6 |
| 2020 bis 2021 | −2,5 | −1,0 | −0,8 | +1,2 | Haredim +1,1, Mitte +0,6, Lager JH +0,3 | Lager JH +0,8, Mitte +0,4, Kulanu +0,4 |
| 2022 | −4,0 (−3,1) | −1,6 (−1,6) | −0,6 (−0,6) | +0,6 (+0,6) | Likud-Abspaltungen +1,5, Haredim +1,1 | Kulanu +0,6, Lager JH +0,5 |
| 2023 bis 2026 | −3,7 (−3,9) | −1,7 (−1,5) | −0,5 (−0,5) | +0,8 (+0,6) | Likud-Abspaltungen +1,5, andere +1,1, Haredim +1,0, Lager JH +1,0 | Likud-Abspaltungen +0,6, Lager JH +0,5 |

Echt ist es umgekehrt. Im April 2019 gewann der Likud 5 Sitze, vor allem von Kulanu (10 auf 4) und aus dem Lager JH. Im Spiel verliert Kulanu 2019 bei den Traditionellen 1,3 Punkte, aber an die Mitte und an die Haredim, nicht an den Likud. Dazu fehlen die verschwendeten rechten Stimmen. 2019a lagen echt rund 6 % der Stimmen rechts unter der Hürde (Neue Rechte 3,2 %, Zehut 2,7 %), im Spiel 0,2 %. Das sind etwa 3 der 10 Sitze, die echt den anderen rechten Listen zugute kamen und im Spiel beim Lager JH bleiben.

### 2b, Lücke je Kanal

Likud-Liste am Wahltag, Punkte, die er zurückbekäme, wenn der Kanal auf dem Stand der Startwahl stünde (Werkzeug likud_kanal.py, 24 Läufe je Stand, Laune und Amt netto gegen denselben Schritt an der Startwahl). Positiv heißt, der Kanal kostet den Likud. Vorher Stand s460, nachher Stand s463.

| Kanal | 2019 vorher / nachher | 2020 | 2021 | 2022 | 2023 bis 2026 |
| --- | --- | --- | --- | --- | --- |
| Likud-Liste mit Ausgangswert | 21,6 / 20,4 | 20,0 / 19,2 | 19,0 / 24,7 | 16,1 / 20,7 | 15,8 / 16,0 |
| Laune zusammen | 2,6 / 2,3 | 1,1 / 1,4 | 2,3 / −1,8 | 1,6 / 1,0 | 1,9 / 2,5 |
| davon Koalitionsärger | 1,7 / 1,8 | 1,3 / 0,9 | 0,6 / 1,2 | 0,7 / 0,8 | 0,7 / 1,3 |
| davon Ressorthaftung | 1,0 / 1,0 | 0,6 / 0,7 | 0,3 / 0,3 | 0,8 / 0,5 | 0,4 / 0,3 |
| davon erwartete Koalition | 1,2 / 0,9 | −0,2 / 0,0 | 0,1 / 0,9 | 0,5 / 0,2 | 0,4 / −0,2 |
| neue Parteien (Ausgangswert und Neuheit) | 2,1 / 2,0 | 2,1 / 2,0 | 2,6 / 1,0 | 2,0 / 2,1 | 2,4 / 1,8 |
| Amt (Wahl des Regierungschefs) | 1,2 / 1,7 | 2,4 / 2,8 | 3,3 / 3,4 | 5,2 / 3,3 | 4,3 / 4,6 |
| Bindung | 0,4 / 0,5 | 1,0 / 1,0 | 1,0 / 1,0 | 1,1 / 1,1 | 1,9 / 1,9 |
| Kandidaten | 0,9 / 1,2 | 0,4 / 0,7 | 0,1 / 0,1 | 0,9 / −0,1 | 0,3 / 0,0 |
| Regionen | 0,8 / 0,7 | 0,6 / 0,6 | 0,7 / 0,7 | 0,5 / 0,8 | 0,8 / 0,8 |
| Wahlkampf, Beteiligung, Positionen, Flügel | unter 0,6 je Kanal | | | | |
| alle zusammen | 3,1 / 3,8 | 2,5 / 3,9 | 3,9 / 0,2 | 3,9 / 3,5 | 3,7 / 3,6 |

2021 nachher beruht auf 6 Wahlen und streut. An der Startwahl liegt der Likud ohne Ausgangswert bei 27,7 % (echt 2019a 26,5 %). Der Ausgangswert des Likud ist negativ (−3,7 Punkte) und klingt ab, das sollte ihn heben. Verloren gehen 2019 rund 6 Punkte, verteilt auf Laune (2,3), neue Parteien (2,0), Amt (1,7), Kandidaten (1,2), Regionen (0,7). Einen einzelnen großen Kanal gibt es 2019 nicht. Ab 2020 wird das Amt der größte Kanal (3 bis 5 Punkte). Zerlegt ist er im Abschnitt Nachtrag, er ist vor allem eine Folge der anderen Verluste.

### 2c, Prüfung gegen das Doc

| Posten | Befund | Folge |
| --- | --- | --- |
| Koalitionsärger, Ressorthaftung, erwartete Koalition | nach dem Doc (Laune, Entscheidung 68 bleibt) | keine Änderung |
| Gemeinsame Listen, Anschlüsse | Kulanu bleibt bestehen, ohne Bonus für die Parteien von 2015 (183), Vorschlag DJ von Pascal am 8. Dezember abgelehnt | keine Änderung |
| Neue Parteien | Partei Bennett holt bei ihrer ersten Wahl 7 bis 10 % (Prüfpunkt im Doc etwa 3 %), davon 3 bis 5 Punkte aus dem Neuheitsbonus. 183 bindet den Bonus an Bekanntheit und Ansehen und schließt Abspaltungen ausdrücklich ein, ein Begriff „neues Gesicht“ fehlt im Doc | Vorschläge 341 und 343 hinter Schalter, Abschnitt Nachtrag |
| Wahl des Regierungschefs, Knappheit | Abweichung, die Knappheit galt zwischen den Lagern als Summe | berichtigt (342), Abschnitt Nachtrag |
| Wahl des Regierungschefs, Eignung (147) | Netanyahu hat zu wenig Eignung. Eine andere Partei liegt im Lager des Likud in 10 von 26 Wahlen 2016 bis 2019 bei der Eignung vor ihm. Ansehen im Spiel 2019 Netanyahu 58, Bennett 57, Kahlon 55, Gantz 65 bis 72, ab 2020 Netanyahu 49 bis 54 und damit fast ohne Eignung (bel_spur.py, Lauf 3). Echt hielten ihn 2015 34 % der jüdischen Befragten für am besten geeignet, Bennett 10,5 %, Lieberman 5,3 %, Kahlon 4,2 % (IDI), 2017 noch 26 % gegen je 8 % für Bennett und Kahlon (Maariv). Das Doc schreibt selbst, die Werte der Beliebtheit seien noch nach Sympathie gesetzt und würden im Verlaufstest neu gesetzt (Startbild). Die Chance des Likud im eigenen Lager liegt so 2016 bis 2019 bei 0,70, 2020 bis 2021 bei 0,50, 2022 bei 0,55 (amt_chance.py) | Befund. Ohne Eignung (v540, v541) verliert der Likud seit der Startwahl fast gleich viel, sie ist nicht der Hebel. Von Pascal entschieden, Startwerte aus der Eignung (344, Abschnitt Nachtrag 2) |
| Lager (198, 203, 206) | 2022 entstehen seltsame Lager, etwa Likud mit Awoda und Yesh Atid gegen Sa'ar, YB und das JH-Lager (Lauf 3), weil 206 das Lager B von der stärksten Liste außerhalb der Koalition des Ministerpräsidenten führen lässt | Von Pascal entschieden, große Koalition (345, Abschnitt Nachtrag 2), Vergleich ohne 203 und 206 v538 und v539 |
| Verschwendete rechte Stimmen | Rechte Listen unter der Hürde 2019a 0,2 % gegen echt etwa 6 % | Befund, Problemliste 113 |

### 2d, wohin die Sitze gehen (vorher und nachher)

Vorher ist der Stand nach Schritt 1 (v520, v521), Mitte der neue Standard nach den Punkten 1 bis 5 und Nachtrag 1 (v530, v531), nachher der Standard mit Nachtrag 2 (v550, v551, Kanäle 24 Läufe). Sitze Mitte über 72 Läufe, Milieu und Kanal in Punkten der Stimmen.

| Wahl | Likud echt | vorher | Mitte | nachher | wohin (nachher, Sitze gegen echt) | Milieu (nachher, Punkte seit der Startwahl) | Kanal (nachher, Punkte) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2019a | 35 | 25 | 27,5 | 25 | Lager JH +9, Links +6, Kulanu +3, Arabisch +4, Mitte −11 | Traditionelle −1,0, Russischsprachige −1,0, säkulares Zentrum −1,3, säkulare Peripherie +1,1 | Amt 3,4, neue Parteien 2,0, Kandidaten 1,0, Laune 0,9, Regionen 0,7, Bindung 0,7 |
| 2019b | 32 | 23 | 22,5 | 20 | Kulanu +7, Lager JH +6, Links +6, Mitte −9 | wie 2019 | wie 2019 |
| 2020 | 36 | 20,5 | 21 | 22 | Lager JH +9, Links +11, Kulanu +8, Mitte −12,5 | Traditionelle −2,5, Russischsprachige −1,0, säkulares Zentrum −0,9 | Amt 3,8, neue Parteien 2,3, Laune 1,1, Bindung 1,1 |
| 2021 | 30 | 20 | 20,5 | 24 | Kulanu +10, Links +5, Likud-Abspaltungen −6, YB −7 (auf gemeinsamen Listen) | Traditionelle −2,1, Russischsprachige −0,7 | Amt 4,1, Laune 2,6, neue Parteien 2,4, Bindung 1,3 |
| 2022 | 32 | 18 | 21,5 | 23 | Links +15, Kulanu +10, Lager JH +3, Mitte −13 | Traditionelle −4,0 (an Haredim, JH-Lager, Likud-Abspaltungen) | Amt 5,0, neue Parteien 2,1, Laune 1,5, Bindung 1,4 |
| 2026 | 27 | 18,5 | 21 | 19,5 | | Traditionelle −4,5, Russischsprachige −1,3 (2023 bis 2026) | Amt 5,2, neue Parteien 2,6, Bindung 2,3, Laune 1,7 |

In Worten. Das rechte Lager hat zusammen etwa seine echten Sitze, der Likud verliert innerhalb des Lagers an Kulanu (bleibt bestehen) und das JH-Lager (Partei Bennett mit großem Neuheitsbonus). Nach Milieus kommen die Verluste vor allem bei den Traditionellen (an Haredim, Mitte und JH-Lager) und den Russischsprachigen. Nach Kanälen wiegt seit Nachtrag 2 das Amt am meisten (die Chance des Likud im eigenen Lager fällt mit Netanyahus Ansehen), dann die neuen Parteien. Die Laune kostet weniger als vorher.

## Abschnitt 3, Treue beim Programmwechsel (339)

| Punkt | Umsetzung |
| --- | --- |
| a | Schalter KT_AN=treue_programm (kern/parteien.py _treue_daempf). Wechselt eine Partei ihre Haltung, bekommen die Gruppen der Mitglieder aus Zielmilieus mit der alten Haltung Groll (30, 15, 5 je Stufe der Achse). Steht eine Gruppe hinter dem Chef (Zustimmung wie in 334, gegen den stärksten Politiker der Partei, dessen Position die neue Haltung ablehnt, sonst den stärksten anderen), grollt sie mal (1 − Treue durch 100), sonst voll |
| b | Ein Politiker kann wegen des Abstands seiner Position zur neuen Linie gehen. Das gibt es schon nach dem Doc (Abweichung 36, groll_gegen). Eine neue Haltung gegen seine Position bringt ihm Groll gegen die Partei (Kernachse seines Milieus 30, Nebenachse 15, Randachse 5, mal Anteil und Typ). Austritt dann nach 336 nur mit Aussicht anderswo. Nichts zu berichtigen |
| c | Messung v556 und v557 gegen den neuen Standard v550 und v551, Abschnitt 6 |

## Abschnitt 4, Likud geht in einer anderen Partei auf (FBN, Problemliste 109)

Neuer Prüfpunkt unter Absurdes, „Likud geht in einer anderen Partei auf“, Grenze 0 (Anschluss, Fusion als kleinere Partei, Auflösung).

| Fall | Was vorher geschah | Anschluss |
| --- | --- | --- |
| v497 Lauf 7, August 2018, an YB | Netanyahu ging 2016 über die Richtung, der Likud stand 2017 auf einer Liste mit YB und Tkuma (28 Sitze), nach der Trennung allein bei 9, dann 6 Sitzen | Likud 4,0 % in der Umfrage, Chance zu scheitern über 20 %, Gespräch in der Not möglich, YB größer |
| v498 Lauf 3, März 2024, an YB | Netanyahu verurteilt 2020, Chefs Katz, Sa'ar, Shalom, Likud im Dezember 2023 bei 20 Sitzen, danach Einbruch | Likud 4,4 % |
| v498 Lauf 23, September 2026, an die Partei Bennett | Netanyahu nicht mehr Chef, mehrere Abspaltungen | Likud 3,3 % |
| v516 Lauf 32, März 2026, an Kulanu | Netanyahu ging 2024 über die Richtung (Likud 8 bis 12 Sitze, Treue 28), die Partei Netanyahu nahm die Wähler | Likud 2,1 % |

Zerlegung nach dem Auftrag. Bedeutungsverlust, in allen Fällen ist der Likud an der Hürde (2 bis 4,4 %), so verlangt es das Doc (Not an der Hürde, Befund 115, FAT ab 20 %). Gespräch, in der Not doppeltes Fenster, die Kernachsen des Likud (Sicherheit und Nation) liegen bei allen Partnern unter 50 Abstand (FAR erfüllt). Vorsitz nach FAS, der Chef des Likud verliert die Spitze, das kostet ihn 20 mal Ämtergewicht, wiegt aber den Wert gegen das Scheitern nicht auf. Treue, im Anschluss nicht beteiligt. Wert der Eigenständigkeit 10 plus 40 mal die stärkste Bindung, die Bindung an den Likud ist nach den Einbrüchen niedrig. Eine Abweichung vom Doc im Anschluss selbst habe ich nicht gefunden. Die Absurdität liegt davor, im Einbruch des Likud auf 2 bis 4 %, fast immer nach dem Abgang Netanyahus. Mit 334 und 335 kommt der Fall noch in 1 von 72 Läufen vor (v516 Lauf 32), im neuen Standard in 2 von 72 (v530 Lauf 13 im Januar 2026 an YB, v531 Lauf 27 im Juli 2025), beide nach einem Einbruch des Likud auf 4 bis 5 Sitze (v530 Lauf 13 von 35 Sitzen 2020 auf 5 im November 2025, v531 Lauf 27 von 25 Sitzen 2021 auf 4 im Juni 2025). Netanyahu geht dabei jeweils mit zu YB und zählt als Weggang. Frage FBP (Wert der Eigenständigkeit auch nach Mitgliedern und Gebäuden).

## Abschnitt 5, Startwahl, jede Liste auf einen Sitz (Problemliste 107)

Zerlegt sind die 22 Ausreißer aus v497 und v498 (Likud 15 Mal, ZU 7, JH 3, Kulanu 4, Yesh Atid 2, mehrfach je Lauf). Chroniken von 7 Läufen bis zur Startwahl. In den Ausreißern stehen Zufallsereignisse zwischen Januar und März 2015, etwa die Ermittlung gegen Netanyahu aus der Altlast im Februar 2015 (v497 Lauf 32, Likud 26 gegen ZU 30, keine Regierung, Neuwahl), Friedensinitiativen, die die Regierung ablehnt, PR-Aktionen und Fehltritte. Gegen das Doc. Der Ausgangswert ist „geeicht mit dem Wahlkampf …, weil auch das echte Ergebnis 2015 einen Wahlkampf enthält“, und „die Startwahl bleibt genau“ (Startbild, Marktlücken). Das echte Ergebnis enthält die echten Ereignisse dieser Wochen schon, Zufallsereignisse kamen oben drauf. Berichtigt (338, Standard, Messschalter KT_AUS=start_ruhig). Historische Ereignisse mit Datum, Wahlkampf und Präsidentenwahl laufen weiter.

| Startwahl, 36 Läufe | jede Liste auf einen Sitz | Block |
| --- | --- | --- |
| vorher, Startwerte 0 / 100 | 25 / 25 | 58 bis 63 / 58 bis 64 |
| mit 338, Startwerte 0 / 100 | 31 / 30 | 60 bis 63 / 60 bis 63 |
| neuer Standard mit 338 und 342 (v530 / v531) | 30 / 28 | 60 bis 63 / 60 bis 63 |

Über 72 Läufe (FBJ) im neuen Standard Block 60 in 4, 61 in 28, 62 in 34, 63 in 6, 10 % bei 61 und 90 % bei 62, ok. Jede Liste auf einen Sitz in 58 von 72 (nur mit 338 61 von 72). Alle 14 Ausreißer betreffen den Likud (13 Mal ±2 bis 3, davon 10 Mal nach oben), zweimal die Union mit −2. Ein Ereignis steckt nicht mehr dahinter. Es bleibt der Zufall am Wahltag und die späte strategische Wahl. Mit 342 ist die Knappheit an der Startwahl größer (Likud 30 gegen Union 24 statt Lager 55 gegen 39, 0,95 statt 0,89), etwas mehr Wähler gehen spät zum Likud. Die Abschlussbedingung 30 von 36 ist mit Startwerten 0 erfüllt (30), mit 100 knapp nicht (28). Befund, Problemliste 107 bleibt offen.

## Abschnitt 6, Abschlussmessung

Neuer Standard ist Stand s465 (338, 342, 344, 345 und die Berichtigungen aus Schritt 1, Wahltag neu geeicht), gemessen mit v550 (Startwerte 0) und v551 (Startwerte 100). Vergleich v515 und v516 (Standard Bericht v44) und v530 und v531 (Standard vor Nachtrag 2).

| Wert | v515 / v516 | v530 / v531 | v550 / v551 |
| --- | --- | --- | --- |
| Band außerhalb | 12 / 11 | 14 / 11 | 11 / 10 |
| Absurdes (10 Prüfpunkte, gleiche Auswertung) | 1 / 2 | 3 / 2 | 1 / 1 |
| Startwahl über 72, Block 10 % und 90 % | 60 und 62, ok | 61 und 62, ok | 60 und 62, ok |
| Startwahl, jede Liste auf einen Sitz | 50 von 72 | 58 von 72 | 59 von 72 |
| Netanyahu verlässt den Likud | 2 / 2 | 1 / 1 | 1 / 0 |
| Herausforderungen im Likud (gewonnen) | 38 (11) / 47 (13) | 28 (15) / 32 (8) | 45 (18) / 42 (8) |
| Austritte aus Groll je Lauf | 15,6 / 16,6 | 7,1 / 8,6 | 8,9 / 10,1 |
| Abspaltungen je Lauf | 2,3 / 2,1 | 1,8 / 2,8 | 2,1 / 2,6 |
| Liste mit YB bei den Russischsprachigen 2016 bis 2020 (wie in v44, yb_milieu.py, gemeinsame Listen eingeschlossen) | 39 % / 35 % | 35 % / 37 % | 44 % / 42 % |
| Dauer, 36 Läufe bei 2 Prozessen | 1182 s / 1140 s | 1749 s / 1192 s | 1356 s / 1384 s (mit fremder Last) |

Likud je Wahl, 10 % der Läufe und Mitte, Sitze.

| Wahl (echt) | v515 | v516 | v530 | v531 | v550 | v551 |
| --- | --- | --- | --- | --- | --- | --- |
| 2015 (30) | 27,5 / 30 | 27 / 30 | 29 / 30 | 29 / 30 | 29 / 30 | 29 / 30 |
| 2019a (35) | 17,5 / 25 | 17,5 / 23,4 | 18,9 / 23 | 18 / 22 | 17 / 21,4 | 16,9 / 22,4 |
| 2019b (32) | 15 / 22,5 | 15 / 22 | 15 / 22 | 15,4 / 19,6 | 16 / 19,5 | 14,3 / 21 |
| 2020 (36) | 15 / 21 | 15 / 19,8 | 15 / 20 | 15,5 / 20 | 14,7 / 19,2 | 14,3 / 19,6 |
| 2021 (30) | 13 / 20,6 | 11 / 17,5 | 16,4 / 21 | 7,5 / 18,5 | 12,8 / 20,6 | 13,1 / 21,4 |
| 2022 (32) | 10 / 20 | 11,5 / 18,2 | 12,3 / 18,8 | 11,6 / 18,5 | 11 / 21 | 11,4 / 18,5 |
| 2026 (27) | 7 / 18,6 | 7 / 20 | 7,5 / 21 | 7,3 / 17,8 | 8 / 16,8 | 7 / 14,3 |

Die Mitte hier ist die Mitte der Likud-Liste am Stichtag nach der Auswertung (auswertung.py), die Tabelle 2d zählt gemeinsame Listen mit dem Likud ganz zum Likud und liegt deshalb höher.

Vorschläge mit Schalter gegen v550 und v551.

| Vorschlag | Schalter | Likud Mitte über 72 (2019a, 2019b, 2020, 2021, 2022, 2026) | Partei Bennett bei der ersten Wahl (Sitze, Mitte s0 / s100) | Band s0 / s100 | Absurdes s0 / s100 |
| --- | --- | --- | --- | --- | --- |
| Standard (v550, v551) | | 25, 20, 22, 24, 23, 19,5 | 9 / 8 | 11 / 10 | 1 / 1 |
| 343 Neuheit nach dem Gesicht (v554, v555) | KT_AN=neuheit_gesicht | 24, 21,5, 21, 23,5, 20,5, 20 | 6 / 6 | 13 / 12 | 1 / 0 |
| 339 Treue beim Programmwechsel (v556, v557) | KT_AN=treue_programm | 25, 20, 22, 24, 23, 20 | 9 / 8 | 11 / 9 | 1 / 0 |
| 341 Neuheit bei Abspaltung halb (v558, v559) | KT_AN=neuheit_abspaltung | 24,5, 22, 21, 23, 23, 20 | 6 / 6 | 12 / 13 | 2 / 1 |
| 346 ein Fall je Person (v552) | KT_AN=ein_fall | s0 wie Standard | 9 / | 11 / | 1 / |

Gegenproben 339. Abspaltungen vom Likud bis 2026 gleich wie im Standard (s0 Läufe mit 4, 4 und 5 Sitzen, Standard 4, 4 und 10, s100 in beiden 4, 5, 5, 12 und 14). Die beiden großen Abspaltungen mit 12 und 14 Sitzen kommen schon im Standard vor, nicht durch 339. Einzelne Austritte 8,9 und 9,9 je Lauf (Standard 8,9 und 10,1).

Feste Tests auf dem neuen Standard, ein Gesamtlauf am Ende, alle 12 grün (test_abspaltung, test_groll_quelle, test_land, test_listen_2015, test_listen_frei, test_neue_rechte, test_regierung_2015, test_richtung, test_spiel_2015, test_verlauf_kurz, test_versagen, test_wahl_2015).

Stand für den Großlauf. Commit bc676aa, ohne Schalter. Dauer je Lauf etwa 38 s auf der Uhr bei 2 Prozessen (36 Läufe in 1356 bis 1384 s), Rechenzeit je Lauf 69 bis 74 s, längster Lauf 103 s.

## Abschnitt Nachtrag 1 v2, Wahl des Regierungschefs im eigenen Lager

### Punkt 1, Chance im eigenen Lager und Knappheit zwischen den Kandidaten

| Teil | Stand im Code vorher | Umsetzung |
| --- | --- | --- |
| a Chance nur gegen das eigene Lager | war schon so (198, 203, 206), Sitze hoch 3 durch die Summe im Lager (176, deine Entscheidung vom 8. Dezember, vorher zum Quadrat), halb nach Eignung (147). Die Größe des anderen Lagers zählt nicht | keine Änderung. Dein Text sagt Sitze zum Quadrat, 176 gilt weiter mit hoch 3. Willst du zurück zum Quadrat, ist das der Messschalter KT_AMT_KOORD=2 |
| b Knappheit zwischen den Kandidaten | Abweichung, sie galt zwischen den Lagern als Summe der Sitze | berichtigt (342, Standard, Messschalter KT_AUS=amt_knapp_kandidat), stärkste Liste je Lager |
| c Lager nach dem Doc | Lager aus der politischen Lage (198), Partner genau eines Führenden (203), Führung der Lager (206) | Zuordnung unten |
| d Rest | 1,18, nur im Wahlkampf, letzte 3 Umfragen, Vorauswahl | unverändert |

Knappheit Erster gegen Zweiter je Lager (stärkste Liste je Lager nach Sitzen am Stichtag, Lager aus der Spur am letzten Umfragetag davor, 24 Läufe, Werkzeug knapp_lager.py mit amt_spur.py).

| Wahl | echt (Sitze) | Spiel Lager A / B (Sitze) | Knappheit echt | Spiel nach Sitzen (342) | Spiel in der Umfrage |
| --- | --- | --- | --- | --- | --- |
| 2015 | 30 zu 24 | 30,5 / 24 | 0,95 | 0,94 | 0,98 |
| 2019a | 35 zu 35 | 27 / 24,5 | 1,00 | 0,96 | 0,98 |
| 2019b | 32 zu 33 | 23 / 19 | 1,00 | 0,90 | 0,97 |
| 2020 | 36 zu 33 | 21 / 21,5 | 0,99 | 0,95 | 0,98 |
| 2021 | 30 zu 17 | 20 / 17,5 | 0,74 | 0,95 | 0,96 |
| 2022 | 32 zu 24 | 22 / 18 | 0,92 | 0,92 | 0,97 |

Die Knappheit liegt im Spiel schon nahe 1 und nahe an echt, nur 2021 ist das Rennen im Spiel enger als echt. Die Knappheit erklärt die Lücke des Likud nicht.

Kanal Amt je Wahl (Punkte der Likud-Liste, 24 Läufe, Stand s460 vor 342 gegen s463 mit 342).

| Wahl | vorher | nachher |
| --- | --- | --- |
| 2019 | 1,2 | 1,7 |
| 2020 | 2,4 | 2,8 |
| 2021 | 3,3 | 3,4 |
| 2022 | 5,2 | 3,3 |
| 2023 bis 2026 | 4,3 | 4,6 |

Von der Likud-Lücke verschwindet mit 342 nichts Messbares (2019a Mitte 25 vorher, 27,5 nachher, 2019b 23 und 22,5, 2020 20,5 und 21, Unterschiede im Rahmen des Zufalls, getrennt gemessen mit v542 und v543, Abschnitt 6). Der Kanal Amt kommt von der Chance des Likud im eigenen Lager, nicht von der Knappheit.

| Zeitraum | Chance Likud im Lager | Eignung Likud | beste Eignung eines Partners im Lager | Partner vor dem Likud |
| --- | --- | --- | --- | --- |
| 2015 | 0,72 | 0,54 | 0,22 (Kulanu) | 0 von 25 |
| 2016 bis 2019 | 0,70 | 0,45 | 0,21 (Partei Bennett, YB) | 10 von 26 |
| 2020 bis 2021 | 0,50 | 0,50 | 0,24 | 9 von 24 |
| 2022 | 0,55 | 0,33 | 0,30 (Partei Bennett, Partei Gantz) | 7 von 14 |

Messung ohne Eignung (KT_AUS=amt_ansehen, v540 und v541) zur Größe. Die Startwahl ist mit der Eignung geeicht und fällt ohne sie aus dem Rahmen (Likud 28, jede Liste auf einen Sitz 1 von 36), deshalb zählt der Weg von der Startwahl. 

| Likud, Mitte über 72 Läufe | 2015 | 2019a | 2019b | 2020 | 2021 | 2022 | 2026 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| neuer Standard (v530, v531) | 30 | 27,5 | 22,5 | 21 | 20,5 | 21,5 | 21 |
| Verlust seit der Startwahl | | −2,5 | −7,5 | −9 | −9,5 | −8,5 | −9 |
| ohne Eignung (v540, v541) | 28 | 24 | 23,5 | 20 | 20,5 | 19 | 20 |
| Verlust seit der Startwahl | | −4 | −4,5 | −8 | −7,5 | −9 | −8 |

Ohne Eignung verliert der Likud seit der Startwahl fast gleich viel (2019b und 2020 je 1 bis 3 Sitze weniger, 2019a 1,5 mehr). Die zu schwache Eignung Netanyahus ist ein Befund gegen die echten Umfragen, aber nicht der Hebel für die Lücke. Der Kanal Amt kommt also weder von der Knappheit noch von der Eignung. Zerlegt habe ich ihn mit 16 Läufen (Stand s463, Werkzeug likud_kanal.py mit amt_var, Auswertung amt_zerl.py). Je Wahl wird der Bonus des Amts nur für einzelne Parteien gerechnet, ohne Ausgangswert, und gegen dieselbe Rechnung an der Startwahl gestellt.

| Zeitraum (Wahlen) | Amt zusammen | eigener Bonus des Likud | davon derselbe Bonus wirkt weniger | davon Chance und Knappheit | Zug des anderen Lagers | Zug der Partner im eigenen Lager |
| --- | --- | --- | --- | --- | --- | --- |
| 2019 (16) | −1,5 | −0,7 | −0,7 | 0,0 | −0,7 | +0,1 |
| 2020 bis 2021 (22) | −2,5 | −2,0 | −1,8 | −0,2 | −0,6 | +0,1 |
| 2022 (11) | −2,3 | −1,8 | −1,5 | −0,3 | −0,8 | +0,3 |
| 2023 bis 2026 (51) | −4,0 | −4,1 | −2,4 | −1,7 | −0,2 | +0,1 |

Punkte der Likud-Liste, negativ kostet den Likud. „Derselbe Bonus wirkt weniger“ ist der eigene Bonus mit Chance und Knappheit der Startwahl, gerechnet im Zustand am Wahltag. Die Chance des Likud im eigenen Lager liegt in diesen Läufen 2019 bis 2022 bei 0,72 bis 0,80 wie an der Startwahl (0,72). Der Kreis der Wähler, für die der Likud in Frage kommt, bleibt gleich (81 % der Wähler an der Startwahl, 79 bis 80 % 2019 bis 2022, gemessen in 8 Läufen, Ultraorthodoxe 15 bis 17 %, Araber 0, sonst alle, 2023 bis 2026 Mitte 76 %, in einem Lauf 36 %). Derselbe Bonus bringt weniger, weil der Likud in den Gruppen schon vorher weniger Anteil hat, ein Bonus im Nutzen wirkt bei einem kleineren Grundanteil schwächer. Der Kanal Amt ist damit vor allem eine Folge der anderen Verluste (Laune, neue Parteien), dazu kommt der Zug der Partei Gantz von 0,6 bis 0,8 Punkten. Beides ist nach dem Doc. Problemliste 117.

Zuordnung der Parteien zu den Lagern (Spuren n0 und n100, 24 Läufe, Lager gleich oder gegen den Likud).

| Partei | 2015 | 2016 bis 2020 | 2021 bis 2022 |
| --- | --- | --- | --- |
| Kulanu | mit 16, gegen 1 | mit 24 | mit 7, gegen 5 |
| Yisrael Beiteinu | mit 17 | mit 23, gegen 1 | mit 10 |
| Partei Bennett | | mit 24 | mit 5, gegen 2 |
| Partei Gantz | | gegen 21, mit 3 | gegen 7, mit 5 |
| Yesh Atid | gegen 17 | gegen 21, mit 2 | gegen 7, mit 3 |
| Awoda, Hatnua | gegen 17 | gegen 13, mit 2 | gegen 10, mit 1 |
| Meretz | gegen 17 | gegen 22, mit 2 | gegen 10, mit 2 |
| Tkuma, Otzma, Yachad, JH | mit | mit, selten gegen | mit, selten gegen |

Nicht klar in einem Lager sind 2021 bis 2022 Kulanu, Partei Gantz und Yesh Atid, gelegentlich Awoda und Meretz mit dem Likud. Das kommt aus 203 und 206 (Partner einer Koalition gehören zum Lager ihres Regierungschefs, das Lager B führt die stärkste Liste außerhalb der Koalition). Echt stand YB ab 2019 gegen Netanyahu, im Spiel fast immer im Lager des Likud, weil die Positionen das so ergeben (198). Shas und UTJ bekommen kein Lager, weil sie als Klientelparteien keinen Ministerpräsidenten stellen, die arabischen Listen nicht, weil ihre Wähler zu beiden Führenden ein negatives Verhältnis haben (Doc). Messung ohne die Regeln 203 und 206 (ein Schalter, KT_AUS=lager_regierung, dann gelten nur die Positionen nach 198), v538 und v539.

| Likud Mitte über 72 | 2019a | 2019b | 2020 | 2021 | 2022 | 2026 |
| --- | --- | --- | --- | --- | --- | --- |
| mit 203 und 206 (v530, v531) | 27,5 | 22,5 | 21 | 20,5 | 21,5 | 21 |
| ohne 203 und 206 (v538, v539) | 28 | 23 | 24 | 24 | 24 | 19 |

Ohne die Regeln der Koalition hat der Likud 2020 bis 2022 etwa 3 Sitze mehr. Band 12 und 12, Absurdes 2 und 2 von 10, Startwahl gleich (58 von 72). Die Regeln sind von dir entschieden und bleiben. Den Fall der großen Koalition berichtigt 345 (Abschnitt Nachtrag 2), welcher Teil der 3 Sitze aus anderen Fällen kommt, ist nicht zerlegt.

Gegenproben.

| Probe | Ergebnis |
| --- | --- |
| Startwahl, jede Liste auf einen Sitz | 30 und 28 von 36 (vorher mit 338 31 und 30), Block über 72 ok |
| JH-Lager nicht unter echt | 2019a 15 bis 17 (echt 5), 2022 17 bis 18,5 (echt 14), ok |
| Shas nicht unter echt | 8 / 8 / 9 / 9 bis 10 / 10 (echt 8 / 9 / 9 / 9 / 11), wie vorher |
| UTJ nicht unter echt | 6 in allen Wahlen (echt 7 bis 8), wie vorher, schon vor 342 darunter |
| Mitte-links bekommt den Effekt | Mitte 2019a 24 auf 25, 2019b 24 auf 24,5, Awoda 10 auf 9 und 8,5, gleich gerichtet wie rechts |

### Punkt 2, Neuheit der Partei Bennett

Das Doc bindet den Neuheitsbonus (183) an Bekanntheit und Ansehen des Spitzenkandidaten und schließt Abspaltungen ausdrücklich ein. Ein Begriff „neues Gesicht“ steht nicht im Doc. Bennett hat 2019 Bekanntheit 86 und Ansehen 57, sein Bonus ist damit groß.

| Vorschlag | Regel | Messung |
| --- | --- | --- |
| 341 | Abspaltungen bekommen den halben Bonus (KT_AN=neuheit_abspaltung) | v558 und v559 (gegen v550 und v551) |
| 343 | ein Gründer, der schon in einer Partei war, bekommt den halben Bonus (KT_AN=neuheit_gesicht), ein neues Gesicht den vollen | v554 und v555 (gegen v550 und v551) |

Gemessen gegen den neuen Standard, Abschnitt 6. Beide drücken die Partei Bennett bei ihrer ersten Wahl auf 6 Sitze (Standard 8 bis 9, Prüfpunkt im Doc etwa 3 %, echt die Neue Rechte im April 2019 mit 3,2 % unter der Hürde). Eine Bindung des Bonus an neue Gesichter kennt das Doc nicht, 343 wäre eine neue Regel, 341 ebenso. Nach der Auswertung je Startwert hat der Likud mit 341 in 11 von 12 Wahlen etwas mehr Sitze als im Standard (0,3 bis 2,6), mit 343 gemischt, das Band ist bei beiden um 1 bis 3 Werte schlechter. Vorschlag 341, er hilft dem Likud mehr und trifft nur Abspaltungen (Frage FBS).

## Abschnitt Nachtrag 2, Eignung nach dem Doc (344) und Lager bei einer großen Koalition (345)

### Punkt 1 a, Startwerte des Ansehens aus der Eignung

Rechnung. Nach 147 ist die Eignung Bekanntheit mal Rampe des Ansehens mal Anteil der Wähler, für die die Partei in Frage kommt, geteilt im Lager nach dem Quadrat. Die Umfrageanteile stehen also im Verhältnis der Quadrate der Eignung. Den Maßstab gibt die feste Eignung der Antwort „keiner“ (0,1), sie steht für den Rest der Umfrage von 19 %. Anteil der Wähler, für die die Partei in Frage kommt, gemessen an der Startwahl (eignung_start.py).

| Politiker | Umfrage IDI Januar 2015 | Bekanntheit | Kreis der Wähler | Ansehen vorher | Ansehen neu |
| --- | --- | --- | --- | --- | --- |
| Netanyahu | 34,4 % | 100 | 0,81 | 60 | 57 |
| Herzog | 17,7 % | 85 | 0,67 | 45 | 57 |
| Bennett | 10,5 % | 90 | 0,53 | 60 | 55 |
| Livni | 6,3 % | 90 | 0,67 | 45 | 50 |
| Lieberman | 5,3 % | 95 | 0,53 | 50 (Ruhewert 65) | 51 (Ruhewert 65) |
| Kahlon | 4,2 % | 80 | 0,79 | 55 | 47 |
| Lapid | 2,6 % | 95 | 0,69 | 45 (Ruhewert 60) | 46 (Ruhewert 60) |
| Sa'ar | Kanal 10, 13 % neben Netanyahu 23 % | 80 | 0,81 | 55 | 56 |

Quellen. IDI, Presseerklärung 12774 (Januar 2015, jüdische Befragte, „Best Suited to Be PM“), Times of Israel „In poll, Herzog only 1% behind Netanyahu as preferred PM“ (Kanal 10, Januar 2015, mit Sa'ar), zur Prüfung 2017 Jerusalem Post 500284 (Panels für Maariv, Netanyahu 26 %, Lapid 14 %, Gabbay 12 %, Bennett und Kahlon je 8 %, Lieberman 3 %, keiner 19 %) und Jerusalem Post 485079 (März 2017, Netanyahu 26 %, Lapid 15 %, Herzog 6 %, Bennett 5 %, Kahlon 4 %).

Politiker ohne Umfragewert behalten ihre Werte (S). Für sie gibt es keine Zahl, an der sich die Eignung festmachen ließe, und die Rückrechnung über eine geringe Bekanntheit hebt Unbekannte hoch (Marzel mit Bekanntheit 35 käme bei 1 % Umfrage auf 55). Vorschlag als Frage FBQ. Der Wahltag ist neu geeicht (eich_wahltag.py, 3 Runden, Likud 23,87 % gegen echt 23,76 %, UTJ bleibt wie bisher 0,1 darunter), die Ausgangswerte eicht das Spiel beim Laden selbst.

### Punkt 1 b, Verfahren und Ansehen Netanyahus

| Quelle (Lauf 0 / Lauf 3, neuer Stand, Summe bis Ende 2022) | Lauf 0 | Lauf 3 |
| --- | --- | --- |
| Verfahren (Ermittlung −5, Anklage −10, je Fall, wie im Doc) | −30 (zwei Fälle) | −15 (ein Fall) |
| Umfragen in den Ruhewert (Entscheidung H, 0,5 je Sitz, höchstens 3 je Termin) | −4,9 | +11,4 |
| Wahlergebnis gegen Erwartung | +4 | −2 |
| Rückkehr zum Ruhewert und Woche | +16,1 | +12,6 |
| Ansehen Ende 2016 / 2018 / 2020 / 2022 | 48 / 42 / 47 / 42 | 48 / 50 / 56 / 64 |

Die Stöße aus den Verfahren entsprechen dem Doc (Ermittlung −5, Anklage −10, je ein Viertel in den Ruhewert). Über dem Doc liegt nichts. Zwei Dinge treiben den Wert unter das echte Bild. Erstens bekommt Netanyahu in einem Teil der Läufe mehr als einen Fall (v530 und v531 bis 2022, zwei oder drei Ermittlungen in 15 von 72 Läufen, zwei Anklagen in 1, Lauf 0 im neuen Stand mit zwei Fällen), jeder Fall kostet neu. Echt gab es 2016 bis 2019 vier Akten und eine Anklage im November 2019. Zweitens zieht der Verlust des Likud in den Umfragen das Ansehen über Entscheidung H dauerhaft nach unten (Lauf 0 bis Ende 2016 −6). Echt hielten ihn auch nach der Anklage die meisten im rechten Lager für am besten geeignet.

| Vorschlag (Befund, nicht gebaut) | Regel |
| --- | --- |
| ein Fall je Person | Läuft gegen einen Politiker schon ein Verfahren, wird eine neue Ermittlung Teil desselben Falls, ohne neuen Stoß (echt vier Akten, eine Anklage) |
| Verfahren polarisieren | Der Stoß aus einem Verfahren gegen einen Chef wirkt bei den Wählern, für die seine Partei in Frage kommt, nur zur Hälfte (Doc misst das Ansehen bei diesen Wählern, nach dem Vorbild von 230, Regieren polarisiert) |

### Punkt 2, Lager bei einer großen Koalition

Kritik am Wortlaut. „Regiert der Ministerpräsident mit einer Partei, deren Positionen ihm fern stehen (Abstand ab 0,1), führt die stärkste solche Partei das andere Lager“ trifft schon die Koalition von 2015. Abstand zum Likud an der Startwahl Kulanu 0,160, Yisrael Beiteinu 0,163, Shas 0,226, Jüdisches Heim 0,031. Kulanu hätte von 2015 an das Lager gegen Netanyahu geführt (Gegenprobe unten). Nach den Positionen steht Gantz dem Likud so nah wie Kulanu (206), was die beiden trennt, ist, dass Gantz bei der Wahl das andere Lager führte.

Gebaut (345, Standard). Sitzen beide Führenden der letzten Knessetwahl in der Koalition (große Koalition), führt der Führende des anderen Lagers dieses weiter. Die übrigen nach 203 und den Positionen, wer mit beiden regiert, nach den Positionen. Sonst 206 wie bisher. Gilt bei den Wählern, beim Ereignis Listen und in der Regierungsbildung. Dein Wortlaut liegt als Messschalter KT_AN=lager_gk_abstand bereit, 345 ganz aus mit KT_AUS=lager_grosse_koalition.

Gegenproben mit festem Feld (gk_probe.py, Sitze wie 2020, Union an Stelle von Gantz).

| Fall | 206 bisher | 345 neu | Wortlaut |
| --- | --- | --- | --- |
| 2015, Likud mit Kulanu, JH, Shas, UTJ | Likud gegen Union, Kulanu bei Likud | gleich | Kulanu führt das andere Lager |
| große Koalition Likud mit Union, Awoda mit beiden | Yesh Atid führt, Union im Lager des Likud, Kulanu im anderen | Union führt, Yesh Atid und Meretz dort, Kulanu bei Likud | wie neu |
| Likud mit Union, Union führte bei der Wahl nicht | Yesh Atid führt, Union beim Likud | gleich (keine große Koalition nach der Regel) | Union führt |
| Likud mit Yesh Atid, Union führte bei der Wahl | Union führt, Yesh Atid beim Likud | gleich | Yesh Atid führt, Kulanu im anderen Lager |

### Punkt 3, Messung (neuer Standard v550 und v551 gegen v530 und v531)

| Wert | v530 / v531 | v550 / v551 |
| --- | --- | --- |
| Band außerhalb | 14 / 11 | 11 / 10 |
| Absurdes (von 10) | 3 / 2 | 1 / 1 (v550 Netanyahu verlässt den Likud, Lauf 35, 2025, v551 Likud geht auf, Lauf 9, 2025) |
| Startwahl über 72, Block | 10 % 61, 90 % 62, ok | 10 % 60, 90 % 62, ok |
| Startwahl, jede Liste auf einen Sitz | 58 von 72 | 59 von 72 (Anspruch 60) |
| Netanyahu verlässt den Likud | 1 / 1 | 1 / 0 |
| Herausforderungen im Likud (gewonnen) | 28 (15) / 32 (8) | 45 (18) / 42 (8) |
| Chefwechsel je Lauf, alle / Likud | 10,2 und 1,0 / 10,2 und 0,7 | 12,1 und 1,3 / 10,9 und 0,9 |
| Austritte, Wechsel, Abspaltungen je Lauf | 7,1, 5,9, 1,8 / 8,6, 6,7, 2,8 | 8,9, 7,2, 2,1 / 10,1, 8,4, 2,6 |

Likud, Mitte über 72 Läufe, Sitze.

| Wahl | echt | v530 und v531 | v550 und v551 |
| --- | --- | --- | --- |
| 2015 | 30 | 30 | 30 |
| 2019a | 35 | 27,5 | 25 |
| 2019b | 32 | 22,5 | 20 |
| 2020 | 36 | 21 | 22 |
| 2021 | 30 | 20,5 | 24 |
| 2022 | 32 | 21,5 | 23 |
| 2026 | 27 | 21 | 19,5 |

Gegenprobe Beliebtheit (1 d). Mit dem niedrigeren Ansehen Netanyahus (57 statt 60, Sa'ar 56) fordern ihn mehr heraus (45 und 42 statt 28 und 32), gewonnen wird kaum öfter. Austritte und Wechsel steigen leicht. Shas, UTJ und das JH-Lager bleiben wie vorher (UTJ 6 statt 7 bis 8 wie schon vorher).

Chance des Likud im eigenen Lager und Kanal Amt (Zerlegung wie im Nachtrag 1, 16 Läufe vorher, 24 Läufe neu).

| Zeitraum | Chance vorher | Chance neu | Amt zusammen vorher | Amt zusammen neu | davon Chance und Knappheit neu |
| --- | --- | --- | --- | --- | --- |
| 2019 | 0,72 | 0,59 | −1,5 | −3,4 | −1,8 |
| 2020 bis 2021 | 0,73 | 0,56 | −2,5 | −3,9 | −1,7 |
| 2022 | 0,80 | 0,44 | −2,3 | −5,0 | −3,2 |
| 2023 bis 2026 | 0,56 | 0,43 | −4,0 | −5,2 | −2,3 |

Die Eignung ist an der Startwahl jetzt richtig verteilt, danach fällt Netanyahus Ansehen aber durch Verfahren und Umfragen (1 b), und Bennett oder Lieberman ziehen im eigenen Lager bei der Eignung an ihm vorbei (Spuren Lauf 0 2016, Lauf 1 2019, Lauf 3 2016 bis 2019). Die Chance des Likud im eigenen Lager fällt deshalb stärker als vorher. Dafür kostet die Laune weniger (Abschnitt 2 d). Der Hebel für den Likud liegt damit bei 1 b.

Vorschlag „ein Fall je Person“ (346, KT_AN=ein_fall) gemessen mit v552 gegen v550. Ergebnis ohne Wirkung, die Mitte des Likud ist in jeder Wahl gleich (21,4, 19,5, 19,2, 20,6, 21,0, 16,8), Band 11, Absurdes 1. Im neuen Standard kommt ein zweiter Fall fast immer erst, wenn der erste beendet ist (eingestellt oder entschieden), die Regel greift dann nicht. Zwei Anklagen bis 2022 gibt es in 1 von 72 Läufen. v553 habe ich deshalb abgebrochen. 346 empfehle ich nicht für den Standard.

## Fragen an Pascal

| Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- |
| FBP | Wenn der Likud nach einem Einbruch an der Hürde steht, kann er sich einer anderen Partei anschließen. Den Wert, eigenständig zu bleiben, rechnet das Spiel nur aus der Bindung der Wähler (10 plus 40 mal die stärkste Bindung). Mitglieder, Apparat und Geschichte einer großen Partei zählen nicht | Wert der Eigenständigkeit zusätzlich nach der Größe der Partei bei ihrer besten Wahl der letzten 10 Jahre (S), dann geht eine frühere Großpartei nicht in einer anderen auf |
| FBQ | Die Startwerte des Ansehens kommen jetzt für acht Spitzenpolitiker aus echten Umfragen zur Eignung. Alle anderen Politiker haben noch die alten Werte nach Sympathie, für sie gibt es keine Umfrage | eine Regel nach Amt und Bilanz (S), etwa Minister oder früherer Generalstabschef höher, Verfahren vor 2015 niedriger, in einer eigenen Runde mit Startwahl und Gegenproben, nicht nebenbei |
| FBR | Die Verfahren gegen Netanyahu kosten wie im Doc, aber jeder neue Fall kostet neu, und sein Ansehen fällt mit den Umfragen des Likud (Entscheidung H). Echt hielten ihn die Wähler rechts trotz Anklage für am besten geeignet | „Ein Fall je Person“ (346) ist gemessen und wirkt nicht. Vorschlag „Verfahren polarisieren“, der Stoß aus einem Verfahren gegen einen Chef wirkt in der Eignung bei den Wählern seiner Partei nur halb (das Doc misst das Ansehen bei diesen Wählern), als eigener Schritt mit Messung |
| FBS | Eine neue Partei bekommt bei Wählern einen Neuheitsbonus nach Bekanntheit und Ansehen ihres Chefs. Die Partei Bennett holt so bei ihrer ersten Wahl 8 bis 9 Sitze, das Doc erwartet etwa 3 % | 341 in den Standard (Abspaltungen halber Bonus), Partei Bennett dann 6 Sitze, Likud etwas stärker. 343 (nach dem Gesicht) nicht |
| FBT | Wechselt eine Partei ihre Haltung, grollen die Gruppen ihrer Mitglieder. Mit 339 grollt weniger, wer hinter einem treuen Chef steht | 339 in den Standard, er wirkt kaum (Likud und Abspaltungen wie im Standard), folgt aber derselben Treue wie im Streit um die Richtung (334) |
