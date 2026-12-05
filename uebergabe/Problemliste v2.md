# Problemliste v2 (Stand 5. Dezember 2026, Branch fable)

Fortschreibung der Problemliste v1. Grundlage sind die Verlaufstests v50 bis v63 auf dem Branch fable (je 18 Läufe, v62 und v63 mit 36, Dateien unter uebergabe/berichte/) und die Prüfskripte unter uebergabe/diag/. Ü heißt belegt oder gemessen, S heißt frei gesetzt. Jede Änderung an Regeln steht als Suchen und Ersetzen in uebergabe/doc_aenderungen.md.

## Das Kritische zuerst

| Punkt | Befund |
| --- | --- |
| 18 Läufe streuen stark | zwei Tests mit demselben Code unterscheiden sich in der Mitte leicht um 2 bis 4 Sitze. Kleine Unterschiede zwischen zwei Tests sind kein Beleg |
| der Verlaufstest hat falsch gemessen | er verglich die Umfrage zwischen den Wahlen mit echten Wahlergebnissen. Zwischen den Wahlen fehlt der Bonus für das Amt des Regierungschefs, der Likud lag deshalb immer 5 bis 8 Sitze zu tief (siehe 6) |
| vieles hängt am Personal | Stürze des Chefs, Tod, Wechsel und Austritte entscheiden über ganze Parteien. In einem Drittel der Läufe verschwindet der Likud bis 2026, weil er nach einem Chefwechsel abstürzt und sich an Kulanu anschließt (siehe 20) |
| die Toleranz 2019 bis 2022 | die arabischen Listen bei 10 Sitzen (2019a, 2021, 2022) setzen voraus, dass sich die Vereinte Liste im Spiel spaltet und der Verdruss die Beteiligung drückt. Das passiert im Spiel selten, ich halte das Band dort noch für erreichbar, aber nur mit einer Regel für den Zerfall von Listen (siehe 9) |

## Übersicht

| Nr | Problem | Stand | Vorrang |
| --- | --- | --- | --- |
| 1 | Kulanu zu stark, kein Anschluss an den Likud | offen, Ursache klarer | hoch |
| 2 | Shas bricht ein | gelöst (Shas fehlt in keinem Lauf, 7 bis 9 Sitze) | prüfen |
| 3 | nationalreligiöses Lager zu groß, Otzma zu stark | zum Teil gelöst | mittel |
| 4 | Auflösungen und gescheiterte Bestätigungen | zum großen Teil gelöst | mittel |
| 5 | Yesh Atid verschwindet, Einbruch der Zionistischen Union fehlt | offen | hoch |
| 6 | Likud zu schwach | Messfehler behoben, Rest hängt an 20 | hoch |
| 7 | Tkuma fällt weg | offen | mittel |
| 8 | Haredim leicht zu klein | offen | mittel |
| 9 | arabische Listen zu stark | eine Ursache behoben, weiter 15 bis 16 Sitze | hoch |
| 10 | Listenverhandlung 2015 (Yachad und Otzma) | nicht bearbeitet | mittel |
| 11 | Stichwahl Jerusalem | nicht bearbeitet | niedrig |
| 12 | keine Rotationsregierungen | 0 bis 2 von 18, schwankt | mittel |
| 13 | Unruhen der Nationalreligiösen | offen, eher mehr | mittel |
| 14 bis 19 | wie in v1 | nicht bearbeitet | niedrig |
| 20 | neu, Chefs werden zu oft gestürzt, der Likud stürzt danach ab | in Arbeit | hoch |
| 21 | neu, absurde gemeinsame Listen (Likud mit UTJ) | gelöst | prüfen |
| 22 | neu, Politiker wechseln zu oft die Partei | offen | hoch |
| 23 | neu, Haushalt über 3 % Defizit in fast jedem Jahr | gelöst | prüfen |
| 24 | neu, Start-Eichung lief ohne die Teilung ähnlicher Parteien | gelöst | erledigt |
| 25 | neu, Mitte-links fehlt nach dem Abklingen des Ausgangswerts | offen | hoch |
| 26 | neu, Meretz scheitert schon 2015 an der Hürde | offen, zwei Varianten verworfen | hoch |
| 27 | neu, der Likud zerfällt auf lange Sicht | offen | hoch |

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
