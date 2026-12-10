# Bericht v30 (10. Dezember 2026, Folgeauftrag zu Bericht v29, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v267 (236, 237, 238), Stand a35af2e |
| Entscheidungen | 1 Abwägung bei Gründungen nach dem Doc (239). 2 Ereignis Listen 7 Wochen vor der Wahl, Gründung bis 8 Wochen davor (240). 3 EI aus, EK in die Problemliste, Prüfung über ziele_aus_chef nach 1 und 2 |
| Parallel | ein zweiter Agent legt uebergabe/Pruefung Doc gegen Code v1.md ab, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 241, Fragen ab EM |

## Schritt 1, Abwägung bei Gründungen (239), Bau

| Teil | vorher (Übergang) | jetzt nach dem Doc |
| --- | --- | --- |
| Wert der eigenen Partei | (Milieu 10 plus Spitze) mal Hürdenchance mal Neigung | (Nähe voll 20 mal Inhaltegewicht, Milieu 10, Aussicht als Chef, Spitze) mal Hürdenchance mal Neigung |
| Aussicht als Chef | fehlte | 20 mal Ämtergewicht seines Typs mal Anteil an einem Amt, erwartete Sitze am Wahltag an 61 mal 10 Ressorts mal Chance zu regieren, höchstens 1 (der Chef nimmt eines) |
| erwartete Sitze | nur für die Hürde | aus derselben Probeumfrage (mit allen anderen Parteien und Messfehler der eigenen Umfrage) |
| Chance zu regieren einer neuen Partei | | wie die nächste Partei mit Sitzen, höchstens 0,5 (Ü) |
| Gegenwert | fest 20 | das beste echte Angebot einer Partei (Summe beim Beitritt mit der Zusage, die sie beim Anwerben gäbe, nur Parteien, die ihn nehmen würden) und seine jetzige Partei |
| Entschluss je Jahr | 50 % an der Schwelle 20 bis 100 % ab Wert 100 | 50 % am Gegenwert bis 100 % bei 80 darüber |
| Austritt, um zu gründen | jederzeit, wenn die eigene Partei über 20 lag | nur im letzten Jahr vor einer Wahl (Doc Zeitpunkt), sonst geht er nur mit einer anderen Partei oder ab dem Groll ohne Alternative |
| Abspaltung | Flügel nach Groll (Doc ohne Abwägung), Streit um die Richtung mit Sitzen aus der Probeumfrage gegen die jetzigen | unverändert, dort steht kein fester Wert |

Schalter KT_AUS=gruend_abwaegung (alles wie vorher) und KT_AUS=austritt_fenster (nur der Zeitpunkt beim Austritt wie vorher). Ausgaben für Einzelläufe KT_DBG_GRUEND=Name (Gründung, Austritt, Anwerbung).

Nachgerechnet in Lauf 1 (Einzellauf).

| Person | Zeitpunkt | Wert eigene Partei | Hürdenchance | erwartete Sitze | jetzige Partei | bestes Angebot |
| --- | --- | --- | --- | --- | --- | --- |
| Danon (Egoist, 55) | Juni 2015, Groll 53 | 136,5 | 0,57 | 4,2 | Likud 19,3 | 12 |
| Regev (Volkstribun, 70) | März 2015, Groll 60 | 85 | 0,99 | 8,7 | Likud 25,3 | 0 |
| Gantz (Egoist, 90) | Juli 2019 | 279 | 1,0 | 12 | | 43,4 |

Auch mit der Abwägung nach dem Doc gründet Danon. Den Ausschlag gibt die Spitze, beim Egoisten 20 mal Ämtergewicht 1,5 mal 3 = 90, zusammen mit der Neigung 2, gegen eine Summe in seiner Partei von 19. Mit dem Gründungsfenster tritt er 2015 nicht mehr aus, um zu gründen. In Lauf 1 treten Regev und Danon im Oktober 2015 trotzdem aus, mit Groll 100 ohne Alternative, als die Regierung um Yisrael Beiteinu erweitert wird (Groll der Übergangenen, Erdan wechselt zur gleichen Zeit mit Groll 86 zu Kulanu). Das ist ein eigener Befund, siehe Problemliste v30, Punkt 33.

Messungen laufen, v269 (239) und v270 (239 mit Schwelle 60).
