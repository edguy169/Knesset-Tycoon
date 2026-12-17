# Bericht v49 (17. Dezember 2026, Folgeauftrag zu Bericht v48)

**Stand für den Großlauf.** STAND

| | |
| --- | --- |
| Zweig | fable |
| Standard | STANDARDZEILE |
| Messungen | MESSUNGEN |
| Nächste Nummer | NUMMERN |

## Zieltabelle

ZIELTABELLE

## 1. Lager auch über die Koalitionssperre (362)

### 1a Bau

| Teil | Umsetzung |
| --- | --- |
| Regel | nach 203 (wer mit genau einem Führenden regiert) gehört, wer eine Koalitionssperre (Groll seines Chefs ab 60) gegen den Chef genau eines der beiden Führenden hat, zum anderen Lager, wer Sperren gegen beide hat, zu keinem, sonst die Positionen (198). Bei einer Liste zählt der Chef der Partei an der Spitze, wie bei den Positionen |
| Orte | kern/waehler.py amt_setzen (Bonus für das Amt, koal_sperre), kern/vt/block3.py pol_lager (Ereignis Listen), kern/vt/vtest.py lager_pol (Regierungsbildung), alle hinter KT_AN=lager_sperre |
| Groll | aus D["GROLL"], jede Woche aus dem laufenden Spiel übernommen (politiker.groll_in_verhandlungen) |
| Eichung | nur Versatz am Wahltag, 8 Runden in eigener Kopie (s511) |
| Messspur | lauf.py schreibt an jeder Wahl die Lager (lager_wahl) und den Groll der Chefs gegeneinander ab 30 mit Quellen (groll_wahl) |

### 1c Hat Gantz eine Sperre gegen Netanyahu (Standard v660, 36 Läufe)

| Punkt | Ergebnis |
| --- | --- |
| Wahlen 2019 bis 2022 mit der Partei Gantz und dem Likud | 71 |
| Groll Gantz gegen Netanyahu ab 60 | 0, auch ab 30 an keiner Wahl, keine Quelle |
| Liste mit Gantz im Lager des Likud | 16, davon 9 mit angeklagtem Netanyahu |
| Gantz führt das andere Lager / steht im anderen Lager | 32 / 20 |

Die Lücke liegt beim Groll. Das Doc kennt bei der Anklage nur Beliebtheit −10 und Zufriedenheit der Partner −10 (Skandale) und in der Regierungsbildung den Abzug 60 für Parteien außerhalb des Lagers des Angeklagten (Punkt 21, 178). Die Quellen des Grolls gegen Personen (übergangen, gebrochene Zusage, Herausforderung, Abspaltung, Entscheidung gegen eine Kernachse aus dem eigenen Lager, Koalition mit Verhassten) treffen Gantz' Absage 2019 nicht. Sie war eine Haltung, keine Kränkung. Gantz ist zudem Egoist, pragmatisch und versöhnlich, Groll wirkt bei ihm nur zu 0,75.

Frage FCH (gestellt 16:45, mit Nachtrag). Vorschlag, wer auf Freiheit und Ordnung klar liberal steht (−25 oder weniger, S), zählt gegen einen angeklagten Chef (ab der Ankündigung) als außerhalb seines Lagers, beim Abzug 178 und bei der Lagerregel 362. 2015 träfe das Gantz (−30), Lapid (−30), Herzog (−50) und Gal-On (−80), nicht Kahlon und Ya'alon (−20), nicht Lieberman (+60, Groll 42 aus den Startdaten) und nicht Sa'ar (+40). Gebaut als 364 hinter KT_AN=anklage_liberal, Messung v666/v667.
