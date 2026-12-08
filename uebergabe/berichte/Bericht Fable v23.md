# Bericht Fable v23 (7. Dezember 2026, Folgeauftrag zu Bericht v22, Zwischenbericht, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger (Stand 8. Dezember, 23:30 Uhr nach der Uhr der Maschine, Nachtrag von Pascal von 23:13 Uhr)

**Das Kritische zuerst.** Die Abschlussbedingung ist nicht erreicht. Der Standard im Branch fable ist wieder genau der Stand v200 (Chronik der Läufe 5 und 23 gleich, feste Tests an diesem Stand um 23:35 Uhr alle grün). Alles, was seit 22:39 Uhr gebaut wurde (211 bis 215), liegt hinter Schaltern und ist im Standard aus. Nichts davon ist halb im Standard. Die Einzelmessung von 213 (v203) bringt keine klare Verbesserung, und Listen von UTJ mit Parteien ohne Rat entstehen weiter, deshalb steht unten die Frage DM.

### Stand je offenem Punkt

| Punkt | Stand | Was fehlt |
| --- | --- | --- |
| 213, Parteien rechnen gemeinsame Listen mit dem Wählermodell (Punkt 1 c) | gebaut, Schalter KT_AN=liste_modell, einzeln gemessen (v203) | Werte außerhalb des Bands 14 wie v200, frühe Wahlen 8 von 28 wie v200, Regierung ohne Likud 17 statt 9, Mittepartei über 30 in 7 statt 4 Läufen, Likud auf gemeinsamer Liste 53 statt 38 mal, Listen ab 4 Parteien 79 statt 89. Dauer ungültig (2276 s, die Eichungen liefen nebenher). Vor dem Einschalten feste Tests mit dem Schalter und ein Lauf ohne fremde Last. Warum der Likud öfter auf einer Liste landet, ist nicht gemessen |
| 211, Ra'am ohne Rat (Punkt 1 a) | gebaut, zurückgestellt, Schalter KT_AUS=raam_rat | wartet auf die Antwort zu DM |
| 212, Rat nur mit Rat auf einer Liste (Punkt 1 b) | gebaut, zurückgestellt, Schalter KT_AN=rat_liste | wartet auf die Antwort zu DM |
| 214, Gewichte der Russischsprachigen (DK) | gebaut, Schalter KT_AN=russ_gewichte, Eichung gerechnet (uebergabe/berichte/eich_wahltag_fuer_214_v1.json, mit 211 bis 213 an) | Eichung für den Stand ohne 211 und 212 neu rechnen, feste Tests, Einzelmessung, Gegenproben Likud etwa 27 % und Blau-Weiß etwa 15 % der Russischsprachigen, Yisrael Beiteinu im September 2019 etwa 8 Sitze über das aktuelle Thema |
| 215, Bindung der Traditionellen (Punkt 3, Shas) | gebaut, Schalter KT_AN=trad_bindung, nur am Grundwert gemessen (Shas im Land 10,1 auf 7,8 %, Traditionelle wählen Shas 25 auf 16 %, Likud 39 auf 46 %), Eichung gerechnet (eich_wahltag_fuer_215_v1.json, mit 211 bis 213 an) | Eichung neu, feste Tests, Einzelmessung im Verlauf. Danach Abzug für Shas nur noch an der Startwahl |
| Kulanu von selbst bei 4 bis 5 % (Punkt 3) | nur gemessen. Grundwert 10,5 %, Kerninteressen, Kandidat und Wichtigkeit Sicherheit ändern nichts, Bindung mal 1,5 senkt auf 8,6, 215 ändert nichts (10,7) | Hebel fehlt noch. Kulanu holt 23 % der Säkularen Peripherie, 30 % der Falken des Zentrums und 23 % der Tauben unter den Traditionellen (grundwert_milieu.py). Echt 2015 in Orten 5 bis 16 %, 2019 2 bis 8 %. Als Nächstes Lage oder Bindung von Kulanu in diesen drei Zellen gegen Ortsdaten prüfen |
| Likud je Milieu an Ortsdaten (Punkt 3) | gemessen (Entwicklungsstädte echt 37,8 auf 44,0 %), 215 hebt den Likud bei den Traditionellen | nach 215 und Kulanu neu messen |
| DL, Abzug bei Verfahren einmal je Fall und erst bei der Anklage (Nachtrag Punkt 2, entschieden ja) | nicht gebaut | bauen mit Nummer 216, gilt für jeden Politiker der Koalition einschließlich des Ministerpräsidenten, der Wert 5 bei Ermittlung gegen den Ministerpräsidenten (BQ) entfällt. Messen mit zufriedenheit_quellen.py über 36 Läufe, Zahl der Partner auf Stufe 3 bis Mitte 2018. Bisher kosten Verfahren je Lauf 116 Punkte in 13 Fällen |
| Patt, rote Linie (Nachtrag Punkt 3) | nur die Ausgangsmessung. Nach der ersten Wahl 2019 regiert der Likud in 19 von 29 Läufen mit Mitte-links, 13 davon unter Anklage oder Ankündigung, die Zugeständnisse (etwa 70 Punkte) überbrücken den Abzug 60 | erst messen (bildung_2019.py, KT_ANKLAGE=100 als Probe), dann als Frage mit Vorschlag. Im Doc nachschlagen, ob es den Zustand Notlage schon gibt, bevor ein Vorschlag steht |
| Frühe Wahl bis Mitte 2018 | 8 von 28 (rot). Die Variante rauswurf_gewollt war ohne Wirkung | hängt an DL |
| Stärke 1,5 mit Prinzipientreue 0,25 (DD) | nicht begonnen | Variante mit eigener Eichung, Meretz-Prüfung bleibt |
| Auffälliges | Urteil nach dem Tod, Netanyahu als Chef von Yisrael Beiteinu, Kulanu als Partei des Ministerpräsidenten mit 39 Sitzen | nicht gemessen |
| DJ | abgelehnt | Variante rest_wahl kann aus dem Code entfernt werden |

### Frage DM (Rat und gemeinsame Listen, laut Nachtrag vorher als Frage)

Auch wenn die Parteien die Listen mit dem Wählermodell rechnen, tritt UTJ in 6 von 36 Läufen mit Parteien ohne Rat an (v203, Beispiele Likud mit Otzma, UTJ und Yachad, Kulanu mit UTJ und Yachad, Partei Sa'ar mit Tkuma und UTJ). Im Standard waren es 7 Listen in 6 Läufen. Shas ging in keinem der beiden Stände eine solche Liste ein. Vorschlag, die Regel b einschalten (eine Partei mit Rat geht nur mit Rat oder Rabbiner auf eine Liste, 212 ist fertig gebaut) und a getrennt entscheiden, weil a nichts mit diesen Listen zu tun hat. Einwand gegen meinen eigenen Vorschlag, 6 Listen in 161 Wahlen sind selten, und die Regel ist ein Verbot statt einer Ursache. Die Ursache (warum UTJ eine solche Liste für besser hält) ist nicht gemessen.

### Schalter (Umgebungsvariablen, durch Komma getrennt)

| Schalter | Wirkung | Standard |
| --- | --- | --- |
| KT_AN=liste_modell | 213 an | aus |
| KT_AN=rat_liste | 212 an | aus |
| KT_AUS=raam_rat | 211 an (Ra'am verliert den Rat) | Ra'am hat den Rat |
| KT_AN=russ_gewichte | 214 an | aus |
| KT_AN=trad_bindung | 215 an | aus |
| KT_AN=rest_wahl | Variante DJ (abgelehnt) | aus |
| KT_AN=rauswurf_gewollt | Variante zum Rauswurf (ohne Wirkung) | aus |
| KT_ANKLAGE=100 | Abzug in der Regierungsbildung unter Anklage, nur als Messgröße | 60 |
| KT_AUS=lager_zweiter, lager_regbildung, schaetzung_altbonus, kz_achse, lager_stadt, lager_regierung | schalten 206, 207, 208, 202, 210, 203 ab | alle an |

### Letzte gültige Verläufe (36 Läufe)

| Lauf | Inhalt | Ergebnis | Text |
| --- | --- | --- | --- |
| v200 | **Standard** (202 neu, 206 bis 210) | 14 Werte außerhalb des Bands, frühe Wahlen 8 von 28 (rot), Likud erste Wahl 2019 Mitte 23, kein Lauf mit 5 Wahlen, 1225 s (rot, über 1200) | uebergabe/berichte, Datei verlauf_v200 |
| v201 | Variante DJ | abgelehnt | Datei verlauf_v201 |
| v202 | DJ mit rauswurf_gewollt | frühe Wahlen 10 von 28, ohne Wirkung | Datei verlauf_v202 |
| v203 | nur 213 | siehe Tabelle oben, Dauer ungültig | verlauf_v203_nur_213.txt |

Die Rohdaten der Läufe lagen nur in /tmp (v200, v203) und sind in einer neuen Sitzung weg. Für Vergleiche mit familien_2019.py, bildung_2019.py oder listen_zaehlen.py den Standard einmal neu laufen lassen. Das ist ohnehin nötig, weil die Dauer von v200 knapp rot war und tests/verlauf/dauern.json noch von einem älteren Lauf stammt. Auch die amtlichen Wahldaten (/tmp/wahl_echt) sind weg, Quelle und Weg stehen in uebergabe/quellen_antworten_8_dezember.md. Heruntergeladene Dateien nur mit python3 -I und Skripten aus einem anderen Ordner lesen.

### Nächste Reihenfolge

1. Standard neu laufen lassen (ohne Arbeit nebenher), Dauer prüfen, als Bezug sichern.
2. 213 einschalten, feste Tests, sauberer Lauf, dann Standard. Antwort zu DM abwarten, 211 und 212 bleiben aus.
3. DL bauen (216) und einzeln messen.
4. 214 und 215 je mit eigener Eichung (6 Runden eich_wahltag.py), festen Tests und Einzelmessung. Dann den Hebel für Kulanu, danach die Abzüge für Kulanu ganz und für Shas außer an der Startwahl entfernen.
5. Patt messen und als Frage mit Vorschlag vorlegen.
6. Alles Angenommene zusammen messen, dann Stärke 1,5 mit Prinzipientreue 0,25.
7. Weiter bis zur Abschlussbedingung. Jede Änderung zuerst einzeln gegen den Standard, dann zusammen.

### Befehle

| Zweck | Befehl |
| --- | --- |
| Verlauf 36 Läufe | `rm -rf /tmp/snap && mkdir /tmp/snap && cp -r kern daten tests /tmp/snap/ && (cd /tmp/snap && KT_AN=... nohup sh tests/verlauf/start.sh 36 > /tmp/verlauf_NNN.txt 2>&1 &)`, Ergebnis in /tmp/verlauf, 18 bis 21 Minuten, nichts nebenher rechnen |
| Feste Tests | alle Dateien tests/test_*.py einzeln mit `PYTHONHASHSEED=0 python3 DATEI` starten, rot ist ein Rückgabewert ungleich 0 oder ein Traceback oder AssertionError in der Ausgabe, etwa 5 Minuten |
| Eichung Wahltag, 6 Runden | je Runde die Läufe 0 bis 35 mit `PYTHONHASHSEED=0 python3 uebergabe/diag/eich_wahltag.py lauf NR` starten (zwei zugleich), die Zeilen mit ## am Anfang in eine Datei sammeln, dann `python3 uebergabe/diag/eich_wahltag.py sammeln DATEI mitte` (schreibt daten/eich_wahltag_gegen.json), am besten in einer Kopie des Repos |
| Vergleich zweier Stände | `python3 uebergabe/diag/vergleich_staende.py "NAME=ORDNER,TEXT" ...`, dazu familien_2019.py, bildung_2019.py, listen_zaehlen.py je mit den Ordnern |
| Grundwerte | grundwert_milieu.py, grundwert_zerlegung.py, shas_bindung_probe.py (alle in uebergabe/diag) |
| Push | `git -c push.negotiate=true push -q` (die Meldung zum Umzug des Repos ist harmlos) |

Nächste Nummer in doc_aenderungen 216, nächster Fragenbuchstabe DN.

## Stand 8. Dezember, 21:45 Uhr (Antworten von 20:46 Uhr, v199 gemessen, v200 läuft)

Gebaut und im Standard sind 206 (DH in deiner Fassung), 207 (Lager in der Regierungsbildung politisch), 208 (DE), 209 (DI), 202 in der neuen Fassung (DG) und 210 (Lager in den Städten politisch). Feste Tests grün. v199 misst 206 bis 209, v200 läuft mit 202 neu und 210 dazu.

### Das Kritische zuerst

1. v199 ist in der Summe nicht besser als v198. 13 Werte außerhalb des Bands (vorher 11), frühe Wahlen wieder 10 von 28 (rot, vorher 7), Regierung ohne Likud 17 Läufe (vorher 10), Likud an der ersten Wahl 2019 Mitte 24,5 (vorher 26,5), Dauer 1311 Sekunden (über 20 Minuten, also rot, ich habe während des Laufs Messskripte laufen lassen, v200 läuft ohne). Besser sind die Liste Gantz mit Yesh Atid (16 Läufe, 15 mit Gantz vorn, vorher 10 und 5) und Yisrael Beiteinu. Ich habe vier Änderungen in einem Lauf gemessen, die Wirkung der einzelnen ist damit nicht getrennt. Zwischen zwei Verläufen liegen etwa 3 Werte Zufall.
2. DI erfüllt die Gegenprobe nur halb. Yisrael Beiteinu holt allein jetzt 4 bis 8 Sitze (Mitte 5, wie echt) und steht in den Umfragen 2018 bei 6,5 Sitzen (vorher 5,6), fehlt aber weiter in 7 Läufen. Die Russischsprachigen wählen auch mit dem Flügel von 20 % zu rund 40 % Mitte-links, sobald Gantz antritt. Der Flügel war nicht die Ursache. Auch der Hauptflügel wählt Mitte, weil das Milieu Religion so schwer gewichtet wie Sicherheit (je 30) und der Likud bei Religion außerhalb seiner Spanne liegt. Frage DK unten.
3. Punkt 2 ist gemessen, das Ergebnis ist klar. Dem Likud fehlen in den Umfragen 2018 rund 9 Sitze, sie stehen bei Shas (plus 6) und Kulanu (plus 4). Frage DJ unten.
4. Neu aufgefallen, noch nicht behoben. Gemeinsame Listen von UTJ mit dem Jüdischen Heim oder dem Likud (22 Listen in 174 Wahlen, in v193 schon 25), Kulanu auf Listen mit Yesh Atid oder Gantz (30, in v198 7), Kulanu mit 39 Sitzen als Partei des Ministerpräsidenten (1 Lauf).

### v199 gegen v198

| Größe | v198 | v199 |
|---|---|---|
| Werte außerhalb des Bands | 11 | 13 |
| Frühe Wahl bis Mitte 2018, Block ab 61 | 7 von 28 | 10 von 28 (rot) |
| Liste Gantz mit Yesh Atid, Läufe (davon Gantz vorn) | 10 (5) | 16 (15) |
| Gantz allein, Läufe | 7 | 5 |
| Mittepartei über 30 (Läufe) | 3 | 4 |
| Likud erste Wahl 2019, Mitte (echt 35) | 26,5 | 24,5 |
| Yisrael Beiteinu allein, Sitze | 4 bis 8, Mitte 4 bis 5 | 4 bis 8, Mitte 5 |
| Yisrael Beiteinu allein unter der Hürde (Läufe) | 8 | 7 |
| Regierung ohne Likud | 10 | 17 |
| Netanyahu gestürzt | 0 | 3 |
| Läufe mit 4 oder mehr Wahlen 2019 bis 2022 | 1 | 3 |
| Likud wirft Yisrael Beiteinu hinaus, bis 2018 (alle Läufe) | 5 | 12 |
| Dauer in Sekunden | 1170 | 1311 |

### Punkt 2, Grundwert des Likud gegen echte Wahldaten

Quellen. Amtliche Ergebnisse je Ort 2015 und April 2019 (Zentrale Wahlkommission), Umfragen 2016 bis 2019 (Wikipedia), Links in uebergabe/quellen_antworten_8_dezember.md, Skripte in uebergabe/diag/echt.

Echt, 2015 auf April 2019, Anteile an den gültigen Stimmen.

| Ort | Likud | Kulanu | Nationalreligiöse Familie | Shas | Yisrael Beiteinu | Mitte-links |
|---|---|---|---|---|---|---|
| Land | 23,4 auf 26,5 | 7,5 auf 3,5 | 9,7 auf 9,7 | 5,7 auf 6,0 | 5,1 auf 4,0 | 31,4 auf 35,9 |
| Entwicklungsstädte (9 Orte) | 37,8 auf 44,0 | 7,6 auf 4,2 | 14,2 auf 11,4 | 14,7 auf 14,8 | 9,2 auf 6,9 | 11,3 auf 12,7 |
| Be'er Scheva | 37,7 auf 43,0 | 8,8 auf 3,9 | 11,0 auf 11,7 | 6,4 auf 6,0 | 12,1 auf 9,5 | 21,2 auf 23,3 |
| Rischon, Petach Tikwa, Netanja | 30,4 auf 34,5 | 10,7 auf 4,9 | 9,9 auf 9,9 | 5,3 auf 5,6 | 7,1 auf 6,0 | 32,8 auf 35,6 |
| Tel Aviv-Jaffa | 18,2 auf 19,3 | 6,9 auf 2,4 | 4,5 auf 5,1 | 3,9 auf 3,2 | 2,1 auf 1,4 | 58,9 auf 65,0 |
| Siedlungen (7 Orte) | 18,2 auf 19,3 | 0,8 auf 0,4 | 76,6 auf 75,7 | 0,8 auf 1,2 | 1,5 auf 0,8 | 0,7 auf 1,5 |

Deine Vermutung stimmt für Kulanu, nicht für die Nationalreligiösen. Kulanu verlor überall die Hälfte, der Likud gewann vor allem in der Peripherie. Die nationalreligiöse Familie hielt ihren Stimmenanteil genau, sie holte nur 5 Sitze, weil 6 Punkte unter der Hürde blieben (Neue Rechte 3,22 %, Zehut 2,74 %).

Umfragen, Spiel (v198, Mittel aus 24 Läufen ohne Wahl bis Ende 2018) gegen echt, Sitze.

| Halbjahr | | Likud | Yesh Atid | Union | Vereinte Liste | Kulanu | Jüdisches Heim | Shas | UTJ | Yisrael Beiteinu | Meretz |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2016, zweites | Spiel | 26,4 | 17,7 | 15,2 | 13,7 | 9,6 | 10,9 | 9,0 | 6,2 | 4,8 | 5,7 |
| | echt | 24 | 25 | 10,5 | 13 | 7 | 11,5 | 6 | 7 | 9 | 6,5 |
| 2017, erstes | Spiel | 25,0 | 18,6 | 14,3 | 13,5 | 9,4 | 10,7 | 9,6 | 6,2 | 5,4 | 6,5 |
| | echt | 27 | 24 | 13 | 12 | 7 | 11 | 6 | 7 | 6 | 6 |
| 2018, zweites | Spiel | 22,7 | 19,8 | 12,7 | 14,7 | 10,0 | 11,1 | 10,2 | 5,7 | 5,6 | 5,9 |
| | echt | 32 | 18 | 12 | 12 | 6 | 10 | 4 | 7 | 6 | 6 |

Echt stieg der Likud von 24 auf 32, im Spiel fällt er von 26 auf 23. Echt fiel Shas von 6 auf 4 und Kulanu von 7 auf 6, im Spiel steigt Shas von 9 auf 10 und Kulanu bleibt bei 10. Alle anderen Parteien liegen 2018 auf 1 bis 2 Sitze richtig (echt kommt Orly Levy mit 6 Sitzen dazu).

Ursache gemessen (uebergabe/diag/eich_bindung.py). Ohne Ausgangswert gibt das Modell Shas 10,1 % (echte Wahlabsicht vor der Wahl 2015 6,1) und Kulanu 10,6 % (7,2). Beide treffen 2015 nur über einen Abzug (Shas minus 1,14, Kulanu minus 1,02). Seit der Ausgangswert in einem Jahr abklingt, stehen beide ab 2016 dort, wo das Modell sie sieht. Für die Union passt das Abklingen (echt von 24 auf 12 Sitze in den Umfragen), für Shas und Kulanu nicht.

Geprüft und verworfen als Hauptursache. Das Ansehen Netanyahus kostet den Likud vor der Wahl 2019 0 bis 1,5 Punkte (uebergabe/diag/likud_ansehen_wirkung.py, 3 Läufe), der Teil aus den Verfahren höchstens 0,8. Die Sammlung am Wahltag ist so stark wie echt (im Spiel plus 6 Punkte, echt von 28,5 Sitzen in den letzten Umfragen auf 35).

### Fragen

| Frage | Worum es im Spiel geht | Vorschlag |
|---|---|---|
| DJ | Shas und Kulanu stehen ab 2016 in den Umfragen 4 bis 6 Sitze zu hoch, der Likud entsprechend zu tief. Beide trafen 2015 ihr Ergebnis nur über einen Abzug, der seit dem Abklingen des Ausgangswerts nach einem Jahr weg ist | Zwei Abzüge klingen nicht mit der Zeit ab, sie halbieren sich mit jeder Wahl. Bei Shas, weil die Ursache im Spiel weiterlebt (Yachad hält die Wähler Yishais). Bei Kulanu, weil die Partei zum Start vier Monate alt war. Sie bekommt wie jede neue Partei ihren Neuheitsbonus, der in sechs Monaten zur Hälfte weg ist, der Abzug dahinter bleibt. Rechnung für Kulanu, nach einem Jahr etwa 5 % statt 7,5 %, das ist der Absturz, den das Doc erwartet. Gebaut hinter Schalter, aus, ich messe es als Variante v201 |
| DK | Russischsprachige wählen im Spiel zu 11 bis 15 % den Likud (echt 2015 29 %, April 2019 27 %) und zu rund 40 % Mitte-links (echt 15 % Blau-Weiß). Grund ist das Gewicht der Religion (30, so viel wie Sicherheit), der Likud fällt damit bei vielen aus der Vorauswahl | Gewichte des Milieus Sicherheit 40, Nation 20, Religion 15 (statt 30, 15, 30), Wirtschaft und Freiheit bleiben. In der Probe wählen sie dann zu 26 % den Likud, zu 25 % Yisrael Beiteinu, zu 20 % Yesh Atid, zu 15 % Kulanu. Mit Religion 20 ändert sich fast nichts (Likud 15 %), die Schwelle liegt bei der Nebenachse. Religion würde für das Milieu zur Randachse, Zivilehe und Konversion bleiben Kerninteressen. Ändert Startdaten, deshalb nur als Frage |

### Punkt 5, DG

Geprüft. Die Kennzahlen der Wirtschaft (Wohnen, Inflation, Arbeitslosigkeit, Armut) stehen schon nur bei Milieus, die Wirtschaft mindestens als Nebenachse gewichten. Nur die Sicherheit galt für alle Milieus gleich. Umgebaut. Das Gewicht folgt jetzt dem Gewicht der Achse Sicherheit im Milieu, Kernachse 0,5 (Säkulare Peripherie, Traditionelle, Nationalreligiöse, Russischsprachige), Nebenachse 0,25 (arabische Bürger, Drusen), Randachse 0 (Säkulares Zentrum, Ultraorthodoxe). Keine Ausnahme für ein Milieu mehr. Messung mit v200.

### Punkt 3, DH, Gegenproben

2015 Likud gegen Union erfüllt (Start, Lager Likud, Kulanu, Jüdisches Heim, Shas, Yisrael Beiteinu, UTJ gegen Union, Yesh Atid, Meretz, Vereinte Liste ohne Lager, erste Regierung wie echt). 2019 Likud gegen Gantz, in v199 entsteht die Liste Gantz mit Yesh Atid in 16 Läufen, 15 davon mit Gantz vorn. 2021 Likud gegen Lapid ist durch die Regel gedeckt (wer mit dem Ministerpräsidenten regiert, führt das andere Lager nicht), in den Läufen kam die Lage noch nicht so vor, dass ich sie zählen kann.

### Rauswürfe (Punkt 6)

Gemessen an Lauf 4 (uebergabe/diag/rauswurf.py). Der Likud wirft Yisrael Beiteinu im Juli 2017 hinaus, weil die Partei auf Stufe 3 unzufrieden ist und die Regierung ohne sie 61 Sitze behält (Regel Übergang, S). Die Abzüge davor. Ermittlung gegen Netanyahu minus 10, überstimmt minus 10, Ärger der Basis minus 5. Einen Monat später will der Likud selbst Neuwahlen (Anreiz 103, sein Lager steht in den Umfragen weit über den 61 Sitzen der Regierung) und wirft dafür auch UTJ hinaus. Das Muster gibt es echt (Lieberman geht im November 2018, die Regierung hat 61 Sitze, Auflösung im Dezember), im Spiel kommt es ein bis zwei Jahre zu früh, und echt ging der Partner selbst. Vorschlag folgt nach v200.

## Stand 8. Dezember, 20:45 Uhr (Antworten von 19:56 Uhr, Standard v198)

Standard ist jetzt v198 (36 Läufe, 1170 Sekunden, feste Tests grün, Commit a03d6aa). Neu darin sind 202 (Ultraorthodoxe protestieren nicht wegen der Sicherheitslage, Frage DG), 203 (Lager mit Regierung), 204 (Lager beim Ereignis Listen politisch) und 205 (Herausforderer nur mit echter Chance).

### Das Kritische zuerst

1. Die Abschlussbedingung ist nicht erreicht. 11 Werte liegen außerhalb des Bands (Likud 2019 bis 2022, arabische Listen, rechts 2022), 5 Wahlen 2019 bis 2022 gibt es in 1 Lauf, die Mittepartei kommt in 3 Läufen über 30.
2. Der Likud steht beim Ereignis Listen der ersten Wahl 2019 im Mittel bei 14 % (etwa 17 Sitze), am Wahltag bei 21 % (Mitte 26,5 Sitze, echt 35). Die Sammlung am Wahltag bringt 6 Punkte, es fehlt am Grundwert. Das ist auch der Grund für Punkt 3.
3. Die Liste Gantz mit Yesh Atid scheitert in allen 7 Läufen, in denen Gantz antritt und allein bleibt, an derselben Stelle. Gantz ist beim Ereignis Listen die stärkste Partei (12 bis 16 %, Likud 10 bis 15 %), und der Erste hat nach der Regel aus v337 (54) kein eigenes Interesse an einer gemeinsamen Liste. In allen 9 Läufen, in denen die Liste an der ersten Wahl entsteht, lag der Likud vorn. Einzelheiten unten.
4. Yisrael Beiteinu verliert an die Partei von Gantz. Dahinter steht der Gegenflügel der Russischsprachigen (säkular-liberale Mitte, 40 % des Milieus, S aus der Selbsteinordnung). Vorschlag DI unten, er würde die Startwahl verschieben und ist deshalb nur eine Frage.

### v198 gegen v193

| Größe | v193 | v198 |
|---|---|---|
| Werte außerhalb des Bands | 10 | 11 |
| Frühe Wahl bis Mitte 2018, Block ab 61 | 10 von 28 (rot) | 7 von 28 (grün) |
| Liste Gantz mit Yesh Atid, Läufe (davon Gantz vorn) | 4 (2) | 10 (5) |
| Gantz allein, Läufe | 13 | 7 |
| Mittepartei über 30 (Läufe) | 2 | 3 |
| Likud erste Wahl 2019, Mitte (echt 35) | 24 | 26,5 |
| Netanyahu gestürzt | 1 | 0 |
| Herausforderungen, alle Parteien | 484 | 140 |
| davon gegen Netanyahu (2021 und 2022) | 148 (26) | 1 (0) |
| Herzog bis 2018 herausgefordert, abgewählt (Läufe) | 32, 24 | 29, 22 |
| Listen von Barak mit Yisrael Beiteinu | 13 in 6 Läufen | 0 |
| Regierung ohne Likud | 13 | 10 |
| Läufe mit 5 Wahlen 2019 bis 2022 | 0 | 1 |
| Dauer in Sekunden | 1112 | 1170 |

Sitze nach Familien an der ersten Wahl 2019 oder 2020 (28 Läufe, Mittel). Likud 28,5 (echt 35), Mitte 24,4 (35), Ultraorthodoxe 17,8 (16), links 17,4 (10), arabisch 11,8 (10), Nationalreligiöse 10,0 (5), Kulanu 6,4 (4), Yisrael Beiteinu 3,2 (5).

### Punkt 1, Lager mit Regierung (203)

Gebaut in kern/waehler.py (amt_setzen) und kern/vt/block3.py (pol_lager). Gegenprobe Kulanu 2019. In den Läufen 0 und 35 steht Kulanu im Lager des Likud, in Lauf 27 nicht, weil dort keiner der beiden Führenden regiert (der zweite Führende war fälschlich die Partei Bennett, siehe Punkt 3, Frage DH). Die Arbeitspartei 2020 ist durch die Regel gedeckt (regiert sie mit beiden Führenden, entscheiden die Positionen), in den Läufen kam der Fall nicht vor.

### Punkt 2, alle Stellen, an denen ein Lager bestimmt wird

| Stelle | Wozu | Einteilung | Stand |
|---|---|---|---|
| kern/waehler.py amt_setzen | Lager für den Bonus des Amts | Lager | politisch seit 198 und 203 |
| kern/vt/block3.py Auslöser Hürde, Nähe, Platz 1 | gemeinsame Liste nur im eigenen Lager | Lager | politisch seit 204 |
| kern/vt/block3.py Summe, Zeile Lager (plus 10, minus 10) | Liste im oder außerhalb des Lagers | Lager | politisch seit 204 |
| kern/vt/block3.py Kandidat im Lager, Empfehlung (p_empf), Schätzung der Wahl | wer wen stützt | Lager | politisch seit 204 |
| kern/buendnis.py 236 | Verzicht gegen Zusage, Angebot vom größten Partner im Lager | Lager | politisch seit 204 (nutzt dieselbe Tabelle) |
| kern/vt/vtest.py 30, kern/regierung.py 136, kern/listenereignis.py 277, kern/spiel.py 54 | Aufbau der Lagertabelle der Regierungsbildung | Lager | noch Wählermischung, als Nächstes |
| kern/vt/vtest.py 329, kern/koalition.py 459 | Regierungswille, plus 10 im Lager des Verhandlers, sonst minus 10 | Lager | noch Wählermischung |
| kern/vt/vtest.py 796, 1004 | Empfehlung an den Präsidenten | Lager | noch Wählermischung |
| kern/koalition.py 541, 580 bis 603 | Anreiz zur Neuwahl, Lager des Ministerpräsidenten in den Umfragen | Lager | noch Wählermischung |
| kern/milieus.py 96, 432 | Ärger der Wähler beim Eintritt in eine Regierung des anderen Lagers | Lager | noch Wählermischung |
| kern/themen.py 278, kern/politiker.py 1479 | Chance zu regieren oder auf ein Amt im Lager eines Kandidaten | Lager | noch Wählermischung |
| kern/politiker.py 328 | Groll eines Abgeordneten gegen den Chef einer Lagerpartei nach einem Gesetz | Lager | noch Wählermischung |
| kern/kommunal.py 75, 91 | Stadtrat, plus 10 im Lager des Verhandlers | Lager | noch Wählermischung |
| kern/kommunal.py 463, 492 | gemeinsame Liste in der Stadt, gleiches Lager | Lager | noch Wählermischung |
| kern/kommunal.py 679 | Parteien ohne Chance stützen den Bürgermeisterkandidaten des eigenen Lagers | Lager | noch Wählermischung |
| kern/vt/block3.py 61, kern/vt/vtest.py 27, kern/kommunal.py 55 | Beziehungswert, Anteil aus dem Verhältnis der Wählerschaften | passende Wählerschaften | bleibt |
| kern/vt/block3.py Summe, Groll der eigenen Gruppen | Wähler, die den Partner nicht mögen | passende Wählerschaften | bleibt |
| kern/waehler.py amt_setzen und kern/vt/block3.py pol_lager, Ausnahme | Listen, deren Wähler beide Führenden ablehnen, gehören zu keinem Lager | passende Wählerschaften | bleibt (198) |

Die Stellen der Regierungsbildung und der Städte stelle ich als Nächstes um, schrittweise mit den festen Tests, weil die erste Regierung 2015 daran hängt. Gegenprobe erfüllt, keine Liste von Barak mit Yisrael Beiteinu (v198, 0 Listen).

### Punkt 3, Liste Gantz mit Yesh Atid

Gemessen an den Läufen 0, 27 und 35 (uebergabe/diag/gantz_yesh_atid_liste.py, pol_abstaende.py) und an allen 28 Läufen mit erster Wahl 2019 oder 2020.

| Lage an der ersten Wahl | Läufe | Stärke beim Ereignis Listen |
|---|---|---|
| Gantz gründet nicht | 12 | Yesh Atid 11 bis 19 % |
| Liste Gantz mit Yesh Atid | 9 (dazu 1 Lauf an einer späteren Wahl) | Likud vor Gantz in allen 9 |
| Gantz allein, Yesh Atid allein | 7 | Gantz vor dem Likud in allen 7 |

Wer führt das Lager B. Bei den Wählern noch Yesh Atid (sie rechnen mit den Umfragen vor der Gründung, Chance Yesh Atid 0,6 bis 0,9, das ist Frage DE). In der Verhandlung ist Gantz der Stärkste, also Führender des ersten Lagers. Der zweite Führende war in Lauf 35 der Likud, in Lauf 0 das Jüdische Heim und in Lauf 27 die Partei Bennett. Ursache. Der Abstand der Positionen zwischen Likud und Gantz liegt bei 0,16 bis 0,19, die Schwelle für fern bei 0,2 (S). Zum Vergleich 2015, Likud zu Kulanu 0,16, zu Yisrael Beiteinu 0,16, zu Yesh Atid 0,31, zur Arbeitspartei 0,61. Der Abstand allein trennt Gantz also nicht von Kulanu, was sie trennt, ist, dass Kulanu mit Netanyahu regiert. Frage DH unten.

Woran die Liste scheitert. Gantz hat als Erster keinen Auslöser (Regel aus v337, 54, der Erste teilt seine Macht nicht ohne Not), und jede Partei braucht einen eigenen Grund. Lapid allein hätte auch abgelehnt (Summe −1,5 bis −3,9, drei Sitze mehr wiegen den Verlust der Spitze nicht auf), das Gegenangebot mit Rotation im Amt (plus 5,6) hätte die Lücke aber geschlossen, wie echt. Es kommt nur nicht dazu.

Dahinter steht der schwache Likud. In Lauf 0 lag der Likud Anfang 2019 bei 16,8 %, Yesh Atid bei 17,8 %. Nach der Gründung Gantz 14,9 %, Likud 13,8 %, Yesh Atid 9,7 %. Die Regel selbst halte ich für richtig. Falsch ist, dass der Likud hinter Gantz liegt.

### Punkt 5, frühe Wahlen bis Mitte 2018

7 von 28 Läufen, die Prüfung ist grün (vorher 10). Der Unterschied kommt von 202, vorher protestierten die Ultraorthodoxen in 8 Läufen wegen der Sicherheitslage und ihre Parteien gingen. Die 7 Läufe einzeln.

| Lauf | Wahl | Ablauf |
|---|---|---|
| 2 | März 2017 | Likud wirft Shas hinaus, bringt das Auflösungsgesetz ein |
| 21 | Dezember 2016 | Likud wirft Shas hinaus, bringt das Auflösungsgesetz ein |
| 17 | Mai 2018 | Likud wirft UTJ hinaus, löst auf |
| 31 | August 2017 | Likud wirft UTJ und Shas hinaus, holt die Union, die Bestätigung scheitert |
| 32 | Mai 2018 | Likud wirft Yisrael Beiteinu hinaus, löst auf |
| 8 | August 2017 | Bestätigung der Regierung scheitert (Block 65) |
| 13 | April 2016 | die Union bringt das Auflösungsgesetz durch (Block 61) |

In 5 von 7 Läufen beginnt es damit, dass der Likud einen Partner hinauswirft. Das messe ich als Nächstes an den Läufen 2 und 17 (warum er Shas oder UTJ hinauswirft, echt nie geschehen).

### Punkt 6, Herausforderer nur mit echter Chance (205)

Gebaut in kern/politiker.py (aussicht, CHANCE_MIN 0,4, S). Der Herausforderer rechnet die Abstimmung mit denselben Größen wie die Wahl des Vorsitzes durch und tritt nur an, wenn er mindestens 40 % erwartet. Gegenproben erfüllt. Netanyahu wird in 36 Läufen einmal herausgefordert (2023), 2021 und 2022 nie, und hält. Herzog wird bis 2018 in 29 Läufen herausgefordert und in 22 abgewählt.

### Punkt 7, Yisrael Beiteinu

| Lage an der ersten Wahl 2019 oder 2020 | Läufe |
|---|---|
| allein im Ergebnis (4 bis 8 Sitze, Mitte 5) | 12 |
| allein unter der Hürde | 8 |
| auf einer gemeinsamen Liste | 8 |

Ursache gemessen. Mit einer Partei von Gantz liegt Yisrael Beiteinu beim Ereignis Listen bei 2,9 % und am Wahltag bei 2,7 %, ohne sie bei 4,1 % und 4,2 % (echt 4,0 %). In Lauf 0 wählten die Russischsprachigen vor der Gründung zu 37 % Yisrael Beiteinu, zu 37 % Yesh Atid und zu 8 % den Likud, danach zu 40 % Gantz, zu 23 % Yisrael Beiteinu, zu 16 % Yesh Atid und zu 7 % den Likud. Schon nach der Wahl 2015 wählen sie im Spiel zu 34 % Yisrael Beiteinu, zu 29 % Yesh Atid, zu 12 % den Likud und zu 11 % die Union.

Echt (Quellen in uebergabe/quellen_antworten_8_dezember.md). Im April 2019 brachten die russischsprachigen Wähler dem Likud etwa 4 Sitze und Blau-Weiß 2 bis 3 von insgesamt bis zu 16. Im Spiel ist die Mitte bei ihnen also etwa doppelt so stark und der Likud höchstens ein Drittel so stark wie echt. Dahinter steht der Gegenflügel aus 173, säkular-liberale Mitte 40 % des Milieus (S, aus der Selbsteinordnung 30 % Mitte und 10 % links). Wer sich Mitte nennt, wählt dort aber oft rechts.

### Fragen

| Frage | Worum es im Spiel geht | Vorschlag |
|---|---|---|
| DG (202) | Ultraorthodoxe gingen wegen Raketen und Anschlägen auf die Straße und ihre Parteien verließen deshalb die Regierung | Sie protestieren nicht wegen der Sicherheitslage. Gebaut und markiert, frühe Wahlen 10 auf 7 |
| DH | Wer das zweite Lager anführt. Mit Gantz vorn galt der Likud nicht als fern genug, dann führte eine kleine rechte Partei das zweite Lager | Das zweite Lager führt die stärkste Partei, die nicht mit dem Ersten regiert und deren Positionen ihm nicht ganz nah sind (Schwelle 0,1 statt 0,2, S). Ich baue es markiert und messe |
| DE (offen seit 19:45 Uhr) | Die Parteien rechnen beim Ereignis Listen noch mit dem alten Bonus aus den Umfragen vor der Gründung von Gantz | wie vorgelegt, mit DE entsteht die Liste in 9 bis 11 Läufen |
| DI | Russischsprachige wählen im Spiel zu rund 40 % die Mitte, echt deutlich weniger. Das kostet den Likud Sitze und drückt Yisrael Beiteinu unter die Hürde, sobald Gantz antritt | Gegenflügel der Russischsprachigen von 40 % auf 20 % (S). Verschiebt die Startwahl, deshalb erst nach deiner Antwort im Standard. Ich messe es als Variante mit eigener Eichung |

## Stand 8. Dezember, 19:45 Uhr (Messungen zu den offenen Fragen)

Standard ist v193 (36 Läufe, 1112 Sekunden, feste Tests grün), gleich v191 plus die Bedingung, dass Listen in Not nur im selben politischen Lager entstehen. Seit 18:20 Uhr ist nichts Neues in den Standard gegangen. Gemessen wurden drei Varianten und ein Wert, den ich wieder zurückgenommen habe.

### Das Kritische zuerst

1. Die feste Prüfung der Richtungen setzt der Stärke der Sammlung eine enge Grenze. Ab 1,3 wählen im Flügel der Kahanisten die Pragmatischen eine gemäßigte Partei vor Tkuma (Umkehrung, rot), auch wenn Prinzipientreue und Kompromisslose gar nicht mehr mitziehen. Grün bleibt die Prüfung nur bis etwa 1,25, und nur mit kleineren Gewichten für Prinzipientreue und Kompromisslose. Tabelle unten, Frage DD.
2. Frühe Wahlen bis Mitte 2018 bleiben bei 10 von 28 Läufen (rot). Mein Versuch, den Abzug bei Ermittlungen von 10 auf 5 zu senken (201), brachte nichts (12 von 28) und ist zurückgenommen. An acht Läufen einzeln gemessen, es gibt keine einzelne Ursache.
3. Likud und arabische Listen wie bisher außerhalb des Bands.

### Varianten

| Größe | v193 Standard | v194 (DE) | v196 (DB und DE) |
|---|---|---|---|
| Werte außerhalb des Bands | 10 | 11 | 11 |
| Liste Gantz mit Yesh Atid, Läufe (davon Gantz vorn) | 4 (2) | 9 (8) | 11 (9) |
| Gantz allein, Läufe | 13 | 6 | 6 |
| Mittepartei über 30 (Läufe) | 2 | 2 | 2 |
| Listen von Barak mit Yisrael Beiteinu (Läufe) | 13 (6) | nicht gezählt | 0 (0) |
| Listen von Barak mit Meretz, mit Gantz oder Yesh Atid | 15, 18 | | 15, 18 |
| Wahlen ab 2016 mit Likud und Kulanu auf einer Liste | 12 von 155 | | 7 von 154 |
| Regierung ohne Likud | 13 | 14 | 7 |
| Netanyahu gestürzt | 1 | 0 | 0 |
| Frühe Wahl bis Mitte 2018 | 10 von 28 | 10 von 28 | 10 von 28 |
| Dauer in Sekunden | 1112 | 1075 | 990 |

DE, warum die Liste der Mitte nicht entstand. Gantz gründet ein bis zwei Wochen vor dem Ereignis Listen. Die Wähler rechnen dann noch mit den Umfragen von vorher, in denen Yesh Atid das Lager führt (Chance 0,8, Gantz 0,1). Die Stärke von Yesh Atid enthält diesen alten halben Bonus, und die Schätzung der Parteien rechnete ihn weiter. Lapid sah sich allein bei 12 bis 13 Sitzen, an der Wahl verliert Yesh Atid neben Gantz im Mittel 3,9 Sitze. Der Vorschlag zieht den alten halben Bonus je Partei ab und rechnet den vollen nach den neuen Chancen dazu. Die Liste entsteht dann in 9 statt 4 Läufen, in 8 mit Gantz vorn, mit 22 bis 30 Sitzen.

DB, Nähe nur im selben politischen Lager. Keine Liste von Barak mit Yisrael Beiteinu mehr, deine Gegenprobe ist damit erfüllt. Barak geht mit Meretz (15 Listen) oder mit Gantz und Yesh Atid (18). Likud und Kulanu stehen noch in 7 von 154 Wahlen auf einer Liste (vorher 12, echt einmal in fünf Wahlen).

### Stärke der Sammlung und die feste Prüfung der Richtungen

| Stärke | Gewicht prinzipientreu | Gewicht kompromisslos | Meretz ohne Ausgangswert (Grenze 3,25 %) | Prüfung |
|---|---|---|---|---|
| 1,0 | 0,5 | 0,25 | 3,76 | grün (Standard) |
| 1,25 | 0,5 | 0,25 | 3,42 | rot, Umkehrung bei prinzipientreuen Nationalreligiösen |
| 1,25 | 0,25 | 0,1 | 4,01 | grün |
| 1,3 bis 1,45 | 0,25 | 0,1 | 3,96 bis 3,83 | rot, Kahanisten wählen gemäßigt vor Tkuma |
| 1,5 | 0,5 | 0,25 | 3,09 | rot |
| 1,5 | 0,25 | 0 | 3,89 | rot, Kahanisten |
| 2 | 0,5 | 0,25 | 2,49 | rot |
| 2 | 0,125 | 0 | 3,85 | rot, Kahanisten |
| 2 | 0 | 0 | 4,21 | rot, Kahanisten |

Meretz lässt sich über die Gewichte schützen, die Umkehrung bei den Kahanisten nicht, sie kommt von den Pragmatischen dieses Flügels. Die Variante mit 1,25, 0,25 und 0,1 läuft als v197 mit eigener Eichung (die Eichung ist dort stabil, kein Kippen).

### Frühe Wahlen, einzeln gemessen (acht Läufe, erster Partner, der geht oder fliegt)

| Lauf | Wer, wann | Verlauf der Zufriedenheit |
|---|---|---|
| 0 | UTJ fliegt Januar 2018 | Ermittlung Netanyahu −5, Ermittlung Deri −15, sechs Wochen je −4 (Ärger der Basis, Herbst 2016), −16 im November 2017, Anklage Netanyahu −12 |
| 15 | UTJ fliegt Januar 2018 | Ermittlung Deri −10, Urteil zum Wehrdienst und Anklage Netanyahu −10, Stand 25 |
| 21 | UTJ fliegt August 2016 | Ermittlung Bennett −10, Protest der Ultraorthodoxen −16, dann je −4 |
| 31 | UTJ fliegt September 2016 | −16 im August 2016 (Ärger der Basis) |
| 35 | Shas fliegt Januar 2017 | Ermittlung −10, sieben Wochen je −4 im Frühjahr 2016, Ermittlungen Netanyahu und Barkat −6 und −12 |
| 2 | Shas fliegt Juli 2016 | Ermittlungen Shalom und Netanyahu −10 und −4 |
| 8 | Shas geht Dezember 2016 | Ermittlungen Bennett und Netanyahu −14, −10, Konversion −10 |
| 32 | Yisrael Beiteinu fliegt Januar 2017 | −10 im August 2016 |

Der Ärger der eigenen Basis (minus 5 je Stufe und Woche, wenn die Empörung eines Zielmilieus steigt) und die Ermittlungen tragen etwa gleich viel. Bei den Ultraorthodoxen steigt die Empörung auch wegen der Sicherheitslage (Protest der Ultraorthodoxen wegen Sicherheit, Stufe 2, während der Anschlagswelle 2015 und 2016), echt haben Shas und UTJ die Koalition darüber nicht belastet. Das wäre der nächste Punkt zum Messen.

### Fragen an dich (ich arbeite weiter)

- **DB, Nähe nur im selben politischen Lager.** Gemessen, Gegenprobe erfüllt, Nebenwirkung klein. Vorschlag ja.
- **DE, die Schätzung der Parteien zieht den schon enthaltenen Bonus ab.** Gemessen, die Liste mit Gantz vorn entsteht in 8 bis 9 statt 2 Läufen. Vorschlag ja. Die Liste bleibt bei 22 bis 30 Sitzen, die 35 hängen an der Stärke der Sammlung.
- **DD, Stärke der Sammlung.** Mit der festen Prüfung geht höchstens 1,25 mit kleineren Gewichten. Für mehr müsstest du entscheiden, ob die Pragmatischen im Flügel der Kahanisten in einem knappen Rennen den Likud vor Tkuma wählen dürfen. Echt gewann der Likud 2015 und 2019 in den letzten Tagen genau solche Wähler (Belege stehen in deiner Entscheidung AR zu den Nationalreligiösen). Mein Vorschlag, die Zelle so prüfen wie bei den pragmatischen Nationalreligiösen (Likud und die Partei des Flügels beide vorn), dann wäre Stärke 1,5 bis 2 mit kleinen Gewichten für Prinzipientreue und Kompromisslose prüfbar. Das ist deine Prüfung, ich ändere sie nicht.
- **Kulanu im Lager** wie um 18:20 Uhr gefragt.

## Stand 8. Dezember, 18:20 Uhr (deine Antworten von 17:00 Uhr)

Standard ist v191 (36 Läufe, 1010 Sekunden ohne Nebenlast, feste Tests grün). Darin die politischen Lager (198), der Rückhalt in der eigenen Partei (199), die gelockerte Inhaltsprüfung in der Not (200) und Barak bei Sicherheit −20 (197). Danach kam noch die Bedingung dazu, dass Listen in Not nur innerhalb eines politischen Lagers entstehen (Teil von 200), der Standard damit läuft als v193.

### Das Kritische zuerst

1. Die neue Lagerregel hat die Startwahl verschoben (Likud 23 statt 30 Sitze), weil die alte Regel Yesh Atid zum Start ins Lager des Likud stellte und die Eichung darauf stand. Der Wahltag ist neu geeicht (6 Runden), 28 von 36 Läufen treffen jede Liste auf einen Sitz (vorher 29, Ziel 30), Block 60 bis 62 in 32 von 36.
2. Frühe Wahlen bis Mitte 2018 jetzt in 10 von 28 Läufen mit Block ab 61 (rot, vorher 7 von 31). Ursachen wie bisher (der Likud wirft UTJ und Shas hinaus, in 3 Läufen verlässt die Union die erste Regierung). Noch nicht einzeln gemessen, ob die neue Lagerregel dazu beiträgt.
3. Der Likud bleibt mit Stärke 1 unter dem Band (25, 24, 23, 2022 18). Mit Stärke 2 kommt er ins Band (Mitte 30, 29, 23,5), aber die feste Prüfung zu Meretz wird rot und die Startwahl wird instabil. Einzelheiten unten, Frage DD.
4. Barak steht weiter mit Yisrael Beiteinu auf Listen (v191 7 Läufe, mit der Lagerbedingung in der Not noch 5). Der Weg läuft jetzt über den Auslöser Nähe, nicht mehr über die Not. Frage DB.
5. Die gemeinsame Liste von Gantz und Yesh Atid entsteht nur noch in 4 Läufen (v189 8). Noch nicht gemessen, warum.

### Vergleich

| Größe | v189 | v191 (Lager, Rückhalt, Not, Barak) | v192 (dazu Stärke 2, eigene Eichung) |
|---|---|---|---|
| Werte außerhalb des Bands | 11 | 10 | 7 (5 arabische Listen, 2 Startwahl) |
| Dauer in Sekunden | 1153 | 1010 | 1123 |
| Likud erste Wahl 2019, Mitte (echt 35) | 24 | 24 | 29 |
| Netanyahu gestürzt (Grenze 9) | 10 | 1 | 1 |
| Mittepartei über 30 (Läufe) | 3 | 2 | 4 |
| Läufe mit 4, mit 5 oder mehr Wahlen 2019 bis 2022 | 1, 0 | 1, 0 | 2, 0 |
| Liste Gantz mit Yesh Atid (Läufe) | 8 | 4 | 4 |
| Gantz allein an der Wahl, Mitte | 15,5 | 17 | 18 |
| Regierung ohne Likud | 10 | 15 | 13 |
| Frühe Wahl bis Mitte 2018, Block ab 61 | 7 von 31 | 10 von 28 (rot) | 10 von 19 (rot) |
| Startwahl, Block 60 bis 62 | 33 von 36 | 32 von 36 | 31 von 36 (rot, Likud Mitte 27) |

### Sitze nach Familien, erste Wahl 2019 (Mittel)

| Familie | v189 | v191 | v192 (Stärke 2) | echt April 2019 |
|---|---|---|---|---|
| Likud | 27,1 | 27,0 | 31,4 | 35 |
| Mitte | 22,9 | 25,4 | 25,5 | 35 |
| Links | 17,1 | 17,5 | 15,4 | 10 |
| Ultraorthodoxe | 16,9 | 16,7 | 15,9 | 16 |
| Nationalreligiöse | 12,1 | 10,5 | 10,7 | 5 (dazu 6 % unter der Hürde) |
| Arabische Listen | 11,4 | 11,7 | 11,9 | 10 |
| Kulanu | 8,2 | 7,7 | 6,6 | 4 |
| Yisrael Beiteinu | 3,3 | 2,2 | 1,9 | 5 |

### Punkt 1, Lager nach der politischen Lage (198)

Gebaut wie entschieden. Das zweite Lager führt die stärkste Liste, deren Positionen der stärksten fern stehen (Abstand ab 0,2, S), jede andere Liste geht zu dem Führenden, dem ihre Positionen näher stehen. Abstand wie in der Verhandlung, gemessen an der Partei an der Spitze der Liste. Die Ausnahme für Listen, deren Wähler beide ablehnen, bleibt. Gegenproben erfüllt (2015 Union, Yesh Atid, Meretz im Lager B, Kulanu, Jüdisches Heim, Yisrael Beiteinu im Lager A, Knappheit zum Start 0,92 statt 0,57). Zwei Grenzfälle. Kulanu liegt 2015 nur knapp näher am Likud (0,16 gegen 0,17 zur Arbeitspartei) und fällt neben Gantz (0,05) oder Yesh Atid (0,11) als Führendem ins andere Lager, echt stand Kahlon 2019 bei Netanyahu. Die Schwelle 0,2 trennt Gantz (0,24) nur knapp von Kulanu und Yisrael Beiteinu (0,16).

### Punkt 2, Sammlung nach Anteil und Stärke 2

Die Sammlung wirkt schon nach Anteil. Der Bonus für das Amt zählt bei Pragmatischen voll, bei Prinzipientreuen halb, bei Kompromisslosen zu einem Viertel (kern/waehler.py, amt_matrix, dieselben Gewichte wie beim Kandidaten, im Standard an).

Stärke 2 als Variante (v192). Die Eichung des Wahltags schwingt mit der üblichen Schrittweite (Union 8, 27, 10, 26, 14, 23 % von Runde zu Runde, Meretz 6, 1, 8, 2, 7, 3 %), das Lager B kippt zwischen der Union und Yesh Atid mit Meretz. Mit einem Drittel der Schrittweite läuft sie ein (12 Runden), ein Lauf von 36 kippt trotzdem (Union 10,6 %, Yesh Atid 18,1 %). Ergebnis. Likud ab 2019 im Band (erste Wahl Mitte 30, 2020 29, 2022 23,5), rechter Block 2022 im Band, Links 15 statt 17,5, Meretz fehlt 2019 bis 2022 in 2 von 58 Wahlen (Standard 3 von 54). Die Mitte gewinnt nichts (25,5), weil sie auf Gantz und Yesh Atid verteilt bleibt. Die feste Prüfung zu Meretz wird rot (ohne Ausgangswert 2,49 %, Grenze 3,25, im Standard 3,76), dazu zwei Abweichungen im selben Test (bei den Kompromisslosen des Friedenslagers liegt die Arbeitspartei vor Meretz, 51,9 zu 46,5 %, in der liberalen Mitte liegt die Arbeitspartei vor Yesh Atid). Die Startwahl ist nach meiner Eichung noch nicht genau (Likud Mitte 27).

### Punkt 3, Rückhalt in der eigenen Partei (199)

Gebaut. Der Rückhalt ist die Beliebtheit ohne Verfahren und Abnutzung plus der Abstand aus den Startdaten (Netanyahu 80, sonst gleich der Beliebtheit). Gegen einen Chef mit Rückhalt ab 70 (S) zählt die Herkunft eines Herausforderers nicht. Gemessen v191. Netanyahu wird in 36 Läufen 148 mal herausgefordert und hält 147 mal, gestürzt in 1 Lauf. Herzog wird in 24 von 36 Läufen gestürzt (21 davon 2016, echt Juli 2017). Offen an der Gegenprobe „unangefochten 2021 bis 2022“. In diesen beiden Jahren gibt es 26 Herausforderungen in 36 Läufen, er gewinnt sie, aber sie finden statt. Echt gab es 2012, 2014 und 2019 aussichtslose Herausforderer, danach keinen.

### Punkt 4, Barak und die Not an der Hürde (197, 200)

Barak bei Sicherheit −20, er bekommt die Russischsprachigen nicht mehr als Zielmilieu. In der Not gilt für das Gespräch das doppelte Fenster, und die Liste entsteht nur innerhalb eines politischen Lagers (dieselbe Einteilung wie in 198, die Partei steht bei dem der beiden Führenden, dem ihre Positionen näher sind). Gemessen an Lauf 0. Barak und Danon (Sicherheit −20 gegen 80) hatten vorher beide den Auslöser Hürde und eine gemeinsame Liste, jetzt keinen. Barak mit Meretz bleibt in der Not möglich. Listen mit Barak über alle Läufe.

| Partner | v189 | v191 | v192 (mit Lagerbedingung) |
|---|---|---|---|
| Yisrael Beiteinu | 30 Listen, 10 Läufe | 16, 7 Läufe | 14, 5 Läufe |
| Gantz oder Yesh Atid | 13 | 19 | 9 |
| Meretz | 9 | 14 | 1 |

Die Gegenprobe ist nicht erfüllt. Die Liste mit Yisrael Beiteinu entsteht jetzt über den Auslöser Nähe. Der verlangt ein gemeinsames Lager nach der Wählermischung (Säkulares Zentrum und Russischsprachige haben Verhältnis 0, das reicht), Beziehungswert ab 60 (hier 69) und das Gespräch, und das Gespräch prüft nur Achsen mit Gewicht zusammen ab 5. Baraks Partei hat bei Sicherheit Gewicht 1, Yisrael Beiteinu 3, geprüft wird nur Religion.

### Fragen an dich (ich arbeite weiter)

- **DB, Nähe nur im selben politischen Lager (hinter Schalter, aus, Messung folgt mit v194).** Auch der Auslöser Nähe verlangt, dass beide Parteien politisch im selben Lager stehen, wie jetzt in der Not. Das beendet Barak mit Yisrael Beiteinu. Nebenwirkung, Kulanu steht neben Gantz oder Yesh Atid politisch im anderen Lager als der Likud, die Liste Likud mit Kulanu über die Nähe fiele dann weg (im Spiel bisher in etwa jeder dritten Wahl, echt einmal, September 2019). Vorschlag ja.
- **DD, Stärke der Sammlung.** Mit 2 kommt der Likud ins Band, die Prüfung zu Meretz wird rot und der Start wird kippelig. Du hast gesagt, die Prüfung bleibt. Dann geht 2 so nicht. Mein Vorschlag, ich messe als Nächstes 1,5 und dazu die Variante, in der die Sammlung bei Prinzipientreuen nur ein Viertel statt die Hälfte zählt (dann halten Ideologieparteien ihre Stammwähler, und die Prüfung könnte grün bleiben). Sag, wenn du es anders willst.
- **Kulanu im Lager.** Nach den Positionen steht Kulanu fast in der Mitte zwischen Likud und Arbeitspartei. Soll für Parteien, die mit einem der beiden Führenden regieren, die Koalition den Ausschlag geben (für oder gegen den Kandidaten im wörtlichen Sinn)? Vorschlag ja, als Zusatz zu 198, noch nicht gebaut.

## Stand 8. Dezember, 17:00 Uhr (deine Antworten von 16:07 Uhr)

Standard ist v189 (36 Läufe, 1153 Sekunden, ohne Nebenlast gemessen, feste Tests grün). Darin CX (195), CW (193), die Stärke der Beweise einer Altlast (196), sechs Monate Halbwertszeit und die Berichtigung 194.

### Das Kritische zuerst

1. Der Likud liegt ab 2019 in allen fünf Wahlen unter dem Band (Mitte 25, 23,5, 21, 21,5, 18, echt 35, 32, 36, 30, 32), der rechte Block 2022 bei 51,5 (echt 64). An der ersten Wahl 2019 fehlen beiden großen Listen je etwa 8 Sitze, die kleinen Parteien ihrer Lager halten sie (Tabelle unten). Das gilt auch in den Läufen mit gemeinsamer Liste der Mitte (Liste 27, Union 10, Meretz 6,5, Likud 27, Kulanu 7). Die Sammlung hinter den beiden Kandidaten ist zu schwach.
2. Netanyahu gestürzt in 10 Läufen (rot, Grenze 9). Gemessen, siehe Punkt 3. Es liegt nicht mehr an der Beliebtheit.
3. Die gemeinsame Liste entsteht in 8 von 21 Läufen (mit CX, vorher 7), mit 14 bis 35 Sitzen, Mitte 27. Deine Gegenprobe (Gantz an der Spitze, etwa 35) ist nicht erfüllt.
4. Mehr Anklagen allein bringen kein Patt. In der Variante v188 stand Netanyahu an der ersten Wahl 2019 in 15 von 32 Läufen unter Ankündigung oder Anklage, die meisten Wahlen 2019 bis 2022 blieben 4. Unter Anklage hat rechts in 7 Läufen eine eigene Mehrheit, in 5 führt die Mitte eine Regierung mit dem Likud als Partner.
5. Beobachtung. Im Wahlkampf 2019 zählt die Regel zur Wahl des Regierungschefs die Arbeitspartei zum Lager des Likud, sobald Gantz das andere Lager führt (Lauf 26). Die Regel 93 teilt nach der Wählermischung, die Union hat 2019 zu 38 % traditionelle Wähler (2015 21 %), ihr Verhältnis zur Mischung des Likud ist 0,83, zu der von Gantz 0,68. Folge, die Knappheit des Rennens fällt auf 0,5 bis 0,75. Noch kein Vorschlag.

### Vergleich

| Größe | v186 | v187 (mit CX) | v188 (Altlast, Einstellung ein Fünftel) | v189 (Standard, CX und 196) |
|---|---|---|---|---|
| Werte außerhalb des Bands | 11 | 11 | 8 | 11 |
| Dauer in Sekunden | 1182 | 1273 | 1127 | 1153 |
| Likud erste Wahl 2019, Mitte (echt 35) | 26 | 24 | 26 | 24 |
| Netanyahu gestürzt (Grenze 9) | 8 | 9 | 8 | 10 |
| Mittepartei über 30 (Läufe) | 3 | 3 | 4 | 3 |
| Läufe mit 4, mit 5 oder mehr Wahlen 2019 bis 2022 | 1, 1 | 0, 0 | 1, 0 | 1, 0 |
| Liste Gantz mit Yesh Atid (Läufe) | 7 | 9 | 5 | 8 |
| Regierung ohne Likud | 10 | 9 | 14 | 10 |
| Frühe Wahl bis Mitte 2018, Block ab 61 | 7 von 31 | 7 von 31 | 8 von 31 (rot) | 7 von 31 |

### Sitze nach Familien an der ersten Wahl 2019 (Mittel über die Läufe, v189)

| Familie | Spiel | echt April 2019 |
|---|---|---|
| Likud | 27 | 35 |
| Mitte (Yesh Atid, Gantz, Barak) | 23 | 35 |
| Links (Union, Meretz) | 17 | 10 |
| Ultraorthodoxe | 17 | 16 |
| Nationalreligiöse (mit Bennett, Zehut) | 12 | 5, dazu 6 % der Stimmen unter der Hürde |
| Arabische Listen | 11 | 10 |
| Kulanu | 8 | 4 |
| Yisrael Beiteinu | 3 | 5 |

Vom Ereignis Listen bis zur Wahl gewinnt der Likud im Spiel 4,7 Sitze, echt lagen die Umfragen acht Wochen vor der Wahl bei 28 bis 30 und das Ergebnis bei 35. Im Code steht dazu eine alte Messung. Die Stärke des Bonus für das Amt wurde von 0,8 bis 3 abgetastet, bei 2 erklärt das Modell die Wahl 2015 am besten (kleinste Ausgangswerte), sie steht auf 1,0, weil ab 1,1 Meretz ohne Ausgangswert unter die Hürde fällt (feste Prüfung). Variante mit 2 läuft (v190), als Messung für eine Frage an dich, nichts davon geht ohne dich in den Standard.

### Punkt 3, Stürze Netanyahus (gemessen, Vorschlag unten)

Gemessen an 6 Läufen mit Sturz (uebergabe/diag/netanyahu_stoesse.py, vorsitzwahl_teile.py), 20 Wahlen des Vorsitzes mit ihm als Amtsinhaber.

Woher der Verfall der Beliebtheit kommt.

| Anlass | Summe der Stöße je Lauf |
|---|---|
| Ermittlung und Anklage | −15 bis −20 |
| Abnutzung im Amt | −3 bis −8 |
| Fehltritt und gute Tat (Zufall) | −3 bis +18 |
| Wahlergebnis gegen die Umfragen | −1 bis +5 |
| Regierungsbilanz (Laune aller Milieus) | −1 bis +2 |

Der Verfall von 60 auf 34 bis 53 kommt fast ganz aus Verfahren und Abnutzung. Beides zählt in der Abstimmung der eigenen Partei nicht (133, seit 194 auch der ganze Stoß). Sein Wert in der Abstimmung liegt bei allen 20 Wahlen bei 53 bis 67, also um den Startwert 60. Zu deiner Frage. Außer den Verfahren zählt nichts, was nur das andere Lager ihm vorwirft. Aber die Beliebtheit selbst ist ein landesweiter Wert. Ein Herausforderer mit landesweit 54 bis 59 steht bei den Mitgliedern fast gleichauf mit ihm, echt lag er unter Mitgliedern des Likud weit vorn (Umfragen im November 2019 81 bis 89 % gegen Sa'ar, Ergebnis am 26. Dezember 2019 72,5 zu 27,5 %).

Woran er dann stürzt (Summen nach Mitgliedern gewichtet).

| Wahl | Netanyahu | Herausforderer | Ergebnis | Was fehlt |
|---|---|---|---|---|
| Lauf 3, Mai 2016, Ministerpräsident nach Wahlsieg | 119,9 (Amt und Bilanz +26) | Sa'ar 86,6 | 100 zu 0 | |
| Lauf 12, Oktober 2019, Ministerpräsident | 109,6 (Amt +15) | Sa'ar 86,9 | 100 zu 0 | |
| Lauf 3, August 2022, Ministerpräsident, Umfragen schwach | 94,9 (Amt +15, Umfragen −13,6) | Minister aus dem Nachwuchs 86,5 | 48 zu 52, Sturz | Herkunft |
| Lauf 9, Mai 2022, Ministerpräsident, Umfragen schwach | 87,8 (Umfragen −10,2, Groll −5,7) | Minister aus dem Nachwuchs 84,9 | 47 zu 53, Sturz | Herkunft |
| Lauf 4, Juli 2021, ohne Amt | 80,7 (Umfragen −5,5, Groll −4) | 80,5 und 81,8 | 39 zu 50, Sturz | Amt |
| Lauf 12, Oktober 2023, Oppositionsführer | 74,1 (Umfragen −7,9) | Galant 83,9 | 0 zu 100, Sturz | Amt |

Drei Dinge entscheiden. Erstens der Bonus des Ministerpräsidenten (15) und die Bilanz der Sitze (bis 15) fallen weg, sobald er das Amt verliert oder die Wahl nicht gewinnt. Zweitens der Abzug für schwache Umfragen (bis 15), und der Likud ist im Spiel ab 2019 zu schwach (Punkt 1 oben), ein Teil der Stürze ist also Folge davon. Drittens die Herkunft. Netanyahu steht in den Startdaten im Milieu Säkulare Peripherie, 52 % der Mitglieder des Likud sind Traditionelle. Ein Herausforderer aus dem Milieu Traditionelle bekommt dort 10 Punkte, er nicht. Liegt er im Schnitt weniger als etwa 10 vorn, verliert er die traditionellen Gruppen und damit die Wahl. Die Zahl der Wahlen des Vorsitzes passt (3 bis 5 je Lauf in acht Jahren, echt 2012, 2014, 2019).

### Punkt 5, Barak mit Yisrael Beiteinu

In v189 in 10 Läufen (30 Listen), mit Gantz oder Yesh Atid 13 Listen, mit Meretz 9. Ursache gemessen (Läufe 9 und 30). Mit Sicherheit +10 liegt Barak im Gegenflügel der Russischsprachigen (säkular-liberale Mitte, Sicherheit 0 bis 40) und bekommt sie als zweites Zielmilieu. Seine Partei gilt damit zur Hälfte als russischsprachig und steht mit Yisrael Beiteinu in einem Lager. Sind beide in Not an der Hürde, überspringt das die Prüfung des Gesprächs, die Abstände bei Sicherheit (10 gegen 75) und Freiheit (−40 gegen 60) sieht niemand. Mit Meretz rechnet sich die Liste für Barak fast gleich (48,7 gegen 50,5), Yisrael Beiteinu bietet nur mehr (16,0 gegen 2,3). Gebaut und markiert (197). Baraks Sicherheit in den Startdaten −20 statt +10, zwischen Lapid und Herzog. Echt ging er am 25. Juli 2019 mit Meretz und Shaffir zur Demokratischen Union zusammen. Wirkung über 36 Läufe im nächsten Stand.

### Punkt 6, Laufzeit

1153 Sekunden ohne Nebenlast (v189), 1127 in der Variante v188.

### Fragen an dich (ich arbeite weiter)

- **DA, Rückhalt in der eigenen Partei (Vorschlag, noch nicht gebaut).** In der Abstimmung der eigenen Partei zählt nicht die landesweite Beliebtheit, sondern ein eigener Wert für das Ansehen bei den eigenen Leuten. Für die Chefs von 2015 kommt er aus den Startdaten, mit Quelle, für alle anderen ist er zum Start gleich der Beliebtheit. Er bewegt sich mit Wahlergebnis, Bilanz und Fehltritten, nicht mit Verfahren und Abnutzung. Netanyahu etwa 80 (S). Damit hätte er alle vier gemessenen Stürze überstanden (rund 15 Punkte mehr). Gegenprobe Herzog, der 2017 als Amtsinhaber in der ersten Runde ausschied (16,7 %), sein Wert bliebe niedrig. Die Alternative wäre, nur die Herkunft zu ändern (Netanyahu als Traditioneller führen), das träfe aber auch die Wähler.
- **CZ, Baraks Sicherheit −20 (gebaut, markiert, 197).** Vorschlag ja, wenn die Messung im nächsten Stand die Listen mit Yisrael Beiteinu beendet.
- **Stärke der Sammlung (Messung läuft).** Folgt mit v190.

## Stand 8. Dezember, 15:40 Uhr (deine Antworten von 13:53 Uhr)

Standard ist jetzt v186 (36 Läufe, 1182 Sekunden bei laufender Nebenmessung). Feste Tests grün. Der Zwischenstand, den ich mit „15:10 Uhr“ überschrieben habe, ging gegen 14:45 Uhr raus.

### Das Kritische zuerst

1. Der Likud liegt ab 2019 in allen fünf Wahlen unter dem Band (Mitte 26, 25, 24, 23, 22, echt 35, 32, 36, 30, 32). Mit drei Monaten Halbwertszeit (v184) war es nur 2020. Die sechs Monate folgen deiner Vorgabe zu CP und halten Gantz bis zur Wahl (allein Mitte 17 statt 10,5 Sitze), sie halten aber auch Bennett (5 bis 20) und Sa'ar (5 bis 22) groß, und das kostet den Likud.
2. Die gemeinsame Liste von Gantz und Yesh Atid entsteht in 7 von 21 Läufen, obwohl Gantz beim Ereignis Listen in 15 Läufen um mindestens 30 % größer ist. Lapids Rechnung in drei Läufen zerlegt. Er verliert die Spitze (minus 10), gewinnt 1 bis 2 Sitze (plus 3 bis 4) und fast nichts beim Amt, weil die Liste die Chance zu regieren kaum hebt (6 auf 8 %). Bis zur Wahl verliert Yesh Atid dann im Mittel 3,3 Sitze, das sieht die Schätzung der Parteien nicht (Frage CX, Variante läuft).
3. An der ersten Wahl 2019 steht Netanyahu nur in 7 von 27 Läufen unter Ankündigung oder Anklage, in 9 ist die Ermittlung eingestellt, in 7 läuft sie noch, in 3 hat sie nicht begonnen. Ohne Anklage tritt die Mitte in 15 von 20 Läufen in seine Regierung ein, mit Anklage in 2 von 7. Das Patt entsteht fast nur mit Anklage (Lauf 32, fünf Wahlen von September 2019 bis Dezember 2021, dreimal keine Regierung). Dazu Frage CY.
4. Barak steht in 12 Läufen irgendwann auf einer Liste mit Yisrael Beiteinu, zum Teil an der Spitze. Ursache gemessen (Lauf 30). Barak bekommt nach der Regel für Personenparteien die Russischsprachigen als zweites Zielmilieu, das Gespräch prüft nur Achsen mit Gewicht zusammen ab 5, bei den beiden nur Religion (minus 60 und minus 70). Sicherheit (10 gegen 75) und Freiheit (minus 40 gegen 60) werden nicht geprüft. Der Egoist Barak rechnet die Spitze dreifach (44 Punkte), der Strippenzieher Lieberman gibt sie ab. Noch kein Vorschlag.
5. Beim Bauen gefunden und behoben. Im zweiten Spiel desselben Prozesses stürzte das Ereignis Listen ab, wenn eine neue Partei gleichen Namens vor ihrer ersten Wahl verhandelte (ein fester Test wurde rot). Der Verlaufstest war nicht betroffen.

### Vergleich

| Größe | v181 | v183 (CR, CV, CS) | v184 (dazu Dauer bis zum Urteil) | v185 (v184 mit CX) | v186 (v184, sechs Monate, 194) |
|---|---|---|---|---|---|
| Werte außerhalb des Bands | 9 | 10 | 6 | 9 | 11 |
| Dauer in Sekunden | 1222 | 1154 | 1244 (Tests nebenher) | 1321 (Messungen nebenher) | 1182 (Messung nebenher) |
| Likud erste Wahl 2019, Mitte (echt 35) | 24 | 27 | 29 | 28,5 | 26 |
| Netanyahu gestürzt (Grenze 9) | 8 | 8 | 11 | 9 | 8 |
| Mittepartei über 30 (Läufe) | 0 | 1 | 0 | 3 | 3 |
| Läufe mit 4, mit 5 oder mehr Wahlen 2019 bis 2022 | 0, 1 | 0, 0 | 0, 1 | 0, 1 | 1, 1 |
| Gantz allein an der Wahl, Mitte | 8 | 9 | 10,5 | 11 | 17 |
| Liste Gantz mit Yesh Atid (Läufe) | 9 | 8 | 7 | 7 | 7 |
| Regierung ohne Likud | 8 | 11 | 9 | 9 | 10 |
| Frühe Wahl bis Mitte 2018, Block ab 61 | 7 von 31 | 7 von 31 | 7 von 31 | 7 von 31 | 7 von 31 |
| Startwahl, Block 60 bis 62 | 33 von 36 | 33 von 36 | 33 von 36 | 33 von 36 | 33 von 36 |

Außerhalb des Bands in v186. Arabische Listen 2019a, 2020, 2021, 2022, 2026, Likud 2019a, 2019b, 2020, 2021, 2022, rechter Block 2022.

### Stand je Punkt

| Punkt | Stand |
|---|---|
| 1 CR | im Standard (190). Überstimmter Minister im eigenen Ressort, minus 30 |
| 2 CU | als deine Entscheidung eingetragen (189) |
| 3 CS | gebaut (192). Die Probeumfrage rechnet mit dem Rest des Neuheitsbonus am Wahltag. Wer einen Bonus hätte und rechnet, gründet oder geht erst in den letzten 2 Wochen vor dem Ereignis Listen (S), Überzeugte und Abgänge aus Kränkung warten nicht. Gemessen, Gantz gründet in allen Läufen 7 oder 14 Tage vor dem Ereignis Listen, Bennett geht in den Läufen mit vorgezogener Wahl in den zwei Wochen nach dem Beschluss |
| 4 CV | gebaut (191), Ankündigung 6 bis 12 Monate (S), Abzug 60 ab der Ankündigung. Unter Ankündigung oder Anklage tritt die Mitte an der ersten Wahl 2019 in 5 von 27 Läufen in eine Regierung Netanyahu ein (v183, v184, v186 zusammen), ohne in 44 von 60 |
| 5 CT | Bennett allein 5 bis 20 Sitze (Mitte 7), in 1 von 23 Läufen nicht im Ergebnis. Offen, hängt an der Mitte und am Likud |
| 6 | aufgeschlüsselt, Dauer bis zum Urteil geeicht (193), Abstimmung der eigenen Partei berichtigt (194) |

### Punkt 6, wie Netanyahu als Chef des Likud endet (36 Läufe je Stand)

| Ende | v183 (Urteil nach 2 bis 4 Jahren) | v184 (1 bis 10 Jahre) | v186 (dazu 194, sechs Monate) |
|---|---|---|---|
| Verurteilung | 15 | 6 | 10 |
| Tod | 6 | 1 | 7 |
| Sturz | 6 | 11 | 8 |
| bleibt bis 2026 | 9 | 18 | 11 |

Die Prüfung zählt nur Stürze, das Urteil nahm ihn aber in 15 Läufen aus dem Spiel, meist 2020 bis 2024, echt gibt es sieben Jahre nach der Anklage keins. Deshalb die Eichung (Frage CW). Die Zahlen schwanken zwischen den Ständen stark, weil jede Änderung die Würfel verschiebt (Tod 1 bis 7). Von den 11 Stürzen in v184 kamen 6 direkt nach einer Wahl, nach der der Likud das Amt verlor, 8 unter Ankündigung oder Anklage. Beim Nachmessen an Lauf 4 fiel auf, dass 133 („Stöße aus Ermittlung und Anklage zählen in der Abstimmung der eigenen Partei nicht“) nur für das Viertel des Stoßes galt, das in den Ruhewert geht. Berichtigt (194).

### Kampagne der Mitte, vom Ereignis Listen bis zur Wahl (Läufe, in denen Gantz und Yesh Atid getrennt antreten)

| Stand | Gantz | Yesh Atid | Arbeitspartei oder Union | Likud |
|---|---|---|---|---|
| v184, drei Monate | minus 5,5 Sitze | minus 2,8 | plus 2,9 | plus 6 bis 13 |
| v186, sechs Monate | minus 0,3 | minus 3,3 | plus 1,8 | plus 4,7 |

Mit drei Monaten verlor Gantz im Wahlkampf ein Drittel, das war der Anlass für die sechs Monate. Die Sammlung hinter dem Regierungschef kommt beim Likud an, die hinter dem Herausforderer gleicht bei Gantz gerade den Verfall des Bonus aus.

### Fragen an dich (ich arbeite weiter)

- **CW (eingebaut, an, dein Auftrag aus Punkt 6).** Von der Anklage bis zum Urteil 1 bis 10 Jahre statt 2 bis 4, kurze Verfahren häufiger, die Hälfte unter 3,2 Jahren. Echte Fälle Lieberman etwa 1 Jahr, Katsav knapp 2, Olmert 2,2 und knapp 3, Deri etwa 6, Netanyahu über 7 ohne Urteil. Vorschlag ja.
- **CX (hinter Schalter, aus).** Beim Ereignis Listen schätzen die Parteien die Wahl laut Doc (25) mit der Regel der Wähler. Die Wähler rechnen seit 176 mit der Koordination im Lager, die Schätzung der Parteien noch mit der alten Regel. Mit drei Monaten Halbwertszeit änderte die Umstellung nichts an der Liste (v185, 7 Läufe). In Lauf 17 mit sechs Monaten hebt sie Lapids Summe von minus 13,2 auf minus 9,5 und die Liste entsteht. Variante mit sechs Monaten läuft (v187). Vorschlag folgt mit der Messung.
- **CY (hinter Schalter, aus).** Eine Altlast sind echte Taten aus den Startdaten. Nach 157 wird ihre Ermittlung wie jede zur Hälfte eingestellt, bei Netanyahu bis zur ersten Wahl 2019 in 9 von 27 Läufen. Vorschlag, die Ermittlung einer Altlast wird nur zu einem Fünftel eingestellt (S). Vorbilder Netanyahu (alle drei Fälle angeklagt) und Deri (Vergleich 2022). Messung folgt.
- **Halbwertszeit sechs Monate.** Nach deiner Vorgabe eingebaut. Der Preis steht oben unter 1. Wenn dir der Likud wichtiger ist als Gantz allein, sind drei Monate der bessere Stand, die Liste entsteht in beiden gleich selten.

## Stand 8. Dezember, 11:45 Uhr (deine Antworten von 8:49 und 11:01 Uhr)

Das Kritische zuerst.

1. Die Abschlussbedingung ist nicht erfüllt. Stand v177 (alles Entschiedene im Standard). 8 Werte außerhalb des Bands, Mittepartei über 30 Sitze in 0 Läufen, 5 Wahlen 2019 bis 2022 in 1 Lauf, Netanyahu gestürzt in 11 Läufen (rot, zu oft), Startwahl 29 von 36.
2. Die Kette, die du beschreibst (Lieberman geht, Koalition mit 61 Sitzen löst auf, Gantz gründet danach, gemeinsame Liste vor dem Stichtag) entsteht nur in einzelnen Läufen. Die erste Wahl nach 2015 liegt in 5 Läufen zwischen Januar und September 2019 (vorher 0), in 21 Läufen weiter am regulären Termin. Grund, gemessen. Yisrael Beiteinu tritt mit CN in 27 Läufen ein und bleibt. Wird der Minister überstimmt (CO a), verliert die Partei nach deiner Regel 5 je Stufe, fällt von 60 auf etwa 50 und bleibt. In 15 Läufen wirft der Likud die Partei bis 2019 hinaus (Unzufriedenheit Stufe 3 aus anderen Gründen), holt sie aber über die Erweiterung zurück. Mit 67 Sitzen greift CO b nicht. Frage CR.
3. Neuheitsbonus. Mit einem Jahr Halbwertszeit (v175) kostete er den Likud fünf Sitze, weil er auch Bennett (allein 6 bis 10 Sitze) und Barak (allein 5 bis 13) trug. Mit drei Monaten und Ansehen (v177) ist das weg, aber Gantz auch. Er gründet in fast jedem Lauf am 5. November 2018, in der ersten Woche des Fensters vor der regulären Wahl, ein Jahr später ist der Bonus verbraucht (allein 5 bis 12 Sitze, Mitte 8). Deine Lesart stimmt, was Gantz bis April trug, war die Sammlung, und die kommt im Spiel nicht, solange die Wahl nicht vorgezogen ist und die Liste nicht entsteht.
4. Laufzeit. Stand 13:50 Uhr 1076 Sekunden (v182, Standard, alle 36 Läufe Zahl für Zahl gleich wie v181 mit 1222 Sekunden). Die neuen Regeln hatten die Rechenzeit von 1915 auf 2405 Sekunden über alle Läufe gehoben. Gespart an zwei Stellen, die nichts am Ergebnis ändern, dem Schlüssel der Ärgerrechnung in der Regierungsbildung und den Zufallswürfen im Ereignis Listen (dieselben Würfe in derselben Reihenfolge ohne Funktionsaufruf je Wurf), dazu rechnet der Starter die längsten Läufe zuerst. Zwei Merkspeicher (Summe der Regierungsbildung, Vorbereitung der Umfrage) brachten keinen messbaren Gewinn und sind wieder draußen.

| Größe | v171 (Stand 4:20 Uhr) | v173 (nur CN) | v175 (Neuheit ein Jahr, CL) | v177 (alle Antworten) |
| --- | --- | --- | --- | --- |
| Werte außerhalb des Bands | 11 | 8 | 12 | 8 |
| Dauer in Sekunden | 1196 | 1135 | 1303 | 1195 |
| Regierung ohne Likud | 5 | 7 | 9 | 11 |
| Netanyahu gestürzt | 6 | 4 | 8 | 11 (rot) |
| Mittepartei über 30 Sitze (Läufe) | 2 | 1 | 2 | 0 |
| Frühe Wahl bis Mitte 2018, Block ab 61 | 3 von 32 | 3 von 32 | 3 von 32 | 6 von 31 |
| Läufe mit 5 oder mehr Wahlen 2019 bis 2022 | 0 | 0 | 1 | 1 |
| Likud erste Wahl 2019, Mitte (echt 35) | 28 | 30,5 | 24 | 26 |
| Arabische Listen erste Wahl 2019, Mitte (echt 10) | 12 | 12 | 13 | 12 |
| Gantz allein, Läufe und Sitze (Mitte) | 12, 7 | 13, 7 | 11, 14 | 12, 8 |
| Liste Gantz mit Yesh Atid, Läufe (davon Gantz vorn) | 12 (11) | 11 (9) | 10 (9) | 9 (6) |
| Union oder Arbeitspartei erste Wahl 2019, Mitte (echt 6) | 11 | 12 | 11 | 12 |
| Erste Wahl nach 2015 zwischen Januar und September 2019 | 0 | 0 | 0 | 5 |
| Yisrael Beiteinu tritt vor der ersten Wahl ein | 0 | 28 | 28 | 27 |

Messung v179 (12:20 Uhr), Standard mit der Sperre aus Frage CU und dem Vorschlag CR (Minister überstimmt, minus 30).

| Größe | v177 (Standard) | v179 (Sperre und CR) |
| --- | --- | --- |
| Erste Wahl nach 2015 zwischen Dezember 2018 und September 2019 | 5 | 13 |
| Erste Wahl regulär im November 2019 | 21 | 10 |
| Erste Wahl vor Mitte 2018, Block ab 61 | 6 von 31 | 7 von 31 |
| Läufe mit 5 oder mehr Wahlen 2019 bis 2022 | 1 | 1 |
| Werte außerhalb des Bands | 8 | 10 |
| Likud erste Wahl 2019, Mitte (echt 35) | 26 | 24 |
| Regierung ohne Likud | 11 | 5 |
| Netanyahu gestürzt | 11 | 9 |
| Mittepartei über 30 Sitze | 0 | 0 |
| Dauer in Sekunden | 1195 | 1260 |

Lesart. Mit Sperre und CR kommt die vorgezogene Wahl in 13 Läufen, in zwei davon fast auf den Tag (Läufe 29 und 32, Auflösung am 17. Dezember 2018, Wahl am 22. April 2019). In diesen 13 Läufen gründet Gantz elfmal vor der Auflösung (am 5. November 2018) und zweimal danach, die gemeinsame Liste mit Yesh Atid entsteht dreimal (16 bis 29 Sitze), und danach folgen meist zwei oder drei Wahlen bis 2022, nicht fünf. Es fehlt jetzt das Patt nach der ersten Wahl 2019 (rechts ohne Yisrael Beiteinu liegt bei 48 bis 60 Sitzen, es bildet sich trotzdem eine Regierung) und die Sammlung der Mitte.

Stand je Punkt.

| Punkt | Gebaut | Gegenproben |
| --- | --- | --- |
| CG, CH, CI, CM | im Standard, 177, 178, 179, 181 als deine Entscheidungen | wie v171 |
| CN (182) | Wert der breiteren Mehrheit bei der Erweiterung (5 je Sitz des Neuen, höchstens 6), Gesetz des Neuen ist seine höchste Priorität, mit der kein alter Partner unter −15 fällt | Eintritt mit Verteidigung grün (27 Läufe, aber Herbst 2015 statt Mai 2016, der erste Versuch ist ein halbes Jahr nach Amtsantritt). Austritt November 2018 rot. Vorgezogene Wahl 2019 in 5 Läufen |
| CO a (185) | weichere Antwort gegen den Minister | Bennett bleibt grün, Lieberman geht nicht (rot, Frage CR) |
| CO b (186) | Neuwahl für eine breitere Mehrheit. Der Wert schrumpft nicht mit der Restzeit, sonst reichte er nie (gemessen Verlust 68 bis 89 vor der Restzeit) | Auflösung durch den Likud 2018 und 2019 in 8 Läufen. Keine Auflösung im ersten Jahr grün. Wahl bis Mitte 2018 in 6 von 31 Läufen (vorher 3), prüfe ich noch |
| CL (184) | Themenwähler, 20 % der Pragmatischen in Milieus, die die Haltung teilen und für die die Partei in Frage kommt | Zehut 2,81 % und 1,69 % in zwei Läufen (echt 2,74 %), unter der Hürde. Ohne die Grenze beim Verhältnis holte Zehut 4,8 % bei arabischen Bürgern |
| CJ (188) | erst getrennt (Tabelle unten), dann Flügel Integrationsorientierte 30 % und Abzug 4,0 nach dem Zerfall | nach einem Zerfall 9,9 % statt 3,3 % für jüdische Parteien, Meretz 7,0 % (echt 7,8 %). Die echten 20,5 % nicht erreicht. Arabische Listen 2019 weiter 12 Sitze (echt 10) |
| CK | 175 und 176 sind gebaut und an | Bindung der Arbeitspartei im Säkularen Zentrum nach 2015 von 0,50 auf 0,54 (vorher auf 0,64) |
| Hatnua (187) | Startbindung höchstens 0,25, im Mittel der Zellen 0,17 statt 0,50 | Union 2019 weiter 12 Sitze. Der Ausgangswert gleicht am Start aus (Hatnua 0,74), die Arbeitspartei selbst hält 0,46 |
| Neuheitsbonus (183), CP, CQ | 1,0 mal Bekanntheit (ab 40, voll ab 80) mal Ansehen (ab 30, voll ab 60), Halbwertszeit drei Monate | Barak tritt allein nicht mehr an (grün). Bennett allein 4 bis 8 Sitze (rot, echt unter der Hürde). Gantz bei der Gründung in zwei Läufen 20 bis 26 Sitze mit Stärke 1,2, danach auf 1,0 gesenkt. Gemeinsame Liste 19 bis 26 Sitze (rot, echt 35) |
| Laufzeit | 2 Kerne, beide genutzt. Wählermodell an Ort und Stelle, Starter lädt das Spiel einmal und rechnet die längsten Läufe zuerst, Ärgerrechnung und Zufallswürfe schneller. 1196 auf 976 Sekunden (v172), mit den neuen Regeln 1222 (v181), jetzt 1076 (v182), jedes Mal alle 36 Läufe gleich | grün, 1076 Sekunden |

Arabische Stimmen für jüdische Parteien, erst getrennt (Rechnung und Quellen in uebergabe/quellen_antworten_8_dezember.md).

| Wahl | mit drusischen Orten | nur arabische Bürger | in % der Wahlberechtigten | im Spiel |
| --- | --- | --- | --- | --- |
| 2015 | 16,8 % | 9,4 % | 6,0 % | 10,7 % ohne Flügel, 10,9 % mit |
| April 2019 | 28,4 % | 20,5 % | 9,9 % | 3,3 % ohne, 9,9 % mit Flügel und Abzug |
| September 2019 | 17,8 % | 11,2 % | 6,7 % | etwa 3 % |
| März 2020 | 12,4 % | 6,2 % | 4,1 % | etwa 3 % |

Kritik an Teil a. Den Sockel von 2015 hat das Spiel am Start schon ohne Flügel (10,7 %, getragen vom Ausgangswert der Union, Hatnua 3,0 und Arbeitspartei 2,4). Bis 2019 fällt er auf 3 %, weil dieser Ausgangswert abklingt. Den Flügel habe ich deshalb nicht am Wert 2015 bemessen, sondern an Meretz im April 2019. Er ist nötig, damit Teil b überhaupt wirkt. Der Abzug allein bringt auch mit 6,0 nur 6 %, weil jüdische Parteien für die meisten arabischen Wähler nach ihrer Lage nicht wählbar sind. Der Zerfall ging echt zu fünf Sechsteln in die Enthaltung und zu einem Sechstel zu jüdischen Parteien.

Fragen an dich (ich arbeite weiter).

| | Worum es geht | Mein Vorschlag |
| --- | --- | --- |
| CR | Lieberman geht im Spiel nicht. Nach deiner Regel verliert seine Partei 5 je Stufe, wenn er überstimmt wird, sie steht danach bei etwa 50 und bleibt. | Wird der Minister in seinem eigenen Ressort gegen sein Veto überstimmt, zählt das für seine Partei wie eine gebrochene Zusage (minus 30). Dann fällt sie auf Stufe 3 und geht oder fliegt. Hinter Schalter und aus. Messung v178 (36 Läufe, ohne die Sperre aus CU) zeigt fast keinen Unterschied, weil die Erweiterung die Partei sofort zurückholte. Probe Lauf 0 mit Sperre, Yisrael Beiteinu fliegt am 24. Dezember 2018, der Likud löst am 31. Dezember auf, Wahl am 6. Mai 2019. Der Fall selbst entsteht im Spiel, 2018 gibt es 19 bis 23 Zwischenfälle mit der Hamas, 12 bis 17 ab Stärke 20. Verlauf v179 mit Sperre und CR läuft |
| CU | Wirft der Likud Yisrael Beiteinu hinaus, holt die Erweiterung die Partei eine Woche später zurück (v178, Lauf 0 dreimal in sieben Monaten). Die Koalition fällt so nie auf 61 Sitze. | Wer dieser Regierung angehört hat, wird bis zur nächsten Wahl nicht wieder gefragt (189). Eingebaut und an, weil das Verhalten absurd war, Schalter vorhanden |
| CS | Gantz gründet in der ersten Woche des Fensters, ein Jahr vor der regulären Wahl (die Chance im Fenster ist 100 %, also schon in der ersten Woche 100 %). Bei drei Monaten Halbwertszeit ist er beim Ereignis Listen so groß wie Yesh Atid, und Lapid sagt als Zweiter nein (Lauf 32, je etwa 9 %, Summe von Yesh Atid −7,7). | Gemessen und verworfen. Mit höchstens 95 % im Fenster (v180, 36 Läufe) entsteht die Liste in 3 von 11 Läufen mit vorgezogener Wahl, vorher 3 von 13. Hinter Schalter und aus. Die Liste hängt nicht am Tag der Gründung, sondern daran, dass Lapid neben einem gleich großen Gantz nicht Zweiter wird. Echt war Gantz doppelt so groß (21 bis 24 gegen 9 bis 12 Sitze) |
| CV | Nach der ersten Wahl 2019 tritt die Mitte in 17 von 24 Läufen im ersten Versuch in eine Regierung des Likud ein (v179). Netanyahu steht an dieser Wahl in 15 von 36 Läufen unter Anklage, in 8 läuft die Ermittlung, in 13 gibt es kein Verfahren. Dein Abzug von 60 gilt nur bei Anklage. | Noch kein Vorschlag. Echt verweigerte sich die Mitte schon nach der Ankündigung der Anklage im Februar 2019, eine Stufe, die es im Spiel nicht gibt. Ich messe zuerst, wie die 15 Läufe mit Anklage ausgehen |
| CT | Bennetts Partei kommt allein auf 4 bis 8 Sitze (echt 3,22 % und kein Sitz). | Noch kein Vorschlag, ich messe zuerst, woher die Stimmen kommen |


## Stand 8. Dezember, 4:20 Uhr (Startwahl über 36 Läufe, frühe Wahlen)

Das Kritische zuerst.

1. Die Startwahl war über 36 Läufe nicht erfüllt. In v165 stimmte in 25 von 36 Läufen jede Liste auf einen Sitz. Meine Messung „10 von 12“ lief nur über die 12 Läufe der Eichung. Die Eichung ging auf das Mittel, einzelne Ausreißer verschoben es, die Union holte in 20 von 36 Läufen 25 oder 26 Sitze. Jetzt mit 36 Läufen auf die Mitte der Läufe geeicht (180). Ergebnis 29 von 36, es fehlt ein Lauf. Die 7 Läufe daneben, zwei mit großem Ausschlag (Yesh Atid 20 und Union 18, Likud 37), fünf mit genau 2 Sitzen (Likud 32, 32, 27, Yesh Atid 9, Union 22).
2. Mit der genaueren Startwahl entsteht die echte Koalition in 27 statt 22 Läufen (große Koalition mit der Union 5 statt 11). Sie hat 61 Sitze, und frühe Wahlen sind damit wieder rot (10 von 32 Läufen mit Block ab 61, vorher 6 von 33).
3. Ursache der frühen Wahlen, gemessen. In 8 von 27 Läufen mit der echten Koalition geht das Jüdische Heim als erster Partner, 6 mal zwischen Mai und August 2016. Lauf 4, Oktober 2015 bis April 2016, neun Entscheidungen „Likud hält sich nach dem Angriff zurück“ während einer Anschlagswelle in Judäa und Samaria (Anlass 22 bis 28, unter der Schwelle 34 aus 166). Jede kostet das Jüdische Heim 4 bis 5 Punkte Zufriedenheit (158), von 60 auf 20. Im April 2016 stimmt es gegen die jährliche Bestätigung, die scheitert mit 53 Stimmen. Echt blieb Bennett in der Welle 2015 und 2016. Vorschlag CM (181) hinter Schalter aus, Messung v170 läuft.
4. v169 (Standard mit neuer Eichung) ist insgesamt schlechter als v165. 11 Werte außerhalb des Bands (9), Wahlen 2019 bis 2022 rot (3 Läufe mit 5 oder 6 Wahlen, nötig 4), Otzma ohne Sitz 18, 10, 13, Dauer 1352 Sekunden. Die Prüfungen liegen an ihren Grenzen, jeder neue Stand würfelt die 36 Läufe neu.

| Größe | v165 | v169 (neue Eichung) |
| --- | --- | --- |
| Startwahl, jede Liste auf einen Sitz | 25 von 36 | 29 von 36 |
| Startregierung, echte Koalition | 22 | 27 |
| Startregierung, Likud mit Union und Kulanu | 11 | 5 |
| Frühe Wahl bis Mitte 2018, Block ab 61 | 6 von 33 (grün) | 10 von 32 (rot) |
| Werte außerhalb des Bands | 9 | 11 |
| Läufe mit 5 oder mehr Wahlen 2019 bis 2022 | 5 (grün) | 3 (rot) |
| Regierung ohne Likud | 6 | 4 |
| Otzma ohne Sitz | 15, 10, 12 | 18, 10, 13 |
| Netanyahu gestürzt | 7 | 9 |
| Dauer | 1002 s | 1352 s (neue Maschine) |

Messung v170 mit Vorschlag CM (dieselbe Welle zählt einmal).

| Größe | v169 (Standard) | v170 (mit CM) |
| --- | --- | --- |
| Frühe Wahl bis Mitte 2018, Block ab 61 | 10 von 32 (rot) | 3 von 32 (grün) |
| Echte Startkoalition, das Jüdische Heim geht als Erster | 8 von 27 | 0 von 27 |
| Echte Startkoalition, Wahl vor Mitte 2018 | 7 von 27 | 0 von 27 |
| Werte außerhalb des Bands | 11 | 10 |
| Läufe mit 5 oder mehr Wahlen 2019 bis 2022 | 3 | 0 (höchstens 4) |
| Mittepartei über 30 | 0 | 1 |
| Otzma ohne Sitz | 18, 10, 13 | 19, 12, 12 |
| Dauer | 1352 s | 1192 s |

Messung v171, alle drei Vorschläge hinter Schaltern zusammen an (CG alte Liste nur einmal, CI Otzma mit eigenen Wählern, CM dieselbe Welle einmal). So sähe der Stand aus, wenn du zu allen dreien ja sagst.

| Prüfung | v169 (Standard) | v171 (CG, CI, CM an) | Ziel |
| --- | --- | --- | --- |
| Startwahl, jede Liste auf einen Sitz | 29 von 36 | 29 von 36 | 30 |
| Frühe Wahl bis Mitte 2018, Block ab 61 | 10 von 32 (rot) | 3 von 32 (grün) | höchstens ein Viertel |
| Otzma ohne Sitz 2019, 2022, 2026 | 18, 10, 13 (rot) | 4, 5, 8 (grün) | höchstens 9 |
| Arabisch erste Wahl 2019 | 14 bis 15 | 12 bis 13 | 10 |
| Arabisch 2020 | 14 bis 16 (grün) | 12 bis 14 (rot) | 15 |
| Arabisch 2021, 2022, 2026 | rot | rot | 10, 10, 19 |
| Likud erste Wahl 2019 | 20 bis 32 | 22 bis 34 | 35 |
| Likud 2020, 2021, 2022 | rot | rot | 36, 30, 32 |
| Rechts 2020, 2022 | rot | rot | 58, 64 |
| Werte außerhalb des Bands | 11 | 11 | 0 |
| Regierungsbildung ohne Ergebnis 2019 bis 2022 | 21 | 7 | |
| Läufe mit 5 oder mehr Wahlen 2019 bis 2022 | 3 (rot) | 0, höchstens 4 (rot) | mindestens 4 |
| Mittepartei über 30 | 0 (rot) | 2 (rot), größte Listen 25 bis 32 | mindestens 4 |
| Regierung ohne Likud | 4 (grün) | 5 (grün) | mindestens 4 |
| Netanyahu gestürzt | 9 (grün) | 6 (grün) | höchstens 9 |
| Dauer | 1352 s (rot) | 1196 s | unter 1200 |

Lesart. Die drei Vorschläge machen frühe Wahlen und Otzma grün und die arabischen Listen 2019 besser. Sie nehmen das Patt weg, weil das rechte Lager dann kaum noch Stimmen verschwendet und mit Kulanu fast immer 61 Sitze hat (unter 61 in 5 statt 11 Läufen). Offen bleiben in beiden Ständen Mittepartei, Likud und rechtes Lager ab 2020, arabische Listen und die Zahl der Wahlen. Sie hängen an denselben zwei Dingen, der Sammlung der Mitte hinter einer Liste (Frage CK) und den verschwendeten Stimmen rechts (Zehut, Frage CL, und Bennetts Partei, die nur in jedem vierten Lauf entsteht).

Lieberman 2016 und 2018, Bennett 2018 (v169, uebergabe/diag/erweiterung_versuche.py).

| Ereignis | Echt | Im Spiel (36 Läufe) |
| --- | --- | --- |
| Yisrael Beiteinu tritt in die Regierung von 2015 ein | Mai 2016, mit Verteidigung | 2 Läufe (2018 und 2019) |
| Yisrael Beiteinu verlässt sie wieder | November 2018 | nie |
| Bennett verlässt das Jüdische Heim vor der ersten Wahl 2019 | Dezember 2018 | 24 Läufe, 18 davon 2018 |
| Bennetts Partei an der ersten Wahl 2019 | 3,22 %, gescheitert | eigene Liste mit Sitzen 11, gemeinsame Liste 4, allein gescheitert 3 |
| Erste Wahl 2019 vor Juli | 9. April | 0 bis 1 Lauf |

Warum die Erweiterung nicht kommt (Lauf 0, fünf Versuche von September 2015 bis September 2017). Yisrael Beiteinu will (Summe plus 50 bis 62), die alten Partner tragen es (Kulanu 95, Jüdisches Heim 60, Shas 36, UTJ 42). Der Likud lehnt jedes Mal ab, seine eigene Summe ist −15 bis −16,5, und zwar mit jedem Koalitionsgesetz und auch ohne. Das sind genau die 15 Punkte für die Verteidigung, die er abgibt (Gewicht 3 mal 5). Ein Wert für die breitere Mehrheit steht in seiner Summe nicht. Die Regel aus dem Doc (eine knappe Regierung versucht, sich zu verbreitern) läuft so ins Leere. Nebenbefund, als Koalitionsgesetz verlangt der Neue immer seine erste Priorität (bei Yisrael Beiteinu der Wehrdienst für Ultraorthodoxe, bei dem Shas und UTJ sofort aussteigen müssten), die alten Partner werden zum Gesetz nicht gefragt. Frage CN.

| Nr | Frage in einfachen Worten | Mein Vorschlag |
| --- | --- | --- |
| CN | Die Regierung von 2015 holt Lieberman fast nie dazu (2 von 36 Läufen), weil Netanyahu nur rechnet, was er abgibt. Soll eine breitere Mehrheit für den Regierungschef einen eigenen Wert haben, wenn seine Koalition an einem einzelnen Partner hängt? | Ja. Der Wert sollte am Amt hängen (wer mit 61 Sitzen regiert, kann es jede Woche verlieren) und nur gelten, solange die Koalition höchstens 62 Sitze hat. Dazu sollte der Neue als Koalitionsgesetz seine höchste Priorität bekommen, die kein alter Partner ablehnen muss. Ohne Lieberman in der Regierung gibt es auch seinen Austritt 2018 nicht und keine vorgezogene Wahl im April 2019 |

| Nr | Frage in einfachen Worten | Mein Vorschlag |
| --- | --- | --- |
| CM | Während einer Anschlagswelle entscheidet die Regierung alle paar Wochen neu, und jedes Mal verliert ein Partner, der härter antworten wollte, Zufriedenheit. Soll dieselbe Welle nur einmal zählen? | Ja. Folgt die nächste Entscheidung gegen dasselbe Ziel innerhalb von vier Wochen, ist es dieselbe Welle. So stapelt sich auch der Anlass nicht (deine Entscheidung vom 4. Dezember). Gebaut hinter KT_AN=einsatz_groll_welle |

## Stand 8. Dezember, 2:45 Uhr (arabische Listen, Tkuma, Patt, Otzma)

Das Kritische zuerst.

1. Die Abschlussbedingung ist nicht erfüllt. Stand v165, 9 Werte außerhalb des Bands (arabisch 2019, 2021, 2022, 2026, Likud 2019, 2020, 2022, rechts 2020, 2022), Mittepartei über 30 in 0 von 36, Otzma ohne Sitz 15, 10 und 12 (Grenze 9).
2. „Wahlen 2019 bis 2022“ ist in v165 grün, aber nicht sicher. Es hängt an 5 von 36 Läufen. In der Messung v166 (anderer Zufall durch Vorschlag CI) sind es 0 Läufe mit 5 Wahlen, höchstens 4. Die Regierungsbildung ohne Ergebnis fällt von 17 auf 8, die Zahl der Läufe mit Anklage bis 2020 von 21 auf 17.
3. Die Laufzeit liegt seit einem Neustart der Umgebung um 2:20 Uhr bei 1200 Sekunden (vorher derselbe Code 1002). Die festen Tests laufen auf der Maschine jetzt 14,5 statt 10,7 und 12,3 Sekunden. Der Code ist nicht langsamer geworden, die Grenze von 20 Minuten ist auf dieser Maschine aber erreicht.

| Punkt | Gemessen | Gebaut | Ergebnis |
| --- | --- | --- | --- |
| Arabische Listen | v162, 143 Verhandlungen mit der alten Vereinten Liste. Sie bricht 131 mal (zuerst geht Hadash 76, Balad 66, Ta'al 27, Ra'am 4 mal), in 86 Fällen steht dieselbe Viererliste eine Runde später wieder. Der Verdruss über den Zerfall (Doc plus 30) greift so nie | 177, Vorschlag CG, hinter KT_AN=alte_liste_einmal, aus | v164 mit Schalter, erste Wahl 2019 12 bis 14,5 Sitze statt 13 bis 15 (echt 10), Beteiligung 53 % statt 63,5 % (echt 49,2 %). Zur nächsten Wahl entsteht die Liste wieder (Lauf 13) |
| Rest bei den arabischen Listen | Im Spiel wählen 96 % der arabischen Bürger arabische Listen, auch nach der Spaltung. Echt gingen im April 2019 28,4 % der Stimmen aus arabischen und drusischen Orten an jüdische Parteien (Meretz 8,7 %, Blau-Weiß 8,1 %), 2015 16,8 %, im September 2019 18,4 %, 2020 12,4 % (Israel Democracy Institute, Dayan Center) | nichts | Im Doc gibt es dafür keinen Mechanismus. Der Verdruss senkt nur die Beteiligung, und der Herkunftsbonus für Kandidaten gilt in Milieus mit eigener Partei nicht (Doc Kandidaten aus dem Milieu). Frage CJ |
| Tkuma | Kompromisslose Nationalreligiöse, Tkuma 35,6, Jüdisches Heim 43,8, Prüfung grün (Grenze 10). Nähe (−0,04) und Bindung (0,90) sind gleich, es entscheidet der Kandidat (Ariel −0,07 gegen Bennett 0,00). Auf der gemeinsamen Liste von 2015 führt Tkuma dort 39 zu 31 | nichts | belassen |
| Frühe Wahlen bis Mitte 2018 | 6 von 33 Läufen mit Block ab 61 | nichts | Prüfung grün |
| Patt, Eintritt unter Anklage | v162, der Likud führt 2019 bis 2022 unter Anklage 17 Regierungen, 12 davon mit Mitte oder Linken, 13 im ersten Versuch. Lauf 8, November 2019, die Liste Gantz mit Yesh Atid tritt mit Summe plus 30,6 ein (Abzug 40, Beziehungswert plus 18, Ressorts Religion, Inneres, Bildung). Netanyahus eigene Summe ist mit ihr 138, mit Shas und UTJ 123 (Ärger seiner Wähler über die Ultraorthodoxen 24 gegen 11,5) | 178, Abzug 60 statt 30, eingebaut und markiert, Frage CH | v165, Eintritt in 3 von 9 Regierungen unter Anklage (echt in einer von vier Regierungsbildungen), Regierungsbildung ohne Ergebnis 17 statt 7, 5 Läufe mit 5 oder 6 Wahlen |
| Likud 2020 und 2022 | Lauf 20, Netanyahu bleibt im Amt. Likud ohne Bonus 16,5 % (2019 bis 2021), mit halbem Bonus 18 %, im Wahlkampf 24 %. Die Bindung ist seit dem Start fast unverändert (Traditionelle 0,72, Peripherie 0,79). 2022 kostet die Laune 3,5 Punkte | nichts | Die Stichtage 2020 und 2022 sind im Spiel meist keine Wahltage. Der Unterschied zum echten Wert ist der Wahlkampf, kein Verfall |
| Otzma ohne Sitz | Lauf 4, Juli 2019. Otzma erbt die Wählermischung der Liste mit Yachad (64 % ultraorthodox, 23 % nationalreligiös). Lagerwert zu Tkuma und zum Jüdischen Heim −0,01, also kein Lager, also kein Auslöser Hürde. Die Liste mit Yachad scheitert in 12 Läufen mit 2,2 bis 3,2 % | 179, Vorschlag CI, hinter KT_AN=lager_partei, aus | v166 mit Schalter, Otzma ohne Sitz 7, 4 und 3 statt 15, 10 und 12 (grün). Otzmas eigene Wähler sind zu 94 % nationalreligiös, die von Yachad zu 84 % ultraorthodox. Lauf 4, Otzma steht auf der Liste des Jüdischen Heims mit Tkuma (echt April 2019) |
| Mittepartei über 30 | 4 Läufe im Wahlkampf 2019. Im Lager der Mitte teilen sich Yesh Atid (ohne Bonus 12 Sitze), Union (13) und Gantz (9) die Chance auf das Amt zu je etwa einem Drittel. Der Likud hat in seinem Lager 0,85 bis 0,97 und gewinnt im Wahlkampf 8 bis 11 Sitze, die Listen der Mitte zusammen keinen | nichts | offen, siehe unten |

Das Patt hängt an zwei Fehlern (Messung v166 und v167). Sobald Otzma einen Partner findet und die arabischen Listen weniger Sitze holen, hat das rechte Lager mit Kulanu fast immer 61 Sitze und bildet sofort eine Regierung.

| Verlauf | Regierungsbildung ohne Ergebnis 2019 bis 2022 | Läufe mit 5 oder mehr Wahlen | Rechts mit Kulanu unter 61 an der ersten Wahl 2019 | Otzma ohne Sitz 2019, 2022, 2026 (Grenze 9) | Arabisch erste Wahl 2019 (echt 10) | Dauer |
| --- | --- | --- | --- | --- | --- | --- |
| v162, Abzug unter Anklage 30 | 7 | 1 | 12 Läufe | 15, 10, 12 | 13 bis 15 | 983 s |
| v165, Abzug 60 (Standard) | 17 | 5 (grün) | 11 | 15, 10, 12 | 12,5 bis 15 | 1002 s |
| v166, dazu CI (Otzma mit eigenen Wählern) | 8 | 0 | 8 | 7, 4, 3 (grün) | 13 bis 15 | 1200 s, neue Maschine |
| v167, dazu CG (alte Liste nur einmal) | 2 | 0 | 5 | 6, 9, 8 (grün) | 12 bis 15 | 1309 s, neue Maschine |

Echt hatte rechts mit Kulanu im April 2019 nur 60 Sitze, weil Neue Rechte (3,22 %) und Zehut (2,74 %) unter der Hürde blieben, Kulanu nur 4 Sitze holte (im Spiel 7 bis 8) und Lieberman nicht eintrat. Im Spiel liegen rechts im Mittel 1,4 % unter der Hürde (v165), mit CI und CG 0,9 %.

Laufzeit. Nach dem Neustart der Umgebung braucht derselbe Lauf 73 statt 54 Sekunden (Läufe 3 und 7). Gebaut, ohne Änderung am Ergebnis (4 Läufe mit v165 verglichen, bis auf die Rechenzeit gleich): Zugkraft und Rat sehen nicht mehr bei jedem Aufruf alle Politiker durch. Gewinn etwa 4 %. Der Rest der Rechenzeit liegt im Wählermodell (je Umfrage drei Rechnungen, echte Wahlabsicht, gemessene Wahlabsicht, Wahlabsicht ohne Bonus), in der Regierungsbildung und im Ereignis Listen. Dort habe ich nichts gefunden, das sich ohne Änderung am Ergebnis sparen lässt. Auf dieser Maschine bleibt der Verlauf über 20 Minuten und damit rot.

Wo die Mittepartei hängt. Echt holte Gantz allein vor seiner Rede 12 bis 15 Sitze und danach 21 bis 24, Yesh Atid 9 bis 12, die Arbeitspartei 5 bis 8. Die gemeinsame Liste lag sofort vor dem Likud, das ist im Spiel der Auslöser Platz 1. Im Spiel kommen Gantz (8,8 %) und Yesh Atid (11,1 %) zusammen auf 19,9 % gegen 21,9 % für den Likud (Lauf 0), der Auslöser greift nicht. Es fehlen etwa 10 Sitze bei Gantz allein, und die Union hält 12 bis 13 Sitze, wo die Arbeitspartei echt bei 6 lag.

Zehut (172, deine Entscheidung BW), jetzt gemessen. Kein Effekt. Zehut liegt in zwei Läufen von Januar 2018 bis zur Wahl 2019 durchgehend bei 0,25 bis 0,35 %, auch im Wahlkampf (echt 2,74 %, in Umfragen 4 bis 8 Sitze). Grund. Ein aktuelles Thema gibt jeder Partei mit derselben Haltung denselben Bonus (bei Cannabis auch Yesh Atid und Meretz), und Zehut fällt mit Wirtschaft +95 und Sicherheit +90 bei fast allen Gruppen aus der Vorauswahl. Frage CL.

Rechts unter der Hürde an der ersten Wahl 2019 (v165). In 19 von 36 Läufen 0 %, in 15 Läufen 1,2 bis 3,2 % (die Liste Yachad mit Otzma), in 2 Läufen 5,4 %. Echt 6 % (Neue Rechte 3,22 %, Zehut 2,74 %). Bennetts Partei scheitert in 2 Läufen, Zehut bekommt nie Stimmen.

Messung v168 mit Koordination 4 ist ungültig. Die Wahltagseichung, die ich dafür genommen habe (/tmp/eg4.json), passt nicht zum Stand, die Startwahl gibt dem Likud 34 statt 30 Sitze. Der Lauf zählt nicht, die Zahlen stehen in keinem Vergleich. Gültig bleibt v163 (Koordination 4 bei Abzug 30, Mittepartei über 30 in 2 Läufen).

Warum die Mitte im Wahlkampf nichts gewinnt (4 Läufe, Wahlkampf 2019, uebergabe/diag/amt_wahlkampf_2019.py). Der Bonus geht an jede Partei, die für eine Gruppe in Frage kommt, mal ihre Chance im eigenen Lager. Der Likud hat dort 0,85 bis 0,97, die stärkste Liste der Mitte 0,34 bis 0,66, weil sich Yesh Atid, Union, Gantz und in manchen Läufen Lieberman die Chance teilen (Eignung im Lager, Lauf 4, Lieberman 0,48, Yesh Atid 0,32). Wähler, für die Likud und eine Liste der Mitte beide in Frage kommen, bekommen für den Likud den größeren Bonus. Lauf 5, Likud ohne Bonus 26 Sitze, an der Wahl 37, Yesh Atid mit Kulanu 18 und 20. Die gemeinsame Liste Gantz mit Yesh Atid entsteht in 9 von 36 Läufen und holt 11 bis 27 Sitze, Likud und diese Liste zusammen 45 bis 51 (echt 70).

Warum die gemeinsame Liste Gantz mit Yesh Atid meist nicht entsteht (Läufe 0 und 2, Juli 2019, uebergabe/diag/gantz_yesh_atid_liste.py). Der Auslöser Nähe greift bei beiden, Yesh Atid will (Summe plus 17 bis 24). Gantz lehnt ab (Summe −72 bis −80). Seine Partei ist kleiner als Yesh Atid (6,3 gegen 8,1 % und 8,8 gegen 11,1 %), also stünde Lapid an der Spitze, und das kostet den Egoisten 60. Das Gegenangebot schließt die Lücke nicht, die Rotation im Amt ist nichts wert, weil die Liste nach der Rechnung der Parteien fast nie regiert (Chance 0,00 bis 0,05). Echt lag Gantz nach der Rede doppelt so hoch wie Yesh Atid und bekam die Spitze. In den 9 Läufen mit gemeinsamer Liste ist Gantz die größere Partei.

Was eine neue Partei im Modell tragen kann (uebergabe/diag/neue_partei_nutzen.py, Lauf 0, Dezember 2018, Probepartei neben den bestehenden). Wie im Spiel 3,6 %. Mit Bekanntheit 95 und Ansehen 75 4,8 %, mit 99 und 90 6,5 %. Mit einem Ausgangswert von 1,0 wären es 10 %, mit 1,5 15 % (die Union hatte 2015 plus 1,56). Die Person allein trägt im Modell also höchstens 6 bis 7 %, echt holten neue Parteien um eine bekannte Person aus dem Stand 10 bis 20 % (Yesh Atid 2013 19 Sitze, Kulanu 2015 10, Gantz 2019 12 bis 24 in Umfragen, Sa'ar im Dezember 2020 16 bis 21 in Umfragen, die Zahlen zu Sa'ar aus dem Gedächtnis).

Fragen an dich (ich arbeite weiter).

| Nr | Frage in einfachen Worten | Mein Vorschlag |
| --- | --- | --- |
| CK | Die Mittepartei über 30 entsteht nicht. Es fehlen zwei Dinge, Gantz allein ist zu schwach (8,8 % gegen echt 12 bis 15 Sitze vor und 21 bis 24 nach der Rede), und die Arbeitspartei hält 12 bis 13 Sitze (echt 6), deshalb bekommt keine Liste der Mitte den Bonus allein. Soll ich an der Stärke der Sammlung im Lager drehen (Koordination 4 statt 3) oder an der Ursache (warum laufen die Wähler der Arbeitspartei nicht zu Gantz über)? | An der Ursache. Koordination 4 bringt nur 2 Läufe über 30 (v163). Dafür brauche ich deine Sicht, was die Wähler der Arbeitspartei 2019 bewegt hat, die Bindung im Modell hält sie fest |
| CL | Zehut bekommt trotz eigenem Thema keine Stimmen (0,3 %). Soll eine Partei mit eigenem Thema bei Wählern, denen das Thema wichtig ist, auch dann wählbar sein, wenn sie ihnen sonst zu weit weg steht? | Ja, als eigene Regel für Themenparteien, nur im Wahlkampf und nur solange ihr Thema aktuell ist. Neuer Mechanismus, deshalb erst nach deiner Entscheidung |
| CG | Wenn bei einer alten gemeinsamen Liste ein Partner nein sagt, darf dieselbe Liste in derselben Verhandlung dann noch einmal entstehen? Heute ja, deshalb bleibt die Vereinte Liste fast immer zusammen | Nein, wie bei jeder abgelehnten neuen Liste. Echt fanden die vier 2019, 2021 und 2022 nach dem Bruch nicht mehr zusammen, zur nächsten Wahl schon |
| CH | Wie stark weigern sich Parteien außerhalb des Lagers, unter einem angeklagten Regierungschef zu regieren? Mit 30 traten sie in 12 von 17 Fällen ein | 60, eingebaut und markiert. KT_ANKLAGE=30 stellt den alten Stand her |
| CI | Beim Aushandeln der Listen zählt für jede Partei die Wählerschaft der Liste, auf der sie zuletzt stand. Otzma gilt dadurch als ultraorthodoxe Partei und findet keinen Partner im eigenen Lager | Jede Partei mit ihren eigenen Wählern rechnen. Gilt nur beim Aushandeln der Listen und bei Anschluss und Fusion, bei der Regierungsbildung bleibt die Liste |
| CJ | Sollen arabische Bürger nach einem Zerfall der gemeinsamen Liste öfter jüdische Parteien wählen (echt 2019 fast jeder Dritte statt jeder Sechste)? | Ja, aber erst nach deiner Entscheidung, wie. Naheliegend wäre, dass der Verdruss über den Zerfall die Parteien der alten Liste trifft (weniger Nutzen bei ihren bisherigen Wählern) und nicht nur die Beteiligung. Das ist ein neuer Mechanismus |

## Kritisches (Stand 7. Dezember)

1. Die Abschlussbedingung ist nicht erfüllt. Stand v157: 9 Werte außerhalb des Bands (v153 6). Rot bleiben Mittepartei über 30 Sitze (0 von 36), Wahlen 2019 bis 2022 (Mitte 1, echt 5), Regierung ohne Likud (2 von 36), arabische Listen (15 statt 10), Otzma ohne Sitz, frühe Wahlen bis Mitte 2018 (13 von 30). Seit der Chance aus der Wahlabsicht und der Altlast (v156) liegt der Likud 2019, 2020 und 2022 wieder knapp unter dem Band und Yesh Atid 2017 bei 11 statt 15 Sitzen. Zehut holt weiter keinen Sitz und bleibt damit wie echt unter der Hürde, der Stimmenanteil ist noch nicht ausgewertet.
2. BK hat das Ziel verfehlt. Die neue Startbindung macht den Startbonus nicht klein. Am Wahltag 2015 ohne Startbonus kommt die Union von 11,2 auf 13,0 % (echt 19,0), Yesh Atid von 11,1 auf 8,9 % (echt 9,0), Mitte-links zusammen bleibt bei 26,2 % (echt 31,9).
3. Der eigentliche Fehler liegt tiefer und ist jetzt gemessen. Ohne Startbonus und ohne strategisches Wählen wählen im Modell 9,3 % die Union. Die Umfragen vor dem Wahlkampf zeigen etwa 14 % (Arbeitspartei 14 Sitze, Hatnua 3), mit der gemeinsamen Liste etwa 17 %. Dem Modell fehlen bei der Union also 5 bis 7 Punkte schon in der aufrichtigen Wahlabsicht. Zu viel haben Shas (10,4 statt etwa 6 %) und Yisrael Beiteinu (7,7 statt etwa 4,6 %).
4. Deshalb hilft der Union auch das strategische Wählen nicht. Der Bonus geht im Lager an die stärkste Liste. Ohne Startbonus ist das Yesh Atid (10,2 %) und nicht die Union (9,3 %). Gemessen: mit Bonus Likud plus 4 Punkte, Union plus 0,2.
5. Mein Vorschlag zu BL in Bericht v22 war falsch gerechnet. Zurückhaltung bei Anlass 30 auf +40 hätte nichts geändert, der Likud (65) liegt dann immer noch näher an begrenzt (60). Gebaut sind vier geänderte Werte, siehe BL. Den begrenzten Einsatz von 2012 trifft die Tabelle damit nicht mehr.
6. Die Bedingung „Startwahl auf einen Sitz stabil bei stärkerem strategischem Wählen“ ist nur mit einer Änderung am Doc zu halten (Frage BX). Gebaut hinter Schalter, aus.

## Fragen an dich (ich arbeite weiter)

| Nr | Frage in einfachen Worten | Mein Vorschlag |
| --- | --- | --- |
| CB | Gegenflügel. In jedem Milieu fehlt eine Minderheit auf der anderen Seite der Lagergrenze. Entwurf gebaut hinter KT_AN=fluegel_gegen, aus. Zahlen im Abschnitt „Entwurf Gegenflügel“ | Noch nicht anschalten. Der Entwurf macht den Startbonus kleiner (Arbeitspartei 1,51 auf 0,61), aber drei Punkte der festen Prüfung der Richtung werden rot und im Säkularen Zentrum liegt Yesh Atid ohne Startbonus weiter vor der Union. Ich brauche deine Entscheidung zu CC |
| CC | Wem gehören die Wähler von Hatnua. 2013 holten Arbeitspartei und Meretz zusammen 21 Sitze, Yesh Atid, Hatnua und Kadima 27. Das passt zu deinen Flügeln 40 zu 60, wenn Hatnua zur Liberalen Mitte zählt. Im Modell steht Hatnua aber im Friedenslager (Sicherheit −40) und hat in der Liberalen Mitte fast keine eigene Bindung | Hatnua bekommt in der Liberalen Mitte eine eigene Bindung aus dem Erbe von Kadima (Regel des Docs für Abspaltungen, die Hälfte der Mutter). Dann kann die Liste Union dort vor Yesh Atid liegen, ohne dass die Arbeitspartei allein es tut, deine Prüfung bleibt grün. Nicht gebaut, weil es die Startwahl verschiebt |
| CD | Eine einzige gute Tat (plus 15 in einer Woche) kippt die Startwahl in 2 von 12 Läufen, weil die Eignung unter Ansehen 50 null ist und Herzog und Lapid beide bei 45 stehen | Die gute Tat wirkt über vier Wochen verteilt statt in einer (gleiche Summe), und die Eignung beginnt nicht bei 50, sondern steigt von 40 an (S). Beides ändert Regeln des Docs, deshalb nicht gebaut |
| CE | Marzel und Gopstein führe ich jetzt als Überzeugte statt als Volkstribune, sonst mäßigen sie sich wie Ben-Gvir | So lassen, Quelle fehlt mir, deshalb als Frage |
| CF | Die Größe der Altlast von Shas und Yisrael Beiteinu ist geeicht und nicht aus einer Regel abgeleitet. Über die Beliebtheit des Chefs geht es nicht, 30 Punkte Beliebtheit bewegen eine Partei um einen halben Prozentpunkt | Wenn Skandale eine Partei im Spiel allgemein so treffen sollen wie Yisrael Beiteinu 2014, braucht es eine Regel für Affären einer Partei. Vorschlag kommt, sobald die Gegenflügel entschieden sind |

## Deine Antworten vom 7. Dezember, Stand

| Punkt | Stand |
| --- | --- |
| 1 Chance auf das Amt aus der Wahlabsicht | an (170). Startwahl im Mittel genau, 10 von 12 Läufen eng (Union 18,8 bis 20,0 %), 2 Ausreißer durch die Eignung, Frage CD |
| 2 Altlast statt Startbonus | gebaut (171), Deri und Yishai mit Quelle geprüft. Die Stimmen, die Shas und Yisrael Beiteinu verlieren (7,6 Punkte), gehen an Likud 2,7, Kulanu 2,6, Yesh Atid 1,8, Yachad 0,4, Union 0,1 |
| 3 Union neu messen | gemessen je Stadt (uebergabe/diag/staedte_bild.py). In Städten fast ohne Säkulares Zentrum holte die Union echt 9 bis 12 % (Be'er Scheva 12, Aschdod 9), im Modell ohne Startbonus 5 %. In Tel Aviv echt 35 %, im Modell 20 % |
| 4 BL und 2012 | Anlass 40 und damit über der Schwelle 34. Die Runde zählt 30, dazu je 5 für die Runde vom 22. bis 24. Oktober und die Panzerabwehrrakete vom 10. November. Meine Aussage im letzten Stand, 2012 werde nicht mehr getroffen, war falsch, in 166 berichtigt |

## Stand 8. Dezember, nach deinen Antworten von 0:17 Uhr

Gebaut und an: Gegenflügel (173) mit fünf eigenen Erwartungen in der Prüfung, Bindung aus der Wahlabsicht ohne Bonus (175), Koordination im Lager mit Sitzen hoch 3 (176). Alle 12 festen Tests grün, Meretz ohne Startbonus 3,56 %.

| Größe | v161 (vorher) | v162 (Koordination 3, Standard) | v163 (Koordination 4, nur Messung) | Ziel |
| --- | --- | --- | --- | --- |
| Startwahl im Mittel | genau | genau | genau | |
| Startwahl, enge Läufe | 10 von 12 | 10 von 12 (Union 23 bis 26 Sitze, Ausreißer 19) | 10 von 12 | erfüllt |
| Umfragen 2017, Yesh Atid | 12 | 15 bis 16, Anfang 2018 17 | 16 | etwa 23 |
| Umfragen 2017, Union | 15 | 13 bis 14 | 13 bis 14 | etwa 16 |
| Umfragen 2017, Likud | 28 | 26, Anfang 2018 25 | 25, Anfang 2018 24 | 22 bis 26 |
| Erste Wahl 2019, Likud | im Band | Mitte 28,5, Band 22 bis 33 (echt 35) | Mitte 28, Band bis 34 | im Band |
| Liste Gantz mit Yesh Atid | 6 Läufe, 15 bis 18 Sitze | 9 Läufe, 11, 22, 27 | 8 Läufe, 9, 21, 23 | über 30 |
| Mittepartei über 30 | 1 von 36 | 0 von 36 | 2 von 36 | ab 4 |
| Regierung ohne Likud | 3, rot | 5, grün | 2, rot | |
| Frühe Wahlen bis Mitte 2018 | 8 von 30, rot | 6 von 33, grün | 9 von 31, rot | |
| Werte außerhalb des Bands | 8 | 9 | 11 | 0 |
| Dauer | 878 s | 983 s | 938 s | unter 1200 |

Gegenproben zu 4. Herzog 2015, die Union führt ihr Lager nur mit Startbonus, ohne ihn liegt Yesh Atid vorn (Wahlabsicht ohne alles 11,6 gegen 9,9 %). Lapid 2017, Yesh Atid führt das Lager und steigt bis Anfang 2018 auf 17, die Union fällt auf 13. Gantz 2019, die gemeinsame Liste kommt in 9 Läufen zustande und erreicht höchstens 27. Lapid 2021 nicht ausgewertet. Im rechten Lager bleibt der Likud in allen Läufen der Führende.

Gute Tat (deine Antwort 1), Größe geprüft. Der größte belegte Sprung ist Gantz nach seiner ersten Rede Ende Januar 2019, bei „am besten geeignet als Ministerpräsident“ von 28 auf 35 % in zwei Wochen, seine Partei von 12 bis 15 auf 21 bis 24 Sitze (Times of Israel, Jerusalem Post, JNS). Im Modell bringt eine gute Tat mit plus 15 dem Likud 6 Sitze. Die Größe liegt am oberen Rand des Belegten, ich lasse sie, wie sie ist.

Offen. Die Wahlabsicht ohne alles liegt für die Union jetzt bei 9,9 % (Ziel 14). Seit die Bindung im Gegenflügel nicht über der Wahlgeschichte liegen darf (nötig für die Erwartung „Yesh Atid vorn“ bei den Russischsprachigen), trägt der Startbonus der Arbeitspartei wieder mehr.

## Deine Antworten von 23:30 Uhr, Stand

| Punkt | Ergebnis |
| --- | --- |
| 3 Rampe bei der Eignung (174) | gebaut. Die beiden Ausreißer der Startwahl bleiben (Lauf 1 Yesh Atid 18, Lauf 8 Likud 37 Sitze), die übrigen 10 Läufe liegen bei Union 23 bis 25. Ursache ist nicht die Eignung. Auch ganz ohne Bonus für das Amt bringt plus 15 Ansehen dem Likud 6 Sitze und Yesh Atid 2, über die Wirkung des Kandidaten selbst. Mit der guten Tat, wie sie ist, ist „jeder Lauf auf einen Sitz“ nicht erreichbar |
| 4 a Bindung von Yesh Atid | wächst nach der Wahl 2015 nicht auf die Hälfte. Die Regel des Docs rückt ein Viertel zum Ziel, und das Ziel ist der eigene Anteil gemessen an der stärksten Partei der Gruppe. 2015 war das in der Liberalen Mitte die Union. Yesh Atid dort nach der Wahl 0,25, 0,27, 0,44 (pragmatisch, prinzipientreu, kompromisslos), die Arbeitspartei stieg von 0,52 auf 0,64 und von 0,21 auf 0,41. Die Bindung schreibt also Stimmen fest, die die Union nur über Startbonus und strategisches Wählen bekam |
| 4 b Herausforderer zwischen den Wahlen | wirkt, mit halber Stärke (Entscheidung vom 5. Dezember). Im Juni 2017 (Lauf 0) Chance Likud 0,70, Yesh Atid 0,51, Arbeitspartei 0,42. Der Effekt teilt sich also fast gleich zwischen Yesh Atid und der Union, Lapid gilt nicht als der eine Herausforderer |
| 4 Ruhewert Lapid | im Lauf 0 fiel er bis Juni 2017 von 61 auf 54 (Ansehen 54, Herzog 41, Netanyahu 60). Nicht geeicht |

## Entwurf Gegenflügel (Frage CB, aus), dritter Stand

Schritt von der Selbsteinordnung zum Flügel. „Mitte“ sagen 55 % aller Juden, das ist kein Lager. Ein Gegenflügel sind die Wähler, die über die Lagergrenze wählen. Die Einordnung gibt die Obergrenze (wer sich rechts nennt, wählt im Zentrum nicht links), die Größe kommt aus Ergebnissen 2015 in Orten, die fast nur aus einem Milieu bestehen.

| Milieu | Flügel | Anteil (S) | Anker (Pew 2016, von dir genannt) | Schritt zum Anteil |
| --- | --- | --- | --- | --- |
| Säkulares Zentrum | Falken | 22 % | Hilonim 62 % Mitte, 14 % links, etwa 24 % rechts | die Rechten unter den Säkularen sitzen rechnerisch in Peripherie und bei den Russischsprachigen (60 % von ihnen rechts). Die Falken des Zentrums nennen sich Mitte und wählen rechts, Größe aus dem Norden Tel Avivs (Likud 22 %, Kulanu 9 %) |
| Säkulare Peripherie | Tauben | 15 % | wie oben | Union, Yesh Atid und Meretz holten in Be'er Scheva 21 %, in Aschdod 18 %. Etwa 7 Punkte davon erklärt die Mitte der Russischsprachigen, 14 % wählen heute schon so, der Rest braucht den Flügel |
| Traditionelle | Tauben | 15 % | Masortim etwa gleich oft Mitte wie rechts | wie Peripherie, Entwicklungsstädte 12 % |
| Russischsprachige | Säkular-liberale Mitte | 40 % | | 30 % Mitte und 10 % links (Bronfman, Ynet 2015), passt zur Rechnung aus Pew (40 % nicht rechts) |
| Nationalreligiöse | Moderate | 7 % | Datiim 56 % rechts, 41 % Mitte | die Mitte der Datiim wählt meist trotzdem Jüdisches Heim. Mit 8 % wird deine Zelle „Nationalreligiöse kompromisslos“ rot (Likud 10,3 statt höchstens 10), deshalb 7 |

Feste Prüfung der Richtung mit dem Entwurf grün, alle alten Zellen unverändert. Meretz ohne Startbonus 3,41 % (Standard 3,36). Dafür bleibt Meretz im Säkularen Zentrum auf dem Wert der Wahlgeschichte (0,7), sonst nimmt der Falkenflügel der Partei Wähler der Liberalen Mitte. Eigene Erwartungen für die neuen Flügel stehen noch nicht in der Prüfung.

| Größe | Standard (v161) | Entwurf (v160g) | Ziel |
| --- | --- | --- | --- |
| Startbonus Arbeitspartei | 1,51 | 0,76 | klein |
| Startbonus Yesh Atid, Meretz | 0,31, 0,95 | −0,12, 0,40 | klein |
| Altlast Shas, Yisrael Beiteinu | −0,96, −1,14 | −0,94, −0,72 | |
| Wahlabsicht ohne alles, Union | 9,4 % | 12,1 % | 14 getrennt |
| Likud im Säkularen Zentrum ohne alles | 1,4 % | 10,5 % | etwa 20 |
| Union bei Peripherie, Traditionellen | 5,8, 4,6 % | 13,8, 12,4 % | 9 bis 12 |
| Startwahl im Mittel | genau | genau | |
| Union in 12 Läufen | 15,5 bis 19,8 % | 14,8 bis 19,9 % | 1 Sitz |
| Umfragen 2017 Union, Yesh Atid, Likud | 15, 12, 28 | 16, 14, 27 | 16, 23, 22 bis 26 |
| Erste Wahl 2019, Likud Mitte | im Band | 27, nicht im Band | 35 |
| Gantz allein | 5 bis 7 | 6 bis 8 | 12 bis 15 |
| Mittepartei über 30 | 1 von 36 | 0 von 36 | ab 4 |
| Frühe Wahlen bis Mitte 2018, Block ab 61 | 8 von 30, rot | 6 von 31, grün | |
| Werte außerhalb des Bands | 8 | 10 | 0 |
| Dauer | 878 s | 954 s | unter 1200 |

Urteil. Der Entwurf halbiert den Startbonus der Arbeitspartei und trifft die Union 2017. Er löst nicht Yesh Atid 2017, nicht die Mittepartei über 30 und macht den Likud ab 2019 eher schwächer (die Falken wählen nach dem Abklingen zum Teil Mitte). Zwischen zwei Verläufen liegen etwa 3 Werte Zufall.

## Stand der Reihenfolge

| Schritt | Punkt | Stand |
| --- | --- | --- |
| 1 | BN, BQ, BT, BU, BO, BP | fertig |
| 2 | BK mit BM | gebaut (165), Ziel verfehlt, Ursache gemessen, Fragen BX bis BZ |
| 2 | BL | gebaut (166), Überfall 19 von 36 (Ziel 2 von 3, Prüfung grün) |
| 2 | BS | gebaut (167), kein Krieg mit der Hisbollah in 12 von 12 Läufen, Überfall der Hamas 28 von 36 |
| 3 | BV | gebaut (168), ohne Rat wählen 1,2 bis 5,1 % der Ultraorthodoxen (Ziel 4 bis 7) |
| 3 | BR | gebaut (169), noch nicht im Verlauf gemessen |
| 3 | BW | gebaut (172), noch nicht im Verlauf gemessen |
| 4 | Arabische Listen, Tkuma, Laufzeit | offen |

## Schritt 1

| Punkt | Bau | Gemessen |
| --- | --- | --- |
| BN (162) | Topf 24, Amt 4, Untergrenze des Kopfs, Gewicht im Wunsch 3 je Punkt mal Ämtergewicht des Chefs (S) | Startregierung echt in 23 von 36, darin Finanzen Kulanu 23, Bildung Jüdisches Heim 23, Verteidigung Likud 23. Yisrael Beiteinu über Erweiterung 2 Läufe, beide Verteidigung. Fall 2021 nicht vergleichbar, in allen 4 Regierungen ohne Likud saß Kulanu und bekam die Finanzen |
| BQ (164) | Abzug bei Ermittlung gegen den Ministerpräsidenten 5 (S) | Partner geht binnen eines Jahres 10 → 3, 5 → 2, 0 → 2 von 28. Unterschied im Zufall. Frühe Wahlen bis Mitte 2018 in den Verläufen 5, 10, 13 von 36 (v151 bis v153), schwankt |
| BT (163) | Salah lehnt Wahlen zur Knesset ab | tritt nicht bei, wird nicht angeworben, gründet nicht |
| BU | geprüft | Vereinte Liste in Umfragen 13,9 bis 14,2 Sitze, vorher 13,4 bis 14,1 |
| BO, BP | Markierung entfernt | |

## Schritt 2, BK mit BM

Lage der Union geprüft (uebergabe/diag/union_lage.py, nutzen_teile.py). In der Position der Partei liegt kein Fehler. Im Friedenslager ist die Union für Pragmatische an allen Stützstellen die nächste Partei, für Prinzipientreue an zwei Dritteln, für Kompromisslose ist es Meretz. In der Liberalen Mitte ist Yesh Atid an 78 bis 100 % der Stützstellen die nächste.

Neues Eichwerkzeug uebergabe/diag/eich_bindung.py, danach uebergabe/diag/eich_wahltag.sh. Regeln: gemessen wird ohne Startbonus, Yesh Atid startet höchstens mit einem Viertel (BM, Regel des Docs für neue Parteien), Kulanu mit 0. Die Regel passt mit deiner Prüfung zusammen, Yesh Atid bleibt in der Liberalen Mitte vorn (25,9 gegen 23), solange die Arbeitspartei dort nicht voll gebunden ist.

| Größe | vorher | nachher | echt |
| --- | --- | --- | --- |
| Union am Wahltag ohne Startbonus | 11,2 % | 13,0 % | 19,0 % |
| Yesh Atid ohne Startbonus | 11,1 % | 8,9 % | 9,0 % |
| Summe der Abweichungen aller Listen ohne Startbonus | 20,8 | 16,9 | 0 |
| Startbonus der Arbeitspartei | 1,64 | 1,51 | |
| Startwahl mit Startbonus | genau | genau | |

Geprüft und verworfen. Hauptpartei des Milieus in jeder Zelle voll gebunden (Union 15,6 %, aber Arbeitspartei vor Yesh Atid in der Liberalen Mitte, Prüfung rot). Flachere Verteilung auf die Flügel als K 7 (Otzma bei den kompromisslosen Kahanisten nicht mehr vorn, Prüfung rot), deshalb K 8 statt 10.

Strategisches Wählen danach gemessen (12 Läufe bis zum Wahltag, Wahltag jeweils neu geeicht).

| Stärke | Chance aus | Union kleinster bis größter Wert | Streuung | Eichung |
| --- | --- | --- | --- | --- |
| 1,0 | Umfragen (heute) | 17,9 bis 20,7 % | 0,69 | fest |
| 1,5 | Umfragen | 16,9 bis 21,9 % | 1,32 | fest |
| 2,0 | Umfragen | 19,5 bis 24,2 % | 1,20 | findet keinen festen Wert |
| 1,0 | Wahlabsicht ohne Bonus | 18,3 bis 20,0 % | 0,41 | fest |
| 2,0 | Wahlabsicht ohne Bonus | 18,5 bis 21,4 % | 0,65 | langsam, Union im Mittel 20,1 % |

Umfragen 2017 (deine Gegenprobe, echt Yesh Atid 24 bis 27, Union 10 bis 13, Likud 22 bis 26).

| Stand | Likud | Yesh Atid | Union |
| --- | --- | --- | --- |
| v152 (neue Bindung) | 26 | 13 | 14 |
| v153 (dazu BL) | 27 | 15 | 14 |
| v153a (Chance aus Wahlabsicht, Stärke 2) | 28 | 17 | 12 |

Wahlabsicht vor dem Wahlkampf als neues Eichziel (im Werkzeug eingebaut, Ergebnis nicht übernommen). Ziel ist der Schnitt der Umfragen der letzten Woche, berichtigt um die Wirkung der gemeinsamen Liste. Ohne Startbonus und ohne Bonus für das Amt liegt das Modell bei Likud 19,7 (Ziel 18,3), Union 9,3 (16,8), Yesh Atid 10,2 (12,5), Jüdisches Heim 8,9 (10,2), Shas 10,4 (6,1), Yisrael Beiteinu 7,7 (4,6). Die Bindung in ihren Grenzen ändert das kaum (Union 9,4).

## Schritt 2, BL

Vier Werte geändert (166). Zurückhaltung bei Stärke 30 und 50 von −10 und −60 auf +55 und −20, begrenzt von +60 und +40 auf +100 und +60. Der Likud hält bis Anlass 34 zurück, wählt bis 49 begrenzt, darüber groß. Yisrael Beiteinu will ab 31 begrenzt, das Jüdische Heim immer.

| Größe | vorher | nachher |
| --- | --- | --- |
| Antworten des Likud auf die Hamas in 8 Läufen bis 2023 | 21 begrenzt, 2 groß, 1 Kontrolle | 11 Waffenruhe, 9 begrenzt, 2 groß, 4 Kontrolle |
| Überfall bis Ende 2025 (36 Läufe) | 11 bis 13 | 19, davon 17 bis Ende 2023, 5 vereitelt |
| Likud an der ersten Wahl 2019 | 26 (nicht im Band) | im Band |
| Netanyahu gestürzt | 12 | 4 |

Der Stichtag 2019a ist jetzt die erste Knessetwahl 2019 mit dem gezählten Ergebnis. Sie gibt es in 26 von 36 Läufen, davon 2 vor Juli. Ohne Wahl 2019 gilt die Wahlabsicht am Jahresende.

## Verläufe

| Verlauf | Stand | nicht im Band | Überfall | Wahlen 2019 bis 2022 Mitte | Mitte über 30 | Dauer |
| --- | --- | --- | --- | --- | --- | --- |
| v151 | Schritt 1 | 8 | 11 | 2 | 0 | 830 s |
| v152 | dazu BK mit BM | 6 | 13 | 1 | 0 | 807 s |
| v153 | dazu BL | 6 | 19 | 1 | 0 | 824 s |
| v153a | Messung BX, Stärke 2 | 6 | 17 | 1 | 0 | 779 s |
| v154 | dazu BS | 6 | 20 | 1 | 0 | 764 s |
| v155 | dazu BV | 8 | 25 | 1 | 0 | 771 s |
| v156 | dazu BR, Chance aus der Wahlabsicht, Altlast | 9 | 28 | 1 | 0 | 954 s |
| v157 | dazu BW, Rechenzeit | 9 | 26 | 1 | 0 | 867 s |
| v158g, v159g, v160g | Entwurf Gegenflügel, drei Stände | 6, 10, 10 | 26, 24, 26 | 1 | 0 | 949 bis 954 s |
| v161 | Standard mit Rampe (174) | 8 | 26 | 1 | 1 | 878 s |
| v162 | Gegenflügel an, 175, 176 | 9 | 29 | 1 | 0 | 983 s |
| v163 | Messung Koordination 4 | 11 | | 1 | 2 | 938 s |

Feste Einzeltests alle 12 grün, nichts gelockert.

## Quellen

- Umfragen 2014 und 2015, [Wikipedia, Opinion polling for the 2015 Israeli legislative election](https://en.wikipedia.org/wiki/Opinion_polling_for_the_2015_Israeli_legislative_election), [Times of Israel, gemeinsame Liste 23 zu 21, getrennt 17](https://www.timesofisrael.com/poll-joint-livni-herzog-list-could-beat-out-likud/), [Globes](https://en.globes.co.il/en/article-joint-herzog-livni-party-could-be-largest-after-election-1000991321)
- Umfragen 2017, [Times of Israel, Likud 26, Yesh Atid 25, Union 10](https://www.timesofisrael.com/new-poll-puts-likud-and-yesh-atid-neck-and-neck/), [Globes, Yesh Atid 27, Likud 22, Union 13](https://en.globes.co.il/en/article-poll-shows-israeli-opposition-parties-drawing-level-1001171009), [Jerusalem Post, je 25](https://m.jpost.com/israel-news/poll-likud-yesh-atid-tied-515729)
- Salah und die nördliche Islamische Bewegung, Times of Israel, ECFR, Brookings (Websuche vom 7. Dezember 2026, ohne Link notiert)

## Dateien

kern/land.py, spiel.py, politiker.py, personen.py, gesetze.py, regierung.py, vt/vtest.py, koalition.py, daten/exakt_ar2.json, eich_wahltag.json, tests/verlauf/lauf.py, auswertung.py, uebergabe/diag/eich_bindung.py, eich_wahltag.sh, startbild_wahltag.py, union_lage.py, nutzen_teile.py, anlass_verteilung.py, ressort_laeufe.py, uebergabe/doc_aenderungen.md 162 bis 166, uebergabe/Problemliste v23.md, uebergabe/berichte/verlauf_v151 bis v153a
