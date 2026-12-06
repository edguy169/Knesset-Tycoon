# Bericht v6, 6. Dezember 2026, 02:30 Uhr (Folgeauftrag zu Bericht v5, Stand v111)

Alle Punkte der Liste sind bearbeitet. Einzelheiten und Zahlen in doc_aenderungen.md (53 bis 64) und in der Problemliste v6.

## Das Kritische zuerst

| Befund | Zahl | was ich getan habe |
| --- | --- | --- |
| Die Sicherheitslage stand ab 2016 im ganzen Land bei 100 (im Doc ist das Krieg). Daraus kamen Dauerproteste, daraus die meisten Austritte aus der Koalition und ein guter Teil der zu vielen Wahlen | v109 Lage 97 bis 100, 75 Proteste wegen Sicherheit je Lauf, 9 Austritte und Rauswürfe je Lauf | Ursache gemessen, behoben (60). Wahlen 2015 bis 2026 jetzt Mitte 7 wie in echt, Austritte 5,1 je Lauf |
| Danach fehlt die Häufung 2019 bis 2022 | Mitte 2 Wahlen, echt 5, außerhalb des Bands | Ursache gemessen. Kulanu bleibt bei 9 Sitzen, mit Kulanu hat das rechte Lager in 35 von 36 Läufen 61 (63). Nicht behoben |
| Der Listentest 2015 ist rot | Jüdisches Heim mit Tkuma in 140 von 300 Läufen | Folge der Entscheidung zu Tkumas Wert (62). Nicht gelockert, Gegenvorschlag steht dort |
| Gegenangebote nach dem Wert für den Fragenden geben fast jedem Königsmacher die Rotation | 35 von 36 Läufen, 2015 bekommt Kahlon sie in 5 von 8 | wie beauftragt gebaut und gemessen, dann Gegenvorschlag gebaut (61), Rotation in 10 von 36 Läufen |
| Sicherheit als Nebenachse im Zentrum hilft Meretz nicht | Meretz ohne Ausgangswert 1,45 statt 1,75 % | nicht übernommen. Sechs weitere Hebel gemessen, keiner reicht (57) |

## Die Punkte der Reihe nach

| Nr. | Punkt | Ergebnis |
| --- | --- | --- |
| 1 | Laufzeit | 14 bis 15,5 Minuten, kein Lauf und keine Prüfung weggelassen |
| 2 | Wahlen | je Zeitraum v107 1,8, 3,4, 4,6, jetzt 2,0, 2,1, 3,1 (echt 1, 5, 1, die Startwahl 2015 zählt mit) |
| 3 | Abspaltungen | der Gruppengroll erreicht die Schwelle 80 in 9 bis 14 von 625 Wochen. Im Spiel 2 bis 2,5 Gründungen aus Parteien je Lauf, echt 8 (von Hand gezählt, S) |
| 4 | Verzicht | der Gebende rechnet mit, er bekommt die Hälfte der Wähler und gibt Plätze für die ganze Stärke. Knapp gescheitert weiter nur 0,22 je Wahl (echt 1,2) |
| 5 | Meretz | ohne Ausgangswert 1,67 %, mit halbem 2,6 %. Auch am Platz der Arbeitspartei nur 2,35 %, mit voller Bindung 2,33 % |
| 6 | Gantz | gründet in 12 von 36 Läufen, Probeumfrage 4 bis 7 Sitze, mit Yesh Atid 10 bis 11. Abstand zu Yesh Atid auf der Religion genau 25, sie reden miteinander |
| 7 | Gegenangebote | drei Fassungen gemessen (fest 2, nach Wert 35, nicht mehr als nötig 10 von 36 Läufen mit Rotation) |
| 8 | Haredim 2022 | 14,2 Sitze im Mittel. 2,6 fehlen aus dem Stimmenanteil (12,0 statt 14,1 %), 1,0 aus den Stimmen unter der Hürde |
| 8a | Austritte | je Austritt im Mittel −36 Punkte aus Protesten wegen Kennzahlen, −14 Defizit, −13 Abstimmungen, −11 rote Linie. Verdruss und Empörung klingen mit Halbwertszeit 2 Jahre ab, steigen aber über den ganzen Lauf. Kein Kreislauf über den Verdruss |
| 8b | Rechtes Lager 2022 | 57,2 Sitze im Mittel. 3,9 fehlen aus den Stimmen unter der Hürde bei den anderen, 2,7 aus den Haredim, 0,6 aus rechten Listen unter der Hürde |
| 9 | Beobachten | Otzma 2022 ohne Sitz 2 von 36 (v107 12). Netanyahu gestürzt 12 von 36 (v107 7) |
| 10 | Problemliste v6, Bericht v6 | geschrieben |

## Entscheidungen der letzten Runde

| Entscheidung | Stand |
| --- | --- |
| Lager im Regierungswillen bleibt | bleibt |
| Verzicht mit sicheren Plätzen zählt als gemeinsame Liste | im Test (64). Die Zählung ist dadurch strenger geworden, Meretz im April 2019 ohne Sitz 26 von 36 |
| Tkumas Wert belegen | umgesetzt, Test rot (62) |
| Fenster 25, Eigenständigkeit, Wurf je Liste 0,08 | unverändert |

## Was im Code anders ist als bei v107

| Stelle | Änderung | Doc |
| --- | --- | --- |
| kern/land.py | Wochen einer Anschlagswelle teilen sich einen Reiz auf die Sicherheitslage | 60, Entscheidung offen |
| kern/vt/vtest.py | Gegenangebot, der Verhandler gibt das Billigste, was reicht (Schalter KT_GEGEN fest, wert, noetig) | 61, Entscheidung offen |
| kern/vt/block3.py | Startwert von Tkuma im Listentest | 62 |
| kern/modell.py | zwei Testschalter (Schmerzgrenze und Streuung auf der Wirtschaft), im Spiel aus | nein |
| tests/verlauf | Verzicht am Stichtag, neue Messfelder | 64 |

## Was wir wissen sollten und nicht wissen

Steht in der Problemliste v6 unter „Nicht untersucht“. Am wichtigsten sind Kulanu (ohne das fehlt das Patt 2019 bis 2022) und die Arbeitspartei 2019 (ohne das gibt es keine Mittepartei über 30).
