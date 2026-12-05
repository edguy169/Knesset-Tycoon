# Bericht Fable v3, Stand 5. Dezember 2026, 15 Uhr (v82 bis v84)

Zwischenbericht als Datei, die Arbeit läuft weiter. Stand im Repo Branch fable. S heißt frei gesetzt, Ü heißt belegt.

## Erledigt

| Auftrag | Ergebnis |
| --- | --- |
| Teil 1, Auslöser Platz 1 berichtigt | hinter dem Gespräch, keine Partei der Liste wäre allein Erste. Feuert in 87 Wahlen 2019 bis 2022 bei keiner Liste |
| Teil 2, Listentest 2015 | wieder streng und grün, Awoda+Hatnua 300 von 300 |
| Teil 3, Gegenangebot allgemein | gebaut, Doc-Änderung 27 |
| Teil 4.1, allein an der Hürde gescheitert | 0,3 je Wahl bis 2022, in echt 1,2 je Wahl (Ü). Kein Fehler. Versuch mit 1,4 statt 0,8 Punkten Unsicherheit zurückgenommen (Doc-Änderung 28, Entscheidung offen) |
| Teil 4.2, Netanyahu gestürzt | 9 von 36, hängt nicht am Start (3 von 20 Läufen mit Likud bis 29 Sitzen, 6 von 16 mit 30 und mehr). Bis 2022 nur 4 |

## Neu gemessen, Listen des Likud

| Messung (v83, 87 Listenereignisse 2019 bis 2022) | Zahl |
| --- | --- |
| Likud in der eigenen Umfrage Erster | 54 |
| Likud nicht Erster | 33 (Awoda vorn 23, Jüdisches Heim 7, Kulanu 2, Shas 1), in 19 von 36 Läufen |
| Likud nicht Erster und auf einer Liste | 30 von 33 |
| Likud Erster und auf einer Liste | 2 von 54 |
| Likud in der Umfrage beim Ereignis, wenn Erster | Mitte 18,5 %, der Zweite 12,9 % |
| Likud in Lauf 2 vier Wochen nach der Wahl 2015 | 13,7 % (Ergebnis der Wahl 23 %) |

Die Kette. Zwischen den Wahlen zeigen die Umfragen die aufrichtige Wahl (Doc, Wahl des Regierungschefs, Entscheidung vom 4. Dezember). Der Likud liegt dort 8 Punkte unter seinem Wahlergebnis und beim Listenereignis in 38 % der Fälle hinter einer anderen Partei. Dann greift bei ihm der Auslöser Nähe (Beziehungswert zu Kulanu 100, weil sie jahrelang zusammen regieren), und die Liste lohnt sich, weil sie nach der Schätzung aus Teil A zur größten wird und den Zulauf der Wähler bekommt. Zerlegt für Lauf 16, Likud 12,9 %, Kulanu 9,3 %, Awoda 15,1 %. Summe des Likud +98 (davon Sitze 70), Kulanu −4, das Gegenangebot schließt die Lücke.

Einordnung. In echt gab es das (Kulanu im September 2019 auf der Liste des Likud, Likud Beiteinu 2013), aber seltener. In echt führte der Likud zwischen den Wahlen fast immer die Umfragen an, weil Befragte dort schon an den Regierungschef denken. Im Spiel sehen Umfragen zwischen den Wahlen anders aus als echte.

Entscheidung offen. Mein Vorschlag, die Regel im Doc bleibt, aber die Parteien beurteilen beim Listenereignis „bin ich Erster" mit derselben Hochrechnung, mit der sie seit Teil A die Sitze schätzen. Das ändert die Reihenfolge nur selten (gemessen ist es nicht). Die größere Frage für Pascal ist, ob Umfragen zwischen den Wahlen den Zuschlag für die Kandidaten zeigen sollen wie echte Umfragen. Das würde auch die Anzeige im Spiel ändern.

## Offen nach Vorrang

| Problem | Stand v83 | Was fehlt |
| --- | --- | --- |
| Listen des Likud zu häufig | 32 von 87 Wahlen | Entscheidung oben |
| Arabische Listen | 2019a, 2021, 2022 Mitte 14 bis 15 (echt 10), 2026 Mitte 13 (echt 19) | die Liste zerfällt nie, Ursache nicht gefunden |
| Likud 2019a und 2020 | Mitte 29 und 28 (echt 35 und 36), unteres Zehntel 19 und 17,5 | hängt an der Kette oben und daran, dass es selten eine große Mitteliste als Gegner gibt (3 von 36) |
| Wahlen 2019 bis 2022 | Mitte 2 bis 3 (echt 5), elf Läufe mit 1 | in elf Läufen hält die Regierung 2015 die volle Zeit bis März 2019 |
| Rotation | 0 von 36 | |
| Netanyahu-Stürze | 5 der 9 in 2024 und 2025 | Ursache je Sturz nicht ausgewertet |

## Was wir nicht wissen

1. Ob der Auslöser Platz 1 in der berichtigten Fassung so gemeint ist, wenn er nie feuert. Die Zionistische Union 2015 entsteht über Hürde (Hatnua) und Nähe (Awoda), nicht über ihn.
2. Warum die Regierung von 2015 in elf Läufen vier Jahre hält (in echt Neuwahl sieben Monate früher).
3. Warum die Vereinte Liste nie zerfällt.

## Werkzeuge neu

| Datei | Zweck |
| --- | --- |
| tests/verlauf/lauf.py | schreibt je Wahl Auslöser der Listen, Stärke beim Listenereignis, Umfrage gegen Ergebnis und an der Hürde Gescheiterte mit |
| uebergabe/diag/listen_zaehlen.py | Häufigkeit der Listen 2019 bis 2022 |
| uebergabe/diag/listen_summe.py | zerlegt die Summe einer Liste in Sitze, Amt, Spitze |
