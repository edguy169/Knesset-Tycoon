# Problemliste v3 (Stand 5. Dezember 2026, Branch fable)

Fortschreibung der Problemliste v2. Neu sind die Verlaufstests v65 bis v71 (je 36 Läufe, Dateien unter uebergabe/berichte/) und die Abschnitte „Neu seit v2" direkt unten. Der Rest ist der Text von v2, in der Übersicht ist der Stand nachgezogen. Ü heißt belegt oder gemessen, S heißt frei gesetzt. Jede Änderung an Regeln steht als Suchen und Ersetzen in uebergabe/doc_aenderungen.md (Punkte 10 bis 15 sind neu).

## Neu seit v2, das Kritische zuerst

| Punkt | Befund |
| --- | --- |
| Likud und Sicherheit hängen zusammen | ohne den Rechtsruck durch gestapelte Strömungen (Punkt 31) liegt der Likud in der Mitte wieder bei 28 statt 32 Sitzen. 2019a und 2020 ist die obere Grenze mit 32,5 und 33 unter dem echten Wert (35 und 36). Die fehlenden Sitze stehen bei Kulanu, das im Spiel bei 9 bis 10 bleibt (echt 4 im April 2019, danach im Likud aufgegangen) |
| arabische Listen | unverändert 15 in der Mitte, 5 der 8 Werte außerhalb. Braucht eine Regel für den Zerfall gemeinsamer Listen, die es nicht gibt |
| Zahl der Wahlen 2019 bis 2022 | Mitte 2 bis 3, echt 5. Seit der Likud stabil ist, sind auch die Regierungen stabil. Die echte Blockade (Parteien, die nicht mit einem angeklagten Regierungschef regieren) hat im Spiel kein Gegenstück |
| Netanyahu wird in 16 bis 20 von 36 Läufen gestürzt | offen, nicht bearbeitet |
| Meretz fehlt in 31 bis 36 von 36 Läufen | offen, seit v2 unverändert |

## Neu seit v2, was geändert wurde und was es brachte

| Nr. | Test | Änderung | Wirkung (36 Läufe) |
| --- | --- | --- | --- |
| 28 | v66 | Laune bei der Wahl 0,015 statt 0,03 (S) | Regieren kostete die Partei des Regierungschefs in der Mitte 6 Sitze je Wahl (Konzept 2 bis 3 Punkte je Legislatur), danach 3. Likud 2019 bis 2021 in der Mitte 26 bis 28 statt 23,5 bis 25 |
| 29 | v67 | Druck aus Washington nimmt nur das auslösende Gesetz zurück (Code gegen Doc) | vorher räumte der Druck wegen des Baubudgets geduldete Außenposten. Allein kaum Wirkung auf die Bänder |
| 30 | v68 | Druck gegen Groll der eigenen Gruppen (S) | Ursache des Likud-Zerfalls. In fast jedem Lauf nahm der Likud ab 2021 auf Druck aus Washington die Todesstrafe zurück, bekam 62,5 Groll bei seinen Kompromisslosen und spaltete sich. In 16 von 19 Läufen mit Likud unter 20 Sitzen 2022 gab es 2021 oder 2022 eine Abspaltung. Danach alle sechs Likud-Werte im Band, Abspaltungen vom Likud in 9 statt 28 von 36 Läufen |
| 30b | v69 | rote Linien als Kosten vor dem Einbringen und beim Abstimmen (S, Doc nennt sie nur bei Beträgen) | nach 30 blieben Tempelberg, Abriegelung und Entzug der Staatsbürgerschaft stehen, Unruhen 12,5 je Lauf. Danach 7, Likud in der Mitte 34, 32,5, 31, 31, 30,5, 25 (echt 35, 32, 36, 30, 32, 27), Kosten des Regierens im Mittel 2,2 Sitze |
| 30c | v70 | Umkehr der Laune für Klientelparteien nur bei Freude (S) | Shas trug den Ärger der Traditionellen voll, der Likud zu einem Viertel. Danach Haredim in allen Wahlen im Band, 5 Werte außerhalb (4 davon arabische Listen) |
| 31 | v71 | Strömungen stapeln sich nicht (S, wie die Stimmung) | Proteste wegen der Sicherheit schoben alle Spannen in zwei Jahren um 25 Punkte nach rechts, die Arbeitspartei rückte nach und verdrängte Yesh Atid. Danach Yesh Atid ohne Sitz 2019a in 2 statt 6, 2022 in 13 statt 21 Läufen, rechts 56 bis 58 statt 59 bis 62. Preis siehe oben, Likud 28 statt 32, 8 Werte außerhalb |

Was nicht funktioniert hat

| Versuch | Ergebnis |
| --- | --- |
| Amtsbonus mal Gewicht des Anteils (v65) | 8 statt 6 Werte außerhalb, zurückgenommen |
| Bindung 1,5 (v64) und Kandidatengewicht 1,6 (v63) | siehe v2, beide verworfen |
| Grenze „Groll würde 80 erreichen" statt der Abwägung unter 30 | nicht gebaut, weil ein einzelnes Gesetz nur 62,5 bringt und erst das nächste Zugeständnis spaltet. Die Grenze hätte das erste Gesetz durchgelassen |

Neue Prüfskripte unter uebergabe/diag/

| Skript | Zweck |
| --- | --- |
| regierkosten.py | Sitze der Partei des Regierungschefs von Wahl zu Wahl aus /tmp/verlauf |
| laune.py, spannung.py | Teile der Laune und der Inneren Spannung eines Milieus |
| spur_partei.py | Wahlabsicht einer Partei Monat für Monat mit ihren Meldungen |
| gruppengroll.py | welche Beschlüsse den Groll der Gruppen einer Fraktion treiben |
| milieu_wahl.py | Stimmen je Milieu für ausgewählte Listen bei jeder Wahl |
| bedrohung.py | Bedrohungen, Spannen auf Sicherheit, Anschlagswellen je Jahr |

Stand der Bänder (v71, 36 Läufe)

| Wahl | rechts | Likud | Haredim | arabisch |
| --- | --- | --- | --- | --- |
| 2019a | 51 bis 60 (56) ok | 18,5 bis 32,5 (35) nein | 13 bis 16,5 (16) ok | 13 bis 17 (10) nein |
| 2019b | 46 bis 60,5 (55) ok | 17 bis 34,5 (32) ok | 13 bis 17 (16) ok | 13 bis 17 (13) ok |
| 2020 | 48,5 bis 61,5 (58) ok | 17,5 bis 33 (36) nein | 13,5 bis 18 (16) ok | 12,5 bis 17,5 (15) ok |
| 2021 | 49 bis 62,5 (52) ok | 16 bis 34 (30) ok | 13,5 bis 18 (16) ok | 12,5 bis 17 (10) nein |
| 2022 | 51 bis 63 (64) nein | 16 bis 35,5 (32) ok | 13 bis 17 (18) nein | 12,5 bis 16 (10) nein |
| 2026 | 51 bis 68 (53) ok | 11,6 bis 36,5 (27) ok | | 12 bis 17 (19) nein |

In Klammern der echte Wert. Ohne Sitz 2022, Yesh Atid 13, Meretz 31, Tkuma 10, Otzma 17 von 36 Läufen (Grenze 9).

## Übersicht

| Nr | Problem | Stand | Vorrang |
| --- | --- | --- | --- |
| 1 | Kulanu zu stark, kein Anschluss an den Likud | offen, Ursache klarer | hoch |
| 2 | Shas bricht ein | gelöst (Shas fehlt in keinem Lauf, 7 bis 9 Sitze) | prüfen |
| 3 | nationalreligiöses Lager zu groß, Otzma zu stark | zum Teil gelöst | mittel |
| 4 | Auflösungen und gescheiterte Bestätigungen | zum großen Teil gelöst | mittel |
| 5 | Yesh Atid verschwindet, Einbruch der Zionistischen Union fehlt | zum Teil gelöst (31), fehlt 2022 noch in 13 von 36 | hoch |
| 6 | Likud zu schwach | zum großen Teil gelöst (28 bis 31), Rest hängt an Kulanu (1) und an 31 | hoch |
| 7 | Tkuma fällt weg | offen | mittel |
| 8 | Haredim leicht zu klein | zum Teil gelöst (30c), Mitte 14 bis 15, echt 16 | mittel |
| 9 | arabische Listen zu stark | eine Ursache behoben, weiter 15 bis 16 Sitze | hoch |
| 10 | Listenverhandlung 2015 (Yachad und Otzma) | nicht bearbeitet | mittel |
| 11 | Stichwahl Jerusalem | nicht bearbeitet | niedrig |
| 12 | keine Rotationsregierungen | 0 bis 2 von 18, schwankt | mittel |
| 13 | Unruhen der Nationalreligiösen | besser (30b, 31), alle Milieus zusammen 5,5 je Lauf | mittel |
| 14 bis 19 | wie in v1 | nicht bearbeitet | niedrig |
| 20 | neu, Chefs werden zu oft gestürzt, der Likud stürzt danach ab | in Arbeit | hoch |
| 21 | neu, absurde gemeinsame Listen (Likud mit UTJ) | gelöst | prüfen |
| 22 | neu, Politiker wechseln zu oft die Partei | offen | hoch |
| 23 | neu, Haushalt über 3 % Defizit in fast jedem Jahr | gelöst | prüfen |
| 24 | neu, Start-Eichung lief ohne die Teilung ähnlicher Parteien | gelöst | erledigt |
| 25 | neu, Mitte-links fehlt nach dem Abklingen des Ausgangswerts | offen | hoch |
| 26 | neu, Meretz scheitert schon 2015 an der Hürde | offen, zwei Varianten verworfen | hoch |
| 27 | neu, der Likud zerfällt auf lange Sicht | gelöst (28 bis 30b), Likud fehlt 2026 in 1 von 36 Läufen | prüfen |

## Was geändert wurde und was es brachte

| Änderung | Messung vorher | Messung nachher |
| --- | --- | --- |
| Verlaufstest misst die Wahlabsicht mit Amtsbonus | Likud 2019a Mitte 25 (echt 35) | Mitte 33 bei gleichem Lauf |
| Empörung nur für neu eintretende verhasste Parteien | arabische Beteiligung Ende 2015 78 % | 58 bis 63 % bis eine Partei wie Otzma neu in die Regierung kommt |
| Wirtschaft in der Mitte auch ohne Kernachse (Code wich vom Doc ab) | ohne Ausgangswert ZU 9,9 %, Fehler Land 103 | ZU 12,0 %, Fehler 65 |
| Neuwahlanreiz aus Sitzen plus Trend der Umfragen | Kulanu bringt vor 2019 in 10 von 18 Läufen ein Auflösungsgesetz ein | in 1 von 18 |
| Belastungen des Haushalts nur, wenn das laufende Defizit unter 3 % bleibt | Defizit 2015 in allen geprüften Läufen 3,0 bis 3,2 %, jeder Partner verliert 20 Punkte | 2,5 bis 2,8 %, erste Neuwahl in 5 von 18 Läufen erst zum regulären Termin 2019 |
| Ausgangswert durchgehend je Partei | Otzma bekam auf einer neu aufgestellten Liste den vollen Wert der Liste, 65 % der Nationalreligiösen nach einem Jahr | Otzma 2019a im Mittel 3,4 statt 6,9 Sitze |
| Kandidatengewicht 1,0 statt 2,3 (S) | ohne Ausgangswert mit Amtsbonus Fehler 97, Likud 31,9 % | Fehler 45, Likud 28,3 % |
| Vorauswahl gegen jede Partei einer gemeinsamen Liste (Code wich vom Doc ab) | Likud mit UTJ verliert zusammen 1,5 Punkte | verliert 7 Punkte, die Verhandlung rechnet damit |
| Start-Eichung am Ende des Moduls und mit Toleranz | Starttests test_wahl_2015 und test_listen_frei rot (auch auf main) | grün |
| Wahlbilanz des Chefs und Politikerwert durch 5 bei der Chefwahl (S) | Netanyahu vor 2019 in 4 bis 5 von 18 Läufen gestürzt, bis 2026 in 12 bis 15 | vor 2019 in 2, bis 2026 weiter in 10 von 18, jetzt aber fast nur nach schweren Wahlniederlagen |
| Groll gegen die eigene Partei aus ihren Entscheidungen halb (S) | Likud ohne Sitz 2026 in 5 bis 7 von 18 Läufen | in 1 bis 5 von 18, Parteiwechsel je Lauf 42 bis 157 statt 68 bis 132 (kaum weniger) |
| Verdruss dämpft die Empörung | arabische Listen Mitte 16, untere Grenze 14 | Mitte 15, untere Grenze 12 bis 13 |
| Aufzählung der Minderheitsregierungen auf die 8 größten Partner begrenzt | ein Lauf mit 14 Fraktionen hing über 15 Minuten | 36 Läufe in 16,5 Minuten |

## 1 Kulanu

Wissen. Kulanu liegt geometrisch besser zu Peripherie und Traditionellen als der Likud (Sicherheit 30 gegen 65, die Pragmatischen stehen bei 7 bis 20). Der Likud hält sich dort nur über Bindung, Kandidat und Amtsbonus. Fällt der Kandidat weg, übernimmt Kulanu das Milieu. Im Spiel wächst Kulanu von 10 auf 12 bis 13 Sitze und bleibt dort (echt 4 im April 2019).

Gelernt. Der Neuwahlanreiz war der Grund für Kulanus ständige Auflösungen, nicht Kulanus Stärke selbst. Kulanu ist außerdem das Sammelbecken für Wechsler aus dem Likud (18 von 30 Wechseln in einem Lauf gingen zu Kulanu, siehe 22).

Offen. Warum Kulanu echt von 10 auf 4 fiel, erklärt das Modell nicht. Kandidat ist eine stärkere Bindung der Stammwähler an den Likud (Bindung 1,5 statt 0,9 wie im Vorschlag an Pascal), das ist noch nicht im Verlauf getestet.

## 3 Nationalreligiöses Lager

Wissen. In Stimmen ist das Lager im Spiel 2019 nicht weit von der Wirklichkeit. Echt holten Union der rechten Parteien, Neue Rechte und Zehut im April 2019 zusammen 9,6 % der Stimmen, aber nur 5 Sitze, weil zwei Listen an der Hürde scheiterten. Im Spiel treten sie fast immer als eine große Liste an (12 bis 16 Sitze).

Gelernt. Der größte Fehler war die Buchführung des Ausgangswerts, nicht das Modell. Seit er je Partei gilt, liegt Otzma bei 3 bis 5 Sitzen. Mit dem kleineren Kandidatengewicht wächst dafür Tkuma (2022 im Mittel 5 bis 10), das muss beobachtet werden.

## 4 Auflösungen

Wissen. Drei Ursachen, zwei sind behoben (Neuwahlanreiz aus der Umfrage, Defizit über 3 %). Die dritte ist der Zerfall durch Personal (Stürze, Nachverhandlungen nach Chefwechsel).

Stand v56. Wahlen 2015 bis 2026 in der Mitte 8 (echt 7), 2016 bis 2018 in der Mitte 1 (echt 0, im Band), 2019 bis 2022 in der Mitte 2 bis 3 (echt 5, nicht im Band). Die echte Häufung 2019 bis 2021 kam aus dem Patt zwischen den Blöcken, das gibt es im Spiel selten, weil die Mitte nach dem Abklingen des Ausgangswerts zu schwach ist (siehe 25).

## 6 Likud

Wissen. Ohne Störung beim Personal liegt der Likud im April 2019 bei 28 bis 35 Sitzen (11 von 18 Läufen in v56, echt 35). In den übrigen Läufen ist der Chef gestürzt oder gestorben, dann liegt er bei 5 bis 20.

Gelernt. Der Likud ist nicht im Wählermodell zu schwach, sondern in der Politikerschicht zu zerbrechlich.

## 9 Arabische Listen

Wissen. Die Größe des Milieus passt (2020 echt 12,7 % der Stimmen bei 65 % Beteiligung, im Spiel 12,9 % bei 69 %). Zu hoch ist die Beteiligung. Sie steigt, sobald eine Partei wie Otzma neu in die Regierung kommt (Empörung 60 bis 90), und das passiert im Spiel früher und öfter als echt. Der Verdruss wirkt (bis 60), wird aber von der Empörung überdeckt.

Offen. Echt fiel die Beteiligung 2019a, 2021 und 2022 nach der Spaltung der Vereinten Liste. Im Spiel bleibt die Liste fast immer zusammen.

## 20 Chefs werden zu oft gestürzt (neu)

Wissen. Bei der Abstimmung zählte der Politikerwert durch 10, Netanyahu 41 gegen Ya'alon 36, dazu ±5 Zufall je Gruppe und der halbe Groll der Gruppen gegen die Partei. Eine Regierungspartei sammelt Groll in ihren kompromisslosen Gruppen, ihr Chef verliert dort jede Abstimmung. Nach der ersten Wahl im Spiel gab es außerdem keine Schonfrist, weil der Vergleich mit 2013 fehlte.

Geändert. Bezug für die erste Wahl sind die Sitze vom Januar 2015. Die Wahlbilanz zählt bei einer Herausforderung für den Chef (1 Punkt je Sitz, höchstens 15, S). Politikerwert durch 5 statt durch 10 (S).

## 21 Gemeinsame Listen (neu)

Wissen. Der Likud trat in mehreren Läufen mit UTJ, Yachad oder Tkuma an. Das Wählermodell bestrafte das kaum, die Regel aus dem Doc (Vorauswahl gegen jede Partei auf der Liste) fehlte im Code. Der Spitzenkandidat einer neuen Liste war außerdem die Partei mit dem höchsten Ausgangswert statt der stärksten.

## 22 Parteiwechsel (neu)

Wissen. 70 bis 130 Wechsel je Lauf in 12 Jahren. Der Groll kommt vor allem aus Gesetzen der eigenen Partei gegen die eigene Position (in einem Lauf beim Likud 2600 von 4800 Punkten in vier Jahren), dann aus übergangenen Ämtern. Eine Regierungspartei beschließt viel und verliert deshalb laufend Leute, auch Minister (Ya'alon mit Groll 99 als Verteidigungsminister).

Offen. Noch keine Änderung. Vorschlag in Arbeit, Gesetze der eigenen Regierung sollen Amtsträger weniger verärgern als einfache Abgeordnete.

## 25 Mitte-links nach dem Abklingen des Ausgangswerts (neu)

Wissen. Echt hielt das Lager aus Awoda, Yesh Atid, Meretz und ihren Nachfolgern von 2015 bis 2022 immer 31 bis 34 % der Stimmen. Das Modell erklärt ohne Ausgangswert und mit Amtsbonus 26,5 % (ZU 15, Yesh Atid 9, Meretz 2,2), der Likud liegt 3 bis 4 Punkte zu hoch, Yisrael Beiteinu 2. Im Spiel fehlen der Mitte 2019 etwa 8 Sitze.

Offen. Der fehlende Teil sitzt bei den Pragmatischen der Traditionellen, der Peripherie und der Russischsprachigen (mit Ausgangswert wählen dort 25 bis 32 % die Zionistische Union, ohne 7 bis 11 %).

## Allgemeine Lehren (zu v1 dazu)

- Erst prüfen, ob der Test das Richtige misst. Zwei der größten „Probleme“ waren Messfehler oder Buchführung (Umfrage gegen Wahl, Ausgangswert an der Liste).
- Was beim Start geeicht ist, darf danach nicht noch einmal ausgelöst werden. Die Beteiligung 2015 enthält die Regierung von 2015, das Defizit 2015 die Gesetze von 2015.
- Parteien müssen mit denselben Regeln rechnen wie die Wähler (Umfrage und Wahl, gemeinsame Listen). Rechnen sie anders, treffen sie reihenweise Entscheidungen, die ihnen schaden.
- Mit KT_AUS und den Gegenproben (uebergabe/diag/gegenprobe.py) lässt sich im laufenden Spiel ein Teil abschalten. Das zeigt schneller als jede Zerlegung, woran eine Partei hängt.
- Während ein Verlaufstest läuft, keine anderen Skripte starten, sonst dauert er doppelt so lang.

## Werkzeuge (neu)

| Werkzeug | Zweck |
| --- | --- |
| uebergabe/diag/null_bild.py | Bild 2015 je Milieu und Anteil mit und ohne Ausgangswert |
| uebergabe/diag/zerlege.py | Teile des Nutzens je Gruppe und Partei im Startbild |
| uebergabe/diag/varianten.py, gitter.py, gitter2.py | Varianten und Gitter im Bild ohne Ausgangswert, mit Amtsbonus |
| uebergabe/diag/spur2.py | Spur eines Laufs (Anteile, Milieus, Empörung, Verdruss, Beteiligung, Chronik) |
| uebergabe/diag/anreiz.py | Neuwahlanreiz je Fraktion im Lauf |
| uebergabe/diag/zufrieden.py | Zufriedenheit der Koalitionspartner mit den Meldungen der Woche |
| uebergabe/diag/chefs.py, groll.py | Beliebtheit der Chefs, Quellen des Grolls |
| uebergabe/diag/gegenprobe.py | Teile des Modells im laufenden Spiel abschalten |

## Stand der Bänder im letzten Test (v62, 36 Läufe, Kandidatengewicht 1,0)

| Größe | im Band | nicht im Band |
| --- | --- | --- |
| Lager rechts | alle 7 Wahlen | |
| Likud | 2015, 2019b, 2021, 2022, 2026 | 2019a (obere Grenze 32,5 bei echt 35), 2020 (33 bei echt 36) |
| Haredim | alle 6 Wahlen | |
| arabische Listen | 2015, 2019b, 2020 | 2019a, 2021, 2022 (untere Grenze 12 bis 13 bei echt 10), 2026 (obere Grenze 16,5 bei echt 19) |
| Wahlen 2016 bis 2018 und 2015 bis 2026 | ja | |
| Wahlen 2019 bis 2022 | | Mitte 2, obere Grenze 4 bei echt 5 |
| Rotation | | 2 von 36 |
| Mittepartei über 30 Sitze | | 1 von 36 |
| Parteien ohne Sitz | Likud bis 2022, Awoda, Shas, UTJ, Yisrael Beiteinu, Hadash und Ra'am bis 2022 | Yesh Atid (2019a 15, 2022 24, 2026 31 von 36), Meretz (fast immer), Tkuma und Otzma ab 2022, Likud 2026 (9 von 36) |

Vergleich mit Kandidatengewicht 1,6 (v63, 36 Läufe). 8 statt 6 Werte außerhalb, Likud 2026 in der Mitte 8,7 statt 20. Das Gewicht bleibt bei 1,0.

## 26 Meretz scheitert 2015 (neu)

Wissen. Bei der Wahl 2015 im Spiel kommt Meretz nur in 4 von 18 Läufen in die Knesset (echt 5 Sitze, Ziel im Doc 85 %). In den Wochen vor der Wahl fällt Meretz von 3,9 auf 2,4 bis 3,2 %. Zwei Dinge wirken zusammen. Der Abzug an der Hürde (0,4 mal Chance zu scheitern) steht im Nutzen und wird bei Prinzipientreuen mit der Streuung 2,5 und bei Kompromisslosen mit 3 verstärkt. Und die Zionistische Union zieht im Rennen um das Amt, ihre Chance liegt in den Umfragen des Spiels bei 0,31 bis 0,38 statt 0,28 wie in der Eichung. Die Kompromisslosen des säkularen Zentrums können Meretz außerdem nicht wählen, weil Meretz bei Wirtschaft (−55) für sie jenseits der Schmerzgrenze liegt.

Probiert. Abzug durch die Streuung geteilt (Meretz drin in 7 von 18, Yachad aber in 10 von 18 statt 1). Dazu die Eichung mit dem Abzug (Meretz 8 von 18, Yachad 15 von 18). Beides verworfen, weil Yachad dann zu oft hineinkommt und die Bänder schlechter wurden (v59).

Gelernt. Eine Liste nahe der Hürde ist im Spiel fast immer ganz drin oder ganz draußen. Einmal draußen, kommt Meretz nie zurück (Sichtbarkeit, Abzug, Geld).

## 27 Der Likud zerfällt auf lange Sicht (neu)

Wissen. Bis etwa 2021 holt der Likud in den Wahlen des Spiels meist 26 bis 41 Sitze. Danach bricht er in einzelnen Läufen plötzlich ein (38 auf 19 auf 5), 2026 fehlt er in 9 von 36 Läufen. Der Ablauf ist immer ähnlich. Schwere Niederlage oder Tod des Chefs, Sturz, Austritte bekannter Politiker (oft zu Kulanu oder zum Jüdischen Heim), der neue Chef hat wenig Bekanntheit, Kulanu übernimmt Peripherie und Traditionelle, der Likud fällt an die Hürde und schließt sich Kulanu an.

Offen. Die Bindung der Stammwähler hält das nicht auf (0,45 bis 0,9 im Nutzen). Zu prüfen sind eine stärkere Bindung (1,5), ob ein Anschluss der größeren an die kleinere Partei erlaubt sein soll, und warum Netanyahu selbst die Partei wechselt.

## Bindung 1,5 im Verlauf (v64, 36 Läufe), verworfen

| Größe | Bindung 0,9 (v62) | Bindung 1,5 (v64) |
| --- | --- | --- |
| Likud Mitte 2019a, 2019b, 2020, 2021, 2022 | 23,5 / 25 / 23,5 / 23,5 / 17 | 30 / 31 / 26,5 / 31 / 25 (echt 35 / 32 / 36 / 30 / 32) |
| Werte außerhalb des Bands | 6 | 5 |
| Shas ohne Sitz 2022 und 2026 | 0 und 0 | 6 und 15 von 36 |
| UTJ Sitze 2026 | 8,7 | 11,8 |
| Yesh Atid ohne Sitz 2022 | 24 | 33 von 36 |
| Awoda Sitze 2022 | 20 | 23 |

Gelernt. Die stärkere Bindung hält den Likud bis 2022 nah am echten Wert, lässt aber Shas bei den Ultraorthodoxen gegen UTJ verschwinden und Yesh Atid noch schneller. Sie hilft der jeweils stärksten Partei eines Milieus und schadet der zweiten. Der Vorschlag aus v1 (1,5 testen) trägt so nicht. Denkbar ist eine Bindung, die nur die Stammwähler (prinzipientreu, kompromisslos) stärker hält, das ist nicht getestet. Der Wert bleibt bei 0,9.

## Nachtrag zu v3, arabische Listen und Kulanu, woran es in echt lag (v72 und v73)

| Frage | In echt | Im Spiel | Stand |
| --- | --- | --- | --- |
| Vereinte Liste, April 2019 (10 Sitze) | Streit um die Plätze (Ta'al wollte nach seinen Umfragen mehr), zwei Listen, Beteiligung 49 % statt 63,5 % | die Liste hält in 34 von 36 Läufen, weil die Rechnung des Bündnisses (Hürde zählt doppelt) immer aufgeht. Verdruss nur 26 bis 29 statt 51 | offen |
| Vereinte Liste, 2021 (10 Sitze) | Ra'am wollte mit der Regierung arbeiten und frei gegen LGBT-Gesetze stimmen, die anderen lehnten ab | die Regel „will in eine Koalition, die der Partner blockiert" gibt es, sie verlangt aber einen Beziehungswert von mindestens 0 zwischen Ra'am und der Partei des Regierungschefs, den es nie gibt | offen |
| Beteiligung der arabischen Bürger | Verdruss, wenn die Listen zu keinem Lager gehören, Empörung erst mit Aussicht auf Wirkung | Empörung 65 bis 86 überdeckte den Verdruss, Beteiligung 65 bis 69 % | gelöst (17), jetzt 48 bis 55 % |
| alle anderen Milieus | Wähler der Opposition blieben an der Urne | Verdruss bis 82, Summe der Stimmen wuchs nicht, der arabische Anteil stieg dadurch | gelöst (18) |
| Kulanu 2019 (4 Sitze) | Wirtschaft war kein Thema der Wahl, die Wohnpreise waren gestoppt. Die Wähler gingen zur Hälfte zu Blau-Weiß, also zu einem neuen großen Herausforderer | einen Herausforderer gibt es (Arbeitspartei mit 21 bis 26 Sitzen), aber keine neue Liste um Gantz. Gantz wurde geworben statt zu gründen | zum Teil (16), Gantz gründet in 8 von 36 Läufen, seine Listen holen 4 bis 13 Sitze, Kulanu bleibt bei 8 bis 9 |

Mein Vorschlag aus v3, den Ärger über eine schlechte Kennzahl dem Minister des Ressorts zu geben, ist damit vom Tisch. Die Wohnpreise waren 2019 nicht der Grund.

Messung. Der Verlaufstest misst die Wahlabsicht an den echten Wahltagen, auch wenn im Lauf gerade keine Wahl ist. Bei den tatsächlichen Wahlen der Läufe (Skript uebergabe/diag/wahlen_echt.py, v73) liegen die arabischen Listen 2019 bis 2022 bei 12 bis 16 Sitzen (Mitte 14), der Likud allein 2019 bis 2021 in der Mitte bei 31 bis 32, 2022 bei 25,5, Kulanu bei 8 bis 9, eine Liste mit Yesh Atid ab 2021 in der Mitte bei 0.

Stand v73, 9 Werte außerhalb (arabisch 5, Likud 2019a und 2020 obere Grenze 34 und 33, rechts 2021 und 2022).

## Nachtrag 2 zu v3 (v74 bis v76)

| Test | Änderung | Wirkung |
| --- | --- | --- |
| v74 | Tibi Ansehen 65. Dazu Trennung einer Klientelpartei ab Beziehungswert −25 | die Trennung feuert zur falschen Zeit und ohne Folgen, zurückgenommen (Ra'am allein 2,4 %, unter der Hürde) |
| v75 | Wahlbilanz bei der Herausforderung nur als Bonus | Netanyahu in 6 statt 13 bis 19 von 36 Läufen gestürzt |
| v76 | Abzug an der Hürde erst ab überwiegender Gefahr | Meretz 2015 in 24 von 36 Läufen drin, Yachad in 12, Likud 2015 bei 28, Meretz 2019 trotzdem weg. Zurückgenommen |

Gelernt zu Meretz. Die Hürde ist nicht die Ursache. Ohne Ausgangswert gibt das Modell Meretz 2,8 %, und der Ausgangswert halbiert sich je Wahl. Auch eine andere Position bei Wirtschaft (−40 oder −25 statt −55) ändert daran nichts (2,7 %).

Stand v75, 9 Werte außerhalb (arabisch 4, Likud obere Grenze 2019a und 2020, Haredim obere Grenze 2019a, 2021 und 2022).

## Nachtrag 3 zu v3 (v77 bis v79)

| Test | Änderung | Wirkung |
| --- | --- | --- |
| v77 | Anklage gegen den Chef des Verhandlers senkt den Regierungswillen fremder Lager um 30 | fast keine, Anklage gegen Netanyahu gibt es nur in etwa einem Viertel der Läufe. Wahlen 2019 bis 2022 weiter Mitte 3 |
| v78 | Ansehen von sechs Politikern, Eichung mit Abzug an der Hürde (Chance aus Umfragen) | Meretz 2015 in 19, Yachad in 18 von 36 Läufen. Die Umfragen schaukeln sich an der Hürde auf |
| v79 | Ziel der Eichung ist das echte Ergebnis, bis zur ersten Wahl gilt die Chance aus der Eichung | Meretz in 20, Yachad in 8 von 36, das echte Ergebnis ist mit 16 von 36 das häufigste. Starttests grün |

Gelernt

- Das Ziel der Eichung im Spiel war nicht das echte Ergebnis. Es wurde im Spiel neu gerechnet, ohne Sichtbarkeit, und lag für Meretz bei 4,34 statt 3,99 % und für Yachad bei 3,62 statt 3,02 %. Dass Yachad trotzdem draußen blieb, lag nur am Abzug an der Hürde, der auch Meretz hinauswarf.
- Der Abzug an der Hürde nach Umfragen macht aus jeder Liste zwischen 2,7 und 4 % einen Münzwurf. Eine Liste, die in den Umfragen über die Hürde rutscht, verliert den Abzug und steigt weiter, und umgekehrt.
- Meretz schwankt im Spiel bis zur Wahl 2015 zwischen 3,4 und 4,3 %, auch ohne Zufall am Wahltag. Das kommt aus dem Rennen um das Amt, die Zionistische Union zieht bei guten Umfragen Wähler von Meretz ab.
- Parteien verschwinden im Spiel fast nie, sie gehen in anderen auf. Der Test zählt das jetzt getrennt. Bis 2022 ist Meretz in 33 von 36 Läufen aufgegangen (13 Verzicht gegen eine Zusage der Arbeitspartei, 12 Anschluss an Hatnua, 7 an die Arbeitspartei), Yesh Atid in 14, Otzma in 16, Tkuma in 11. Wirklich ohne Sitz und ohne Nachfolger sind 2022 Otzma in 4, Yesh Atid in 2, Meretz in 1 Lauf.
- 2015 bildet in 9 von 36 Läufen die Zionistische Union allein eine Minderheitsregierung. Das passiert, wenn Likud, Kulanu, Jüdisches Heim, Shas und UTJ zusammen unter 61 Sitzen bleiben. Yisrael Beiteinu fällt aus, weil Liebermans Groll gegen Netanyahu zum Start bei 64 liegt (in echt trat er im Mai 2015 auch nicht ein).

Stand v79, 8 Werte außerhalb (arabisch 4, Likud 2015 und 2019a, Haredim 2019b und 2022).

## Nachtrag 4 zu v3 (v80)

Eigener Fehler aus v72, behoben. Die neue Funktion für „wer selbst gründen kann" hieß wie eine vorhandene und ersetzte sie. Seit v72 trat deshalb kein Parteimitglied mehr aus, weil es gründen könnte (nach verlorener Herausforderung und beim Austritt aus Groll). Die Tests v72 bis v79 sind an dieser Stelle verfälscht. v80 ist der erste saubere Test mit allen Änderungen.

Stand v80, 6 Werte außerhalb (arabisch 2019a, 2021, 2022, 2026, Likud 2015, Haredim 2019b). Likud 2019a bis 2026 im Band, Mitte 30, 30, 30, 28,5, 30, 23,5. Netanyahu in 8 von 36 Läufen gestürzt. Alle elf Einzeltests grün (gelaufen nach v79).

Geprüft und so gelassen

| Punkt | Befund |
| --- | --- |
| arabische Parteien einzeln | Hadash 3,9, Balad 2,8, Ra'am 2,4, Ta'al 1,6 %. Hadash mit Ta'al 51 %, Ra'am mit Balad 49 % der arabischen Stimmen, echt im April 2019 57 zu 43. Passt. Ra'am wuchs in echt erst 2021 mit dem neuen Kurs unter Abbas auf 3,8 % |
| Zufall bei der Wahl 2015 | Likud in 22 von 36 Läufen bei 28 bis 32 Sitzen (Doc 2 von 3), Yachad in 8 von 36 drin (Doc 35 %), Meretz in 20 von 36 (Doc 85 %). Meretz schwankt schon vor dem Wahltag zwischen 3,4 und 4,3 % |
| Meretz und Hatnua | eine gemeinsame Liste Hatnua mit Meretz holt 4 bis 8 Sitze. In echt gab es sie nicht, als Bündnis zweier kleiner linker Parteien ist sie denkbar (2019 traten Meretz, Barak und Shaffir gemeinsam an). Bleibt so, der Anschluss von Meretz an Hatnua als Partei wirkt weniger glaubhaft |

## Nachtrag 5 zu v3, geprüft ohne Änderung (Stand v80)

| Punkt | Befund | Einordnung nach dem Maßstab vom 5. Dezember |
| --- | --- | --- |
| Likud 2015 im Test bei 28 | der Test misst am 17. März, einen Tag nach der Wahl, die Wahlabsicht neu. Bei der Wahl selbst holt der Likud im Mittel 29,3 Sitze (Mitte 29, 22 von 36 Läufen bei 28 bis 32). Ohne Zufall am Wahltag liegt er im Mittel genau auf dem Eichziel (23,7 % gegen 23,76 %) | Start stimmt, die Zeile im Test misst nicht die Wahl |
| Zionistische Union regiert 2015 allein | 9 von 36 Läufen. Nach dem Doc zulässig (Minderheitsregierung, wenn kein Kandidat eine Mehrheit hat, bei der alle ja sagen). Der Likud hat dann keine Option, weil er mit vier Partnern unter 61 bleibt und Lieberman (Groll 64) weder eintritt noch toleriert. Die Zionistische Union nimmt die Variante, in der alle anderen nur tolerieren | dass Herzog dann regiert, ist denkbar. Dass er es mit 22 bis 28 Sitzen allein tut, statt die Tolerierer ins Kabinett zu holen, ist es nicht. Vorschlag an Pascal |
| Haredim Mitte 14 statt 16 | Yachad bleibt in 33 von 36 Läufen bestehen und sitzt 2019 in etwa 30 Läufen in der Knesset, allein oder auf Listen mit Jüdischem Heim, Tkuma und Otzma. Seine rund 3 % ultraorthodoxe Wähler fehlen Shas. In echt verschwand Yachad nach 2015 und die Wähler kehrten zurück | Abweichung mit Ursache. Ein Yachad, das 2019 mit den Nationalreligiösen antritt, ist denkbar (2019 wurde darüber verhandelt, das ist aus dem Gedächtnis und nicht nachgeschlagen) |
| arabische Listen 2026 bei 12,5 statt 19 | das Doc rechnet für 2026 mit Empörung 70 und Verdruss 14 nach vier Jahren ohne Wahl. Im Spiel gibt es nach 2022 zwei bis vier weitere Wahlen, jede bringt den arabischen Wählern neuen Verdruss (Bilanz), er bleibt bei 40 bis 66 und löscht die Empörung | Abweichung mit Ursache (mehr Wahlen nach 2022). Der echte Wert 19 kommt aber in keinem Lauf vor, höchstens 15 bis 17 |

## Nachtrag 6 zu v3, Folgeauftrag vom 5. Dezember (v81)

Teil B

| Punkt | Befund | Stand |
| --- | --- | --- |
| Zionistische Union 2015 allein | toleriert vom Likud und von Kulanu, nicht von der Vereinten Liste (Skript uebergabe/diag/minderheit.py). Der Likud als Kandidat ließ die Regierung des anderen Kandidaten durch | gelöst, Kandidaten tolerieren nicht (Doc-Änderung 24) |
| Meretz Start | 2015 drin in 20 von 36 Läufen. Mit der neuen Schätzung bleibt Meretz bis 2022 in 12 statt 3 Läufen eigenständig | besser, Start nicht sicherer |
| Häufigkeit von Ermittlungen | gegen Netanyahu wird in 10 von 12 geprüften Läufen bis 2022 ermittelt, immer in der ersten Januarwoche (Weg über die gefundene Großspende), Anklage in 3 von 12. Ermittlungen sind also häufig, Anklagen kommen spät, weil eine Ermittlung 1 bis 3 Jahre dauert und nur die Hälfte zur Anklage führt | keine Änderung, kein Sonderweg |
| Chance aus dem echten Ergebnis | durch echte Umfragen vom Februar 2015 ersetzt (Doc-Änderung 26) | erledigt |
| Netanyahu gestürzt | v75 und v77 je 6, v80 8, v81 10 von 36 (v78 und v79 mit 12 und 11 waren durch den Namenskonflikt verfälscht). Der Anstieg von 6 auf 8 bis 10 kommt vermutlich vom Start. Seit Meretz öfter einzieht, liegt der Likud 2015 bei 29 statt 30 bis 31 Sitzen und hat seltener den Bonus aus der Wahlbilanz. Nicht einzeln nachgemessen | offen |

Teil A, Stand v81

| Prüfung | Ergebnis |
| --- | --- |
| Mittepartei über 30 Sitze 2019 bis 2020 | 2 von 36 (vorher 0) |
| Wahlen 2019 bis 2022 | Mitte 2, unverändert |
| große Listen rechts | es gibt sie, bis 45 Sitze (Likud mit Jüdischem Heim, Tkuma, Otzma und Yachad). Listen des Likud mit Otzma und Yachad gab es schon vor der Änderung, ob sie häufiger geworden sind, ist nicht gemessen |
| häufigste Listen 2019 bis 2022 (83 Wahlen) | Hadash mit Ra'am und Ta'al 13, Awoda mit Hatnua und Meretz 12, Kulanu mit Yesh Atid 11, Awoda mit Meretz 10, Likud mit Otzma und Yachad 6 |
| Partei scheitert allein an der Hürde, obwohl eine Liste möglich war | nicht ausgewertet |
| Bänder | 7 Werte außerhalb (arabisch 4, Likud 2015, 2019a, 2020). Der Likud liegt im Test tiefer, Mitte 27,6, 27,1, 27, 25,2, 24,2. Der Test zählt den Likud auf einer gemeinsamen Liste nur zu 70 % |
| Listentest 2015 | Awoda mit Hatnua und Meretz jetzt in 53 % der Fälle, nur Awoda mit Hatnua in 47 % (vorher 39 zu 59). Prüfung im Test angepasst (mindestens ein Drittel) |

Warum große Listen der Mitte trotzdem selten bleiben (Lauf 0, Ereignis Listen vom 19. November 2018, Skript uebergabe/diag/listen_mitte.py)

| Schritt | Befund |
| --- | --- |
| Umfrage | Likud 20,1 %, Awoda 14,3, Kulanu 10,2, Yesh Atid 10,0, Hatnua 4,1 |
| Auslöser | Platz 1 greift für Awoda mit Yesh Atid (22,6 %), mit Yesh Atid und Hatnua (28,6 %) und mit Yesh Atid und Kulanu (30,7 %) |
| Summe mit allen Teilen | Awoda 85, Hatnua 33, Yesh Atid 15, alle im Plus |
| Summe, wie verhandelt wird (Nähe, Lager und Inhalte zählen nur als Kosten) | Awoda 56, Hatnua −2, Yesh Atid −20 |
| woran es scheitert | Lapid ist Egoist, die abgegebene Spitze kostet ihn 60 (20 mal 3). Ein Gegenangebot (Rotation, Plätze) gibt es nur von −15 bis 0, er steht bei −20 und sagt nein. Hatnua steht als Mitglied der alten Liste knapp unter 0, deshalb macht die Zionistische Union in Runde 2 kein Angebot mehr |
| Kulanu | −63 mit Awoda, Kahlon sitzt in der Regierung des Likud |

Yesh Atid fehlen in dieser Lage 5 Punkte bis zum Fenster für das Gegenangebot, in dem Lapid die Rotation bekäme wie 2019 von Gantz. Wie viel die neue Schätzung dazu beiträgt, ist nicht einzeln gemessen.


## Nachtrag 7 zu v3, Folgeauftrag Teil 1 bis 4 (v82 bis v84)

| Punkt | Ergebnis | Stand |
| --- | --- | --- |
| Auslöser Platz 1 berichtigt | feuert in 87 Wahlen 2019 bis 2022 bei keiner Liste (v83, Auslöser je Liste mitgeschrieben) | erledigt, aber wirkungslos. Offen, ob er so gemeint ist |
| Rechte Großlisten | nicht verschwunden. Likud auf einer Liste in 32 von 87 Wahlen (v75 8 von 91), mit Otzma oder Yachad 10 (v75 3). Auslöser beim Likud immer Nähe, nur wenn er in der eigenen Umfrage nicht Erster ist. Ursache ist die Schätzung der Sitze aus Teil A (Zulauf zur großen Liste) | offen, Vorrang 1 |
| Listentest 2015 | wieder streng, grün (Awoda+Hatnua 300 von 300). Meretz geht nicht mehr mit | erledigt |
| Gegenangebot allgemein | gebaut (Doc-Änderung 27) | erledigt |
| Allein an der Hürde gescheitert | 0,3 je Wahl bis 2022, in echt 1,2 je Wahl. Kein Fehler, eher zu selten. Parteien unterschätzen ihr Risiko zwar (0,8 gegen gemessen 1,2 bis 1,6 Punkte), die Korrektur auf 1,4 hat die Bänder verschlechtert (Doc-Änderung 28) | geprüft, ohne Änderung |
| Netanyahu gestürzt | 9 von 36. Nicht am Start, gestürzt in 3 von 20 Läufen mit Likud bis 29 Sitzen 2015 und in 6 von 16 mit 30 und mehr. 5 der 9 Stürze 2024 und 2025, bis 2022 nur 4 (v75 5) | Vermutung widerlegt, Ursache je Sturz offen |

Messfehler der neuen Zählung. Von 158 als gescheitert gezählten Listen hatten 15 doch Sitze (Anteil der sonstigen Parteien grob abgezogen), die Zählung liegt etwa 10 % zu hoch.


## Nachtrag 8 zu v3, Folgeauftrag Umfragen und Unsicherheit (v85 bis v87)

| Punkt | Ergebnis | Stand |
| --- | --- | --- |
| 3 Institute je Termin | gebaut (Doc-Änderung 29). Die Bewegung kleiner Parteien zwischen Ereignis Listen und Wahl ist dadurch nicht kleiner geworden (Streuung 1,1 bis 1,65 Punkte vorher wie nachher) | erledigt, Vermutung Rückkopplung nicht bestätigt |
| Umgehung bis zur ersten Wahl | entfernt. Startwahl 2015, Yachad zieht in 0 von 36 ein, Meretz in 17 von 36 | hält knapp, Entscheidung offen |
| Unsicherheit der Parteien | zwei Teile, Messfehler und Bewegung 1,3 (Doc-Änderung 30). Gerechnete und eingetretene Chance zu scheitern stimmen überein (39 zu 39, 19 zu 19, 6 zu 6 %) | erledigt |
| Abfluss in der Hochrechnung | steckt schon drin, die Hochrechnung ist eher zu vorsichtig (Ergebnis 0,3 bis 1,0 Punkte darüber) | Vorschlag offen |
| Warum so wenige Parteien knapp über der Hürde stehen | Bei der ersten Wahl 2019 treten im Mittel 7,5 Parteien allein an, davon 0,46 mit 3,25 bis 5 % und 1,85 mit 5 bis 6,5 %. Neue Parteien, die allein antreten, gibt es außer Zehut in 0 von 26 Läufen. In echt traten im April 2019 fünf neue Parteien an (Neue Rechte, Gesher, Zehut, Hosen, Telem), drei davon scheiterten. Es fehlen also die Neugründungen und Abspaltungen, nicht die Bewegung | Ursache gefunden, offen. Abspaltungen stehen in den geprüften Läufen bei 0 |
| Teilliste (alte Liste gegen ihre Teillisten prüfen) | getestet v85, ohne Wirkung (Bänder und Listen wie v83), nicht übernommen. Die arabischen Parteien haben im Spiel keinen Grund zu gehen, weil der Schlüssel den neuen Umfragen folgt. In echt ging Ta'al 2019 im Streit um einen Schlüssel, der seiner Umfrage nicht folgte | offen, Vorschlag alter Schlüssel als erstes Angebot, nicht gebaut |

Stand v87, 10 Werte außerhalb (arabisch 2019a, 2021, 2022, 2026, Likud 2019a und 2020, Haredim 2019a, 2019b, 2022, rechts 2022). Netanyahu gestürzt 10 von 36, Rotation 0, Wahlen 2019 bis 2022 Mitte 2 bis 3. Neu auffällig, Liste aus Otzma, UTJ und Yachad in 10 von 96 Wahlen.

Nachtrag 8, Stand v88. Bewegung je Partei aus ihren öffentlichen Umfragen (Doc-Änderung 31, Entscheidung offen), die Listen von UTJ mit Otzma oder Yachad sind weg. Listen des Likud 13 von 90 Wahlen (in echt 1 von 5), Vorrang 1 damit erledigt, ohne dass an den Listen des Likud selbst etwas geändert wurde. 8 Werte außerhalb (arabisch 2019a, 2021, 2022, 2026, Haredim 2019a und 2019b, Likud 2020, rechts 2022). Wahlen 2019 bis 2022 Mitte 2 bis 3, Rotation 2 von 36, Mittepartei über 30 Sitze 1 von 36, Netanyahu gestürzt 9 von 36. Alle elf Einzeltests grün.


## Nachtrag 9 zu v3, Folgeaufträge vom 5. Dezember abends (v89 bis v96)

| Punkt | Ergebnis | Stand |
| --- | --- | --- |
| Neugründungen, O2 | nicht die Ursache (Doc-Änderung 34). Schwelle 40 allein bringt nichts | geklärt |
| Bekannte wechseln statt zu gründen | behoben, wer gründen kann, wägt ab (Doc-Änderung 34) | Entscheidung offen |
| Gründer zählte bei den Wählern nicht | Fehler im Code behoben (Doc-Änderung 38). Neue Partei je nach Gründer 4 bis 11 % statt immer 4,6 % | erledigt |
| Gründung nach dem Doc | Chance auf die Hürde aus einer Probeumfrage, Schwelle 40 (Doc-Änderung 39). Gründungen bis April 2019 31 je 36 Läufe (vorher 17 bis 22), Barak 3 statt 12. Von 110 neuen Parteien ziehen 7 allein ein, 27 über eine Liste, 11 scheitern allein, 57 treten nicht an | gebaut, offen warum 57 nicht antreten |
| Alter Schlüssel | gebaut (Doc-Änderung 32). In rund 60 % der Ereignisse zerbricht eine alte Liste, die arabische fast nie (84 zu 3) | Vorschlag Teilliste als Rückfallposition, nicht gebaut |
| Bonus für das Amt zur Hälfte | gebaut (Doc-Änderung 33), Likud in Umfragen 2016 bis 2018 26,8 Sitze (echt 25,7) | Entscheidung offen |
| Unsicherheit der Wähler 1,6 | gebaut (Doc-Änderungen 35 und 40). Kein Schaden, aber Meretz 2015 weiter in 17 bis 18 von 36 | Entscheidung offen |
| Verlaufstest | nimmt jetzt das gezählte Ergebnis. Danach unterschätzen die Parteien hohes Risiko etwas (gerechnet 26, 46, 79 %, gescheitert 36, 58, 92 %, v93) | offen, Bewegung 1,3 neu ableiten |
| Wahlen 2019 bis 2022 | Zahl aller Wahlen 2015 bis 2026 stimmt (Mitte 8, echt 7), die Häufung fehlt. Abzug bei Anklage griff nicht, berichtigt (Doc-Änderung 41), Wahlen danach weiter Mitte 2 | Ursache der fehlenden Häufung offen |
| Haredim | Shas 7 und UTJ 7. Yachad hält rund ein Viertel der ultraorthodoxen Stimmen dauerhaft (138 Tausend gegen Shas 129 und UTJ 294 in Lauf 4, v93), in echt kehrten sie nach 2015 zu Shas zurück. Das Doc legt Yachad und Otzma zu einer Partei zusammen, im Code sind es zwei | gemessen, nichts geändert |
| Parteiwechsel | 25 bis 37 je Lauf | nicht untersucht |
| Rotation, Mittepartei über 30 Sitze | 1 und 2 von 36 | nicht untersucht |
| Laufzeit Verlaufstest | etwa 18 Minuten seit der Probeumfrage | nah an der Grenze |

Stand v96, 9 Werte außerhalb (arabisch 2019a, 2019b, 2021, 2022, 2026, Haredim 2019a und 2022, Likud 2020, rechts 2021). Netanyahu gestürzt 7 von 36. Alle elf Einzeltests grün.
