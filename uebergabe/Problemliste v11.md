# Problemliste v11 (Stand 6. Dezember 2026, Verlauf v124, 36 Läufe, 17,2 Minuten)

S heißt frei gesetzt, Ü hochgerechnet oder vereinfacht.

## Kritisch

| Nr | Problem | Zahl | Ursache, gemessen | Vorschlag |
| --- | --- | --- | --- | --- |
| 1 | Feste Prüfung früher Wahlen rot | 20 von 36, davon 16 mit zweiter Wahl 2015 (erlaubt 9) | 11 Läufe, der rechte Block hat ohne Yisrael Beiteinu 58 bis 60 Sitze, Yisrael Beiteinu steht zum Start unter einer roten Linie (Groll gegen den Likud 64, Grenze 60). 5 Läufe, Block 61 bis 64, aber Kulanu, Jüdisches Heim oder UTJ wollen nur tolerieren. Entscheidung B ändert daran nichts | Entscheidung offen, siehe Bericht, Fragen E und F |
| 2 | Ernsthafte Gespräche der Union fehlen weiter | 1 von 36 | Die Summe der Union für den Eintritt liegt bei −51 bis −65 (3 Läufe gemessen), die Schwelle bei −15. Diese Summe rechnet schon mit den Gewichten des Typs des Chefs. Mit erwartetem Groll und Bindungsverlust würde sie noch kleiner. C wie beschrieben bringt also keine Gespräche. Nicht gebaut | Zuerst die Zeilen der Summe aufschlüsseln (fehlt noch). Vermutung, nicht gemessen, es fehlt ein Angebot in der Sache an den Neuen (echt die Friedensinitiative und das Außenministerium) |
| 3 | Wahlen 2019 bis 2022 zu wenige | Mitte 2 (echt 5), rot | nicht untersucht | offen |
| 4 | Mittepartei über 30 Sitze | 0 von 36, rot | nicht untersucht | offen |
| 5 | Regierung ohne Likud zu selten | 3 von 36 (Prüfung will mindestens 4), neu rot, v123 5 | wahrscheinlich Folge von B (Minderheitsregierungen der Union entfallen), nicht einzeln geprüft | offen |
| 6 | test_richtung rot | wie v10 | nicht bearbeitet | offen |

## Wichtig

| Nr | Problem | Zahl | Vorschlag |
| --- | --- | --- | --- |
| 7 | Yesh Atid steigt nicht | 14 statt echt 18,5 bis 26 | Wählerflüsse der Union je Milieu nicht gemessen, offen |
| 8 | Shas steigt 2016 bis 2018 statt zu fallen | 8,1 auf 9,5, echt 7 auf 4 | Nebenwirkung von 96 (Ausgangswert −0,69 klingt ab). Echt verlor Shas in den Umfragen an den Likud und litt unter den Ermittlungen gegen Deri. Ursache im Modell suchen |
| 9 | Kulanu zu stark | 10, echt 6 bis 7 | schon vor 96, Ausgangswert 0,02 |
| 10 | Beliebtheit folgt den Umfragen kaum | Herzog 45 auf 43, Lapid 45 auf 46 | Der Stoß hängt an der Änderung je Termin, die Rückkehr zum Ruhewert hebt ihn auf. Vorschlag, der Ruhewert selbst verschiebt sich mit dem Stand der Umfragen gegen das letzte Ergebnis, Entscheidung offen |
| 11 | Union bricht nicht | bei der zweiten Wahl 36 von 36 Läufen noch zusammen, bei der dritten 33 | Das Listenereignis bewertet die alte Liste neu, mit altem Schlüssel gegen die eigene Umfrage (kern/vt/block3.py, gelesen, nicht gemessen). Für den Zerfall einer alten Liste rechnet es 30 Verdruss, und Hatnua bringt Stimmen. Echt brach Gabbay aus persönlichem Streit. Die Trennung über Groll ab 60 gibt es, ein neuer Chef hat diesen Groll nicht |
| 12 | Stürze bis April 2019 | 0,72 je Lauf, echt etwa 2 | besser (v123 0,19), bei anderen Parteien nicht untersucht |
| 13 | Tolerierer wollen immer Neuwahlen | Anreiz über 10 bei jedem Tolerierer direkt nach der Wahl | Im Neuwahlanreiz zählen erwartete Ämter nach der Neuwahl, obwohl dieselbe Partei den Eintritt gerade abgelehnt hat. Minderheitsregierungen kommen so nie zustande. Vorschlag, erwartete Ämter nur, wenn die Partei nach den erwarteten Sitzen in eine Regierung eintreten würde |
| 14 | Likud, arabische Listen, Otzma 2026 | wie v10 (Likud 2019 Mitte 29,5, arabisch 15, Otzma 2026 ohne Sitz in 19 Läufen) | offen |

## Geprüft, kein Fehler

Silvan Shalom als Chef der Arbeitspartei (2 von 36 Läufen in v123). Es ist Silvan Shalom vom Likud. Weg in Lauf 15, im September 2018 wirbt die Arbeitspartei ihn mit der Zusage eines Amts ab (Regel Abwerben, er ist Karrierist ohne Amt), im März 2019 gewinnt er die Vorsitzwahl. Das ist derselbe Weg wie echt bei Gabbay (von Kulanu zur Arbeitspartei, dann Vorsitz). Meine Aussage in v10, einen solchen Quereinstieg gebe es nicht, war falsch. Warum Gabbay selbst nicht wechselt, ist nicht gemessen. Nach dem Code kommen zwei Gründe in Frage. Die Regel wirbt nur Leute ohne Amt ab, und eine Partei mit genug Personal nur Leute ab Bekanntheit 60 (S), Gabbay startet mit 35. Echt trat er im Mai 2016 aus Protest gegen Liebermans Ernennung als Minister zurück, einen solchen Rücktritt gibt es im Spiel nicht.
