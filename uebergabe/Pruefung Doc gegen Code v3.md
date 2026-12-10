# Prüfung Doc gegen Code v3

Stand 10. Dezember 2026, Branch fable bis 9322264 (mit 239 bis 242 und der Sammelentscheidung vom 10. Dezember 2026). Diese Fassung enthält v2 vollständig und ergänzt sie, v1 und v2 bleiben unverändert liegen. In v3 sind die offenen Bereiche aus v2 Regel für Regel nachgeholt, Regieren zuerst. Am Code und an den Daten ist nichts geändert. In der Spalte Art steht „neu“ für neue Zeilen und „neu geprüft“ für Zeilen aus v1, die sich durch die Änderungen seit v1 verschoben haben.

Urteil 1 heißt gebaut wie im Doc, nichts zu tun. Urteil 2 heißt Abweichung ohne Entscheidung von Pascal, nach dem Doc zu bauen. Urteil 3 heißt offener Vorschlag oder Wert, der als Standard läuft, Pascal muss entscheiden oder der Doc-Wert wird gesetzt.

## Was in v2 geprüft ist

| Bereich | Stand |
| --- | --- |
| G a, Wählermodell | Nutzen (Lage, Kandidat mit Beliebtheit je Milieu und „Einer von uns“, Bonus für das Amt, Laune, Haftung, Themen, Neuheitsbonus, Bindung, Hürde und Wirksamkeit), Beteiligung, Lebenslage, Mobilisierung, Empörung, Drohung, Verdruss, Boykott der Empörten geprüft |
| G b, Listen | Ereignis Listen (240), Verzicht und Auflösung, Lager (204), Listenschlüssel, Fusion, Anschluss, Stimmteilungsabkommen geprüft (v3) |
| G c, Regierungsbildung | Auftrag, Vorsprung, Lager, Regierungswille, Phasen und Fristen (3, 2, 1 Versuche, 12 Wochen), Auftrag in Phase 3, Minderheit (119), Neuwahl nach Scheitern geprüft (v3) |
| G d, Verhandlung | Summe (242 a), Bedingungen (242 c), Koalitionsgesetz, Rotation, beste andere Option, Verteilung der übrigen Ressorts (Block 2) geprüft (v3) |
| G e, Personal | Austritt, Werte je Typ, Herausforderung, Gründung, Abspaltung, Beitritt, Anwerben, Nachfolge und Wahl des Vorsitzes (154) geprüft (v3) |
| G f, Regieren | Haftung, Proteste (Deckel 220), Skandale, Anklage, Beliebtheit je Milieu, Laune aus Gesetzen, Laune bei der Wahl als Kosten des Regierens, Zufriedenheit der Partner, Farben, Takt und Wahlpause, Abstimmungen, gebrochene Zusagen und Versprechen geprüft (v3) |
| Abschnitte ohne eigenen Bereich | Formeln in Zustandsdaten (Wirtschaft, Soziales, Gesundheit, Bevölkerung, Sicherheit, Außen, rote Linien), Parteienfinanzierung, Wahlkampf nach Regionen, Kommunalwahlen, Umfragen und Wirkungen je Gesetz. Geprüft sind daraus in v1 bis v3 nur einzelne Regeln (Innere Spannung, Proteste, Skandale, Umfragen mit drei Instituten, Zugkraft, Obergrenze der Beteiligung, Raketenabwehr in Konstanten). Eine Prüfung Regel für Regel steht für diese Abschnitte noch aus |
| Anhang | jeder Schalter (191 aus KT_AN und KT_AUS, 55 aus der Kommandozeile), jeder KT-Wert (64), jede benannte Konstante (90) und jede Person (82) einzeln |

## Neu in v3

1. Wahlpause ab dem Stichtag (14 Wochen) statt ab dem Ereignis Listen (seit 240 7 Wochen), 240 hat die Zeile nicht angepasst (Urteil 3).
2. Die Plätze einer gemeinsamen Liste werden nach dem größten Rest verteilt statt nach Bader-Ofer (Urteil 2, gering).
3. Phase 3 der Regierungsbildung geht immer an den dritten in der Reihenfolge der Empfehlungen, nicht an den Vorschlag einer Knesset-Mehrheit (Urteil 3, gering).
4. Der Computer wirbt bis zur ersten Wahl nicht an, das steht nicht im Doc (Urteil 3, gering).
5. Berichtigung zu v2, der Ärger aus einer Drohung (0,5 je Monat) steht so im Doc, der Fund entfällt.
6. Laune aus Gesetzen, Laune bei der Wahl, Zufriedenheit der Partner, Abstimmungen, gebrochene Zusagen, Block 2, Fusion, Abkommen, Nachfolge und Anwerben folgen sonst dem Doc.

## Die wichtigsten Funde aus v2

1. Die Verhandlungsregeln aus dem Doc fehlen weiter in Nachverhandlung, Erweiterung und Rauswurf. Die Berichtigung 242 a ist gebaut, läuft aber nur mit KT_AN=regeln_immer (Urteil 2).
2. Die Chance zu regieren ist im Standard weiter eine feste Stufe. Die Rechnung aus der Umfrage (242 b) läuft nur mit KT_AN=chance_umfrage. Dazu ist doc_aenderungen 18 zu berichtigen, dort stehen noch die festen Stufen (Urteil 2).
3. Neue Fraktionen bekommen weiter nur eine Bedingung, die Berichtigung 242 c läuft nur mit KT_AN=bed_zwei (Urteil 2).
4. Übergangen nach dem Doc (241) ist gebaut, läuft aber nur mit KT_AN=uebergangen_neu. Im Standard bekommt bei jeder Vergabe jeder ohne Amt mit Anspruch erneut Groll (Urteil 2).
5. Die Macht hinter einer Drohung rechnet mit eigenen Stufen (Lager 0,3, sonst 0) statt mit der Chance zu regieren (Urteil 2, neu).
6. Berichtigung zu v2. Der Ärger aus einer Drohung (0,5 je Monat mal Drohung) steht so im Doc (Laune und Tempo), der Fund aus v2 entfällt (jetzt Urteil 1).
7. Für Tkuma sagt die Sammelentscheidung „62 gilt“, im Standard läuft weiter der Gegenvorschlag 69 (Urteil 2).
8. Die Lücke je Milieu und Anteil nach dem Doc (242 d) läuft nur mit KT_AN=luecke_doc (Urteil 2).
9. Offen bleiben die Schwelle 40 für Gründungen und die Chance auf den Entschluss nach Wert. Die Sammelentscheidung verweist auf „239 d“, dieser Text steht nicht in doc_aenderungen (Urteil 3).
10. Von der Sammelentscheidung ausgenommen und weiter offen sind der halbe Bonus für das Amt zwischen den Wahlen (33), die Rettung an der Hürde (43), die erwartete Koalition (68) und der Typ von Marzel und Gopstein (169) (Urteil 3).

Durch die Sammelentscheidung sind 21 Zeilen aus v1 von Urteil 3 auf Urteil 1 gegangen. Im Anhang tragen Urteil 2 die fünf Schalter aus 241 und 242, die die Doc-Regel nur auf Wunsch einschalten, und zehn Schalter der Kommandozeile, neun fehlen in Nachverhandlung, Erweiterung und Rauswurf, dazu --zwei bei neuen Fraktionen.

## Treffer je Art und Urteil

| Art | Urteil 1 | Urteil 2 | Urteil 3 | zusammen |
| --- | --- | --- | --- | --- |
| A | 10 | 1 | 2 | 13 |
| B | 26 | 1 | 3 | 30 |
| C | 8 | 2 | 0 | 10 |
| D | 4 | 0 | 0 | 4 |
| E | 2 | 0 | 0 | 2 |
| F | 5 | 0 | 1 | 6 |
| G | 26 | 4 | 5 | 35 |
| alle | 81 | 8 | 11 | 100 |

## Tabelle

| Nr | Art | Datei und Zeile | Doc-Stelle | was der Code tut | Urteil | Wirkung |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | C neu geprüft | kern/koalition.py Zeile 715-807 (nachverhandlung), 1051 (Rauswurf); kern/regierung.py Zeile 79; kern/vt/vtest.py (summe, wichtig, zugestehen) | Konzept, Angebote und Antworten (Summe mit Amt des Ministerpräsidenten, Gewichten nach Typ, Wunschressorts, Groll im Haus …), Rauswurf und Erweiterung „Nachverhandlung … nach Wert“ | Die Regeln aus REGELN (--mp, --typgewichte, --wunschabzug, --wunschanteil, --hausgroll, --bwhalb, --reichweite, --schutz, --kompromiss, --nachbessern u. a.) liest vtest zur Laufzeit aus sys.argv. Gesetzt wird sys.argv nur in regierung.bilden. Nachverhandlung, Erweiterung und Rauswurf rufen V.summe und V.wichtig außerhalb davon auf und rechnen ohne diese Regeln. Probe 2015 (Likud, Kulanu, JH, Shas, UTJ) Summe Likud 78,7 statt 220,9, JH 6,1 statt −44,0. Neu geprüft (Stand 9322264). Die Berichtigung 242 a ist gebaut (kern/koalition.py, _mit_regeln), läuft aber nur mit KT_AN=regeln_immer, im Standard fehlen die Regeln weiter | 2 | hoch |
| 2 | G neu | kern/themen.py Zeile 273-278 (_macht) | Konzept, Gegenreaktion, Drohung „Die Macht ist die Chance zu regieren (siehe Summe beim Beitritt), bei Parteien der Regierung 1“; doc_aenderungen 18 (Kandidat oder sein Lager 0,5, sonst 0,2) | Regierung 1, Kandidat 0,5, Partei mit Sitzen im Lager eines Kandidaten 0,3, alle übrigen 0. Weicht von der Chance zu regieren in politiker._chance_reg ab (Lager 0,5, sonst 0,2) | 2 | mittel |
| 3 | G neu | kern/politiker.py (aemter, _UEBERG_NEU) | Konzept, Übergangen, Zeile Vergabe; Commit 7f1e00b „241 Berichtigung, Widerspruch zwischen Doc und Code“, Eintrag 241 fehlt noch in doc_aenderungen | Die Berichtigung nach dem Doc (voller Groll nur bei Bildung der Regierung, sonst nur für den, der sein Amt verliert) ist gebaut, aber nur mit KT_AN=uebergangen_neu an. Im Standard bekommen bei jeder Vergabe alle ohne Amt mit Anspruch erneut +30 (Regev und Danon Groll 100 im Oktober 2015) | 2 | mittel |
| 4 | C neu geprüft | kern/listenereignis.py Zeile 384, kern/regierung.py Zeile 141 (bedingungen) | Konzept, Angebote und Antworten, Bedingungen der Klientelparteien (Startfraktionen mit --zwei, zwei Wunschressorts) | Neue Fraktionen bekommen ihre Bedingungen zur Laufzeit ohne --zwei, also höchstens 1 statt 2. Neu geprüft (Stand 9322264). Berichtigung 242 c gebaut, nur mit KT_AN=bed_zwei | 2 | mittel |
| 5 | G neu geprüft | kern/politiker.py Zeile 1578-1584 (_chance_reg), kern/koalition.py Zeile 599-606 (neuwahlanreiz) | Konzept, Summe beim Beitritt, Zeile Chance zu regieren „Vor einer Wahl ist es die Chance aus dem Messfehler der Umfrage wie bei der Hürde, dass die Parteien, die einen Kandidaten empfehlen würden, zusammen auf 61 Sitze kommen“; Neuwahlanreiz „Chance zu regieren aus Block und Empfehlung“ | Feste Stufen, im Code als „Ü“ markiert. Anwerben, Beitritt und Gründung (über _chance_reg_neu, 239) rechnen 1 für die Partei des Ministerpräsidenten, 0,5 für Kandidaten und ihr Lager, sonst 0,2. Der Neuwahlanreiz rechnet 1, wenn das Lager des Ministerpräsidenten 61 erwartete Sitze hat, sonst 0,5 im Lager und 0,2 außerhalb. Neu geprüft, das Doc widerspricht sich. Die Zeile Chance zu regieren in Summe beim Beitritt verlangt die Rechnung mit Messfehler und Empfehlungen, doc_aenderungen 18 nennt für dieselbe Chance „Kandidat für das Amt oder sein Lager 0,5, sonst 0,2“ und 2 „Lager des Ministerpräsidenten in erwarteten Sitzen“. Pascal muss festlegen, welche Fassung gilt. Neu geprüft (Stand 9322264). Die Rechnung aus der Umfrage ist als 242 b gebaut (chance_regieren, chance_kandidat), läuft aber nur mit KT_AN=chance_umfrage. Damit gilt die Zeile Chance zu regieren des Konzepts als Ziel, 18 ist entsprechend zu berichtigen. Ein Eintrag 242 fehlt noch in doc_aenderungen | 2 | mittel |
| 6 | G neu | kern/listenereignis.py (sitze_an_fraktionen, Rundung der Sitze in einer Liste) | Konzept, Listenschlüssel „Nach Stärke (Standard), Plätze im Verhältnis zur erwarteten Stärke beim Abschluss, umgerechnet nach Bader-Ofer“ | Stärke beim Abschluss, Schlüssel der letzten Wahl (32, 42) und gesicherte Plätze wie im Doc. Die Plätze werden aber nach dem größten Rest verteilt, nicht nach Bader-Ofer. Bei knappen Resten kann ein Sitz beim kleineren Partner landen, den Bader-Ofer dem größeren gäbe | 2 | gering |
| 7 | A neu geprüft | kern/politiker.py Zeile 1189-1197 (luecke), 1408-1411 (gruendung_luecke) | Konzept, Neugründung aus einem Milieu, Lücke „je Milieu und Anteil (ohne Boykott) … Nahe Gruppen … wenn sie in den Schmerzgrenzen der jeweils anderen liegen“ | luecke („Übergang, Gewicht der Gruppe im Land“) rechnet Wähler ohne Partei mal Gewicht der Gruppe an allen Wahlberechtigten mal 120, Boykott nicht abgezogen. Nahe Milieus nur, wenn die Mitte des einen in der Spanne des anderen liegt (Spanne statt Schmerzgrenze, enger). Neu geprüft (Stand 9322264). Berichtigung 242 d gebaut, nur mit KT_AN=luecke_doc | 2 | gering |
| 8 | B neu geprüft | kern/vt/block3.py Zeile 20-24 (VOR Jüdisches Heim und Tkuma) | doc_aenderungen 62 (Entscheidung vom 6. Dezember, Wähleranteil mal Umfrage Dezember 2014) und 69 (Gegenvorschlag, Entscheidung offen) | Standard ist der Gegenvorschlag 69 (4,05 und 3,33 durch 0,8), die entschiedene Fassung 62 nur mit KT_TKUMA_UMFRAGE=1. Wirkt nur auf die Listenbildung zum Start 2015. Die Sammelentscheidung (Zeile 27) sagt „62 gilt“, der Standard ist aber weiter der Gegenvorschlag 69 | 2 | gering |
| 9 | A neu geprüft | kern/politiker.py Zeile 1216 (GRUEND_BEK) | Konzept, Gründung durch Parteilose, Bedingung „Bekanntheit ab 60 (Startwert)“; doc_aenderungen 39 „Bekanntheit ab 40 (S)“, Überschrift „Schwelle Entscheidung offen“ | Standard 40, Kommentar „Vorschlag vom 5. Dezember 2026, Entscheidung offen, vorher 60“. Gilt auch für kann_gruenden beim Austritt, Anwerben, Eintritt. Laut Sammelentscheidung ausgenommen, „entschieden in 239 d“. Ein Text 239 d steht nicht in doc_aenderungen (Stand 87710c5), im Code weiter 40. Bleibt offen, bis der Eintrag nachgetragen ist | 3 | hoch |
| 10 | A neu geprüft | kern/politiker.py Zeile 1348-1351 (gruendungen) | Konzept, Gründung durch Parteilose, Entschluss; doc_aenderungen 123 „Chance der Gründung nach Wert (Vorschlag, Entscheidung offen)“ | Chance im Jahr 50 % an der Schwelle bis 100 % ab Wert 100 läuft als Standard (Schalter KT_AUS=gruend_chance). Laut Sammelentscheidung ausgenommen, „entschieden in 239 d“, Text in doc_aenderungen nicht auffindbar, Code unverändert | 3 | hoch |
| 11 | B neu geprüft | kern/waehler.py Zeile 269, kern/spiel.py Zeile 422 (AMT_ZWISCHEN) | doc_aenderungen 33 „Bonus für das Amt zwischen den Wahlen zur Hälfte (Entscheidung offen)“ | Standard 0,5 zwischen den Wahlen, Kommentar im Code nennt „Entscheidung vom 5. Dezember 2026“, in doc_aenderungen steht keine Entscheidung. Wirkt auf alle Umfragen zwischen den Wahlen, damit auf Neuwahlanreiz, Ereignis Listen, Gründungen. Von der Sammelentscheidung ausgenommen und eigens behandelt (Zeile 5), weiter offen | 3 | hoch |
| 12 | B neu geprüft | kern/waehler.py Zeile 168, 431-444 (Rettung, KT_RETT_K 1,2) | doc_aenderungen 43 „Rettung an der Hürde (… Entscheidung offen)“ | im Standard an, Stärke 1,2 „(S, geeicht, Entscheidung offen)“. Von der Sammelentscheidung ausgenommen, wird gemessen (Zeile 6) | 3 | hoch |
| 13 | B neu geprüft | kern/milieus.py Zeile 72-136, 347 (koal_erw) | doc_aenderungen 68 „Erwartete Koalition bei der Wahlentscheidung (Idee von Pascal, Ausgestaltung Entscheidung offen)“ | im Standard an (Schalter KT_AUS=koal_erw). Von der Sammelentscheidung ausgenommen, wird zerlegt (Zeile 8) | 3 | hoch |
| 14 | G neu | kern/koalition.py Zeile 918 (wahlpause), 976-985 (Takt) | Konzept, Reihenfolge der Gesetze, Zeile Wahlpause „vom Ereignis Listen einer Knessetwahl bis zur neuen Regierung wird kein Gesetz eingebracht“; doc_aenderungen 240 (Ereignis Listen 7 Wochen vor der Wahl) | Wahlpause ab dem Stichtag 14 Wochen vor der Wahl, vorher ab dem Ereignis Listen (16). 240 hat die Zeile Wahlpause nicht angepasst, nach dem Doc läge sie jetzt bei 7 Wochen. Takt 8 Wochen und Abstimmung nach 4 Wochen wie im Doc | 3 | mittel |
| 15 | G neu | kern/buendnis.py Zeile 225-237 (verzicht_oder_aufloesung) | Konzept, Ablauf vor jeder Wahl und Dynamisches Parteiensystem, Auflösung „klar unter der Hürde (Chance zu scheitern ab 80 %, S) und ohne Liste, Anschluss, Fusion oder Verzicht“ | Schwelle 80 % und Wert der Eigenständigkeit (47) wie im Doc. Eine allein antretende Partei unter 0,3 % wird übersprungen, sie verzichtet nicht und löst sich nicht auf, tritt also allein an. Die Grenze 0,3 steht nicht im Doc | 3 | gering |
| 16 | G neu | kern/vt/vtest.py Zeile 949-951, 1112-1114; kern/regierung.py Zeile 30-41 (_praes) | Konzept, Ablauf der Regierungsbildung, Auftrag „wer 61 Empfehlungen hat oder mehr als 3 Sitze Vorsprung, bekommt den ersten Auftrag automatisch. Sonst entscheidet der Präsident, zuerst nach seinem Lager (gemessen an seinem Milieu), dann nach seinem Groll“ | 61 und Vorsprung 3 wie im Doc. Das Lager des Präsidenten ist ein fester Wert (rechts oder links), das der Kandidaten wird an der Sicherheit ihrer Partei ab 50 gemessen, nicht am Milieu. Danach Groll, dann Empfehlungen wie im Doc | 3 | gering |
| 17 | G neu | kern/vt/vtest.py Zeile 939-955, 1112-1127 (formation, Versuche); kern/spiel.py Zeile 356, 372-378 (neuwahl) | Konzept, Ablauf der Regierungsbildung (Phase 1 drei Versuche in 6 Wochen, Phase 2 zweiter Kandidat zwei Versuche in 4 Wochen, Phase 3 „wen eine Knesset-Mehrheit vorschlägt“ ein Versuch in 2 Wochen, danach Neuwahl), Kandidaten (Egoist als dritter Kandidat ohne 61 Empfehlungen) | Versuche 3, 2, 1 alle 2 Wochen und Neuwahl nach 12 Wochen wie im Doc. Phase 3 bekommt immer der dritte in der Reihenfolge der Empfehlungen (Kommentar „Ü der größte Egoist außerhalb der Kandidaten“), einen Vorschlag der Knesset-Mehrheit für einen der beiden ersten Kandidaten gibt es nicht | 3 | gering |
| 18 | G neu | kern/politiker.py Zeile 1794-1850 (eintritte, Anwerben) | Konzept, Anwerben (kein Abwerben mit Amt, Computer wirbt bei weniger Politikern als der Hälfte seiner Sitze oder für bekannte, Angebot Amt als Zusage 20 mal Chance zu regieren, Parteilose alle 4 Wochen in den 26 Wochen vor dem Ereignis Listen, Egoist und Volkstribun ohne Angebot nur, wenn sie nicht gründen können) | wie im Doc. Zusätzlich wirbt der Computer bis zur ersten Wahl gar nicht („(S) die Startdaten 2015 gelten bis zur ersten Wahl“), das steht nicht im Doc | 3 | gering |
| 19 | F neu geprüft | daten/politiker_2015.json (Baruch Marzel, Benzi Gopstein, Feld typ) | doc_aenderungen 169 „Baruch Marzel und Benzi Gopstein, suchen Volkstribun, ersetzen Überzeugter (Vorschlag, im Bericht v23 als Frage)“ | Daten stehen auf Überzeugter, im Konzept Volkstribun. Eine Entscheidung zum Typ ist nicht vermerkt. Wirkt auf das Risiko des Ausschlusses nach 7A (25 statt 5 %). Von der Sammelentscheidung ausgenommen (Zeile 31), weiter offen | 3 | gering |
| 20 | A | kern/politiker.py Zeile 1285-1312 (gruend_wert, bestes_angebot) | Konzept, Gründung durch Parteilose, Abwägung (Nähe voll, Milieu +10, Aussicht als Chef, Spitze, bestes Angebot und jetzige Partei); doc_aenderungen 239 | Seit 239 (heute vom anderen Agenten gebaut, im Standard) rechnet gruend_wert mit Nähe, Milieu, Aussicht aus erwarteten Sitzen und vergleicht mit dem besten echten Angebot und der jetzigen Partei. Die frühere Übergangsformel mit festem Angebot 20 gilt nur noch mit KT_AUS=gruend_abwaegung. | 1 |  |
| 21 | A | kern/politiker.py Zeile 1234-1250 (huerden_chance) | doc_aenderungen 39 (Probeumfrage statt Übergangsformel) | Probeumfrage gebaut. Ohne laufendes Spiel (_SPIEL leer) fällt sie auf die alte Übergangsformel (pw minus 250) durch 150 zurück, im Spiel nie | 1 |  |
| 22 | A | kern/politiker.py Zeile 439-444 (passt) | Konzept, Eintritt, „welche Partei passt“ (Schmerzgrenzen nach Milieu und Anteil, Groll unter 30) | Funktion mit „Übergang, gewichteter Abstand“ wird nirgends aufgerufen. Eintritt prüft über _summe_beitritt (Schmerzgrenzen je Achse, Groll 30), toter Code | 1 |  |
| 23 | A | kern/politiker.py Zeile 958-959 (fluegel Docstring) | Konzept, Abspaltung | Docstring „Übergang, als eigene Partei im Wählermodell kommt sie erst mit dem dynamischen Parteiensystem“ ist veraltet, _spaltung legt die Partei mit neue_partei_anlegen an | 1 |  |
| 24 | A | kern/gesetze.py Zeile 2, 196-204 (auswahl) | Konzept, Prioritäten der Parteien, „was die Partei einbringt“ | auswahl („Übergang, Prioritäten aus dem Verhandlungstest“) wird nirgends aufgerufen, eingebracht wird über koalition.einbringen mit reihenfolge und druck_gesetze | 1 |  |
| 25 | A | kern/vt/abgeleitet.py (prioritaeten), gesetze.py Zeile 2 | Konzept, Prioritäten der Parteien und Eingetragen oder ausgerechnet („Prioritäten ausgerechnet aus Kernachsen, Positionen und Kerninteressen“) | „Übergangsform“ heißt hier, Haltung, Wunsch und Prioritäten kommen aus kern/vt/abgeleitet.py. Die Rechnung folgt dem Doc (Kernachse, Beträge höchstens 30, Kerninteresse nach oben, Klientel ganz oben, Gegnerschaft 225 im Standard) | 1 |  |
| 26 | A | kern/koalition.py Zeile 2 | Konzept, Neuwahlanreiz, Rauswurf | Docstring „Übergang, Neuwahlanreiz und Rauswurf fehlen noch“ veraltet, beides ist gebaut | 1 |  |
| 27 | A neu geprüft | kern/koalition.py Zeile 1019-1020 | Konzept, Rauswurf „geprüft wird alle 4 Wochen zusammen mit dem Neuwahlanreiz“ | „Rauswurf (S, Übergang)“, geprüft jede Woche (Verweis „Lücke 124“, nicht in doc_aenderungen). Regel selbst (61 ohne ihn, Nachverhandlung +10, Neuwahl gewollt) wie im Doc. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 25 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 28 | A neu geprüft | kern/politiker.py Zeile 1437 (gruendung_luecke) | Konzept, Neugründung aus einem Milieu, Typ „Personen, wenn der Gründer allein steht oder doppelt so bekannt ist wie der Zweite“ | Typ Personen nur ab Bekanntheit 60, sonst Protest (S). Gründer steht hier immer allein, nach dem Doc wäre es immer Personen. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 26 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 29 | A neu geprüft | kern/politiker.py Zeile 1314-1317 (SPANNE_TOL) | Konzept, Gründung durch Parteilose, Bedingung „eine Wählergruppe, in deren Spanne er liegt“; doc_aenderungen 67 Punkt 1 (Text „mit 10 Punkten Spielraum“, Überschrift „Entscheidung offen“) | 10 Punkte Spielraum an den Rändern im Standard, Kommentar „Entscheidung offen (6. Dezember 2026)“, ohne Schalter. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 11 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 30 | B | kern/personen.py Zeile 198-234 (pr_aktionen) | Konzept, Gute Taten und PR-Aktionen (2 im Jahr, vor der Wahl doppelt, Freude 1, Ärger 1 anderthalbfach, ein Thema zugleich, Entscheidung vom 3. Dezember 2026) | Kommentare „v337 (66, Vorschlag)“, die Werte sind die des Docs | 1 |  |
| 31 | B | kern/personen.py Zeile 41-43, kern/politiker.py Zeile 127 | doc_aenderungen 133 und 132, eingeschaltet mit 135 (Entscheidungen AG, AI, AJ, AK) | Kommentare „Vorschlag, Entscheidung offen“ veraltet, Regeln im Standard wie entschieden | 1 |  |
| 32 | B neu geprüft | kern/land.py Zeile 599-628 (Spannung, Schalter spannung_frisch) | Konzept, Zustandsdaten, Innere Spannung, Ärger aus Haltung und Ereignissen der Laune, „Bei arabischen Bürgern kommt die Bedrohung aus Judäa und Samaria minus 35 dazu“ | Im Standard zählt nur Ärger der letzten 3 Monate, bei arabischen Bürgern statt Stand minus 35 nur der Anstieg der Bedrohung (0,5 je Punkt). Kommentar „Befund 98, Vorschlag“, kein Eintrag in doc_aenderungen. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 12 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 33 | B neu geprüft | kern/land.py Zeile 1152, 1163 (Schalter welle_lage) | doc_aenderungen 60 „Eine Anschlagswelle stapelt sich auch in der Sicherheitslage nicht (Entscheidung offen)“ | Wochen einer Welle teilen sich einen Reiz, im Standard an. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 13 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 34 | B | kern/land.py Zeile 632, 651 | doc_aenderungen 220 (DQ entschieden, im Standard) | Deckel 10 im Standard, Kommentar „Frage DQ, Vorschlag, Standard aus“ veraltet | 1 |  |
| 35 | B neu geprüft | kern/spiel.py Zeile 230, 240 (Schalter bindung_huerde) | doc_aenderungen 45 „Stimmen für eine gescheiterte Liste bauen keine Bindung auf (Entscheidung offen)“ | im Standard an. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 14 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 36 | B | kern/spiel.py Zeile 268, kern/waehler.py Zeile 58-66 | doc_aenderungen 223 und DX (aus, Pascal „DX in dieser Form nicht“) | beide aus. Kommentar bei 223 „eingeschaltet, Entscheidung offen“ veraltet, Zeile darunter ist aus | 1 |  |
| 37 | B neu geprüft | kern/waehler.py Zeile 266 (WIRK_SD) | Konzept, Wirksamkeit „Messfehler (S, im Test 1 Punkt)“; doc_aenderungen 35 „1,6 statt 1 Punkt (Entscheidung offen)“ | Standard 1,6. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 15 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 38 | B | kern/waehler.py Zeile 476-480 (amt_anteil) | doc_aenderungen 93 (von Pascal freigegeben, „wirkt je Anteil mit seinem Gewicht für den Kandidaten“) | wie entschieden, Kommentar „Entscheidung offen“ veraltet | 1 |  |
| 39 | B | kern/waehler.py Zeile 450-457 (themenhoheit) | Frage ED, Pascal nein | aus | 1 |  |
| 40 | B neu geprüft | kern/listenereignis.py Zeile 184-193 (BEWEG_P) | doc_aenderungen 31 „Bewegung je Partei aus ihren öffentlichen Umfragen, Entscheidung offen“ | immer an, ohne Schalter. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 16 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 41 | B neu geprüft | kern/vt/vtest.py Zeile 402-417 (summe, _fremd) | doc_aenderungen 50 „Lager im Regierungswillen (Entscheidung offen)“ und 41 „Anklage … wer außerhalb seines Lagers steht (Entscheidung offen)“ | im Standard ohne Schalter, zusätzlich zum politischen Lager aus 207 gilt als fremd, wer der andere Kandidat ist oder ihm nach Beziehungswert näher steht. Wirkt auf Regierungswille ±10 und Abzug 60 bei Anklage. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 7 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 42 | B | kern/vt/vtest.py Zeile 760-765 | doc_aenderungen 224 (DU entschieden, im Standard) | im Standard, Kommentar „Standard aus“ veraltet | 1 |  |
| 43 | B neu geprüft | kern/vt/vtest.py Zeile 759, 842-851 (KT_GEGEN noetig) | doc_aenderungen 61 „Gegenangebote, der Verhandler zahlt nicht mehr als nötig (Entscheidung offen)“ | Standard „noetig“. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 17 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 44 | B neu geprüft | kern/buendnis.py Zeile 249-258 | doc_aenderungen 56 „Verzicht gegen Zusage, der Gebende rechnet mit (Entscheidung offen)“ | immer an. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 18 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 45 | B neu geprüft | kern/koalition.py Zeile 621-625 (Schalter verlust_wunsch) | doc_aenderungen 138 „Verlust im Neuwahlanreiz mit dem Wunschwert der Ressorts (… Entscheidung offen)“ | im Standard an. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 19 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 46 | B neu geprüft | kern/koalition.py Zeile 29-30 (Schalter groll_tolerierer) | doc_aenderungen 117 „Groll der Gruppen gegen Tolerierer (… Entscheidung offen)“ | im Standard an. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 20 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 47 | B neu geprüft | kern/modell.py Zeile 200, 263; kern/waehler.py Zeile 196, 859 (Flügel, Bindung je Zelle) | doc_aenderungen 65 „Flügel je Milieu (Ausgestaltung Entscheidung offen)“ und 74 „Bindung je Anteil und Flügel (Entscheidung offen)“ | im Standard, tragen das ganze Wählermodell. Spätere Entscheidungen (165, 168, 173, 209) bauen darauf auf, ausdrücklich entschieden sind 65 und 74 nirgends. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 9 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 48 | B neu geprüft | kern/milieus.py Zeile 382-400 (Schalter fluegel_fluss) | doc_aenderungen 77 „Flügel verschieben sich (Ausgestaltung Entscheidung offen)“ | im Standard an. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 21 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 49 | B | kern/milieus.py Zeile 502 | doc_aenderungen 75 „Bindung mit Bedingung (von Pascal gewünscht, Werte S)“, dazu 232 | im Standard, Kommentar „Entscheidung offen“ veraltet | 1 |  |
| 50 | B neu geprüft | kern/politiker.py Zeile 454-457 (niederlage_bleibt) | doc_aenderungen 116 (U entschieden, T „Vorschlag von Pascal, gebaut und markiert“) | T im Standard an. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 28 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 51 | B neu geprüft | kern/politiker.py Zeile 469-477 (austritte) | doc_aenderungen 34 „Austritt, wer gründen kann, wägt die Alternative gegen die eigene Partei ab (Entscheidung offen)“ | immer an, ohne Schalter. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 22 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 52 | B | kern/politiker.py Zeile 1352-1357 (gruend_verteilt) | Vorschlag CS 95 % | aus | 1 |  |
| 53 | B | kern/koalition.py Zeile 1028-1033 (rauswurf_gewollt) | Frage DL (Standard aus) | aus | 1 |  |
| 54 | B | kern/vt/vtest.py Zeile 358-365 | doc_aenderungen 218 (DN entschieden, im Standard) | im Standard, Kommentar „Standard aus, an mit KT_AN“ veraltet | 1 |  |
| 55 | B neu geprüft | kern/politiker.py Zeile 43-50 (gruend_fenster), 1358 (gruendungen) | doc_aenderungen 139 „Entscheidung offen für den zweiten Satz“ („Der Entschluss verteilt sich auf diese Wochen“) | Entschluss über das Fenster bis zum Ereignis Listen verteilt, im Standard. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 29 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 56 | C | kern/vt/vtest.py und block3.py, Schalter außerhalb von REGELN (--abloese, --polster, --kandidat, --junior, --sparen, --umverteilen, --dringend, --wunsch, --bestesfreies, --prio_konflikt, --programm_gesetze, --ki_linie, --kahlon, --grolllapid, --pruefprio, --erste, --bieten, --nurnaehe u. a.) | im Doc keine Regel dazu gefunden | Testvarianten, im Spiel aus | 1 |  |
| 57 | C | kern/vt/block3.py Modulschalter (RANGCHANCE, FRAKTIONSWERT, BLOCKCHANCE, KLIENTEL, POKER) | Konzept, Verhandlungen zwischen Parteien | im Spiel an (beim Import gesetzt, geprüft) | 1 |  |
| 58 | C | kern/vt/abgeleitet.py Zeile 129, 148 (gegnerschaft, --gegner) | doc_aenderungen 225 | im Standard an (_GEGNER_AN), Prioritäten Yesh Atid und YB beginnen mit Wehrdienst, geprüft | 1 |  |
| 59 | C | kern/vt/block3.py Zeile 431, 510-513 (naehe_lager) | doc_aenderungen DB „aufgegangen in 204“, 204 (Lager beim Ereignis Listen politisch) | Schalter aus, aber listenereignis.py Zeile 156-158 setzt B.LAGER im Spiel auf das politische Lager, damit gilt 204 auch für Nähe, Platz 1, Hürde, Summe ±10, Empfehlung | 1 |  |
| 60 | C | kern/modell.py Zeile 19-24 (fluegel_s) | doc_aenderungen 219 Nachtrag „wieder aus“ | aus, Kommentar „eingeschaltet“ veraltet | 1 |  |
| 61 | C | Mess- und Testschalter ohne eigene Regel (KT_AUS=amt, anlass_ende, asc_halb, boykott, buendnis, empoerung, erweiterung, gespraech, haltung, haft_stand, koalitionsaerger, mf_schnell, minderheit, ministerbilanz, mobil, mp_bonus, personen, pr, pr_laune, pr_thema, quer, radikal, richtung_spaltung, skandale, spenden, startlaune, teilung, umfrage_gemeinsam, umfrage_messfehler, verhaeltnisse, wahlkampf, wahltag, wirk, wt_bet, wt_liste, wt_sich, zelle) | jeweils die Doc-Regel oder Entscheidung im Kommentar daneben (etwa 84, 85, 79, 101, Lücke 18) | Standard ist die Regel, der Schalter schaltet sie nur zum Messen ab | 1 |  |
| 62 | C | Schalter mit Eintrag „entschieden“ in doc_aenderungen (über 90 Namen, Liste in schalter.json der Prüfung, z. B. abgang_wahl 149, aerger_gleich 108, gegnerschaft 225, bruch_waehlerlager 232, verhasst_milieu 233, spitzen_bek 237, mitgruender_wert 238) | Eintrag in doc_aenderungen mit „von Pascal entschieden“ oder „IM STANDARD“ | Standard an, wie entschieden | 1 |  |
| 63 | C | Schalter KT_AN aus, Vorschlag nicht angenommen oder offen und aus (koalitionswahl DT, zehut_fluegel 223, zehut_fans DX, rel_eigen 227, platz1_wert EH, liste_eigen DO, themenhoheit ED, versprechen_haftung EE, neuheit_breit EI, tribun_buehne EK, ziele_toleranz EG, rest_wahl DJ, rauswurf_gewollt DL, raam_rat, boden_amt, ressort_gewicht, unentbehrlich, bindung_alter, partei_grenze, gruend_verteilt, wahltag_wurf) | jeweilige Frage oder Eintrag | aus, Doc-Stand gilt | 1 |  |
| 64 | D neu geprüft | kern/vt/vtest.py Zeile 8 (ALPHA), 217 (KONSENS), 319 (Übergangen-Groll) | Konzept, Angebote und Antworten, „erwarteter Ärger der Wähler −5 je Sitz in der Vorschau“, Übergangen; eine Zahl für den Anteil je Stufe Abneigung und für Konsensgesetze nennt das Doc nicht | Werte mit „(S, Test)“ und „(S, neu im Test)“ aus dem Verhandlungstest, Anteil 5 % je Stufe Abneigung, Konsens ab 75 % der Sitze. Nicht sicher zuzuordnen. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 30 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 65 | D | kern/vt/vtest.py Zeile 646 | Konzept, Verhandlungen zwischen Parteien, gemeinsame Liste mit Fraktion „In Koalitionsfragen entscheidet das strengste Mitglied“ | „(S, neu im Test)“, Regel wie im Doc | 1 |  |
| 66 | D | kern/politiker.py Zeile 1274-1283 (_chance_reg_neu) | doc_aenderungen 239 „Die Chance zu regieren einer neuen Partei ist die der nächsten Partei mit Sitzen, höchstens 0,5 (Ü)“ | wie im Doc, ohne Partei mit Sitzen fest 0,2 (Rückfall, im Spiel praktisch nie) | 1 |  |
| 67 | D | kern/spiel.py Zeile 151-176 (WT_LISTE 0,08, WT_BET, WT_SICH) | Konzept, Zufall am Wahltag (Streuung 0,1 je Liste); doc_aenderungen 101 „Kein Wurf am Wahltag (von Pascal entschieden)“ | Würfe nur mit KT_AN=wahltag_wurf, Standard ohne Wurf wie entschieden | 1 |  |
| 68 | E | kern/politiker.py (MP_BONUS 15, CHANCE_MIN 0,4, SITZ_AUFGABE 0,2); kern/parteien.py (POT_SITZE 2, FUEHRUNG_BEK 60); kern/land.py (EINHEIT_ABSTAND 40); kern/gedaechtnis.py (HALB 2 Jahre); kern/personen.py (ERM_PARTNER 10, ALTLAST_JAHR 0,3, BEK Generalstab 85 bis 95); kern/waehler.py (NEU_HALB 0,5, AMT_FERN 0,5, AMT_FERN_POL 0,1, AMT_KOORD 3); kern/themen.py (THEMA_ANTEIL 0,10); kern/milieus.py (HAFT_PUNKTE 15); kern/modell.py (SCHMERZ 80, 60, 40 und 90, 70, 50) | Doc-Zahlen in 79, 205, 115, Parteitypen, Verteidigung (Einheitsregierung 40 Punkte), Gedächtnis „halbiert sich in 2 Jahren“, 216, 157, 237, Nachtrag 183, 93, 206, 176, 229, 78, Gewichte und Schmerzgrenzen | Zahlen gleich | 1 |  |
| 69 | E | kern/politiker.py (GRUEND_BEK 40), kern/waehler.py (WIRK_SD 1,6, RETT_K 1,2, AMT_ZWISCHEN 0,5), kern/beliebtheit.py (RUHE_START Lapid 60) | siehe Funde unter A und B | Abweichungen schon unter A und B aufgeführt, hier nicht doppelt gezählt | 1 |  |
| 70 | F neu geprüft | daten/politiker_2015.json (Feld ruhe), kern/beliebtheit.py Zeile 8-15 (RUHE_START) | doc_aenderungen 155 „Ruhewert Lapid … (Wert S, gebaut und markiert)“, keine Entscheidung | Seit 87710c5 steht der Ruhewert in den Startdaten (Lapid 60, Lieberman 65), im Code nur noch der Messwert KT_LAPID. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 23 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 71 | F | daten/daten_2015.json (gewichte, spannen) | Konzept, Gewichte und Schmerzgrenzen, Spannen je Milieu; doc_aenderungen 214 | Die Basisdatei hat alte Werte (etwa Peripherie Wirtschaft 30, Sicherheit 30; Arabische Bürger Religion 5; Spannen der Wirtschaft bis +10, +20, +50). Im Spiel gelten die Änderungen aus daten/final_v2.json (Teil A) und 214, geprüft im laufenden Modell, alle Spannen und Gewichte gleich dem Doc | 1 |  |
| 72 | F | daten/daten_2015.json (regionen, anteile), daten/daten.json (REL, KI) | Konzept, Verteilung der Gruppen 2015, Anteile je Milieu 2015, Verhältnisse der Milieus, Haltung der Parteien zu den Kerninteressen | im laufenden Modell geprüft, alle 17 Regionen, Anteile (Boykott als Teil der Kompromisslosen), alle Verhältnisse und alle Haltungen gleich dem Doc. Die Restregionen heißen im Code anders (Restregion Tel Aviv statt Gusch Dan usw.), Zahlen gleich | 1 |  |
| 73 | F | daten/politiker_2015.json | Konzept, Startdaten Personen 2015, mit doc_aenderungen 19, 22, 125, 134 und 135, 154, 197, 237 | Abweichungen von der Konzepttabelle bei Regev, Peretz, Abbas, Zoabi, Tibi, Ben-Gvir, Gopstein, Gantz, Barak, Salah sind alle durch diese Einträge gedeckt. Frühere Generalstabschefs bekommen zum Start mindestens 90 im Code (237) | 1 |  |
| 74 | F | daten/final_v2.json (zeta 0), daten/daten.json (KI) | doc_aenderungen 234 „Einer von uns 0“ | gleich | 1 |  |
| 75 | G | kern/koalition.py Zeile 538-652 (neuwahlanreiz) | Konzept, Neuwahlanreiz, mit doc_aenderungen 2 (Wissen), 186, 217 | Gewinn (Sitze je 5 mal Stimmengewicht, Ämter Sitzanteil an 61 mal 20, Kandidat 50, Regierungswille), Verlust, Zeit, wackelnde Mehrheit nach 217, Schwelle, Wissen (jetzige Sitze plus Veränderung seit den ersten drei Umfragen, erst ab sechs Umfragen) wie im Doc | 1 |  |
| 76 | G | kern/waehler.py Zeile 847-900 (bindung_nach_wahl) | Konzept, Parteiidentifikation (ein Viertel des Wegs je Wahl, Ziel nach Stimmen relativ zur stärksten, Obergrenzen 50, 80, 100), Parteiidentifikation neuer Parteien (unvertretenes Milieu die Hälfte), doc_aenderungen 83 | wie im Doc, je Zelle (siehe 74 unter B). Der Rückfall ohne Zellwerte (Zweig „je Milieu“) rechnet eine gemeinsame Liste noch bei allen Partnern an (gegen 83), läuft im Standard nicht | 1 |  |
| 77 | G neu geprüft | kern/milieus.py Zeile 507-531 (BRUCH, bruch_regierung) | doc_aenderungen 75 (5, 25, 50 %, „Tolerierer zählen halb“) und 232 (Lager der Wählerschaften) | wie im Doc. Tolerierer brechen mit halber Stärke, in der Rechnung „Mehrheit der Sitze der übrigen Partner“ zählen ihre Sitze aber voll. Das Doc lässt offen, wo „halb“ gilt. Entschieden mit der Sammelentscheidung vom 10. Dezember 2026 (doc_aenderungen, Zeile 32 der Prüfung v1), Regel bleibt wie im Standard | 1 |  |
| 78 | G | kern/beliebtheit.py Zeile 62-115 (woche, stoss_milieu) | doc_aenderungen 230 und 233 (Beliebtheit je Milieu, Abnutzung je Milieu bei Laune unter 0, höchstens 10, ein Viertel in den Ruhewert, 5 % je 4 Wochen) | wie im Doc, Abnutzung in Schritten von 1/13 je 4 Wochen statt einmal je vollem Jahr | 1 |  |
| 79 | G | kern/politiker.py Zeile 10-13, 1199-1200, 1573-1575 (UEBERG, AUSTRITT, ANTF, NEIGUNG, BINDUNG_TYP, INHALT_TYP, AMT_TYP) | Konzept, Werte je Typ (übergangen, Austritt mit und ohne Alternative, Gründungsneigung, Bindung beim Abwerben) | alle Zahlen gleich | 1 |  |
| 80 | G | kern/politiker.py Zeile 958-1080 (fluegel, _spaltung) | Konzept, Abspaltung (Groll ab 80, 5 % je Punkt über 79, Flügel aus passenden Gruppen, Sitze ab 4 oder ein Drittel, nie unter 2) | wie im Doc, Chance je Woche umgerechnet | 1 |  |
| 81 | G | kern/vt/vtest.py Zeile 399-410 (summe, Regierungswille) | Konzept, Angebote und Antworten, Regierungswille (Klientel und Brücke +20, Protest −20, ab 15 Sitzen 0, Typen +10 bis −10, Lager ±10) | Zahlen gleich, zum Lager siehe B (Punkt 50) | 1 |  |
| 82 | G | kern/themen.py Zeile 19 | doc_aenderungen 1 (Gegenreaktion nur bei einer Partei, die neu in die Regierung kommt, auch gegenüber 2015) | gebaut | 1 |  |
| 83 | G | kern/politiker.py Zeile 1602-1650 (_summe_beitritt) | Konzept, Eintritt und Summe beim Beitritt (Schmerzgrenzen nach Milieu und Anteil, Groll unter 30, Nähe −20 bis +20 mal Inhaltegewicht, Milieu mal 5), doc_aenderungen 110 und 115 | wie im Doc mit den Grenzen für Politiker aus 110 und den Kosten der Sitzaufgabe aus 115 | 1 |  |
| 84 | G neu geprüft | kern/themen.py Zeile 280-290 (drohung) | Konzept, Laune und Tempo, Tabelle der Auslöser „Drohung gegen ein Kerninteresse, 0,5 je Monat mal Drohung, nur Anteile“ und Regel Drohung „Mit 0,5 erreicht eine dauernde Drohung etwa 60 % eines echten Beschlusses“ | Berichtigung zu v2. Der Ärger von 0,5 je Monat mal Drohung (0,125 je Woche) steht ausdrücklich im Doc. Die Regel „Ärger mit der Hälfte der Punkte“ unter Gegenreaktion gilt für die übrigen Auslöser. Der Fund mit Urteil 2 aus v2 war falsch | 1 |  |
| 85 | G neu | kern/themen.py Zeile 347-369 (beteiligung), 292-298 (abbau), 310-345 (verdruss_listen) | Konzept, Wahlbeteiligung und Mobilisierung, Gegenreaktion, Verdruss mit doc_aenderungen 8, 17, 18, 109 | Lebenslage 0,15, Empörung mal Abstand zu 95 mit 1 minus Verdruss durch 50, Boykott die Hälfte, Verdruss aus Bilanz mal 1 minus Chance zu regieren, Zerfall plus 30, Vereinigung minus 15, Abbau in zwei Jahren, alles wie im Doc | 1 |  |
| 86 | G neu | kern/modell.py Zeile 712-735 (Beteiligung je Region), kern/mobil.py (politiker) | Konzept, Wahlbeteiligung, Obergrenze 95 nach dem Faktor außerhalb der Großstädte; Politiker der Partei (0,015 mal Zugkraft, Heimat 1,2, stärkster voll, jeder weitere halb, höchstens das Doppelte); Zugkraft bei Großveranstaltungen (Milieufaktor 1,5 und 1,75 beim Volkstribun) | wie im Doc | 1 |  |
| 87 | G neu | kern/milieus.py (laune, LAUNE_WAHL, Umkehr bei Klientelparteien, ressort_haftung) | doc_aenderungen 10 (0,015), 14 (Umkehr für Klientelparteien nur bei Freude), 78 und 84 (Haftung 15 je Stufe seit Amtsantritt) | wie im Doc | 1 |  |
| 88 | G neu | kern/modell.py Zeile 368-382 (Kandidatenwert), kern/waehler.py (neuheitsbonus) | Konzept, Kandidatenorientierung (Beliebtheit je Milieu plus 10 mal Verhältnis, „Einer von uns“), doc_aenderungen 5 (eta 1,0), 230 (Versatz je Milieu), 234 (zeta 0), 183 mit Nachtrag (Neuheitsbonus, Halbwertszeit sechs Monate) | bel_rel 10, eta 1,0 und zeta 0 im laufenden Modell geprüft, Versatz je Milieu, Neuheitsbonus mit Bekanntheit und Ansehen wie im Doc. Bonus 1,0 für ein Milieu ohne eigene Partei (xi) wie im Doc | 1 |  |
| 89 | G neu | kern/spiel.py Zeile 326-347 (Rotation), kern/koalition.py Zeile 518-533 (rotation_chance) | Konzept, Rotation („Wechsel immer zur Halbzeit nach 2 Jahren“, Tod des Ersten, der Zweite fällt weg), doc_aenderungen 136 (AH) | Wechsel nach 2 Jahren, Wechsel-Ministerpräsident, Folgen beim Wegfall und Chance auf die Übergabe nach 136 wie im Doc | 1 |  |
| 90 | G neu | kern/politiker.py Zeile 888-930 (herausforderungen) | Konzept, Gegen den Chef (Egoist 80 % der Bekanntheit und schwacher Chef 25 %, Volkstribun 10 Punkte beliebter 10 %, Überzeugter Groll 60 und Bekanntheit 50 10 %, Karrierist Favorit mit 80 % des Politikerwerts 15 %, Strippenzieher Hälfte der Gruppen mit Groll 40 und Bekanntheit 40 15 %), doc_aenderungen 111 (N), 205 | Zahlen und Bedingungen wie im Doc, je Woche umgerechnet | 1 |  |
| 91 | G neu | kern/personen.py Zeile 78-160 (skandale, ermittlung, Anklage, Urteil) | Konzept, Skandale (Fehltritt 2 % mal Bekanntheit durch 50 mal Risiko, Ermittlung 0,5 % mal Amt 4 oder 2, Ende nach 1 bis 3 Jahren), doc_aenderungen 157, 191, 193, 216 | wie im Doc, Dauer bis zum Urteil nach 193 | 1 |  |
| 92 | G neu | kern/vt/vtest.py Zeile 600-620 (standardangebot, Koalitionsgesetz) | Konzept, Ablauf Block 1, Punkt 2 „Das Koalitionsgesetz bekommt der Partner, bei dem es die Summe am meisten hebt, wenn es den Verhandler weniger als 20 kostet“ | wie im Doc | 1 |  |
| 93 | G neu | kern/koalition.py Zeile 63, 99, 400-414, 846, 905, 918-935, 1032 (Zufriedenheit) | Konzept, Was die Zufriedenheit bewegt (eigenes Gesetz +5, Strippenzieher +10, Scheitern an einem Partner −10, Orange und Rot minus Wert, Zusage gebrochen −30, Empörung −5 je Stufe, Erholung +2 je 4 Wochen Richtung Startwert, Start 60 plus halbe Summe, 40 bis 90), Farben der Partner (Toleranz −20, −10, 0, schwarz mit Austritt) | wie im Doc, Erholung je Woche umgerechnet | 1 |  |
| 94 | G neu | kern/milieus.py Zeile 36-71 (beschluss), 10-15 (HALBWERT, FREUDE, AERGER), 272-300 und 336-345 (Laune bei der Wahl); kern/koalition.py Zeile 391 | Konzept, Laune und Tempo (Kerninteresse 15, Kernachse 7,5, Neben 2,5, Rand 1, Freude halb, quadratische Abstände durch 100 zum Quadrat, Abklingen in 1 Jahr, pragmatisch ½, kompromisslos 2), Zwei Ebenen, Laune bei der Wahl (Regierungschef voll, Partner ein Viertel, Klientel umgekehrt nur bei Freude, einbringende Partei ein Viertel zusätzlich, gebrochenes Versprechen voll bei der Partei), doc_aenderungen 10 und 14 | wie im Doc. Kosten des Regierens sind im Doc keine eigene Regel, sie entstehen aus dieser Laune (0,015, geeicht) | 1 |  |
| 95 | G neu | kern/koalition.py Zeile 420-445 (verrat) | Konzept, Laune und Tempo, gebrochenes Versprechen (Ärger 15 bei Kerninteresse, 7,5 Kernachse, 2,5 Neben, 1 Rand) | wie im Doc | 1 |  |
| 96 | G neu | kern/buendnis.py Zeile 132-195 (zusammenlegen) | Konzept, Parteiidentifikation neuer Parteien, Fusion (b1 plus b2 minus b1 mal b2 durch die Obergrenze), Verhandlungen zwischen Parteien (Name beim Anschluss der größeren, bei der Fusion mit Chance 1 minus Stärke der kleineren durch die der größeren), Zusage beim Anschluss | wie im Doc, je Flügel gerechnet | 1 |  |
| 97 | G neu | kern/sitze.py Zeile 20-45 (bader_ofer), kern/listenereignis.py Zeile 340-360 | Konzept, Knesset-Wahlsystem, Stimmteilungsabkommen (gilt nur, wenn beide die Hürde allein schaffen, Sitz intern nach Bader-Ofer), doc_aenderungen 140, 144 | wie im Doc | 1 |  |
| 98 | G neu | kern/regierung.py Zeile 88-115 (bilden, Minderheit) | Konzept, Ablauf der Regierungsbildung, Minderheit (je Kandidat, wenn er keine Option mit allen ja hat); doc_aenderungen 119 „Minderheit nur als Notfall (von Pascal entschieden)“, 129 | Minderheitsoptionen nur, wenn kein Kandidat eine Mehrheitsoption hat, sonst erst nach einem gescheiterten Lauf. Das folgt 119 | 1 |  |
| 99 | G neu | kern/vt/vtest.py Zeile 191-208 (verteilen), 150-160 (wichtig) | Konzept, Verteilung der übrigen Ressorts, Block 2 (Anzahl aus Block 1, Rest an den Verhandler, Reihenfolge Sitze durch erhaltene Ämter plus 1 mit dem Amt des Ministerpräsidenten und den benannten Ressorts als erhalten, bestes freies Ressort nach Rangfolge, Bedingung nur für ihn oder eine Klientelpartei mit demselben Zielmilieu, Gleichstand die größere, Karrieristen und Egoisten die großen drei in Reichweite) | wie im Doc. Die Reichweite der großen drei hängt am Schalter --reichweite, der bei der Regierungsbildung gesetzt ist, in der Nachverhandlung nicht (siehe Zeile zu 242 a) | 1 |  |
| 100 | G neu | kern/politiker.py Zeile 795-818 (nachfolge, vorsitzwahl) | doc_aenderungen 154 (alle aktiven Politiker treten an, Zustimmung nach AJ, 40 % oder Stichwahl, Zweiter +15 Groll, Personenpartei nach demselben Maß, Rat mit Vorsprung 5), 89, 128, 199 | wie im Doc | 1 |  |

## Anhang A, Schalter

Standard an heißt, die Regel läuft im Spiel, der Schalter (KT_AUS) schaltet sie ab. Standard aus heißt, die Regel läuft nur mit KT_AN.

| Nr | Schalter | Datei und Zeile | Standard | Eintrag in doc_aenderungen | Stand | Urteil |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | abgang_wahl | kern/parteien.py Zeile 261 | an | 149 | entschieden | 1 |
| 2 | abkommen_sicher | kern/vt/block3.py Zeile 760 | an | 140 | Berichtigung nach Doc | 1 |
| 3 | abkommen_start | kern/listenereignis.py Zeile 351 | an | 144 | entschieden | 1 |
| 4 | aerger_gleich | kern/vt/vtest.py Zeile 260 | an | 108 | entschieden | 1 |
| 5 | allein_nach_abgang | kern/listenereignis.py Zeile 207 | an | 153 | entschieden | 1 |
| 6 | alte_liste_einmal | kern/vt/block3.py Zeile 494 | an | 177 | entschieden | 1 |
| 7 | altlast | kern/personen.py Zeile 91 | an | 157 | entschieden | 1 |
| 8 | altlast_beweise | kern/personen.py Zeile 103 | an | 196 | entschieden | 1 |
| 9 | amt | kern/waehler.py Zeile 166 | an | schaltet die Regel Wahl des Regierungschefs ab | Testschalter | 1 |
| 10 | amt_ansehen | kern/waehler.py Zeile 410 | an | 147 | entschieden | 1 |
| 11 | amt_anteil | kern/waehler.py Zeile 480 | an | 93 | entschieden | 1 |
| 12 | amt_aufrichtig | kern/spiel.py Zeile 125 | an | 170 | entschieden | 1 |
| 13 | amt_lager | kern/waehler.py Zeile 324 | an | 93, 198 | entschieden | 1 |
| 14 | amt_partner | kern/waehler.py Zeile 421 | an | 147 | entschieden | 1 |
| 15 | amtszeit_grenze | kern/politiker.py Zeile 679, kern/politiker.py Zeile 701 | an | 154 | entschieden | 1 |
| 16 | anklage_einmal | kern/personen.py Zeile 145 | an | 216 | entschieden | 1 |
| 17 | ankuendigung | kern/personen.py Zeile 107 | an | 191 | entschieden | 1 |
| 18 | anlass_ende | kern/land.py Zeile 468 | an | 159 | Berichtigung nach Doc | 1 |
| 19 | ansehen_bek | kern/politiker.py Zeile 522 | an | 124 | entschieden | 1 |
| 20 | asc_halb | kern/spiel.py Zeile 243, kern/spiel.py Zeile 392 | an | alte Regel vor 96 | Testschalter | 1 |
| 21 | asc_zeit | kern/spiel.py Zeile 243, kern/spiel.py Zeile 244 | an | 96 | entschieden | 1 |
| 22 | asc_ziel | kern/waehler.py Zeile 28 | an | 127 | entschieden | 1 |
| 23 | aufloesung_a | kern/koalition.py Zeile 551 | an | 217 | entschieden | 1 |
| 24 | ausschluss_7a | kern/listenereignis.py Zeile 307 | an | 160 | entschieden | 1 |
| 25 | austritt_fenster | kern/politiker.py Zeile 483 | an | 239 | entschieden | 1 |
| 26 | bed_zwei | kern/regierung.py Zeile 126 | aus | 242 c, nur mit dem Schalter | Berichtigung nach Doc | 2 |
| 27 | beliebtheit_milieu | kern/beliebtheit.py Zeile 43 | an | 230 | entschieden | 1 |
| 28 | bindung_alter | kern/waehler.py Zeile 249 | aus | 155, Versuch gilt nicht | aus oder abgelehnt | 1 |
| 29 | bindung_aufrichtig | kern/spiel.py Zeile 235 | an | 175 | entschieden | 1 |
| 30 | bindung_huerde | kern/spiel.py Zeile 240 | an | 45 | entschieden (Sammelentscheidung 10.12.) | 1 |
| 31 | boden_amt | kern/vt/vtest.py Zeile 382 | aus | 119 | entschieden | 1 |
| 32 | boykott | kern/boykott.py Zeile 49 | aus | Boykott nach Doc | Testschalter | 1 |
| 33 | boykott | kern/spiel.py Zeile 213, kern/spiel.py Zeile 381 | an | Boykott nach Doc | Testschalter | 1 |
| 34 | bruch | kern/milieus.py Zeile 510 | an | 75 | entschieden | 1 |
| 35 | bruch_waehlerlager | kern/milieus.py Zeile 508 | an | 232 | entschieden | 1 |
| 36 | buendnis | kern/spiel.py Zeile 418 | an | kein Eintrag | Testschalter | 1 |
| 37 | chance_umfrage | kern/politiker.py Zeile 1629 | aus | 242 b, nur mit dem Schalter | Berichtigung nach Doc | 2 |
| 38 | chefwahl_alle | kern/politiker.py Zeile 777, kern/politiker.py Zeile 804 | an | 154 | entschieden | 1 |
| 39 | dz_verdruss | kern/listenereignis.py Zeile 62 | an | 226 | entschieden | 1 |
| 40 | eich_wahltag | kern/wahlkampf.py Zeile 313 | an | 112, Eichung | entschieden | 1 |
| 41 | eignung_rampe | kern/waehler.py Zeile 402 | an | 174 | entschieden | 1 |
| 42 | einsatz_groll | kern/land.py Zeile 800, kern/land.py Zeile 817 | an | 158 | entschieden | 1 |
| 43 | einsatz_groll_welle | kern/land.py Zeile 829 | an | 181 | entschieden | 1 |
| 44 | eintritt_anreiz | kern/spiel.py Zeile 301 | an | 98 | entschieden | 1 |
| 45 | empoerung | kern/themen.py Zeile 196, kern/themen.py Zeile 224 | an | Gegenreaktion | Testschalter | 1 |
| 46 | erweiterung | kern/koalition.py Zeile 708 | an | Erweiterung 94, 182 | Testschalter | 1 |
| 47 | finanz_veto | kern/vt/abgeleitet.py Zeile 42 | an | 152 | entschieden | 1 |
| 48 | fluegel_fluss | kern/milieus.py Zeile 393 | an | 77 | entschieden (Sammelentscheidung 10.12.) | 1 |
| 49 | fluegel_gegen | kern/waehler.py Zeile 47 | an | 188 | entschieden | 1 |
| 50 | fluegel_s | kern/modell.py Zeile 24 | aus | 219 | aus oder abgelehnt | 1 |
| 51 | fluegel_verwandt | kern/modell.py Zeile 169 | an | 168 | entschieden | 1 |
| 52 | fortfuehrung | kern/politiker.py Zeile 138 | an | 135 | entschieden | 1 |
| 53 | gegen_alternative | kern/vt/vtest.py Zeile 765 | an | 224 | entschieden | 1 |
| 54 | gegnerschaft | kern/vt/abgeleitet.py Zeile 129 | an | 225 | entschieden | 1 |
| 55 | gespraech | kern/koalition.py Zeile 38, kern/milieus.py Zeile 568 | an | 95 | entschieden | 1 |
| 56 | grenze_politiker | kern/politiker.py Zeile 1715 | an | 110 | entschieden | 1 |
| 57 | groll_tolerierer | kern/koalition.py Zeile 47 | an | 117 | entschieden (Sammelentscheidung 10.12.) | 1 |
| 58 | gruend_abwaegung | kern/politiker.py Zeile 1312 | an | 239 | entschieden | 1 |
| 59 | gruend_chance | kern/politiker.py Zeile 1391, kern/politiker.py Zeile 1399 | an | 123, laut Sammelentscheidung in „239 d“ entschieden, Text fehlt | offen | 3 |
| 60 | gruend_verteilt | kern/politiker.py Zeile 1397 | aus | Frage CS, aus | Vorschlag | 1 |
| 61 | gruend_wahltag | kern/parteien.py Zeile 269, kern/politiker.py Zeile 1267 | an | 192 | entschieden | 1 |
| 62 | haft_stand | kern/milieus.py Zeile 456 | an | 84 | entschieden | 1 |
| 63 | haftung | kern/milieus.py Zeile 449 | an | 78 | entschieden | 1 |
| 64 | haltung | kern/spiel.py Zeile 426 | an | kein Eintrag | Testschalter | 1 |
| 65 | herausf_chance | kern/politiker.py Zeile 933 | an | 205 | entschieden | 1 |
| 66 | herkunft_halb | kern/politiker.py Zeile 526 | an | 128 | entschieden | 1 |
| 67 | knapp | kern/waehler.py Zeile 382, kern/waehler.py Zeile 393 | an | 211 | entschieden | 1 |
| 68 | knesset_nein | kern/politiker.py Zeile 884, kern/politiker.py Zeile 1361 | an | 163 | entschieden | 1 |
| 69 | koal_erw | kern/milieus.py Zeile 109 | an | 68, von der Sammelentscheidung ausgenommen | offen | 3 |
| 70 | koalitionsaerger | kern/milieus.py Zeile 628 | an | Ärger über Koalitionen (Lücke 88) | Testschalter | 1 |
| 71 | koalitionswahl | kern/milieus.py Zeile 150 | aus | Vorschlag DT | offen | 1 |
| 72 | koalitionswahl_16 | kern/milieus.py Zeile 160 | an | DT aus | nur mit koalitionswahl | 1 |
| 73 | kopf_mp | kern/regierung.py Zeile 11 | an | 162 | entschieden | 1 |
| 74 | kz_achse | kern/land.py Zeile 1207 | an | 202 | entschieden | 1 |
| 75 | lager_listen | kern/vt/block3.py Zeile 202 | an | 204 | entschieden | 1 |
| 76 | lager_partei | kern/listenereignis.py Zeile 141 | an | 179 | entschieden | 1 |
| 77 | lager_politisch | kern/waehler.py Zeile 342 | an | 198 | entschieden | 1 |
| 78 | lager_regbildung | kern/vt/vtest.py Zeile 48 | an | 207 | entschieden | 1 |
| 79 | lager_regierung | kern/waehler.py Zeile 344, kern/waehler.py Zeile 362 | an | 203 | entschieden | 1 |
| 80 | lager_stadt | kern/kommunal.py Zeile 41 | an | 210 | entschieden | 1 |
| 81 | lager_zweiter | kern/waehler.py Zeile 284, kern/vt/block3.py Zeile 433 | an | 206 | entschieden | 1 |
| 82 | liste_alle | kern/waehler.py Zeile 868 | an | 83 | entschieden | 1 |
| 83 | liste_eigen | kern/vt/block3.py Zeile 144 | aus | Vorschlag DO | aus oder abgelehnt | 1 |
| 84 | liste_modell | kern/vt/block3.py Zeile 143 | an | 213 | entschieden | 1 |
| 85 | listen_7 | kern/politiker.py Zeile 30, kern/vt/block3.py Zeile 162 | an | 240 | entschieden | 1 |
| 86 | listen_fest | kern/politiker.py Zeile 41, kern/politiker.py Zeile 42 | an | 139 | entschieden (Sammelentscheidung 10.12.) | 1 |
| 87 | luecke_doc | kern/politiker.py Zeile 1203 | aus | 242 d, nur mit dem Schalter | Berichtigung nach Doc | 2 |
| 88 | maessigung_7a | kern/listenereignis.py Zeile 323 | an | 169 | entschieden | 1 |
| 89 | mf_schnell | kern/listenereignis.py Zeile 55 | an | gleiches Ergebnis | Laufzeit | 1 |
| 90 | minderheit | kern/regierung.py Zeile 93, kern/regierung.py Zeile 110 | an | Sondierung mit Minderheit (Abweichung 13) | Testschalter | 1 |
| 91 | minderheit_neuwahl | kern/koalition.py Zeile 500 | an | 129 | entschieden | 1 |
| 92 | minister_ueberstimmt | kern/land.py Zeile 806 | an | 190 | entschieden | 1 |
| 93 | ministerbilanz | kern/beliebtheit.py Zeile 174 | an | 85 | entschieden | 1 |
| 94 | mitgruender_wert | kern/politiker.py Zeile 1424 | an | 238 | entschieden | 1 |
| 95 | mobil | kern/spiel.py Zeile 414 | an | kein Eintrag | Testschalter | 1 |
| 96 | mp_bonus | kern/politiker.py Zeile 587, kern/politiker.py Zeile 620 | an | 79 | entschieden | 1 |
| 97 | mp_weicher | kern/land.py Zeile 798 | an | 185 | entschieden | 1 |
| 98 | naehe_lager | kern/vt/block3.py Zeile 431 | aus | 200 | entschieden | 1 |
| 99 | naehe_vorsitz | kern/politiker.py Zeile 536 | an | 106 | entschieden | 1 |
| 100 | neuheit | kern/waehler.py Zeile 721 | an | 183 | entschieden | 1 |
| 101 | neuheit_breit | kern/waehler.py Zeile 29 | aus | EI, Pascal nein | aus oder abgelehnt | 1 |
| 102 | niederlage_bleibt | kern/politiker.py Zeile 465 | an | 116 T | entschieden (Sammelentscheidung 10.12.) | 1 |
| 103 | not_inhalt | kern/vt/block3.py Zeile 473 | an | 200 | entschieden | 1 |
| 104 | okt7_chance | kern/ereignisse.py Zeile 151, kern/ereignisse.py Zeile 198 | an | 151 | entschieden | 1 |
| 105 | partei_abnutzung | kern/politiker.py Zeile 503 | an | 135 | entschieden | 1 |
| 106 | partei_grenze | kern/politiker.py Zeile 1250 | aus | 236 | entschieden | 1 |
| 107 | partei_recht | kern/politiker.py Zeile 502 | an | 135 | entschieden | 1 |
| 108 | partei_recht_stoss | kern/politiker.py Zeile 502 | an | 194 | Berichtigung nach Doc | 1 |
| 109 | partei_thema | kern/themen.py Zeile 99 | an | 172 | entschieden | 1 |
| 110 | partner_alter | kern/waehler.py Zeile 584 | an | 187 | entschieden | 1 |
| 111 | personen | kern/spiel.py Zeile 431 | an | kein Eintrag | Testschalter | 1 |
| 112 | platz1_wert | kern/vt/block3.py Zeile 432 | aus | Frage EH | Vorschlag | 1 |
| 113 | pr | kern/personen.py Zeile 381 | an | kein Eintrag | Testschalter | 1 |
| 114 | pr_laune | kern/personen.py Zeile 219 | an | kein Eintrag | Testschalter | 1 |
| 115 | pr_thema | kern/personen.py Zeile 234 | an | kein Eintrag | Testschalter | 1 |
| 116 | probe_ki | kern/waehler.py Zeile 740 | an | 86 | Berichtigung nach Doc | 1 |
| 117 | protest_deckel | kern/land.py Zeile 632 | an | 220 | entschieden | 1 |
| 118 | quer | kern/personen.py Zeile 383 | an | kein Eintrag | Testschalter | 1 |
| 119 | raam_rat | kern/modell.py Zeile 145 | aus | 211 | entschieden | 1 |
| 120 | radikal | kern/milieus.py Zeile 310 | an | Radikalisierung, Doc Laune und Tempo | Testschalter | 1 |
| 121 | rat_fluegel | kern/modell.py Zeile 153, kern/waehler.py Zeile 40 | an | 161 | entschieden | 1 |
| 122 | rat_liste | kern/vt/block3.py Zeile 480 | an | 212 | entschieden | 1 |
| 123 | rauswurf_gewollt | kern/koalition.py Zeile 1055 | aus | Frage DL, aus | Vorschlag | 1 |
| 124 | rauswurf_option | kern/koalition.py Zeile 1062 | an | 130 | Berichtigung nach Doc | 1 |
| 125 | rauswurf_sondierung | kern/koalition.py Zeile 1063 | an | 137 | entschieden | 1 |
| 126 | regeln_immer | kern/koalition.py Zeile 12 | aus | 242 a, nur mit dem Schalter | Berichtigung nach Doc | 2 |
| 127 | rel_eigen | kern/modell.py Zeile 84 | aus | 227 | aus oder abgelehnt | 1 |
| 128 | ressort_gewicht | kern/vt/vtest.py Zeile 383 | aus | V a, aus | Vorschlag | 1 |
| 129 | ressort_kontext | kern/gesetze.py Zeile 113 | an | 152 | entschieden | 1 |
| 130 | ressort_wert | kern/vt/vtest.py Zeile 385 | an | 131, eingeschaltet mit 135, der Schalter stellt den alten Stand her | entschieden | 1 |
| 131 | ressort_wunsch | kern/vt/vtest.py Zeile 381 | an | 135 | entschieden | 1 |
| 132 | rest_wahl | kern/waehler.py Zeile 916 | aus | Frage DJ | aus oder abgelehnt | 1 |
| 133 | rettung | kern/waehler.py Zeile 168 | an | 43, von der Sammelentscheidung ausgenommen | offen | 3 |
| 134 | richtung_letzte | kern/parteien.py Zeile 268 | an | 235 | entschieden | 1 |
| 135 | richtung_mitstreiter | kern/parteien.py Zeile 201 | an | 148 | entschieden | 1 |
| 136 | richtung_spaltung | kern/parteien.py Zeile 243 | an | Streit um die Richtung (Befund 113b) | Testschalter | 1 |
| 137 | rote_linie_anklage | kern/vt/vtest.py Zeile 365 | an | 218 | entschieden | 1 |
| 138 | rueckhalt | kern/politiker.py Zeile 504, kern/politiker.py Zeile 623 | an | 199 | entschieden | 1 |
| 139 | russ_gewichte | kern/kommunal.py Zeile 14, kern/modell.py Zeile 17 | an | 214 | entschieden | 1 |
| 140 | schaetzung_altbonus | kern/vt/block3.py Zeile 201 | an | 208 | entschieden | 1 |
| 141 | schaetzung_lager | kern/vt/block3.py Zeile 199 | an | 195 | entschieden | 1 |
| 142 | sitz_recht | kern/politiker.py Zeile 1727 | an | 115 | entschieden | 1 |
| 143 | skandale | kern/personen.py Zeile 380 | an | kein Eintrag | Testschalter | 1 |
| 144 | soll_hisbollah | kern/land.py Zeile 509, kern/land.py Zeile 541 | an | 167 | entschieden | 1 |
| 145 | spannung_frisch | kern/land.py Zeile 599 | an | Befund 98 | entschieden (Sammelentscheidung 10.12.) | 1 |
| 146 | spenden | kern/personen.py Zeile 382 | an | kein Eintrag | Testschalter | 1 |
| 147 | sperre_listen | kern/politiker.py Zeile 896 | an | 116 | entschieden (Sammelentscheidung 10.12.) | 1 |
| 148 | spitzen_bek | kern/politiker.py Zeile 1251 | an | 237 | entschieden | 1 |
| 149 | startlast | kern/waehler.py Zeile 925 | an | 171 | entschieden | 1 |
| 150 | startlaune | kern/milieus.py Zeile 24 | an | Doc Startbild (Lücke 18) | Testschalter | 1 |
| 151 | teilung | kern/waehler.py Zeile 157 | an | Neue und ähnliche Parteien | Testschalter | 1 |
| 152 | termin_cheschwan | kern/spiel.py Zeile 353 | an | 156 | entschieden | 1 |
| 153 | thema_vorauswahl | kern/modell.py Zeile 152 | an | 221 | entschieden | 1 |
| 154 | thema_waehler | kern/themen.py Zeile 101 | an | 184 | entschieden | 1 |
| 155 | themenhoheit | kern/waehler.py Zeile 456 | aus | Frage ED | Vorschlag | 1 |
| 156 | trad_bindung | kern/waehler.py Zeile 231 | an | 215 | entschieden | 1 |
| 157 | tribun_buehne | kern/personen.py Zeile 197 | aus | Frage EK, aus | Vorschlag | 1 |
| 158 | tribun_schwach | kern/politiker.py Zeile 919 | an | 111 | entschieden | 1 |
| 159 | ueberfall_zustand | kern/ereignisse.py Zeile 253, kern/ereignisse.py Zeile 268 | an | 159 | entschieden | 1 |
| 160 | uebergangen_neu | kern/politiker.py Zeile 131 | aus | 241, Doc-Regel nur mit dem Schalter, siehe Haupttabelle | Berichtigung nach Doc | 2 |
| 161 | umfrage_alt | kern/regierung.py Zeile 52 | an | 103 | Berichtigung nach Doc | 1 |
| 162 | umfrage_bilanz | kern/politiker.py Zeile 593, kern/politiker.py Zeile 621 | an | 99 | entschieden | 1 |
| 163 | umfrage_gemeinsam | kern/spiel.py Zeile 67 | an | 101 | entschieden | 1 |
| 164 | umfrage_messfehler | kern/spiel.py Zeile 107 | an | 29 | Testschalter | 1 |
| 165 | umfrage_ruhe | kern/beliebtheit.py Zeile 219 | an | 104 | entschieden | 1 |
| 166 | umfrage_schwach | kern/beliebtheit.py Zeile 239 | an | 92 | entschieden | 1 |
| 167 | umfrage_stoss | kern/beliebtheit.py Zeile 198 | an | 91 | entschieden | 1 |
| 168 | unentbehrlich | kern/vt/vtest.py Zeile 384 | aus | 131 | offen | 1 |
| 169 | urteil_dauer | kern/personen.py Zeile 152 | an | 193 | entschieden | 1 |
| 170 | verdruss_bruch | kern/themen.py Zeile 332, kern/vt/block3.py Zeile 98 | an | 109 | entschieden | 1 |
| 171 | verhaeltnisse | kern/verhaeltnisse.py Zeile 11 | an | Wandel der Verhältnisse | Testschalter | 1 |
| 172 | verhasst_milieu | kern/beliebtheit.py Zeile 44 | an | 233 | entschieden | 1 |
| 173 | verlust_wunsch | kern/koalition.py Zeile 646 | an | 138 | entschieden (Sammelentscheidung 10.12.) | 1 |
| 174 | versprechen_haftung | kern/milieus.py Zeile 471 | aus | Frage EE | Vorschlag | 1 |
| 175 | vorsitz_wert | kern/politiker.py Zeile 523 | an | 120 | entschieden | 1 |
| 176 | waffenruhe_mitte | kern/land.py Zeile 691 | an | 166 | entschieden | 1 |
| 177 | wahlkampf | kern/spiel.py Zeile 441, kern/spiel.py Zeile 453 | an | kein Eintrag | Testschalter | 1 |
| 178 | wahltag | kern/spiel.py Zeile 164, kern/spiel.py Zeile 176 | an | kein Eintrag | Testschalter | 1 |
| 179 | wahltag_wurf | kern/spiel.py Zeile 67, kern/spiel.py Zeile 164 | aus | 101 | entschieden | 1 |
| 180 | welle_lage | kern/land.py Zeile 1163 | an | 60 | entschieden (Sammelentscheidung 10.12.) | 1 |
| 181 | wirk | kern/spiel.py Zeile 145 | an | kein Eintrag | Testschalter | 1 |
| 182 | wt_bet | kern/spiel.py Zeile 165 | an | nur mit wahltag_wurf | Testschalter | 1 |
| 183 | wt_liste | kern/spiel.py Zeile 176 | an | nur mit wahltag_wurf | Testschalter | 1 |
| 184 | wt_sich | kern/spiel.py Zeile 172 | an | nur mit wahltag_wurf | Testschalter | 1 |
| 185 | wunsch_gewicht | kern/gesetze.py Zeile 113 | an | 162 | entschieden | 1 |
| 186 | zehut_fans | kern/spiel.py Zeile 272 | aus | Frage DX | Vorschlag | 1 |
| 187 | zehut_fluegel | kern/waehler.py Zeile 66 | aus | 223 | aus oder abgelehnt | 1 |
| 188 | zelle | kern/waehler.py Zeile 858 | an | 74 | entschieden (Sammelentscheidung 10.12.) | 1 |
| 189 | zerfall_nutzen | kern/themen.py Zeile 336 | an | 188 | entschieden | 1 |
| 190 | ziele_toleranz | kern/politiker.py Zeile 1253 | aus | Frage EG, aus | Vorschlag | 1 |
| 191 | zurueckhalten | kern/land.py Zeile 517, kern/land.py Zeile 526 | an | 151 | entschieden | 1 |

## Anhang B, Schalter der Kommandozeile

Gesetzt werden sie nur über REGELN in kern/regierung.py (Verhandlungstest) und kern/listen.py (Block 3). Wer während der Rechnung gelesen wird, wirkt nur, solange sys.argv gesetzt ist, also in regierung.bilden, beim Ereignis Listen und in buendnis.

| Nr | Schalter | Datei und Zeile | gelesen | in REGELN | Standard im Spiel | Urteil |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | --2026 | kern/vt/abgeleitet.py Zeile 187, kern/vt/vtest.py Zeile 18 | beim Laden | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 2 | --abloese | kern/vt/vtest.py Zeile 509 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 3 | --aergerabstand | kern/vt/vtest.py Zeile 270 | während der Rechnung | ja | Regierungsbildung an, Nachverhandlung, Erweiterung und Rauswurf aus | 2 |
| 4 | --alt | kern/vt/block3.py Zeile 38 (not) | beim Laden | nein | Grundregel aktiv, Variante aus | 1 |
| 5 | --bestesfreies | kern/vt/vtest.py Zeile 792 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 6 | --bieten | kern/vt/block3.py Zeile 710 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 7 | --blockchance | kern/vt/block3.py Zeile 369 | beim Laden | ja | an | 1 |
| 8 | --bwhalb | kern/vt/vtest.py Zeile 503 (not) | während der Rechnung | ja | Regierungsbildung Variante, in Nachverhandlung, Erweiterung und Rauswurf die Grundregel | 2 |
| 9 | --dringend | kern/vt/vtest.py Zeile 616 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 10 | --einachse | kern/vt/vtest.py Zeile 116 | beim Laden | ja | an | 1 |
| 11 | --empf_alle | kern/vt/vtest.py Zeile 903 | während der Rechnung | ja | an, wo gesetzt | 1 |
| 12 | --erste | kern/vt/vtest.py Zeile 101 | beim Laden | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 13 | --fraktionswert | kern/vt/block3.py Zeile 351 | beim Laden | ja | an | 1 |
| 14 | --gegner | kern/vt/abgeleitet.py Zeile 148 | während der Rechnung | ja | an über KT_AUS=gegnerschaft (225) | 1 |
| 15 | --grolllapid | kern/vt/vtest.py Zeile 87 | beim Laden | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 16 | --hausgroll | kern/vt/vtest.py Zeile 459 | während der Rechnung | ja | Regierungsbildung an, Nachverhandlung, Erweiterung und Rauswurf aus | 2 |
| 17 | --junior | kern/vt/vtest.py Zeile 528 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 18 | --kahlon | kern/vt/vtest.py Zeile 115 | beim Laden | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 19 | --kandidat | kern/vt/vtest.py Zeile 545 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 20 | --ki_linie | kern/vt/vtest.py Zeile 170, kern/vt/vtest.py Zeile 514 (not) | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 21 | --klientel | kern/vt/block3.py Zeile 425 | beim Laden | ja | an | 1 |
| 22 | --kompromiss | kern/vt/vtest.py Zeile 796 | während der Rechnung | ja | an, wo gesetzt | 1 |
| 23 | --minderheit_immer | kern/vt/vtest.py Zeile 691 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 24 | --minderheit_nach_scheitern | kern/vt/vtest.py Zeile 1131 | während der Rechnung | ja | an, wo gesetzt | 1 |
| 25 | --mitglieder | kern/vt/vtest.py Zeile 681 | während der Rechnung | ja | an, wo gesetzt | 1 |
| 26 | --mp | kern/vt/vtest.py Zeile 529 | während der Rechnung | ja | Regierungsbildung an, Nachverhandlung, Erweiterung und Rauswurf aus | 2 |
| 27 | --nachbessern | kern/vt/vtest.py Zeile 853, kern/vt/vtest.py Zeile 958 | während der Rechnung | ja | an, wo gesetzt | 1 |
| 28 | --nurnaehe | kern/vt/block3.py Zeile 314 (not) | während der Rechnung | nein | Grundregel aktiv, Variante aus | 1 |
| 29 | --ohnerotation | kern/vt/block3.py Zeile 662 (not) | während der Rechnung | nein | Grundregel aktiv, Variante aus | 1 |
| 30 | --ohnesache | kern/vt/block3.py Zeile 93 (not) | beim Laden | nein | Grundregel aktiv, Variante aus | 1 |
| 31 | --ohnestrategie | kern/vt/block3.py Zeile 164 (not) | beim Laden | nein | Grundregel aktiv, Variante aus | 1 |
| 32 | --plan | kern/vt/vtest.py Zeile 878, kern/vt/vtest.py Zeile 890 | während der Rechnung | ja | an, wo gesetzt | 1 |
| 33 | --poker | kern/vt/block3.py Zeile 691, kern/vt/vtest.py Zeile 864 | beim Laden | ja | an | 1 |
| 34 | --polster | kern/vt/vtest.py Zeile 553 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 35 | --prio_konflikt | kern/vt/vtest.py Zeile 520 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 36 | --programm_gesetze | kern/vt/vtest.py Zeile 229 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 37 | --pruefprio | kern/vt/vtest.py Zeile 100 | beim Laden | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 38 | --rangchance | kern/vt/block3.py Zeile 350 | beim Laden | ja | an | 1 |
| 39 | --rangkosten | kern/vt/block3.py Zeile 39 (not) | beim Laden | nein | Grundregel aktiv, Variante aus | 1 |
| 40 | --reichweite | kern/vt/vtest.py Zeile 150, kern/vt/vtest.py Zeile 431 (not) | während der Rechnung | ja | Regierungsbildung an, Nachverhandlung, Erweiterung und Rauswurf aus | 2 |
| 41 | --schutz | kern/vt/vtest.py Zeile 793 | während der Rechnung | ja | an, wo gesetzt | 1 |
| 42 | --schwesterbed | kern/vt/vtest.py Zeile 564, kern/vt/vtest.py Zeile 584 | während der Rechnung | ja | an, wo gesetzt | 1 |
| 43 | --sondohnewunsch | kern/vt/vtest.py Zeile 426 | während der Rechnung | ja | Regierungsbildung an, Nachverhandlung, Erweiterung und Rauswurf aus | 2 |
| 44 | --sparen | kern/vt/vtest.py Zeile 619 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 45 | --toleranz | kern/vt/vtest.py Zeile 689, kern/vt/vtest.py Zeile 1219 | beim Laden | ja | an | 1 |
| 46 | --typen_neu | kern/vt/vtest.py Zeile 13 | beim Laden | ja | an | 1 |
| 47 | --typgewichte | kern/vt/vtest.py Zeile 254 (not), kern/vt/vtest.py Zeile 311 | während der Rechnung | ja | Regierungsbildung an, Nachverhandlung, Erweiterung und Rauswurf aus | 2 |
| 48 | --uebel | kern/vt/vtest.py Zeile 894 | während der Rechnung | ja | an, wo gesetzt | 1 |
| 49 | --umverteilen | kern/vt/vtest.py Zeile 822 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 50 | --wahl | kern/vt/block3.py Zeile 13 (not) | beim Laden | nein | Grundregel aktiv, Variante aus | 1 |
| 51 | --wunsch | kern/vt/vtest.py Zeile 595 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 52 | --wunsch_ungewichtet | kern/vt/vtest.py Zeile 443 | während der Rechnung | nein | aus, Testvariante ohne Doc-Regel | 1 |
| 53 | --wunschabzug | kern/vt/vtest.py Zeile 426 | während der Rechnung | ja | Regierungsbildung an, Nachverhandlung, Erweiterung und Rauswurf aus | 2 |
| 54 | --wunschanteil | kern/vt/vtest.py Zeile 435, kern/vt/vtest.py Zeile 440 | während der Rechnung | ja | Regierungsbildung an, Nachverhandlung, Erweiterung und Rauswurf aus | 2 |
| 55 | --zwei | kern/vt/vtest.py Zeile 112 | während der Rechnung | ja | Startfraktionen an, neue Fraktionen aus | 2 |

## Anhang C, Werte über KT-Umgebungsvariablen

| Nr | Wert | Datei und Zeile | Standard | Eintrag | Urteil |
| --- | --- | --- | --- | --- | --- |
| 1 | K ALPHA | kern/vt/block3.py Zeile 52 | 0.05 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 2 | K AMT_REST | kern/vt/block3.py Zeile 162 | 0.5 if "listen_7" in (_os.environ.get("KT_AUS | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 3 | K AUSL_HUERDE | kern/vt/block3.py Zeile 504 | 0.20 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 4 | K AUSL_NAEHE | kern/vt/block3.py Zeile 513 | 60 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 5 | K BEWEGUNG | kern/vt/block3.py Zeile 42 | 1.3 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 6 | K EMPF_SKALA | kern/vt/block3.py Zeile 371 | 10.0 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 7 | K FRAKTION | kern/vt/block3.py Zeile 315 | 0.5 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 8 | K GEWICHT | kern/vt/vtest.py Zeile 458 | 5 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 9 | K GRUPPEN | kern/vt/block3.py Zeile 343 | 15 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 10 | K HERZOG | kern/vt/block3.py Zeile 390 | -1 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 11 | K HUERDE_EXTRA | kern/vt/block3.py Zeile 272 | 1 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 12 | K LAGERBW | kern/vt/block3.py Zeile 70 | 20 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 13 | K LAGERGRENZE | kern/vt/block3.py Zeile 72 | 0 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 14 | K LISTE_AERGER | kern/vt/block3.py Zeile 147 | 2 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 15 | K MOBIL | kern/vt/block3.py Zeile 52 | 0.03 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 16 | K MP | kern/vt/block3.py Zeile 290 | 50 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 17 | K SD | kern/vt/block3.py Zeile 40 | 0.8 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 18 | K SITZ | kern/vt/block3.py Zeile 279 | 5 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 19 | K SPITZE | kern/vt/block3.py Zeile 297 | 20 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 20 | K TAU_S | kern/vt/block3.py Zeile 163 | 1.8 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 21 | K VERDECKT | kern/vt/block3.py Zeile 524 | 0.5 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 22 | K WIRK_SD | kern/vt/block3.py Zeile 75 | 1.6 | Robustheitswert im Verhandlungstest (rob.K), im Spiel der Standard | 1 |
| 23 | KT_AMT_BETA | kern/waehler.py Zeile 262 | 1.0 | 93 (Stärke 1,0) | 1 |
| 24 | KT_AMT_KOMPR | kern/waehler.py Zeile 448 | leer | Messung DD | 1 |
| 25 | KT_AMT_KOORD | kern/waehler.py Zeile 276 | 3 | 176 | 1 |
| 26 | KT_AMT_PRINZ | kern/waehler.py Zeile 448 | leer | Messung DD | 1 |
| 27 | KT_AMT_ZWISCHEN | kern/waehler.py Zeile 269 | 0.5 | 33 (offen, ausgenommen), nur Messwert | 3 |
| 28 | KT_ANKLAGE | kern/vt/vtest.py Zeile 350 | 60 | 178 (60) | 1 |
| 29 | KT_DBG | kern/parteien.py Zeile 246 | leer | nur Ausgabe oder Prüfung | 1 |
| 30 | KT_DBG_ALLE | kern/parteien.py Zeile 246 | leer | nur Ausgabe oder Prüfung | 1 |
| 31 | KT_DBG_GRUEND | kern/politiker.py Zeile 479 | leer | nur Ausgabe oder Prüfung | 1 |
| 32 | KT_ERM_MP | kern/personen.py Zeile 75 | 5 | 164 (5), ersetzt durch 216 | 1 |
| 33 | KT_ERM_PARTNER | kern/personen.py Zeile 76 | 10 | 216 (10) | 1 |
| 34 | KT_ERW_SITZE | kern/koalition.py Zeile 735 | 6 | 182 (6) | 1 |
| 35 | KT_GEGEN | kern/vt/vtest.py Zeile 759 | noetig | 61, Sammelentscheidung 10.12. | 1 |
| 36 | KT_GRUEND_BEK | kern/politiker.py Zeile 1255 | 40 | Gründung durch Parteilose „Bekanntheit ab 60“, 39 (40, offen) | 3 |
| 37 | KT_GRUEND_SPAET | kern/politiker.py Zeile 1264 | 8 | 240 (8 Wochen) | 1 |
| 38 | KT_HAMAS_A | kern/land.py Zeile 421 | 0.05 | 231 (0,05) | 1 |
| 39 | KT_KOAL_WAHL | kern/milieus.py Zeile 151 | 0.3 | DT, aus | 1 |
| 40 | KT_LAND_PRUEF | kern/modell.py Zeile 828 | leer | nur Ausgabe oder Prüfung | 1 |
| 41 | KT_LAPID | kern/beliebtheit.py Zeile 13 | leer | nur Messwert, Ruhewert in den Daten | 1 |
| 42 | KT_MODUS | kern/ereignisse.py Zeile 38 | historisch | Szenario historisch | 1 |
| 43 | KT_NEU_ANSEHEN | kern/waehler.py Zeile 718 | 1 | 183 (CQ) | 1 |
| 44 | KT_NEU_BONUS | kern/waehler.py Zeile 711 | 1.0 | 183 (1,0) | 1 |
| 45 | KT_NEU_HALB | kern/waehler.py Zeile 718 | 0.5 | Nachtrag zu 183 (sechs Monate) | 1 |
| 46 | KT_PARTEIEN_MAX | kern/politiker.py Zeile 1249 | 20 | nur mit KT_AN=partei_grenze (236) | 1 |
| 47 | KT_RETT_K | kern/waehler.py Zeile 432 | 1.2 | 43 (1,2, offen, ausgenommen) | 3 |
| 48 | KT_SD_W | kern/modell.py Zeile 206 | 0 | nur Messwert | 1 |
| 49 | KT_SOLL | kern/land.py Zeile 505 | 52 | Sollstärke Hamas, 151 und 159 | 1 |
| 50 | KT_SOLL_H | kern/land.py Zeile 509 | 70 | 167 | 1 |
| 51 | KT_THEMA_ANTEIL | kern/themen.py Zeile 93 | 0.10 | 229 | 1 |
| 52 | KT_TH_K | kern/waehler.py Zeile 457 | 1.0 | ED, aus | 1 |
| 53 | KT_TKUMA_ALT | kern/vt/block3.py Zeile 20 | 0 | 62 | 1 |
| 54 | KT_TKUMA_UMFRAGE | kern/vt/block3.py Zeile 20 | leer | 62 gilt laut Sammelentscheidung, Standard ist 69 | 2 |
| 55 | KT_VERS_PUNKTE | kern/milieus.py Zeile 472 | 60 | EE, aus | 1 |
| 56 | KT_WIRK_SD | kern/waehler.py Zeile 266 | 1.6 | 35 (1,6), Sammelentscheidung 10.12. | 1 |
| 57 | KT_WT_BET | kern/spiel.py Zeile 151 | 0.05 | nur mit wahltag_wurf (101) | 1 |
| 58 | KT_WT_LISTE | kern/spiel.py Zeile 151 | 0.08 | nur mit wahltag_wurf (101) | 1 |
| 59 | KT_WT_SICH | kern/spiel.py Zeile 151 | 5 | nur mit wahltag_wurf (101) | 1 |
| 60 | KT_WUNSCH_GEW | kern/gesetze.py Zeile 112 | 3 | 162 | 1 |
| 61 | KT_W_SCHMERZ | kern/modell.py Zeile 205 | leer | nur Messwert | 1 |
| 62 | KT_ZEHUT_FANS | kern/spiel.py Zeile 273 | 0.5 | DX, aus | 1 |
| 63 | KT_ZERFALL_NUTZEN | kern/themen.py Zeile 309 | 4.0 | 188 | 1 |
| 64 | KT_ZETA | kern/waehler.py Zeile 24 | leer | 234 (0) | 1 |

## Anhang D, benannte Zahlenkonstanten in kern/

„im Doc nicht genannt“ heißt, das Doc hat für diese Größe keine Zahl, der Wert ist ein Schätzwert (S) oder rein technisch.

| Nr | Konstante | Datei und Zeile | Wert im Code | Zahl im Doc | Stelle | Urteil |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | AERGER_STUFE | kern/milieus.py Zeile 610 | 0.07 | im Doc nicht genannt |  | 1 |
| 2 | AKT_ZURUECK | kern/land.py Zeile 511 | 0.25 | im Doc nicht genannt |  | 1 |
| 3 | ALPHA | kern/kommunal.py Zeile 20 | 0.05 | 5 % je Stufe | Sammelentscheidung 10.12. Zeile 30 | 1 |
| 4 | ALTLAST_JAHR | kern/personen.py Zeile 74 | 0.3 | 30 % im Jahr | 157 | 1 |
| 5 | AMTSBONUS | kern/kommunal.py Zeile 641 | 0.5 | im Doc nicht genannt |  | 1 |
| 6 | AMT_ANSEHEN | kern/waehler.py Zeile 394 | 0.5 | im Doc nicht genannt |  | 1 |
| 7 | AMT_BETA | kern/waehler.py Zeile 262 | 1.0 | 1,0 | 93 | 1 |
| 8 | AMT_FERN | kern/waehler.py Zeile 277 | 0.5 | die Hälfte | 93 | 1 |
| 9 | AMT_FERN_POL | kern/waehler.py Zeile 285 | 0.1 if _ZWEITER else 0.2 | 0,1 | 206 | 1 |
| 10 | AMT_KEINER | kern/waehler.py Zeile 395 | 0.1 | im Doc nicht genannt |  | 1 |
| 11 | AMT_KOORD | kern/waehler.py Zeile 276 | 3 | 3 | 176 | 1 |
| 12 | AMT_ZWISCHEN | kern/waehler.py Zeile 269 | 0.5 | 0,5 | 33 (offen), 33 offen, ausgenommen | 3 |
| 13 | ASC_HALB_JAHRE | kern/waehler.py Zeile 932 | 1.0 | ein Jahr | 96 | 1 |
| 14 | AUS | kern/buendnis.py Zeile 12 | -50.0 | im Doc nicht genannt |  | 1 |
| 15 | BEITRAG0 | kern/finanzen.py Zeile 10 | 64.0 | im Doc nicht genannt |  | 1 |
| 16 | BETRAG_SCHRITT | kern/gesetze.py Zeile 9 | 10.0 | 10 Punkte je 10 % | Achsenwerte je Option, Wirtschaft | 1 |
| 17 | BLOCK_GROLL | kern/parteien.py Zeile 108 | 2.0 | im Doc nicht genannt |  | 1 |
| 18 | BOX | kern/waehler.py Zeile 30 | float(EXTRA.pop("box", 1.0)) | im Doc nicht genannt |  | 1 |
| 19 | CHANCE_MIN | kern/politiker.py Zeile 613 | 0.4 | 40 % | 205 | 1 |
| 20 | CHEF_MAX_SITZE | kern/parteien.py Zeile 111 | 20 | im Doc nicht genannt |  | 1 |
| 21 | EICH_TOLERANZ | kern/waehler.py Zeile 545 | 0.0005 | im Doc nicht genannt |  | 1 |
| 22 | EIGENE_PARTEI | kern/politiker.py Zeile 249 | 0.5 | im Doc nicht genannt |  | 1 |
| 23 | EINHEIT0 | kern/finanzen.py Zeile 9 | 1.37e6 | im Doc nicht genannt |  | 1 |
| 24 | EINHEIT_ABSTAND | kern/land.py Zeile 979 | 40 | 40 | Verteidigung, Einheitsregierung | 1 |
| 25 | EINHEIT_DAUER | kern/land.py Zeile 980 | 26 | im Doc nicht genannt |  | 1 |
| 26 | ERM_PARTNER | kern/personen.py Zeile 76 | 10 | 10 | 216 | 1 |
| 27 | ERW_SITZE | kern/koalition.py Zeile 735 | 6 | 6 | 182 | 1 |
| 28 | FUEHRUNG_BEK | kern/parteien.py Zeile 109 | 60 | Bekanntheit ab 60 | Parteitypen | 1 |
| 29 | GEFAHR | kern/buendnis.py Zeile 13 | 0.10 | im Doc nicht genannt |  | 1 |
| 30 | GESPRAECH_ANTEIL | kern/milieus.py Zeile 557 | 0.5 | die Hälfte | 95 | 1 |
| 31 | GEW_LAND | kern/waehler.py Zeile 31 | float(EXTRA.pop("gew_land", 4. | im Doc nicht genannt |  | 1 |
| 32 | GRUEND_BEK | kern/politiker.py Zeile 1255 | 40 | 60 | Gründung durch Parteilose, Bedingung, Code 40, Doc 60, laut Sammelentscheidung in „239 d“ entschieden, Text fehlt | 3 |
| 33 | GRUEND_SPAET | kern/politiker.py Zeile 1264 | 2 | 8 | 240 | 1 |
| 34 | GUELTIG_2015 | kern/modell.py Zeile 65 | 4210884 | gültige Stimmen 2015 | Startdaten | 1 |
| 35 | HAFT_PUNKTE | kern/milieus.py Zeile 428 | 15.0 | 15 | 78 | 1 |
| 36 | HALB | kern/gedaechtnis.py Zeile 5 | 0.5 ** (1 / 104) | Halbierung in 2 Jahren (Gedächtnis), 1 Jahr (Wichtigkeit) | Gedächtnis und Startwerte, Wichtigkeit | 1 |
| 37 | HALB | kern/wichtigkeit.py Zeile 7 | 0.5 ** (1 / 52) | Halbierung in 2 Jahren (Gedächtnis), 1 Jahr (Wichtigkeit) | Gedächtnis und Startwerte, Wichtigkeit | 1 |
| 38 | HUERDE | kern/sitze.py Zeile 18 | 0.0325 | 3,25 % | Knesset-Wahlsystem | 1 |
| 39 | HUERDE | kern/wahl.py Zeile 4 | 0.0325 | 3,25 % | Knesset-Wahlsystem | 1 |
| 40 | INSTITUTE | kern/spiel.py Zeile 54 | 3 | 3 Institute | 29 | 1 |
| 41 | JUNG_JAHRE | kern/parteien.py Zeile 112 | 8 | im Doc nicht genannt |  | 1 |
| 42 | KOAL_ERW | kern/milieus.py Zeile 78 | 0.6 | 0,6 | 68 (offen), 68 offen, ausgenommen | 3 |
| 43 | KOAL_ERW_SKALA | kern/milieus.py Zeile 80 | 15.0 | 15 | 68 (offen), 68 offen, ausgenommen | 3 |
| 44 | KOAL_WAHL | kern/milieus.py Zeile 151 | 0.3 | 0,3 | DT (aus) | 1 |
| 45 | LAUNE_WAHL | kern/milieus.py Zeile 190 | 0.015 | 0,015 | 10 | 1 |
| 46 | LEBEN_W | kern/milieus.py Zeile 391 | 5.0 | 5 je Stufe | 77 | 1 |
| 47 | LISTEN_WOCHEN | kern/politiker.py Zeile 31 | 16 if _LISTEN_ALT else 7 | 7 Wochen | 240 | 1 |
| 48 | MAESSIGUNG | kern/listenereignis.py Zeile 297 | 0.2 | ein Fünftel | 169 | 1 |
| 49 | MINISTER_STOSS | kern/beliebtheit.py Zeile 167 | 20.0 | im Doc nicht genannt |  | 1 |
| 50 | MIN_SITZE | kern/parteien.py Zeile 115 | 4 | im Doc nicht genannt |  | 1 |
| 51 | MP_BONUS | kern/politiker.py Zeile 574 | 15.0 | 15 | 79 | 1 |
| 52 | NEU_ANTEIL | kern/parteien.py Zeile 113 | 0.25 | im Doc nicht genannt |  | 1 |
| 53 | NEU_BONUS | kern/waehler.py Zeile 711 | 1.0 | 1,0 | 183 | 1 |
| 54 | NEU_HALB | kern/waehler.py Zeile 718 | 0.5 | sechs Monate | Nachtrag zu 183 | 1 |
| 55 | NUT | kern/waehler.py Zeile 185 | 2 if (AKT and FIX_UT is None)  | im Doc nicht genannt |  | 1 |
| 56 | OKT7_REST | kern/ereignisse.py Zeile 145 | 0.1 | im Doc nicht genannt |  | 1 |
| 57 | OKT7_VORB | kern/ereignisse.py Zeile 144 | 104 | 104 Wochen | 151 | 1 |
| 58 | PARTEIEN_MAX | kern/politiker.py Zeile 1249 | 20 | 20 | 236 (nur mit Schalter) | 1 |
| 59 | PERIODE_ZAEHLT_AB | kern/politiker.py Zeile 603 | 730 | im Doc nicht genannt |  | 1 |
| 60 | PERSON | kern/kommunal.py Zeile 640 | 2.0 | 2 mal Kandidatenwert | Kommunalwahlen, Bürgermeisterwahl | 1 |
| 61 | POL_GEWICHT | kern/parteien.py Zeile 106 | 0.2 | im Doc nicht genannt |  | 1 |
| 62 | POT_SITZE | kern/parteien.py Zeile 110 | 2.0 | mindestens 2 Sitze | Parteitypen | 1 |
| 63 | P_ABLEHNUNG | kern/listenereignis.py Zeile 296 | 0.05 | 5 % | 160 | 1 |
| 64 | P_HETZE | kern/listenereignis.py Zeile 295 | 0.25 | 25 % | 160 | 1 |
| 65 | RAT_VORSPRUNG | kern/politiker.py Zeile 602 | 5.0 | Vorsprung von 5 | 154 | 1 |
| 66 | RESSORT_GRUEN | kern/gesetze.py Zeile 102 | 0.5 | im Doc nicht genannt |  | 1 |
| 67 | RETT_K | kern/waehler.py Zeile 432 | 1.2 | 1,2 | 43 (offen), 43 offen, ausgenommen | 3 |
| 68 | RUECKHALT_HOCH | kern/politiker.py Zeile 500 | 70.0 | ab 70 | 199 | 1 |
| 69 | SITZ_AUFGABE | kern/politiker.py Zeile 1677 | 0.2 | 0,2 | 115 | 1 |
| 70 | SPANNE_TOL | kern/politiker.py Zeile 1357 | 10.0 | 10 | 67, Sammelentscheidung | 1 |
| 71 | SPERRE_JAHRE | kern/parteien.py Zeile 107 | 8 | im Doc nicht genannt |  | 1 |
| 72 | STICHTAG_WOCHEN | kern/politiker.py Zeile 32 | 14 | 14 Wochen | 240 | 1 |
| 73 | STICHWAHL_AB | kern/politiker.py Zeile 599 | 0.40 | 40 % | 154 | 1 |
| 74 | TARNUNG | kern/land.py Zeile 512 | 0.75 | im Doc nicht genannt |  | 1 |
| 75 | THEMA_ANTEIL | kern/themen.py Zeile 93 | 0.10 | 0,10 | 229 | 1 |
| 76 | TH_K | kern/waehler.py Zeile 457 | 1.0 | 1,0 | ED (aus) | 1 |
| 77 | UEBERSCHAETZUNG | kern/parteien.py Zeile 114 | 2.0 | doppelt | 153 | 1 |
| 78 | UEB_VERLUST | kern/land.py Zeile 510 | 0.3 | im Doc nicht genannt |  | 1 |
| 79 | UMFRAGE_STOSS | kern/beliebtheit.py Zeile 191 | 0.5 | 0,5 je Sitz | 91 | 1 |
| 80 | VERS_PUNKTE | kern/milieus.py Zeile 472 | 60 | 60 | EE (aus) | 1 |
| 81 | VOLLER_AUSSCHLAG | kern/politiker.py Zeile 250 | 25.0 | im Doc nicht genannt |  | 1 |
| 82 | VORB_WOCHEN | kern/land.py Zeile 513 | 26 | 26 Wochen | 151 | 1 |
| 83 | WAHLKAMPF_KOSTEN | kern/buendnis.py Zeile 57 | 15 | im Doc nicht genannt |  | 1 |
| 84 | WIRK_SD | kern/waehler.py Zeile 266 | 1.6 | 1,6 | 35, Sammelentscheidung | 1 |
| 85 | WOCHE | kern/land.py Zeile 9 | 1 / 52 | im Doc nicht genannt |  | 1 |
| 86 | WOCHEN | kern/wahlkampf.py Zeile 17 | 14 | 14 Wochen | Ablauf vor jeder Wahl, Stichtag | 1 |
| 87 | WOCHEN | kern/wahlkampf_kommunal.py Zeile 10 | 14 | 14 Wochen | Ablauf vor jeder Wahl, Stichtag | 1 |
| 88 | WT_LISTE | kern/spiel.py Zeile 151 | 0.08 | 0,08 | 48 (nur mit wahltag_wurf) | 1 |
| 89 | WUNSCH_GEW | kern/gesetze.py Zeile 112 | 3 | 3 | 162 | 1 |
| 90 | ZERFALL_NUTZEN | kern/themen.py Zeile 309 | 4.0 | 4,0 | 188 | 1 |

## Anhang E, Personen zum Start

Je Person die Werte in daten/politiker_2015.json und in der Tabelle Startdaten Personen 2015 des Konzepts (Bekanntheit, Beliebtheit, Milieu, Typ, Anteil). Abweichungen der Positionen auf den Achsen stehen in der Haupttabelle (Peretz 125, Gantz 134 und 135, Barak 197). Frühere Generalstabschefs bekommen im Code zum Start mindestens 90 Bekanntheit (237).

| Nr | Person | Daten (Bek, Bel, Milieu, Typ, Anteil) | Konzept | Abweichung und Eintrag | Urteil |
| --- | --- | --- | --- | --- | --- |
| 1 | Benjamin Netanyahu | 99, 60, Säkulare Peripherie, Egoist, prinzipientreu | 99, 60, Säkulare Peripherie, Egoist, prinzipientreu | gleich | 1 |
| 2 | Moshe Ya'alon | 85, 55, Säkulare Peripherie, Überzeugter, prinzipientreu | 85, 55, Säkulare Peripherie, Überzeugter, prinzipientreu | gleich | 1 |
| 3 | Tzipi Hotovely | 55, 45, Nationalreligiöse, Überzeugter, kompromisslos | 55, 45, Nationalreligiöse, Überzeugter, kompromisslos | gleich | 1 |
| 4 | Silvan Shalom | 80, 45, Traditionelle, Karrierist, pragmatisch | 80, 45, Traditionelle, Karrierist, pragmatisch | gleich | 1 |
| 5 | Gilad Erdan | 65, 50, Säkulare Peripherie, Karrierist, prinzipientreu | 65, 50, Säkulare Peripherie, Karrierist, prinzipientreu | gleich | 1 |
| 6 | Yisrael Katz | 65, 45, Säkulare Peripherie, Strippenzieher, pragmatisch | 65, 45, Säkulare Peripherie, Strippenzieher, pragmatisch | gleich | 1 |
| 7 | Yuval Steinitz | 60, 45, Säkulare Peripherie, Loyalist, prinzipientreu | 60, 45, Säkulare Peripherie, Loyalist, prinzipientreu | gleich | 1 |
| 8 | Miri Regev | 70, 55, Traditionelle, Volkstribun, kompromisslos | 70, 40, Traditionelle, Volkstribun, kompromisslos | bel 55 statt 40 (22) | 1 |
| 9 | Ze'ev Elkin | 50, 45, Russischsprachige, Strippenzieher, prinzipientreu | 50, 45, Russischsprachige, Strippenzieher, prinzipientreu | gleich | 1 |
| 10 | Yariv Levin | 45, 45, Traditionelle, Loyalist, kompromisslos | 45, 45, Traditionelle, Loyalist, kompromisslos | gleich | 1 |
| 11 | Danny Danon | 55, 45, Traditionelle, Egoist, kompromisslos | 55, 45, Traditionelle, Egoist, kompromisslos | gleich | 1 |
| 12 | Ayoob Kara | 40, 45, Drusen, Karrierist, pragmatisch | 40, 45, Drusen, Karrierist, pragmatisch | gleich | 1 |
| 13 | Gideon Sa'ar | 75, 55, Säkulare Peripherie, Egoist, prinzipientreu | 75, 55, Säkulare Peripherie, Egoist, prinzipientreu | gleich | 1 |
| 14 | Yehuda Glick | 35, 40, Nationalreligiöse, Überzeugter, prinzipientreu | 35, 40, Nationalreligiöse, Überzeugter, prinzipientreu | gleich | 1 |
| 15 | Miriam Feirberg | 35, 60, Traditionelle, Loyalist, pragmatisch | 35, 60, Traditionelle, Loyalist, pragmatisch | gleich | 1 |
| 16 | Nir Barkat | 65, 60, Säkulare Peripherie, Egoist, prinzipientreu | 65, 60, Säkulare Peripherie, Egoist, prinzipientreu | gleich | 1 |
| 17 | Isaac Herzog | 85, 45, Säkulares Zentrum, Loyalist, pragmatisch | 85, 45, Säkulares Zentrum, Loyalist, pragmatisch | gleich | 1 |
| 18 | Shelly Yachimovich | 75, 55, Säkulares Zentrum, Überzeugter, prinzipientreu | 75, 55, Säkulares Zentrum, Überzeugter, prinzipientreu | gleich | 1 |
| 19 | Amir Peretz | 80, 45, Säkulare Peripherie, Volkstribun, prinzipientreu | 80, 45, Säkulare Peripherie, Volkstribun, prinzipientreu | gleich | 1 |
| 20 | Eitan Cabel | 40, 45, Säkulares Zentrum, Strippenzieher, pragmatisch | 40, 45, Säkulares Zentrum, Strippenzieher, pragmatisch | gleich | 1 |
| 21 | Stav Shaffir | 45, 55, Säkulares Zentrum, Volkstribun, kompromisslos | 45, 55, Säkulares Zentrum, Volkstribun, kompromisslos | gleich | 1 |
| 22 | Itzik Shmuli | 40, 55, Säkulares Zentrum, Karrierist, pragmatisch | 40, 55, Säkulares Zentrum, Karrierist, pragmatisch | gleich | 1 |
| 23 | Omer Bar-Lev | 30, 50, Säkulares Zentrum, Loyalist, pragmatisch | 30, 50, Säkulares Zentrum, Loyalist, pragmatisch | gleich | 1 |
| 24 | Merav Michaeli | 45, 45, Säkulares Zentrum, Überzeugter, kompromisslos | 45, 45, Säkulares Zentrum, Überzeugter, kompromisslos | gleich | 1 |
| 25 | Erel Margalit | 30, 50, Säkulares Zentrum, Egoist, pragmatisch | 30, 50, Säkulares Zentrum, Egoist, pragmatisch | gleich | 1 |
| 26 | Saleh Saad | 15, 50, Drusen, Karrierist, pragmatisch | 15, 50, Drusen, Karrierist, pragmatisch | gleich | 1 |
| 27 | Yair Lapid | 95, 45, Säkulares Zentrum, Überzeugter, pragmatisch | 95, 45, Säkulares Zentrum, Überzeugter, pragmatisch | gleich | 1 |
| 28 | Ofer Shelah | 35, 50, Säkulares Zentrum, Überzeugter, prinzipientreu | 35, 50, Säkulares Zentrum, Überzeugter, prinzipientreu | gleich | 1 |
| 29 | Yael German | 40, 55, Säkulares Zentrum, Überzeugter, prinzipientreu | 40, 55, Säkulares Zentrum, Überzeugter, prinzipientreu | gleich | 1 |
| 30 | Meir Cohen | 35, 55, Säkulare Peripherie, Loyalist, pragmatisch | 35, 55, Säkulare Peripherie, Loyalist, pragmatisch | gleich | 1 |
| 31 | Yaakov Peri | 50, 50, Säkulares Zentrum, Karrierist, pragmatisch | 50, 50, Säkulares Zentrum, Karrierist, pragmatisch | gleich | 1 |
| 32 | Ron Huldai | 65, 55, Säkulares Zentrum, Karrierist, pragmatisch | 65, 55, Säkulares Zentrum, Karrierist, pragmatisch | gleich | 1 |
| 33 | Yona Yahav | 45, 50, Säkulares Zentrum, Karrierist, pragmatisch | 45, 50, Säkulares Zentrum, Karrierist, pragmatisch | gleich | 1 |
| 34 | Yehiel Lasri | 35, 55, Traditionelle, Karrierist, pragmatisch | 35, 55, Traditionelle, Karrierist, pragmatisch | gleich | 1 |
| 35 | Moshe Kahlon | 80, 55, Säkulare Peripherie, Karrierist, pragmatisch | 80, 55, Säkulare Peripherie, Karrierist, pragmatisch | gleich | 1 |
| 36 | Yoav Galant | 55, 50, Säkulare Peripherie, Karrierist, prinzipientreu | 55, 50, Säkulare Peripherie, Karrierist, prinzipientreu | gleich | 1 |
| 37 | Avi Gabbay | 35, 50, Säkulares Zentrum, Karrierist, pragmatisch | 35, 50, Säkulares Zentrum, Karrierist, pragmatisch | gleich | 1 |
| 38 | Eli Alalouf | 30, 55, Traditionelle, Überzeugter, pragmatisch | 30, 55, Traditionelle, Überzeugter, pragmatisch | gleich | 1 |
| 39 | Akram Hasson | 25, 50, Drusen, Karrierist, pragmatisch | 25, 50, Drusen, Karrierist, pragmatisch | gleich | 1 |
| 40 | Dov Tzur | 30, 50, Säkulare Peripherie, Karrierist, pragmatisch | 30, 50, Säkulare Peripherie, Karrierist, pragmatisch | gleich | 1 |
| 41 | Itzik Braverman | 20, 50, Säkulare Peripherie, Karrierist, pragmatisch | 20, 50, Säkulare Peripherie, Karrierist, pragmatisch | gleich | 1 |
| 42 | Ruvik Danilovich | 40, 70, Säkulare Peripherie, Karrierist, pragmatisch | 40, 70, Säkulare Peripherie, Karrierist, pragmatisch | gleich | 1 |
| 43 | Aryeh Deri | 90, 50, Ultraorthodoxe, Strippenzieher, pragmatisch | 90, 50, Ultraorthodoxe, Strippenzieher, pragmatisch | gleich | 1 |
| 44 | David Azoulay | 25, 50, Ultraorthodoxe, Loyalist, prinzipientreu | 25, 50, Ultraorthodoxe, Loyalist, prinzipientreu | gleich | 1 |
| 45 | Yaakov Margi | 35, 50, Ultraorthodoxe, Loyalist, pragmatisch | 35, 50, Ultraorthodoxe, Loyalist, pragmatisch | gleich | 1 |
| 46 | Naftali Bennett | 90, 60, Nationalreligiöse, Egoist, pragmatisch | 90, 60, Nationalreligiöse, Egoist, pragmatisch | gleich | 1 |
| 47 | Ayelet Shaked | 65, 55, Säkulare Peripherie, Überzeugter, prinzipientreu | 65, 55, Säkulare Peripherie, Überzeugter, prinzipientreu | gleich | 1 |
| 48 | Eli Ben-Dahan | 25, 45, Nationalreligiöse, Loyalist, prinzipientreu | 25, 45, Nationalreligiöse, Loyalist, prinzipientreu | gleich | 1 |
| 49 | Avigdor Lieberman | 95, 50, Russischsprachige, Strippenzieher, prinzipientreu | 95, 50, Russischsprachige, Strippenzieher, prinzipientreu | gleich | 1 |
| 50 | Orly Levy | 55, 60, Säkulare Peripherie, Überzeugter, pragmatisch | 55, 60, Säkulare Peripherie, Überzeugter, pragmatisch | gleich | 1 |
| 51 | Hamad Amar | 20, 50, Drusen, Karrierist, pragmatisch | 20, 50, Drusen, Karrierist, pragmatisch | gleich | 1 |
| 52 | Yaakov Litzman | 50, 50, Ultraorthodoxe, Loyalist, prinzipientreu | 50, 50, Ultraorthodoxe, Loyalist, prinzipientreu | gleich | 1 |
| 53 | Moshe Gafni | 45, 40, Ultraorthodoxe, Strippenzieher, prinzipientreu | 45, 40, Ultraorthodoxe, Strippenzieher, prinzipientreu | gleich | 1 |
| 54 | Hanoch Zeibert | 20, 50, Ultraorthodoxe, Loyalist, prinzipientreu | 20, 50, Ultraorthodoxe, Loyalist, prinzipientreu | gleich | 1 |
| 55 | Tzipi Livni | 90, 45, Säkulares Zentrum, Überzeugter, prinzipientreu | 90, 45, Säkulares Zentrum, Überzeugter, prinzipientreu | gleich | 1 |
| 56 | Yoel Hasson | 25, 45, Säkulares Zentrum, Loyalist, pragmatisch | 25, 45, Säkulares Zentrum, Loyalist, pragmatisch | gleich | 1 |
| 57 | Zehava Gal-On | 60, 50, Säkulares Zentrum, Überzeugter, prinzipientreu | 60, 50, Säkulares Zentrum, Überzeugter, prinzipientreu | gleich | 1 |
| 58 | Tamar Zandberg | 35, 50, Säkulares Zentrum, Überzeugter, kompromisslos | 35, 50, Säkulares Zentrum, Überzeugter, kompromisslos | gleich | 1 |
| 59 | Ayman Odeh | 55, 60, Arabische Bürger, Überzeugter, pragmatisch | 55, 60, Arabische Bürger, Überzeugter, pragmatisch | gleich | 1 |
| 60 | Dov Khenin | 35, 55, Säkulares Zentrum, Überzeugter, prinzipientreu | 35, 55, Säkulares Zentrum, Überzeugter, prinzipientreu | gleich | 1 |
| 61 | Abdullah Abu Ma'aruf | 15, 50, Drusen, Überzeugter, prinzipientreu | 15, 50, Drusen, Überzeugter, prinzipientreu | gleich | 1 |
| 62 | Masud Ghnaim | 25, 45, Arabische Bürger, Loyalist, prinzipientreu | 25, 45, Arabische Bürger, Loyalist, prinzipientreu | gleich | 1 |
| 63 | Mansour Abbas | 25, 60, Arabische Bürger, Strippenzieher, pragmatisch | 10, 50, Arabische Bürger, Strippenzieher, pragmatisch | bek 25 statt 10 (154); bel 60 statt 50 (154) | 1 |
| 64 | Ali Sallam | 30, 45, Arabische Bürger, Strippenzieher, pragmatisch | 30, 45, Arabische Bürger, Strippenzieher, pragmatisch | gleich | 1 |
| 65 | Jamal Zahalka | 40, 40, Arabische Bürger, Überzeugter, kompromisslos | 40, 40, Arabische Bürger, Überzeugter, kompromisslos | gleich | 1 |
| 66 | Haneen Zoabi | 60, 40, Arabische Bürger, Volkstribun, kompromisslos | 60, 25, Arabische Bürger, Volkstribun, kompromisslos | bel 40 statt 25 (22) | 1 |
| 67 | Uri Ariel | 55, 40, Nationalreligiöse, Überzeugter, kompromisslos | 55, 40, Nationalreligiöse, Überzeugter, kompromisslos | gleich | 1 |
| 68 | Bezalel Smotrich | 25, 40, Nationalreligiöse, Überzeugter, kompromisslos | 25, 40, Nationalreligiöse, Überzeugter, kompromisslos | gleich | 1 |
| 69 | Ahmad Tibi | 80, 65, Arabische Bürger, Volkstribun, pragmatisch | 80, 40, Arabische Bürger, Volkstribun, pragmatisch | bel 65 statt 40 (19) | 1 |
| 70 | Eli Yishai | 80, 40, Ultraorthodoxe, Egoist, prinzipientreu | 80, 40, Ultraorthodoxe, Egoist, prinzipientreu | gleich | 1 |
| 71 | Itamar Ben-Gvir | 30, 45, Nationalreligiöse, Volkstribun, kompromisslos | 30, 20, Nationalreligiöse, Volkstribun, kompromisslos | bel 45 statt 20 (22) | 1 |
| 72 | Benzi Gopstein | 20, 30, Nationalreligiöse, Überzeugter, kompromisslos | 20, 10, Nationalreligiöse, Volkstribun, kompromisslos | bel 30 statt 10 (22); typ Überzeugter statt Volkstribun (169 (Vorschlag, von der Sammelentscheidung ausgenommen)) | 3 |
| 73 | Baruch Marzel | 35, 40, Nationalreligiöse, Überzeugter, kompromisslos | fehlt | in der Konzepttabelle nicht enthalten, Bekanntheit und Beliebtheit 35, 40 aus 22, Typ Überzeugter aus 169 (Vorschlag, ausgenommen), Milieu und Anteil ohne Doc-Stelle | 3 |
| 74 | Moshe Feiglin | 55, 35, Nationalreligiöse, Überzeugter, kompromisslos | 55, 35, Nationalreligiöse, Überzeugter, kompromisslos | gleich | 1 |
| 75 | Reuven Rivlin | 90, 65, Traditionelle, Überzeugter, prinzipientreu | 90, 65, Traditionelle, Überzeugter, prinzipientreu | gleich | 1 |
| 76 | Gabi Ashkenazi | 75, 60, Säkulares Zentrum, Karrierist, pragmatisch | 75, 60, Säkulares Zentrum, Karrierist, pragmatisch | gleich | 1 |
| 77 | Benny Gantz | 80, 65, Säkulares Zentrum, Egoist, pragmatisch | 80, 65, Säkulares Zentrum, Egoist, pragmatisch | gleich | 1 |
| 78 | Ehud Barak | 95, 30, Säkulares Zentrum, Egoist, pragmatisch | 95, 30, Säkulares Zentrum, Egoist, pragmatisch | gleich | 1 |
| 79 | Avi Nissenkorn | 40, 50, Säkulares Zentrum, Strippenzieher, pragmatisch | 40, 50, Säkulares Zentrum, Strippenzieher, pragmatisch | gleich | 1 |
| 80 | Raed Salah | 55, 45, Arabische Bürger, Überzeugter, kompromisslos | 55, 15, Arabische Bürger, Überzeugter, kompromisslos | bel 45 statt 15 (22) | 1 |
| 81 | Daphni Leef | 45, 45, Säkulares Zentrum, Volkstribun, kompromisslos | 45, 45, Säkulares Zentrum, Volkstribun, kompromisslos | gleich | 1 |
| 82 | Shimon Peres (Ruhestand) | 99, 70, Säkulares Zentrum, Strippenzieher, pragmatisch | 99, 70, Säkulares Zentrum, Strippenzieher, pragmatisch | gleich | 1 |
