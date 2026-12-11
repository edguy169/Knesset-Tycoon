# Bericht v33 (11. Dezember 2026, Folgeauftrag zu Bericht v32 mit Nachtrag 1 und 2, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v327, Stand 02f4145 |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 262, Fragen ab FE, Problemliste ab 53 |

## Entscheidungen aus dem Folgeauftrag, umgesetzt

| Nr | Entscheidung | Umsetzung |
| --- | --- | --- |
| FA (258) | doppelter Verdruss fällt weg | verdruss_einfach im Standard, Schalter KT_AUS=verdruss_einfach |
| EX (259) | Schwelle 205 bleibt 40 %, Bekanntheit von Sa'ar mit Quelle | Sa'ar 80 statt 75. Quelle ist die Regel des Docs selbst (übrige Minister wachsen bis 80, wer über der Grenze seines Postens liegt, verliert 2 im Jahr). Sa'ar war bis November 2014 Innenminister, beim Start im Januar 2015 also etwa 80 |
| Nachtrag 2 | Danon und Regev prinzipientreu | in daten/politiker_2015.json und daten/personen2015.json, Typ und nachtragend unverändert |
| FB (260) | Kennzahl Wohnen prüfen | siehe Punkt A |

## Punkt A, Daten nach dem Doc (47, 50, FB)

### FB, Kennzahl Wohnen (260)

Im Spiel steigen die Wohnpreise von 2015 bis 2019 um knapp 3 %, echt um etwa 14 % (Index der Wohnungspreise nach dem Statistikamt bei der BIS, Q1 2015 136,5, Q3 2017 158,2, Q1 2019 156,2). Grund im Spiel ist der Bestand beim Start, der genau dem Bedarf entspricht. Die Preise folgen dann nur dem Wachstum der Wahlberechtigten (bis 2018 +6 %) mit einem Jahr Halbwertszeit, ab 2018 kommen die ersten Wohnungen aus der Pipeline. Das Doc sieht die Eichung über den privaten Bau vor, der kann die Preise aber nur senken.

Geeicht wird deshalb der Bestand beim Start, ein vorhandener Wert (S, Einwohner durch 3,3). Es fehlten 2015 Wohnungen, die Schätzungen reichen von 30.000 bis 40.000 (Bank of Israel, Braude, nur jüdischer Sektor) bis über 100.000 (Galant und Kahlons Beauftragter Itzchaky 2016). 100.000 sind gut 4 % des Bestands. Mit 0,96 steigen die Preise in Lauf 1 bis Mitte 2017 um 8,8 % und flachen 2018 ab wie echt, der Druck aus Wohnen liegt 2018 bei 0,63 statt 0,41. Die volle Höhe von 14 % erreicht das Modell nicht, weil Zinsen und Anleger fehlen. Unkritisch, markiert, Messwert KT_BESTAND0, im Standard ab v329.

### 47, Likud nimmt Bau statt Inneres

Der Code rechnet die Rangfolge der Ressorts nach der Regel im Doc (Abschnitt Wunschressorts, Stufe der Achse mal gewünschte Verschiebung, Kerninteressen extra, ein Gesetz zählt auch beim Ressort mit Zustimmung). Für den Likud ergibt das Finanzen 18,8, Verteidigung 11,2, Bau 9,0, Justiz 5,1, Inneres 3,0, Außen 0,9. Bau kommt aus Wohnungsbau (Kerninteresse der Peripherie und Traditionellen, 2,1), Außenposten 1,5, Mietrecht 1,4, Abzugsgesetz 1,2, illegales Bauen 1,0, Gasrahmen 0,9 und Baubudget Judäa und Samaria 0,9. Inneres hat für den Likud nur die Zuweisungen an die Städte (3,0).

Das ist kein Widerspruch zwischen Doc und Code, sondern einer im Doc selbst. Die Regel ergibt mit den Daten der Gesetze Bau für den Likud, der Prüffall in Block 2 nennt Inneres, und die Prüfliste der Wunschressorts nennt Außen unter den ersten drei (im Modell Rang 8, das Ressort hat für den Likud nur ein Gesetz mit Gewicht). Echt hielt der Likud 2015 Verkehr (Katz) und Kulanu Wohnen (Galant). Im Spiel sind beide ein Ressort. Frage FC.

### 50, Prioritäten gegen die Prüfliste

Auch hier folgt der Code der Regel im Doc (Abschnitt Prioritäten). Der Unterschied kommt aus den Daten. Beim Likud zählt Gelder der Autonomiebehörde 3,9, weil die Stufen weit auseinander liegen (−60 bis +70, Weg 130, mal Kernachse 3), das Nationalstaatsgesetz nur 1,5 (ja +70, nein +20, Weg 50). Beträge sind bei 30 Punkten gedeckelt, Stufen nicht. Zivildienst für arabische Bürger kommt über die Gegnerschaft auf 3,6, Zuweisungen über das Kerninteresse auf 3,0. Für das Nationalstaatsgesetz gibt es keine Gegnerschaft, weil es im Doc nur Kerninteresse der Drusen ist, und die mögen die Zielmilieus des Likud.

| Partei | Prüfliste | Modell (erste drei) |
| --- | --- | --- |
| Likud | Nationalstaatsgesetz, Baubudget Judäa und Samaria | Gelder der Autonomiebehörde, Zivildienst für arabische Bürger, Zuweisungen an die Städte |
| Jüdisches Heim | Baubudget, Richterwahl | dieselben drei wie der Likud |
| Kulanu | Wohnungsbau, Mehrwertsteuer | Mietrecht, Zuweisungen, Wohnungsbau |
| Awoda | Friedensverhandlungen, Wohnungsbau | Mietrecht, Verkehr am Schabbat, Zuweisungen |
| Yesh Atid | Wehrdienst, Wohnungsbau | Wehrdienst, Verkehr am Schabbat, Kindergeld |
| Shas, UTJ, Ra'am | Kerninteressen | Kerninteressen (stimmt) |
| Yisrael Beiteinu | Zivilehe, Rentenzuschlag, Wehrdienst | Wehrdienst, Konversion, Zivilehe |
| Meretz | Friedensverhandlungen, Zivilehe | Abriegelung von Gaza, Sperrklausel, Richterwahl |
| Hadash | Förderprogramm, Mindestlohn | gemeinsamer Staat, Mietrecht, Zukunft von Judäa und Samaria |
| Balad | Nationalstaatsgesetz verhindern | gemeinsamer Staat, Zukunft von Judäa und Samaria, Rückkehrgesetz |
| Otzma | Todesstrafe, Baubudget | Gelder, Zivildienst, Zukunft von Judäa und Samaria |
| Zehut | Cannabis, Wehrdienstdauer | Kindergeld, Zuweisungen, Cannabis |

Echt brachte die Regierung 2018 beides durch, das Nationalstaatsgesetz und den Abzug der Zahlungen an Häftlinge (Gelder der Autonomiebehörde). Das Modell liegt beim zweiten also nicht falsch, es fehlt das erste. Frage FD.
