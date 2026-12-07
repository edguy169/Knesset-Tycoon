<!-- Seite Überblick -->
# Israel-Mod Politik Tycoon Konzept v338

Das Konzept ist nach Bereichen auf Tabs verteilt, jeder Tab hat Platz bis 20.000 Blöcke. Verweise wie „siehe Wirksamkeit“ gelten über alle Tabs.

| Tab | Abschnitte |
| --- | --- |
| Überblick | Ausgangslage und Technik, Offene Punkte, UI-To-do, Reihenfolge der Umsetzung, Quellen |
| Szenario 2015 | Szenarien und historische Ereignisse |
| Wahlsystem | Knesset-Wahlsystem, Kommunalwahlen und Regionen |
| Originalspiel und Politiker | So arbeitet das Originalspiel heute, Laufbahn und Chronik |
| Wählermodell | Wählermodell mit Wählergruppen |
| Parteien und Wahlkampf | Computerwahlkampf und Parteitypen, Parteienfinanzierung, Dynamisches Parteiensystem |
| Zustandsdaten 2015 | Zustandsdaten 2015 (Entwurf) |
| Gesetze und Ressorts | Gesetze und Ressorts |
| Koalitionen | Koalitionsverhandlungen und Beziehungen, Koalitionszufriedenheit, Neuwahlen und Präsidentenwahl |
| Bildschirme | Übersicht und Wege, Rahmen, Spielfenster, Eigene Partei, Land und Wähler, Knesset und Regierung, Ereignisse vor und nach Wahlen, Archiv und Editor, Bilder und Sonderfälle, Offene Fragen |
| Theorie | Theoretischer Unterbau |
| Startdaten Personen 2015 | Spitzenkandidaten, Regierung, Bürgermeister und Präsident zum Start |
| Quellen | alle Quellen als Liste |

## Ausgangslage und Technik

Entscheidung vom 1. Dezember 2026. Aus dem Mod wird ein eigenes Spiel. Der Kern wird in Python gebaut, die Oberfläche mit HTML und CSS in einem eigenen Programmfenster ohne Browserleisten (pywebview), verpackt als Datei zum Doppelklicken (PyInstaller). Gründe sind, dass das Konzept inzwischen größer ist als das Original mit seinen etwa 49.000 Zeilen Java, dass die Oberfläche ohnehin neu gebaut werden sollte, dass die Grauzone durch den zurückübersetzten Code wegfällt und dass sich Python direkt hier bauen und testen lässt, ohne .NET. Geschwindigkeit ist bei 20 Parteien kein Problem, Testläufe von einigen Minuten sind in Ordnung. Erster Baustein ist der Prototyp für den Verlaufstest (Schritt 11), er wird gleich als Spielkern gebaut, ein Modul je Abschnitt des Docs. Das Originalspiel bleibt Ideenquelle, die Befunde unten beschreiben es weiter. Bisher galt, der Mod baut auf der Vollversion von Politik Tycoon auf und macht daraus eine Simulation der israelischen Politik. Grundlage ist der zurückübersetzte Java-Code, an den Demo-Sperren wird nichts verändert.

| Punkt | Befund |
| --- | --- |
| Technik | Java 7, Installer mit Inno Setup, die .exe startet nur die .jar |
| Code | nicht verschleiert, deutsche Namen (Partei, Politiker, Wahl, Parlament), lässt sich lesbar zurückübersetzen |
| Spieldaten | Daten/Editor.dat mit Ländern, Regionen, Parlamenten, Parteien, Politikern und Namen, als gespeicherte Java-Objekte |
| Grafiken und Sounds | rund 300 lose JPG-Dateien und 3 WAV-Dateien, einfach austauschbar |
| Aufbau | Spiellogik steckt zum großen Teil in sehr großen Dateien mit den Fenstern zusammen (Spiel rund 470 KB, Knopf-Funktionen rund 230 KB), Wahl und Parlament sind kleine eigene Teile |
| Spielstände | neue Felder in gespeicherten Objekten machen alte Spielstände unbrauchbar, der Mod startet mit frisch angelegten Daten |
| Weitergabe | vor einer Veröffentlichung mit geändertem Code oder Originalgrafiken den Entwickler fragen |
| Grundlage der Analyse | Vollversion 1.02 und Demo 1.02, beide zurückübersetzt. In der Demo sind Koalitionen abgeschaltet (Demo-Sperre, bleibt unangetastet), in der Vollversion läuft die Prüfung normal |

## Offene Punkte

Die großen Fragen sind entschieden. Was noch fehlt, steht im Fahrplan.

### Zusätzliche Wahlen (entschieden, Histadrut und parteiinterne Vorwahlen gestrichen)

| Wahl | Wann | Spielwert |
| --- | --- | --- |
| Vorgezogene Knesset-Wahl | Auflösungsgesetz mit mindestens 61 Stimmen, Auflösung durch den Ministerpräsidenten oder automatisch, wenn die jährliche Bestätigung scheitert (siehe Wege zur vorgezogenen Neuwahl), Wahl 18 Wochen später ([IDI](https://en.idi.org.il/articles/63274)) | Legislaturen werden kürzer und spannender, die jährliche Bestätigung wird zum Druckmittel der Koalitionspartner |
| Präsidentenwahl in der Knesset | alle 7 Jahre, geheim, absolute Mehrheit nötig, sonst weitere Wahlgänge ([Wikipedia](https://en.wikipedia.org/wiki/President_of_Israel)) | der Präsident beauftragt nach jeder Wahl den Regierungsbildner, das macht die Wahl strategisch. Wegen der geheimen Wahl sind Abweichler möglich |
|  |  |  |

### Zurückgestellte Ideen

| Idee | Inhalt | Wann |
| --- | --- | --- |
| Vorgeschichte bei Politikern | ein Hintergrund wie General aus Armee oder Sicherheitsdienst als Teil der Persönlichkeit, in manchen Lagern typisch | nach Version 1.0, falls sich das zusätzliche Detail lohnt |
| Direktwahl des Ministerpräsidenten | Gesetz ja oder nein, Vorbild 1996 bis 2001. Technisch über die Bürgermeister-Direktwahl mit Stichwahl, die Schwelle für den ersten Wahlgang ist ein Wert im Gesetz (historisch mehr als die Hälfte der Stimmen), der Gewählte führt die Koalitionsverhandlungen. Ohne Eigennutz will sie keine Partei. Lebendig wird sie erst, wenn ein Chef, der die Direktwahl gewinnen würde, sie will, wie Shas mit dem Likud 2021. Dafür braucht es für jeden Chef eine Chance, sie zu gewinnen | nach Version 1.0 |

### Notizen zu den Schritten 5 bis 9

Aus der Ideensammlung, je Punkt mit dem, was im Konzept schon steht.

| Schritt | Punkt | Stand im Konzept |
| --- | --- | --- |
| 5 | was jeder Typ des Chefs konkret tut | Entwurf steht (siehe Was die Typen tun) |
| 5 | was eine Abspaltung auslöst, wer mitgeht, wer als Gründer gilt | Entwurf steht (siehe Was die Typen tun) |
| 5 | wann ein Parteiloser selbst eine Partei gründet | Entwurf steht (siehe Was die Typen tun) |
| 5 | Anwerben mit Milieus und Austritt ohne Zufall | Entwurf steht (siehe Personal, Anwerben und Austritt) |
| 6 | weniger Zufall bei der Regierungsbildung | steht (Versuche nacheinander statt Lotterie, siehe Ablauf der Regierungsbildung) |
| 6 | Ressorts und Gesetze als Verhandlungsmasse | Entwurf steht (siehe Angebote und Antworten) |
| 6 | Koalitionsgesetz, eins je Regierung, der Spieler stellt es unabhängig vom Ressort zur Abstimmung, Frist mit Strafe, der Computer stellt es zuerst | Entwurf steht (siehe Angebote und Antworten) |
| 6 | ein versprochenes Ressort als Verhandlungsbonus, keine Pflicht, die Verteilung neu bauen | das Original verteilt die Ressorts nach Sitzanteil, nachdem es die Koalition fast per Zufall gewählt hat (siehe Wahl und Koalition), das fliegt raus. Entwurf steht (siehe Verteilung der übrigen Ressorts) |
| 6 | Koalitionen ohne feste Obergrenze | das Original erlaubt 2 bis 4, dass diese Grenze fällt, steht (siehe Wahl und Koalition). Entschieden, keine feste neue Grenze, 2021 regierten 8 Parteien. Ein versprochenes Ressort ist nur ein Verhandlungsbonus, mehr Partner heißt weniger Verhandlungsmasse für jeden |
| 6 | Minderheitsregierungen. In der Verhandlung wählt man eine Partei, die die Vertrauensabstimmung stützt, und gibt ihr dafür ein Gesetz wie beim Koalitionsgesetz. Danach stimmt sie frei ab, jedes Gesetz braucht Stimmen aus der Opposition, nicht immer von derselben Partei | Entwurf steht (siehe Angebote und Antworten). Der Rahmen steht schon, gestürzt wird nur mit 61 Stimmen für eine Alternativregierung, und scheitert die jährliche Bestätigung der Regierung, kommt automatisch die Neuwahl. Für die Vertrauensabstimmung reicht die Mehrheit der Abstimmenden (Bennett 2021 mit 60 zu 59 bei einer Enthaltung), die Stütze kann also auch eine Enthaltung sein. Kommunal regiert der Bürgermeister schon ohne Mehrheit |
| 6 | gemeinsame Listen trennen, nicht nur ein Flügel, auch eine ganze Partei auf einer Liste kann die gemeinsame Fraktion verlassen und eine gemeinsame Liste bei der nächsten Wahl ausschließen | Grundlage steht (Trennung einer gemeinsamen Liste, Listenschlüssel), für Parteien einer Liste gilt keine Mindestzahl. Der Auslöser steht unter Trennung bei Verhandlungen zwischen Parteien, ab Groll 60 der Chefs oder für eine Koalition, die der Partner blockiert. Das Gedächtnis senkt danach den Beziehungswert, sodass die nächste gemeinsame Liste schwer wird |
| 7 | Anzeige schon vor dem Einbringen für jede Partei in der Knesset, grün dafür, orange dafür mit Abzug bei der Koalitionszufriedenheit, grau Enthaltung, rot dagegen, ein Partner bleibt aber, schwarz dagegen und richtig sauer, die Beziehung leidet, und ein Partner verlässt danach die Regierung. Zwischen Einbringen und Abstimmung kann sich die Lage ändern, etwa durch einen neuen Chef, das bleibt Risiko | Entwurf steht mit Zahlen (siehe Farben der Partner, Stufen und Rauswurf), Test an fünf Fällen bestanden. Startwerte der Beziehungen und Milieuanzeige stehen ebenfalls |
| 7 | Anzeige auch für die 8 Milieus aus Sicht der eigenen Partei | Entschieden, das genaue Aussehen kommt im UI-Teil. Grün Freude, orange gespalten zwischen den Anteilen, grau egal, rot Ärger, schwarz Kerninteresse oder rote Linie verletzt, dazu der Anteil des Milieus an den eigenen Wählern. Die Farben kommen aus der letzten eigenen Umfrage im Milieu, also mit Messfehler und vielleicht veraltet, wie beim Computer |
| 7 | dem Koalitionsgesetz stimmen alle zu, außer bei einer Partei hat sich etwas geändert, etwa ein neuer Chef | Entwurf steht (siehe Angebote und Antworten) |
| 7 | wann der Computer eigene Gesetze einbringt und welche | steht (siehe Reihenfolge der Gesetze), welche nach dem Wert bei den eigenen Zielmilieus, Druck hebt Gesetze nach oben (siehe Prioritäten der Parteien), wann nach Takt und Proporz |
| 7 | Ablauf aus dem Original prüfen | im Original läuft je Land nur eine Gesetzesänderung zur Zeit, und vor der Abstimmung kann man Parteien mit Geld bestechen. Entschieden, eine Runde alle 8 Wochen nach Proporz, ein zweites Gesetz gleichzeitig nur im Notfall (siehe Reihenfolge der Gesetze). Entschieden, die Bestechung mit Geld fällt ersatzlos weg. Abgestimmt wird nach Haltung, Koalitionsdisziplin und beim Strippenzieher nach der Beziehung, eigene Verhandlungen um einzelne Gesetze gibt es nicht |
| 7 | wann eine Partei außerhalb der Regierung zustimmt, ablehnt oder sich enthält, gleich ob die Regierung eine Mehrheit hat | Grundlage steht (eine Partei stimmt für einen Schritt in Richtung ihrer Wunschstufe). Der Gewinn aus dem Inhalt (nach Kern, Neben und Rand) wird mit einem Abschlag aus dem Beziehungswert zur Regierung verrechnet, den die Haltung der Anteile verstärkt oder dämpft. Deutlich mehr Gewinn heißt dafür, deutlich mehr Abschlag heißt dagegen, dazwischen liegt die Enthaltung. Ist der Partei das Gesetz egal, bringt es keinen Gewinn, sie enthält sich also oder stimmt bei schlechter Beziehung dagegen. Fernbleiben zählt wie Enthaltung. Partner in der Regierung enthalten sich nicht, für sie gelten grün, orange, rot und schwarz. Die Regel ist entschieden, die Schwellen kommen im Rechentest |
| 7 | Koalitionszufriedenheit je Partei oder gesamt | steht schon je Partei |
| 7 | Beziehungen zwischen Parteien als System, wie sie sich ändern, Startwerte auch neuer Parteien nach Milieus und Abspaltung | Entwurf steht (siehe Gedächtnis und Startwerte der Beziehungen), getestet im Verhandlungstest Bericht v26 |
| 8 | Stufen aus dem Original, neue Kosten, übersichtlichere Oberfläche | Wahlkampf nach Regionen mit 4 Werbearten, Internet nach Milieus und Kampagnenagentur steht als Entwurf mit Preisen (S), die Mobilisierung ist geeicht, der Zuspruch hat eine Sättigung und wird in 8b neu geeicht, die Fenster stehen in der UI-Liste. Parteienfinanzierung mit beiden Ausgabengrenzen, Finanzfenster, Zentralbank und Gebäude stehen ebenfalls als Entwurf, Parteizeitung, Spionagebüro und Spione sind gestrichen, ebenso die Drohung gegen ein Kerninteresse als Auslöser der Gegenreaktion. Die Wirkung der Werbearten mit Wahlkampfwert, Zuspruch und Mobilisierung steht als Entwurf, die Mobilisierungsstärke hat ihren Startwert aus dem Rechentest Wahlkampf v1, die Zuspruchsstärke eine erste Schätzung aus Codereife 8b Wahlbeteiligung v3 |
| 8 | Planung des Computers | Entwurf steht (siehe Wie der Computer plant). Der Computer verteilt sein Budget nach Stimmen je Schekel aus den eigenen Zielmilieus auf alle Wochen der Frist. Im Rechentest Wahlkampf v1 geplant und gerechnet. Große Parteien geben etwa die Hälfte für Großveranstaltungen und gut ein Drittel fürs Internet aus, kleine wie Meretz vor allem fürs Internet |
| 8 | Fehler mit 52 Wochen landesweiter Fernsehwerbung | entschieden, die Frist, die Halbierung je weiterer Aktion in derselben Woche und der Abbau des Wahlkampfwerts schließen ihn, die nach Größe gestaffelte Ausgabengrenze (10 bis 70 Einheiten) gilt nur im Wahlkampf, und Wahlkampf gibt es nur vom Stichtag 14 Wochen vor der Wahl an. Die israelischen Fristen für Wahlwerbung in Radio und Fernsehen bleiben bewusst draußen, damit die Werbung einfach bleibt |
| 8 | Parteienfinanzierung | steht als Entwurf, ohne Bedeutungsstufe, Website und Spenden. Beide Ausgabengrenzen sperren Buchungen, der Staatskontrolleur kommt mit den Großspenden in Schritt 9, die Bank wird zum Finanzfenster mit Kredit vom Staat und Rücklage. Das Startkonto steht, jede Partei startet mit ihrer Ausgabengrenze 2015 als Startgeld und ohne Schulden |
| 8 | Mitgliedersystem übernehmen oder anpassen | entschieden, Mitglieder zahlen nur einen festen Beitrag und bestimmen nichts mit, Eintritte und Austritte mit Formeln je Milieu und Anteil, Startwerte für alle Parteien (siehe Mitglieder) |
| 9 | historische Ereignisse | Liste 2015 bis 2026 mit Klassen steht (siehe Historische Ereignisse), Häufigkeiten der Zufallsereignisse fehlen noch |
| 9 | Reaktionen auf Dinge im Spiel | Zwischenfälle (Schritt 9a), Proteste, Unruhen, Einzeltäter und Anschläge auf Politiker (Schritt 9b), Weltwirtschaft, Friedensinitiativen, Einwanderungswellen und Urteile des Höchstgerichts (Schritt 9c), Skandale, Großspenden und Begnadigung (Schritt 9d), gute Taten, PR-Aktionen und Boykottaufrufe (Schritt 9e), Kleinkram aus dem Original (Schritt 9f) und die Stärken der historischen Ereignisse (Schritt 9g) stehen, Schritt 9 ist fertig, dazu Druck durch schlechte Kennzahlen, rote Linien und Kipppunkte |

### Fahrplan zum fertigen Konzept

Die Schritte bauen aufeinander auf. Schritt 3 prüft das Wählermodell, bevor Gesetze und Politiker dazukommen, damit ein Fehler im Kern früh auffällt. Jede Regel muss codereif sein, also sagen, wann sie greift, worauf sie wirkt und um wie viel, mit Zahl oder Formel. Eine geschätzte Zahl mit (S) reicht, Eichung im Rechentest oder Verlaufstest ersetzt keinen Startwert.

| Schritt | Inhalt | baut auf | Umfang |
| --- | --- | --- | --- |
| 1. Milieus abschließen | erledigt als Entwurf (Verhältnisse, Gewichte, Schmerzgrenzen, Lebenslagen-Profile, Wahlbeteiligung, Medienzugang), geeicht wird im Rechentest. Die Blockdurchlässigkeit ist gestrichen, weil sie sich aus den Verhältnissen und dem pragmatischen Anteil ergibt. Die Stufen der Achsen (Kern, Neben, Rand) ergeben sich aus den Gewichten | Verteilung und Anteile 2015 | mittel |
| 2. Parteienlandschaft 2015 | als Entwurf erledigt sind 17 Parteien mit Typ, Zielmilieus, Startsitzen und Listenschlüssel, Positionen auf allen 5 Achsen und die Stufen der Achsen je Partei. Die Haltung zu den Kerninteressen steht, ebenso die Regel für neue Parteien, die Prioritäten werden ausgerechnet. Rote Linien und Wunschressorts werden abgeleitet. Die Stimmteilungsabkommen 2015 stehen. Die fiktiven Namen kommen mit allen anderen am Ende in Schritt 11, Schritt 2 ist damit fertig. Die Startbindung entsteht im Rechentest | 1 | groß |
| 3. Rechentest Startbild | erledigt. Das Skript rechnet die Wahl 2015 aus Milieus und Parteien nach, alle 11 Listen treffen ihre Sitze genau, über den Ausgangswert je Partei. Geprüft wird an 10 Städten und 5 Sektoren aus den echten Ergebnissen je Wahllokal, das Fehlermaß sank von 0,335 auf 0,123, mit den Ausgewanderten und der neuen Wahlbeteiligung aus Schritt 4 auf 0,112, mit Religion als Nebenachse der arabischen Bürger (v308) auf 0,110. Daraus entstanden neue Gewichte, Spannen und Anteile, die Bindung zum Start, der Ausgangswert mit Regeln für Spaltung und Fusion, die Vorauswahl nach Lager mit Klientelregel, die Bündelregel, die Regel für Kandidaten aus dem Milieu, die Streuung je Milieu mit Werten, das Verhältnis −1 zwischen Nationalreligiösen und Ultraorthodoxen und breitere Spannen der Drusen. Offen für den Verlaufstest bleibt die aktuelle Politik getrennt vom Ausgangswert. Bekannte Schwächen sind UTJ in den aschkenasisch geprägten ultraorthodoxen Städten (51 statt 58 %, die Stimmen bleiben bei Shas und Yachad im Lager) und bei den Drusen zu viel Kulanu und zu wenig Yisrael Beiteinu, das mit den einzelnen drusischen Kandidaten in Schritt 5 neu geprüft wird | 1, 2 | mittel |
| 4. Policy | Teil 1 Zustandsdaten steht als Entwurf (Kennzahlen je Land, Region und Milieu, Sicherheit und Außenbeziehungen mit zehn Einheiten zu je einem Wert, Bevölkerung, Ausgewanderte und Boykott je Region, Größe des ultraorthodoxen Milieus, Beträge der Parteienfinanzierung und Preise der Umfragen, siehe Zustandsdaten 2015). Der Rechentest ist mit den Ausgewanderten neu gerechnet (Fehlermaß 0,112, Beteiligung je Stadt im Mittel 2,3 Punkte neben echt). Teil 2 steht mit allen elf Ressorts, samt den Gesetzen für die roten Linien (Annexion, Status quo des Tempelbergs, Gelder der Autonomiebehörde, Legalisierung von Außenposten, Abriegelung von Gaza) und den Spiegelpaaren bis zu beiden Polen jeder Achse (siehe Spielraum bis zum Extrem). Teil 3 läuft in drei Schritten, Schritt 1 steht für alle fünf Achsen, Schritt 2 mit Wirkungen, Gegenprobe und Synergien (siehe Achsenwerte je Option und Wirkungen je Gesetz), abgeglichen, damit alle Stärken zueinander im Verhältnis bleiben. Schritt 1 läuft in einem Durchgang über alle Ressorts, damit Gesetze auf derselben Achse vergleichbar bleiben, Schritt 2 Ressort für Ressort und Schritt 3 am Ende über alles. Erstens bekommt jede Option jedes Gesetzes einen Wert von −100 bis +100 auf jeder Achse, die es betrifft. Zweitens steht für jedes Gesetz, auf welche Zustandsdaten, Lebenslagen und Milieus es wirkt und wie stark, bei den Milieus auch auf Größe und Anteile, damit sie sich mit der Politik verändern. Dazu gehören die langen Umwege über die Kennzahlen, etwa Bildung und Wohlstand hin zu säkular oder Anerkennung durch den Staat hin zu pragmatisch, jeweils mit Beleg. Dazu kommt, ob es alle Regionen gleich trifft oder nach einem Schlüssel aus den Daten (etwa dem Anteil eines Milieus, den Wohnpreisen oder der Lage). Drittens wird geprüft, ob es für jede Kennzahl mindestens ein Gesetz gibt, das sie verbessert, und eines, das sie verschlechtert. Kennzahlen ohne Hebel bekommen ein Gesetz oder bleiben bewusst den Ereignissen überlassen, Gesetze ohne nennenswerte Wirkung fliegen raus. Dazu gehört auch die Wirkung der Zustandsdaten auf Wähler und Ereignisse | 2 | groß |
| 5. Personen | Spitzenkandidaten, Regierung Januar 2015, Bürgermeister der 10 Städte und Präsident, jeweils mit Heimatstadt, Milieu, Anteil, Typ, Werten auf den 5 Achsen, Bekanntheit, Beliebtheit und Laufbahn vor 2015. Dazu Machtwechsel in Parteien (Sturz, Rücktritt, Nachfolge) und Ruhestand. Startpunkt für Beliebtheit und Bekanntheit sind die vorläufigen Werte aus dem Rechentest (Netanyahu 60 und 100, Herzog 45 und 85, Lapid 45 und 95, Kahlon 55 und 80, Bennett 60 und 90, Deri 50 und 90, Lieberman 30 und 95, Odeh 60 und 55, Litzman 50 und 50, Gal-On 50 und 60, Yishai 40 und 80). Bei den Drusen bekommt jeder drusische Kandidat seine eigene Bekanntheit, im Rechentest ist Yisrael Beiteinu dort zu schwach und Kulanu zu stark. Dazu, was jeder Typ des Chefs konkret tut, was eine Abspaltung auslöst, wer mitgeht und wer als Gründer gilt, und wann ein Parteiloser selbst eine Partei gründet. Als Entwurf stehen die Typen, die Abspaltung, die Gründung durch Parteilose, das Anwerben und der Austritt (siehe Was die Typen tun und Personal, Anwerben und Austritt), Zugang und Abgang, Eintritt und Austritt, Abspaltung und Neugründung sowie die Werte je Typ stehen als Entwurf. Als Entwurf stehen außerdem Nominierung und Wahl des Präsidenten, wen er mit der Regierungsbildung beauftragt, der Bildschirm Politiker, Bekanntheit und Beliebtheit, der Chef und die Startdaten Personen 2015. Offen ist nur noch der Abgleich im Verlaufstest | 2 | mittel |
| 6. Verhandlungen | In drei Blöcken. Block 1 sind die Koalitionsverhandlungen samt Minderheitsregierung, Koalitionsgesetz und den dort versprochenen Ressorts, dasselbe System gilt für Nachverhandlung, Alternativregierung und kommunale Koalitionen. Block 2 ist die Verteilung der übrigen Ressorts. Block 3 sind die Verhandlungen zwischen Parteien, also gemeinsame Liste mit oder ohne gemeinsame Fraktion, Unterstützung eines Bürgermeisterkandidaten, Verzicht gegen eine Zusage, Fusion und Stimmteilungsabkommen. Der Parteibeitritt läuft über das Anwerben aus Schritt 5, Verhandlungen um einzelne Gesetze gibt es nicht. Koalitionsverhandlungen mit weniger Zufall, Ressorts und Gesetze als Verhandlungsmasse. Je Regierungsbildung und Nachverhandlung ein Koalitionsgesetz, das der Spieler unabhängig vom Ressort zur Abstimmung stellen kann, mit Frist und Strafe, der Computer stellt es immer zuerst. Der Entwurf für Block 1 steht (siehe Angebote und Antworten). Ein versprochenes Ressort ist ein Verhandlungsbonus und keine Pflicht, die Verteilung wird neu gebaut, weil das Original nur nach Sitzanteil verteilt. Der Entwurf für Block 2 steht (siehe Verteilung der übrigen Ressorts). Der Entwurf für Block 3 steht (siehe Verhandlungen zwischen Parteien). Der Verhandlungstest 2015 läuft, der Stand liegt als Verhandlungstest 2015 Bericht v23 in Drive. Der Robustheitstest ist gelaufen (Bericht v19). Kritisch sind der Ärger der Wähler, das Gewicht je Ressort, die Grenzen beim Markieren, der Wert je Sitz und der Preis der Spitze in Block 3, die Streuung des verdeckten Werts und das Ressortgewicht beim Beitritt. Der Ärger wird im Rechentest geeicht, die übrigen im Verlaufstest an den Regierungsbildungen 2019 bis 2022. Koalitionen ohne feste Obergrenze an Parteien. Dazu Minderheitsregierungen, bei denen eine Partei außerhalb der Regierung die Vertrauensabstimmung stützt und dafür ein Gesetz bekommt wie beim Koalitionsgesetz, danach stimmt sie frei ab. Dazu die Trennung gemeinsamer Listen durch eine ganze Partei, mitten in der Legislatur und für die nächste Wahl. Dazu die Nachverhandlung, wenn eine Koalition ihre Mehrheit verliert, der Entwurf steht (siehe Nachverhandlung), ebenso die kommunalen Koalitionen (siehe Kommunale Koalitionen). Nachverhandlung und Tolerierung sind getestet (Bericht v7 und v8), der kommunale Test ist an den Startkoalitionen 2013 gelaufen (Schritt 10 Startkoalitionen v3). Das Pokern ist national getestet (Verhandlungstest Pokern v3), der Likud hält nach der Korrektur der Wünsche etwa die Hälfte des Gewichts wie 2015 echt (Verhandlungstest Pokern v5), das Pokern in Block 3 ändert 2015 nichts (Verhandlungstest Pokern Block 3 v2). Der Neuwahlanreiz steht als Entwurf (siehe Neuwahlanreiz) und ist an 2014, 2018, 2022 und 2016 bis 2017 getestet (Bericht v23) | 2, 5 | groß |
| 7. Abstimmungen und Koalition | Der Spieler sieht schon vor dem Einbringen, wie jede Partei in der Knesset abstimmen wird, grün dafür, orange dafür, weil sie als Partner muss (kostet Koalitionszufriedenheit), grau Enthaltung, rot dagegen, schwarz dagegen und richtig sauer. Bei Schwarz leidet die Beziehung zur einbringenden Partei, und ein Partner verlässt danach die Regierung, bei Rot bleibt er. Dieselbe Anzeige gibt es für die 8 Milieus aus Sicht der eigenen Partei, mit dem Anteil jedes Milieus an den eigenen Wählern. Positionen sind nicht geheim, ein Zurückziehen braucht es deshalb nicht. Dem Koalitionsgesetz stimmen alle zu, außer bei einer Partei hat sich etwas geändert, etwa ein neuer Chef. Dazu eine Regel für alle Parteien außerhalb der Regierung, wann sie zustimmen, ablehnen oder sich enthalten, gleich ob die Regierung eine Mehrheit hat. Dazu der Takt der Gesetze mit Runden nach Proporz für alle Partner, auch den Spieler, und welche Gesetze der Computer einbringt, die Koalitionszufriedenheit je Partei und die Beziehungen zwischen Parteien als System, also wie sie sich ändern und womit neue Parteien starten | 4, 6 | groß |
| 8. Wahlkampf und Parteienfinanzierung | erledigt als Entwurf und codereif, mit Startwerten aus den Rechentests Gebäude und Budget v1 und Wahlkampf v1. Inhalt waren Stufen aus dem Original mit neuen Kosten, eine übersichtlichere Oberfläche und eine bessere Planung des Computers. Den Fehler des Originals schließen, bei dem genug Geld für 52 Wochen landesweite Fernsehwerbung am Ende überall die absolute Mehrheit bringt. Dazu Parteienfinanzierung und das Mitgliedersystem des Originals, übernehmen oder anpassen. Dazu die Partei als Organisation mit Mitgliedern und Gebäuden, samt der Wirkung des Propaganda Centers auf Bekanntheit und Beliebtheit und der Frage, ob das Spionagebüro bleibt | 5, 7 | mittel |
| 8a. Start Januar 2015 | erledigt (siehe Start im Januar 2015). Start im Januar 2015 vor der Wahl statt im Mai danach, damit der Spieler die Wahl 2015 selbst spielt. Sitze der 19. Knesset, Kadima fällt weg (kreativer Freiraum, ihre 2 Sitze sind bis zur Wahl parteilos), Kulanu und Zehut sind schon da. Zehut tritt 2015 nur an, wenn es sich für den Computer lohnt oder der Spieler es will. Daraus neu Monatsgeld, Vorschuss, Ausgabengrenze, Gebäude, Mitglieder und Startkonto, dazu die Übergangsregierung nach Dezember 2014 mit ihren Ministern, die Listen von 2015 als Startdaten mit noch etwa 11 Wochen Wahlkampf und das Startbild als erwartetes Ergebnis der ersten Wahl. Dazu die Gründung einer eigenen Partei durch den Spieler | 2, 4, 5, 8 | mittel |
| 8b. Codereife | jede Regel der Schritte 1 bis 7 bekommt Formel und Startwert, Abschnitt für Abschnitt in der Reihenfolge des Docs, mit einer Entscheidungsliste je Abschnitt. Ausgangspunkt ist die Prüfliste Codereife Prüfung v3 mit 30 Lücken in diesen Schritten. Erledigt sind die Einflüsse auf die Wahlbeteiligung mit dem Rechentest 8b, der das Startbild mit dem Wahlkampf aller Computerparteien eicht, die Regeln für neue und ähnliche Parteien aus dem Test der Spielerpartei (Szenarien Spielerpartei v4), Mehrspieler, Umfragen, der Ausgangswert für Zehut sowie Trägheit und Zufall bei der Wahl (Codereife 8b Wählermodell v1), Laune, Tempo und Ruhelage der Anteile, Boykott und die Wirkung der Laune bei der Wahl (Codereife 8b Wählermodell v3), Umfragen mit festen Befragtenzahlen, drei Preisstufen, Topf des Computers und Bauchgefühl, der Wechsel zwischen Milieus mit Grundraten, Erstwählern, Faktoren je Kennzahl und Bildungsstand (Codereife 8b Wählermodell v4), die Bindung neuer Parteien bei Abspaltung, Fusion und Neugründung (Codereife 8b Wählermodell v7), Kandidaten aus dem Milieu und aktuelle Themen (Codereife 8b Wählermodell v8), Druck durch schlechte Kennzahlen und der Wandel der Verhältnisse zwischen Milieus (Codereife 8b Wählermodell v10). Damit ist das Wählermodell codereif. Die Empörung wird im Verlaufstest an 2022 und 2026 geeicht, die Laune an den Kosten des Regierens. Personen und Parteitypen sind codereif, der Freiraum des Chefs und der Rückblick auf zu kurz gekommene Listenpartner sind gestrichen, weil die Regeln zum Groll und die Listenverhandlung dasselbe schon leisten (Codereife 8b Personen und Parteien v1). Die Verhandlungen sind codereif, zwei alte Entwürfe ohne Zahlen sind gestrichen (Codereife 8b Verhandlungen v1). Wirtschaft und Soziales sind codereif. Die Pfeile der Wirkungen je Gesetz bekommen ihre Stärke über eine Hebelregel, dazu kommen Formeln für Wachstum, Wirtschaftslage, Armut, Wohnpreise, Geburtenrate, Einkäufe und den Abgang in Arbeit (Codereife 8b Lage im Land v2). Gesundheit, Bevölkerung und Innere Spannung sind codereif, mit Versorgung, Lebenserwartung bis zur Grenze 92, Sterbefällen, Zu- und Abwanderung über die Laune, Umzug und der Inneren Spannung aus Kompromisslosen und Ärger je Milieu (Codereife 8b Bevölkerung und Spannung v2). Die Sicherheit ist codereif, mit Gewalt je Milieu, Zustand der Armee, Raketenabwehr nach dem Budget, Zwischenfällen auf der Skala des Anlasses, Sicherheitslage, Vergeltung, Sammlung, Diplomatie und dem Kipppunkt EU, der Boykottdruck ist gestrichen (Codereife 8b Sicherheit v2). Das Startbild ist mit der Laune beim Start nachgeeicht, die Sitze bleiben genau, die Ausgangswerte ändern sich um höchstens 0,008 (Codereife 8b Startbild v1). Damit ist 8b abgeschlossen | 1 bis 7, 8 | groß |
| 9. Ereignisse | erledigt als Entwurf. Historische Ereignisse ab 2015 mit Datum und Wirkung, Reaktionen auf Dinge im Spiel, Häufigkeiten der Zufallsereignisse, dazu Proteste der Milieus als Ereignis mit Chance, Wirkung und Dauer (Entwurf unter Proteste), dazu Größe und Häufigkeit von Krise und Boom der Weltwirtschaft (Vorschlag unter Strömungen und Ereignisse), dazu Häufigkeit und Dauer der Unruhen und Häufigkeit und Stärke der Zwischenfälle je Einheit, dazu Skandale als Ereignisse eines Politikers (Ermittlung, Anklage, Urteil, Deri-Regel, Begnadigung durch den Präsidenten). Die Parteiskandale und das gekaufte Aufdecken des Originals fallen weg. Dazu Aktionen außerhalb des Wahlkampfs, etwa für Volkstribune ein Auftritt mit Kamerateam wie Ben-Gvir am Tempelberg, mit Bekanntheit und Eintritten im eigenen Milieu, Empörung bei den Gegnern und einem Risiko wie Polizei, Anklage oder Ärger mit dem Ausland. Dazu Großspenden mit dem Staatskontrolleur, der bis zu 15 % der Staatsfinanzierung streichen kann (siehe Parteienfinanzierung) | 4 | mittel |
| 10. Kommunale Startdaten | Sitze je Stadt- und Regionalrat und Koalitionen nach den Kommunalwahlen 2013, Ratsgrößen, Wahltermine und Startsitze der 10 Stadträte erledigt (siehe Landesaufbau), Startsitze der Restregionen, Startkoalitionen, Amtsinhaber und Regionales Personal erledigt (siehe Landesaufbau, Bericht Schritt 10 Startkoalitionen v3), Stimmteilungsabkommen kommunal erledigt (erlaubt), Wanderungsbilanz je Region und Zuzug erledigt (siehe Wanderung) | 2, 5 | mittel |
| 11. Abschluss | Verlaufstest, der 2015 bis 2019 mit den historischen Ereignissen durchspielt und mit der Wahl im April 2019 vergleicht, zumindest in der Richtung (Absturz von Kulanu, Schrumpfen der Russischsprachigen, Abspaltung der Neuen Rechten, Aufstieg von Blau-Weiß). Dazu ein Test der Präsidentenwahl ohne Eingriff des Spielers, wen die Parteien nominieren und wer gewählt wird, mit 2014 (Rivlin) und 2021 (Herzog) als Prüffall. Danach fiktive Namen für Parteien, Politiker und Logos. Orte und Gebiete behalten in Daten und Oberfläche die offizielle israelische Bezeichnung, in Texten der Parteien nutzt jede ihr eigenes Wort. Zum Schluss eine Gesamtdurchsicht auf Widersprüche durch einen frischen Agenten, Datenformat je Szenario, Konzept als Version 1.0 einfrieren | alle | klein |

## UI-To-do

Die Liste ist seit dem 6. Dezember 2026 im Tab Bildschirme aufgegangen. Dort stehen alle Bildschirme des eigenen Spiels mit Zweck, Inhalt, Aktionen des Spielers und Quelle, dazu die offenen Fragen zur Anzeige. Neue Punkte für die Oberfläche kommen dorthin.

## Reihenfolge der Umsetzung

Vorschlag, jeder Schritt baut auf dem vorigen auf.

1. Grundlage schaffen, Vollversion zurückübersetzen und neu bauen, ohne etwas zu ändern
2. Knesset-Wahlsystem
   1. Sperrklausel als Gesetz und Bader-Ofer
   2. Stimmteilungsabkommen
   3. Regierungsbildung über den Präsidenten
   4. Gemeinsame Listen
3. Kommunalwahlen, erst nur als Daten mit Städten und Restregionen, dann Bürgermeister-Direktwahl und Koalitionsführung durch den Bürgermeister
4. Neue Achsen, Milieus und Lebenslagen, Anteile pragmatisch, prinzipientreu und kompromisslos mit ihrer Verschiebung, Spannen und Schmerzgrenzen, Wahlentscheidung nach dem Ann-Arbor-Modell, Wahlbeteiligung und Mobilisierung je Gruppe, Strömungen und Ereignisse
5. Gesetze als Datensätze, Gesetzesliste und Ressorts für Israel
6. Gleiche Regeln für alle Parteien, Parteienfinanzierung nach israelischem Vorbild, Trennung von Spiellogik und Fenstern
7. Computerwahlkampf mit Parteitypen, Mobilisierung, Wahlkampf nach Regionen und bezahlten Umfragen
8. Koalitionsverhandlungen mit Ressortwünschen, Lagern, Beziehungen, Gedächtnis und Rotation. Dafür wird das heutige Verhandlungsereignis umgebaut (Lotterie nach Reihenfolge und höchstens 4 Parteien fallen weg, Versuche nacheinander kommen dazu)
9. Koalitionszufriedenheit, vorgezogene Neuwahlen, Misstrauensvotum und Präsidentenwahl
10. Laufbahn der Politiker und Chroniken
11. Dynamisches Parteiensystem, erst Fusion und Auflösung, dann Abspaltung und Neugründung
12. Ausbaustufe Flügel und Listenaufstellung
13. Startdaten Szenario 2015 und historische Ereignisse
14. Feinjustierung mit automatischen Testläufen über viele Spieljahre ohne Spieler, geeicht an echten Ergebnissen und Wahlbeteiligungen
15. Szenario 2003

## Quellen

Weitere Quelle zur Geschichte der Sperrklausel und der Direktwahl des Ministerpräsidenten ist die [Jerusalem Post](https://www.jpost.com/jerusalem-report/article-911529).

Zur Wahlbeteiligung je Gruppe dienen die Tabelle der [Jewish Virtual Library](https://www.jewishvirtuallibrary.org/israeli-central-elections-committee), die Analyse des [Doha Institute](https://www.dohainstitute.org/en/PoliticalStudies/Pages/Arab-Israeli-Voting-Patterns-and-their-Ramifications-in-the-24th-Knesset-Elections.aspx) und der Bericht der [Times of Israel](https://www.timesofisrael.com/low-voter-turnout-projected-among-arab-israelis-amid-frustration-party-squabbles/amp/).

Für die Verteilung der Gruppen und die drei Anteile je Milieu dienen die Bevölkerungszahlen des [CBS](https://www.cbs.gov.il/he/publications/DocLib/2024/2.ShnatonPopulation/st02_01.pdf), die Großstädte Ende 2015 in [Israel at 69](https://embassies.gov.il/delhi/NewsAndEvents/Pages/Israel-at-69.aspx), die Religiosität der jüdischen Erwachsenen beim [JIIS](https://jerusaleminstitute.org.il/wp-content/uploads/2019/05/PUB_505_facts-and-trends_eng_2019_web.pdf), die Studie von [Pew](https://www.pewresearch.org/religion/2016/03/08/israels-religiously-divided-society/), die Wahlberechtigten 2015 beim [IDI](https://en.idi.org.il/israeli-elections-and-parties/elections/2015/), das arabische Wahlverhalten 2015 beim [INSS](https://www.inss.org.il/wp-content/uploads/systemfiles/Bayan%20no-5%20June-15%20ENG.pdf) und beim [Dayan Center](https://dayan.org/file-download/download/public/16721), der Bericht der [Times of Israel](https://www.timesofisrael.com/the-russian-vote-is-disintegrating/) zu russischsprachigen Wählern und der Bericht der [Jerusalem Post](https://www.jpost.com/Israel-Elections/Haredi-leader-says-theres-no-one-to-vote-for-in-election-effectively-ruling-out-UTJ-394090) zur Jerusalemer Fraktion.

Für Lebenslagen und Wahlbeteiligung dienen die Analyse der Wahlbeteiligung 2015 beim [IDI](https://www.idi.org.il/articles/3458), die Auswertung der Kommunalwahlen 2013 beim [IDI](https://en.idi.org.il/articles/6916) und beim [INSS](https://www.inss.org.il/publication/the-2013-municipal-elections-in-the-israeli-arab-communities/) sowie die Beschäftigungszahlen bei [Ynet](https://www.ynetnews.com/articles/0,7340,L-4699516,00.html) und in der [Jerusalem Post](https://m.jpost.com/business-and-innovation/more-haredi-men-working-as-arab-women-drop-out-of-labor-force-444176).

Alle Quellen stehen im Tab Quellen.

---

<!-- Seite Szenario 2015 -->
# Szenario 2015

## Szenarien und historische Ereignisse

Das erste Szenario startet 2015, ein Szenario 2003 folgt später. Alle Parteien, Politiker und Logos sind fiktiv, Shas und UTJ bekommen getrennte fiktive Gegenstücke.

| Szenario | Ausgangslage | Status |
| --- | --- | --- |
| 2015 | Sperrklausel gerade auf 3,25 % erhöht, arabische Parteien treten gemeinsam an, Regierung mit nur 61 von 120 Sitzen | erstes Szenario |
| 2003 | Sperrklausel 1,5 %, starke säkulare Partei, Konflikt um den Rückzug aus Gaza steht bevor | später |

### Parteienlandschaft 2015

Mehrere Knesset-Listen von 2015 waren Bündnisse eigenständiger Parteien, die sich später getrennt haben ([Wikipedia](https://en.wikipedia.org/wiki/2015_Israeli_legislative_election)). Deshalb startet das Szenario mit Parteien statt Listen, und Bündnisse laufen als gemeinsame Listen.

| Knesset-Liste 2015 | Fiktive Parteien darin |
| --- | --- |
| Likud, Yesh Atid, Kulanu, Yisrael Beiteinu, Shas, Meretz | je eine Partei |
| Zionist Union | zwei Parteien (Gegenstücke zu Labor und Hatnuah) |
| Jewish Home | zwei Parteien, ein Tkuma-Gegenstück als Vorläufer der RZP und ein Jewish-Home-Gegenstück mit einem Flügel, der sich später als New Right abspalten kann. Tkuma lief 2015 auf der Liste mit den Plätzen 2, 8, 13 und 17 ([Wikipedia](https://en.wikipedia.org/wiki/National_Union%E2%80%93Tkuma)) |
| United Torah Judaism | eine Partei mit zwei Flügeln, Dauerstreit, aber sehr geringe Trennungsneigung |
| Joint List | vier Parteien (Gegenstücke zu Hadash, Ra'am, Balad, Ta'al) |
| Yachad (ohne Sitze) | gemeinsame Liste aus zwei Parteien, Yachad mit Eli Yishai und Otzma Yehudit mit Baruch Marzel (Entscheidung vom 4. Dezember 2026). Die Liste scheiterte 2015 mit etwa 2,97 % ([Israel National News](https://www.israelnationalnews.com/news/236450)) |

Das ergibt 16 Parteien aus den Listen von 2015. Dazu kommt Zehut, also 17 Parteien zum Start.

### Parteien zum Start (Entwurf)

Vorerst mit echten Namen, die fiktiven stehen unter Fiktive Namen der Startparteien (Schritt 11).

| Liste 2015 (Schlüssel) | Partei | Typ | Zielmilieus | Sitze |
| --- | --- | --- | --- | --- |
| Likud | Likud | Programm | Peripherie, Traditionelle | 30 |
| Zionistische Union (gesicherte Plätze) | Awoda | Programm | Zentrum, Peripherie | 19 |
|  | Hatnua | Personen (Livni) | Zentrum | 5 |
| Vereinte Liste (fester Schlüssel) | Hadash | Programm | Arabische Bürger | 5 |
|  | Ra'am | Klientel | Arabische Bürger | 3 |
|  | Balad | Programm | Arabische Bürger | 3 |
|  | Ta'al | Personen (Tibi) | Arabische Bürger | 2 |
| Yesh Atid | Yesh Atid | Personen (Lapid) | Zentrum | 11 |
| Kulanu | Kulanu | Personen (Kahlon) | Peripherie, Traditionelle | 10 |
| Jüdisches Heim (gesicherte Plätze) | Jüdisches Heim | Programm | Nationalreligiöse, Traditionelle | 6 |
|  | Tkuma | Programm | Nationalreligiöse | 2 |
| Shas | Shas | Klientel | Ultraorthodoxe, Traditionelle | 7 |
| Yisrael Beiteinu | Yisrael Beiteinu | Personen (Lieberman) | Russischsprachige | 6 |
| UTJ | UTJ | Klientel | Ultraorthodoxe | 6 |
| Meretz | Meretz | Programm | Zentrum | 5 |
| Yachad | gemeinsame Liste aus Yachad und Otzma Yehudit. Yachad mit Eli Yishai ist Klientelpartei der Ultraorthodoxen und Traditionellen, als Abspaltung von Shas ohne Rat, Yishai bringt Rabbi Meir Mazuz als eigenen Rabbiner mit (siehe Rabbiner), Positionen Sicherheit +80, Nation +75, Religion +80, Wirtschaft −40, Freiheit +55, Haltungen wie Shas, bei den arabischen Gesetzen und dem Nationalstaatsgesetz wie Otzma (S). Otzma mit Baruch Marzel ist Programmpartei der Nationalreligiösen (Entscheidung vom 4. Dezember 2026) | Programm | Nationalreligiöse, Traditionelle | 0 (2,97 %) |
| keine (2015 nicht angetreten) | Zehut | Personen (Feiglin) | Nationalreligiöse | 0 |

| Punkt | Entscheidung |
| --- | --- |
| Summe | 120 Sitze, kein Paar von Zielmilieus steht bei −1 oder −2 |
| Likud | Programmpartei, weil Peripherie und Traditionelle bei +2 stehen und nichts überbrückt werden muss. Nationalreligiöse, Russischsprachige und Drusen gewinnt er über breiten Wahlkampf und Kandidaten |
| Shas und UTJ | beide Klientelparteien. Shas hat zwei Zielmilieus, weil grob die Hälfte der Sitze von Traditionellen kommt, UTJ nur die Ultraorthodoxen |
| Drusen | für keine Partei Zielmilieu. Sie wählen Personen, ein bekannter drusischer Kandidat öffnet seine Liste für sie auch jenseits der Schmerzgrenze (siehe Kandidaten aus dem Milieu). Dazu kommen breite Kampagnen |
| Protestpartei | gibt es zum Start nicht, sie soll durch die Dynamik entstehen |
| Awoda und Hatnua | Amir Peretz saß formal auf einem Hatnua-Platz und wechselte später zur Awoda, er zählt gleich zur Awoda, die Grüne Bewegung zu Hatnua. Das ergibt 19 zu 5 |
| Yachad und Otzma | zwei Parteien mit gemeinsamer Liste (Entscheidung vom 4. Dezember 2026). Yachad ist Klientelpartei der Ultraorthodoxen und Traditionellen, Otzma die radikale Randgruppe der Nationalreligiösen |
| Yisrael Beiteinu | Personenpartei mit klarem Fokus auf die Russischsprachigen. Direkte Umfragen zu den Gründen der Wähler gibt es nicht, aber die Unterstützung folgt Liebermans Beliebtheit (Times of Israel 2014, Jerusalem Post 2024), das IDI nennt sie als Beispiel einer auf den Anführer zugeschnittenen Partei, und die Sitze schwanken stark (15 im Jahr 2009, 6 im Jahr 2015). Tritt Lieberman ab, wird sie über Stufe 4 zur Klientelpartei, ob sie das überlebt, zeigt ihre Bindung |
| Jüdisches Heim | Partei und Liste bekommen bei den fiktiven Namen verschiedene Namen |
| Zehut | Feiglin verließ den Likud im Januar 2015, schaffte die Gründung aber nicht mehr zur Wahl. Mit dem Start im Januar 2015 ist es schon gegründet (kreativer Freiraum) und tritt 2015 nicht an, außer ein Spieler spielt es. Füllt den freien Platz rechts auf der Wirtschaft und ist eine der seltenen Parteien mit ungewöhnlicher Kombination der Achsen |

#### Fiktive Namen der Startparteien (Schritt 11)

Jede Partei bekommt ein Gegenstück, das man an der Bedeutung wiedererkennt. Kein Name steht in den Pools (siehe Parteinamen und Listennamen). Arabische Parteien heißen wie die echten kurz, ohne Artikel. Soweit bekannt ist keiner der Namen eine echte Partei, der Abgleich mit allen je angetretenen Parteien folgt vor dem Abschluss (Schritt 11 Startparteien fiktiv v1).

| echt | fiktiv | Bedeutung |
| --- | --- | --- |
| Likud | Maoz | Bollwerk |
| Awoda | HaPoalim | Die Arbeiter |
| Hatnua | HaDerech | Der Weg |
| Hadash | Chazit HaShalom, kurz Chashal | Front des Friedens |
| Raam | Shura | Beratung |
| Balad | Watan | Heimat |
| Taal | Nida | Ruf |
| Yesh Atid | Machar | Morgen |
| Kulanu | Kol Echad | Jeder Einzelne |
| Jüdisches Heim | HaBayit HaLeumi | Das nationale Haus |
| Tkuma | Hitchadshut | Erneuerung |
| Shas | Keter Sfarad | Krone Sefarads |
| UTJ | Brit HaTorah | Bund der Tora |
| Yisrael Beiteinu | Artzeinu | Unser Land |
| Meretz | Oz | Stärke |
| Otzma mit Yachad | Magen Yehudi | Jüdischer Schild |
| Zehut | Ribonut | Souveränität |

| Liste 2015 | fiktiv | Regel |
| --- | --- | --- |
| Zionistische Union | HaBrit HaTzionit (Der zionistische Bund) | eigener Name, gebunden an HaPoalim und HaDerech |
| Vereinte Liste | Jamia (Die Gemeinsame) | eigener Name, gebunden an alle vier |
| Jüdisches Heim mit Tkuma | HaBayit HaLeumi | Regel großer Partner, 6 von 8 Sitzen |
| alle übrigen | Name der Partei | treten allein an |

#### Start im Januar 2015

Gespielt wird ab Anfang Januar 2015, die Wahl am 17. März ist die erste des Spiels. Die Sitze in der Tabelle oben sind ihr echtes Ergebnis und damit das Ziel. Ohne besonders gutes oder schlechtes Spiel soll ungefähr das herauskommen. Zum Start gelten die Sitze der 19. Knesset bei ihrer Auflösung im Dezember 2014 (Wikipedia). Abgestimmt wird bis zur Wahl nicht mehr (siehe Wahlpause unter Reihenfolge der Gesetze), die Sitze zählen deshalb nur fürs Geld, also für Monatsgeld bis zur Wahl, Ausgabengrenze, Startgeld und das Wahlkampfgeld nach der Wahl, das alte und neue Sitze mittelt. Angezeigt wird die alte Knesset nicht, das Parlamentsfenster zeigt bis zur Wahl nur den Wahltermin. Im Ergebnis steht dann Gewinn und Verlust je Liste in Sitzen, Stimmen und Prozent gegen ihre Vergleichswerte (Tabelle unten), Kadima taucht nicht auf. Ab der zweiten Wahl vergleicht das Spiel mit den Sitzen der Liste in der alten Knesset und ihren Stimmen bei der letzten Wahl.

| Partei | Sitze Januar 2015 |
| --- | --- |
| Likud | 18 |
| Awoda | 16, mit Amir Peretz wie oben |
| Hatnua | 5 |
| Hadash | 4 |
| Ra'am | 3 (S) |
| Balad | 3 |
| Ta'al | 1 (S) |
| Yesh Atid | 19 |
| Kulanu | 0 |
| Jüdisches Heim | 10 (S) |
| Tkuma | 2 (S) |
| Shas | 11 |
| Yisrael Beiteinu | 13 |
| UTJ | 7 |
| Meretz | 6 |
| Otzma | 0 |
| Zehut | 0 |
| parteilos, früher Kadima | 2 |

| Teil | Regel |
| --- | --- |
| Kadima | fällt weg (kreativer Freiraum). Ihre 2 Sitze sind bis zur Wahl parteilos, ohne Monatsgeld |
| Geld | Monatsgeld bis zur Wahl nach diesen Sitzen, Ausgabengrenze und Startgeld ebenso (siehe Finanzfenster) |
| Wahlkampf | der Stichtag 14 Wochen vor der Wahl lag am 9. Dezember 2014, zum Start bleiben knapp 11 Wochen. In der ersten Woche bucht jede Partei Agentur und Aktionen wie sonst am Stichtag |
| Listen | die Listen von 2015 stehen fest wie in der Tabelle oben, das Ereignis Listen ist vorbei. Stimmteilungsabkommen kommen wie immer beim Ereignis 2 Wochen vor der Wahl. Zehut tritt 2015 nicht an, außer ein Spieler spielt es. Spielt ein Spieler Zehut oder eine eigene Partei, tritt sie allein an oder gar nicht |
| Regierung | die Übergangsregierung aus Likud, Yisrael Beiteinu und Jüdischem Heim mit 43 Sitzen regiert bis zur neuen Regierung nach der Wahl (siehe Startdaten Personen) |
| Gebäude und Mitglieder | wie unter Gebäude und Mitglieder. Die Startausstattung ist mit dem Stand nach der Wahl gerechnet, der Computer prüft sie ohnehin nach jeder Knessetwahl |
| Startbild | der Rechentest zur Wahl 2015 ist das erwartete Ergebnis der ersten Wahl. Geeicht ist er mit dem Wahlkampf aller Computerparteien und trifft die Sitze genau (Rechentest 8b) |

Vergleichswerte für die erste Wahl. Sitze nach der 19. Knesset bei der Auflösung, Stimmen und Prozent nach der Wahl 2013 (Zentraler Wahlausschuss), bei gemeinsamen Listen die Summe der Partner. Likud und Yisrael Beiteinu traten 2013 gemeinsam an, ihre Stimmen sind nach den Sitzen 20 zu 11 geteilt (S).

| Liste 2015 | Sitze | Stimmen | Prozent | aus |
| --- | --- | --- | --- | --- |
| Likud | 18 | 571.073 | 15,06 | Likud Beiteinu 2013 anteilig |
| Zionistische Union | 21 | 621.285 | 16,38 | Awoda und Hatnua |
| Vereinte Liste | 11 | 348.919 | 9,20 | Ra'am-Ta'al, Hadash und Balad |
| Yesh Atid | 19 | 543.458 | 14,33 | Yesh Atid |
| Kulanu | neu | neu | neu |  |
| Jüdisches Heim | 12 | 345.985 | 9,12 | Jüdisches Heim mit Tkuma |
| Shas | 11 | 331.868 | 8,75 | Shas |
| Yisrael Beiteinu | 13 | 314.090 | 8,28 | Likud Beiteinu 2013 anteilig |
| UTJ | 7 | 195.892 | 5,16 | UTJ |
| Meretz | 6 | 172.403 | 4,55 | Meretz |
| Yachad | 0 | 66.775 | 1,76 | Otzma LeYisrael 2013 |
| Zehut, nur als Spielerpartei | neu | neu | neu |  |
| eigene Partei des Spielers | neu | neu | neu |  |

### Positionen auf der Achse Sicherheit (Entwurf)

Werte von −100 (Verhandlungslösung) bis +100 (harte Linie), Stand 2015, geeicht wird im Rechentest.

| Partei | Wert | Begründung |
| --- | --- | --- |
| Balad | −95 | arabisch-nationalistisch, Ende der Besatzung ohne Abstriche |
| Hadash | −85 | Rückzug auf die Grenzen von 1967, zwei Staaten |
| Ta'al | −80 | wie Hadash, etwas pragmatischer |
| Ra'am | −75 | beim Konflikt klar auf palästinensischer Seite, aber der pragmatischste der vier |
| Meretz | −70 | zwei Staaten, Ende der Siedlungen, Verhandlungen zuerst |
| Hatnua | −40 | Livni führte 2013 und 2014 die Verhandlungen |
| Awoda | −30 | zwei Staaten und Trennung, aber mit Generälen und Sicherheitsprofil |
| Yesh Atid | +5 | Mitte, regionale Konferenz statt Rückzug, Jerusalem ungeteilt |
| Kulanu | +30 | Mitte-rechts, Sicherheit ist kein Schwerpunkt |
| UTJ | +30 | Sicherheit ist ihr kaum wichtig, sie geht mit dem rechten Lager |
| Shas | +40 | Ovadia Yosef erlaubte früher Gebietsabtretungen, um Leben zu retten, 2015 steht Shas aber klar rechts |
| Likud | +65 | Netanyahu sagte kurz vor der Wahl, unter ihm gebe es keinen palästinensischen Staat |
| Yisrael Beiteinu | +75 | harte Linie, Gebietstausch samt Bevölkerung (Lieberman-Plan) |
| Jüdisches Heim | +80 | Annexion von Gebiet C (Bennetts Plan) |
| Tkuma | +90 | Siedlerpartei, kein palästinensischer Staat |
| Zehut | +90 | Annexion von Judäa und Samaria |
| Otzma | +100 | kahanistisch |

| Punkt | Anmerkung |
| --- | --- |
| Awoda | −30 liegt außerhalb der Spanne der Säkularen Peripherie (0 bis +80), und Sicherheit ist dort Kernachse. Pragmatische Wähler der Peripherie bleiben erreichbar (Abstand 30, Schmerzgrenze 80), vor allem über Wirtschaft, Prinzipientreue und Kompromisslose verliert die Awoda. Für 2015 realistisch |
| arabische Parteien | auf dieser Achse eng beieinander, unterscheiden werden sie sich bei Religion und Staat (Ra'am), Wirtschaft (Hadash) und Nation (Balad) |
| Otzma | liegt mit +100 knapp außerhalb der Spanne der Traditionellen (bis +90). Gewollt, sie erreicht dort nur die Kompromisslosen am Rand |
| Drusen | ihre Spanne reicht jetzt bis +90 (siehe Spannen je Milieu), Yisrael Beiteinu bleibt damit als Partner für die Drusen möglich |

### Positionen auf der Achse Nation (Entwurf)

Werte von −100 (antizionistisch) bis +100 (jüdischer Nationalstaat), Stand 2015, geeicht wird im Rechentest.

| Partei | Wert | Begründung |
| --- | --- | --- |
| Balad | −70 | Erfinder der Formel „Staat aller Bürger“, dazu arabisch-nationalistisch |
| Ta'al | −55 | Staat aller Bürger, Tibi als bekanntester Vertreter |
| Hadash | −50 | Staat aller Bürger, aber jüdisch-arabische Partei mit jüdischen Abgeordneten |
| Ra'am | −40 | islamisch-konservativ und der pragmatischste Teil, am Rand der arabischen Spanne |
| Meretz | +10 | zionistische Linke mit starkem Schwerpunkt auf Gleichstellung |
| Awoda | +20 | jüdisch und demokratisch |
| Hatnua | +25 | Livni legte 2014 eine eigene Fassung des Nationalstaatsgesetzes mit Gleichheitsklausel vor |
| Yesh Atid | +35 | jüdischer Staat, aber mit Gleichheitsklausel |
| UTJ | +50 | auf dieser Achse auf der Seite des jüdischen Staates, die religiöse Distanz läuft über Religion und Staat |
| Kulanu | +50 | Mitte-rechts |
| Shas | +55 | wie UTJ, dazu näher an den Traditionellen |
| Likud | +65 | treibende Kraft hinter dem Nationalstaatsgesetz |
| Jüdisches Heim | +75 | jüdischer Charakter und Vorrang bei Land und Siedlung |
| Yisrael Beiteinu | +80 | „ohne Loyalität keine Staatsbürgerschaft“, arabische Orte sollen an einen palästinensischen Staat gehen |
| Tkuma | +85 | Siedlerpartei, Vorrang für Juden |
| Zehut | +85 | jüdische Identität und Souveränität |
| Otzma | +100 | kahanistisch |

| Punkt | Anmerkung |
| --- | --- |
| Kulanu | bewusst +50, damit sie in der Spanne ihrer beiden Zielmilieus liegt (Peripherie und Traditionelle, je +50 bis +100) |
| Yisrael Beiteinu und Drusen | mit +80 liegt Lieberman außerhalb der Spanne der Drusen (bis +60), und Nation ist bei ihnen Nebenachse. Als Zielmilieu fallen die Drusen damit von selbst weg, Wähler gewinnt die Partei dort über drusische Kandidaten. Die Obergrenze von +60 bleibt, denn „Vorrang für Juden“ ist auch für patriotische Drusen kein Ziel, wie der Protest gegen das Nationalstaatsgesetz 2018 gezeigt hat |
| Ra'am | steht 2015 bei −40 und kann sich über die Dynamik bewegen. 2021 hat Abbas den jüdischen Charakter des Staates öffentlich anerkannt |
| Awoda | liegt mit +20 außerhalb der Spanne der Peripherie (+50 bis +100), Nation ist dort aber nur Nebenachse mit weiter Schmerzgrenze und kostet wenig |

### Positionen auf der Achse Religion und Staat (Entwurf)

Werte von −100 (säkular) bis +100 (religiös), Stand 2015, geeicht wird im Rechentest.

| Partei | Wert | Begründung |
| --- | --- | --- |
| Meretz | −85 | Trennung von Religion und Staat, Zivilehe, Rechte für Homosexuelle |
| Yisrael Beiteinu | −70 | Zivilehe, Reform der Konversion, Verkehr am Schabbat, Wehrdienst für Ultraorthodoxe |
| Hatnua | −65 | Livni trieb die Ehe für alle über ein Gesetz zur Zivilehe seit 2013 voran |
| Yesh Atid | −65 | „gleiche Last“, Wehrdienst und Kernlehrplan für Ultraorthodoxe, Gesetzentwürfe zur Zivilehe |
| Awoda | −60 | Programm 2015 mit Zivilehe auch für gleichgeschlechtliche Paare und Anerkennung nichtorthodoxer Strömungen |
| Hadash | −55 | säkular, kommunistische Wurzeln, für Zivilehe und Rechte für Homosexuelle |
| Zehut | −40 | Trennung von Religion und Staat, das Oberrabbinat soll den Großteil seiner Macht verlieren, aber bleiben. Die jüdische Identität zählt bei Nation (+85) |
| Balad | −35 | säkular-nationalistisch, gesellschaftlich konservativer als Hadash |
| Ta'al | −20 | säkular, aber nah an traditionellen Wählern |
| Kulanu | −10 | Status quo, für Kahlon kein Thema |
| Likud | +20 | Status quo erhalten, Tradition im öffentlichen Raum, regiert mit den Ultraorthodoxen |
| Ra'am | +50 | islamisch-konservativ, gegen Rechte für Homosexuelle, für religiöse Gerichte im Familienrecht |
| Jüdisches Heim | +55 | religiöser Zionismus, Oberrabbinat stärken, dazu der liberalere Flügel um Bennett und Shaked |
| Otzma | +65 | seit der Trennung von Yachad +55, mehr Religion im Staat. Yishais ultraorthodoxe Wähler gehören jetzt zu Yachad (Religion +80) |
| Shas | +70 | ultraorthodox, Religionsrecht im Familienrecht, der Rabbinerrat entscheidet. Offener für traditionelle Wähler als UTJ, deshalb im Rechentest von +80 auf +70 |
| Tkuma | +75 | strenger als das Jüdische Heim |
| UTJ | +95 | Tora über Knessetgesetzen, ließ jahrzehntelang keine Minister zu |

| Punkt | Anmerkung |
| --- | --- |
| Yisrael Beiteinu und UTJ | 165 Punkte auseinander, und für beide ist die Achse Kernachse. Die Feindschaft und der Bruch 2019 am Wehrdienst ergeben sich damit von selbst |
| Ra'am und Hadash | 105 Punkte auseinander. Hier trennt sich die Vereinte Liste, das passt zum Bruch 2021, bei dem auch der Streit um Rechte für Homosexuelle eine Rolle spielte |
| Shas | liegt mit +70 außerhalb der Spanne der Traditionellen (−10 bis +40). Für sie ist die Achse Nebenachse, Shas bleibt aber für alle Anteile innerhalb der Schmerzgrenze. Sie wählen Shas über Herkunft und Bindung |
| Likud | liegt mit +20 genau auf der Stufe „Status quo erhalten“ und außerhalb der Spanne der Peripherie (−60 bis −10). Für die Peripherie ist das Nebenachse, wegen der Bündelregel stehen ihre Kompromisslosen aber am traditionelleren Ende, so bleibt der Likud für alle Anteile innerhalb der Schmerzgrenze |
| Awoda | genau am Rand der Spanne der Peripherie (−60) |

### Positionen auf der Achse Wirtschaft (Entwurf)

Werte von −100 (Sozialstaat) bis +100 (freier Markt), Stand 2015, geeicht wird im Rechentest.

| Partei | Wert | Begründung |
| --- | --- | --- |
| Hadash | −80 | kommunistische Wurzeln, starke Gewerkschaften |
| Meretz | −55 | sozialdemokratisch, starker Sozialstaat |
| Shas | −55 | Partei der Armen, Wahlkampf 2015 für die „Unsichtbaren“, Kindergeld |
| Balad | −55 | links, gleiche Budgets für arabische Gemeinden |
| Ta'al | −50 | wie Balad, Schwerpunkt auf Geld für arabische Gemeinden |
| Ra'am | −45 | Förderprogramme für arabische Gemeinden und Beduinendörfer, sonst wenig festgelegt |
| UTJ | −40 | Kindergeld und Geld für Jeschiwot, sonst kaum festgelegt |
| Awoda | −40 | Lebenshaltungskosten und Wohnungen, Trajtenberg als Kandidat für das Finanzministerium |
| Otzma | −20 | seit der Trennung von Yachad +10, Yishais soziales Profil gehört jetzt zu Yachad (Wirtschaft −40) |
| Kulanu | −15 | Lebenshaltungskosten und Wettbewerb gegen Monopole, Kahlon hatte als Minister den Mobilfunkmarkt geöffnet |
| Hatnua | −15 | Mitte |
| Tkuma | +10 | Geld für Siedlungen, sonst kein Schwerpunkt |
| Yesh Atid | +20 | Mittelschicht, Lapid sparte als Finanzminister 2013 |
| Yisrael Beiteinu | +25 | eher marktliberal, aber Renten für Einwanderer |
| Likud | +30 | Netanyahu marktliberal, die Partei mit sozialem Flügel |
| Jüdisches Heim | +40 | Bennett als Hightech-Unternehmer, marktliberal |
| Zehut | +95 | Minimalstaat |

| Punkt | Anmerkung |
| --- | --- |
| Likud | Peripherie und Traditionelle wollen eher Sozialstaat (Mitte ihrer Spannen bei 0). Auf Netanyahus echtem Kurs (etwa +55) läge der Likud weit von ihnen weg. Dass Arbeiter aus der Peripherie eine marktliberale Partei wählen, ist das bekannte Rätsel der israelischen Wahlforschung, die Antwort ist Identität vor Wirtschaft. Deshalb +30 als Mischung aus Chef und Partei. Der Rechentest bestätigt die Antwort, bei Peripherie und Traditionellen ist die Wirtschaft jetzt nur Randachse |
| Shas und UTJ | beide links, Shas über die Armen, UTJ über Kindergeld und Jeschiwot, passend zu den Kerninteressen |
| Jüdisches Heim | liegt mit +40 außerhalb der Spanne der Traditionellen (bis +20), gewinnt sie also eher über Religion und Nation |
| Zehut | passt nur bei Sicherheit und Nation zu den Nationalreligiösen. Bei Religion und Staat (Nebenachse) und bei der Wirtschaft liegt sie außerhalb ihrer Spannen. Sie hat damit kein natürliches Zuhause, lebt von der Streuung und scheitert leicht an der Hürde, wie im April 2019 mit 2,7 % |

### Positionen auf der Achse Freiheit und Ordnung (Entwurf)

Werte von −100 (liberal) bis +100 (Ordnung), Stand 2015, geeicht wird im Rechentest.

| Partei | Wert | Begründung |
| --- | --- | --- |
| Balad | −85 | Bürgerrechte und Minderheitenschutz, mehrfach von der Wahl ausgeschlossen und vom Höchstgericht wieder zugelassen |
| Meretz | −80 | Bürgerrechte, Schutz von Presse und Organisationen |
| Hadash | −80 | gegen Notstandsrecht und Verwaltungshaft |
| Ta'al | −75 | wie Hadash |
| Hatnua | −65 | Livni stoppte als Justizministerin Gesetze gegen das Höchstgericht |
| Awoda | −50 | für unabhängige Justiz, in Sicherheitsfragen weniger streng |
| Zehut | −50 | Freiheit des Einzelnen, gegen Überwachung, für Cannabis, will aber das Höchstgericht schwächen |
| Ra'am | −40 | Rechte der arabischen Bürger, sonst konservativ |
| Yesh Atid | −30 | Rechtsstaat, trug aber das Regierbarkeitsgesetz 2014 mit |
| Kulanu | −20 | Kahlon sicherte sich im Koalitionsvertrag 2015 ein Veto gegen Gesetze, die das Höchstgericht schwächen |
| UTJ | +35 | gegen das Höchstgericht wegen Wehrdienst und Jeschiwa-Geld, sonst ohne Profil |
| Likud | +40 | Druck auf Organisationen und Medien (NGO-Gesetz 2016, Streit um den öffentlichen Rundfunk), daneben der liberale Flügel um Begin |
| Shas | +45 | gegen das Höchstgericht, für mehr Macht der Rabbinatsgerichte |
| Jüdisches Heim | +55 | Shaked als Justizministerin, Richterwahl und Überstimmung des Höchstgerichts |
| Yisrael Beiteinu | +60 | Todesstrafe für Terroristen, treibende Kraft hinter dem Regierbarkeitsgesetz 2014 |
| Tkuma | +65 | wie Jüdisches Heim, radikaler |
| Otzma | +85 | Abschiebung und Todesstrafe, an der Grenze zum Autoritären |

| Punkt | Anmerkung |
| --- | --- |
| Shas und UTJ | gegen das Höchstgericht, aber nicht für mehr Staat, denn Polizei und Behörden in ihren Vierteln lehnen sie ab. Deshalb nur mittlere Werte, für die Ultraorthodoxen ist die Achse ohnehin Rand |
| Zehut | verbindet beide Seiten der Achse, liberal gegenüber dem Bürger und gegen die Macht des Höchstgerichts. Mit −50 im Schnitt trennt die Achse sie klar vom Jüdischen Heim |
| Kulanu | liegt mit −20 außerhalb der Spanne der Traditionellen (ab 0). Dort ist die Achse aber Rand und kostet kaum etwas |
| Säkulares Zentrum | hier ist die Achse Neben. Der Likud bleibt für die Pragmatischen wählbar (Abstand 60, Grenze 90), für die Prinzipientreuen nicht (Abstand 95, Grenze 70) |
| Arabische Parteien | alle deutlich liberal, weil Notstandsrecht und Verwaltungshaft vor allem arabische Bürger treffen. Die Kriminalität in arabischen Städten kann später über Ereignisse Richtung Ordnung ziehen, wie bei Ra'am 2021 |

### Stufen der Achsen je Partei (Entwurf)

Jede Partei hat je Achse eine Stufe, Kernachse, Nebenachse oder Randachse. Die Stufen stehen direkt in den Daten und werden nicht aus den Milieus abgeleitet. Parteien setzen auf die Themen, die sie „besitzen“, und das sind nicht immer die Kernachsen ihrer Wähler (Issue Ownership). Für die Peripherie ist Wirtschaft Kernachse, der Likud setzt trotzdem auf Sicherheit und Nation. Neue Parteien bekommen als Kernachse die Achse, an der sie sich abgespalten haben, sonst die am stärksten gewichtete Achse ihrer Zielmilieus. Von den übrigen Achsen wird die Randachse, auf der ihre Position am nächsten an der Mitte liegt, alle anderen werden Nebenachsen. Die Stufen bleiben im ganzen Spiel fest, bei der Partei des Spielers ab der Gründung. Für die Partei des Spielers siehe Gründung und Position einer Partei.

| Stufe | Verhandlungen | Beziehungswert |
| --- | --- | --- |
| Kernachse (1 bis 2 je Partei) | Zugeständnisse sind sehr teuer, hier scheitern Verhandlungen am ehesten. Programmparteien und überzeugte Chefs zählen Zugeständnisse hier mehrfach und geben fast nie nach | zählt dreifach |
| Nebenachse | Zugeständnis nur gegen Ausgleich (Ressort, Kerninteresse) | zählt doppelt |
| Randachse | Tauschware, die Partei gibt fast umsonst nach | zählt einfach |

Die Wunschressorts werden aus den Kernachsen abgeleitet. Im Wahlkampf wirken die Stufen nicht, er bleibt bei der Wahl von Region und Milieu. Für ihre Kernwähler punktet eine Partei über die Gesetze, die sie einbringt (siehe Zwei Ebenen).

| Partei | Kern | Neben | Rand | Anmerkung |
| --- | --- | --- | --- | --- |
| Likud | Sicherheit, Nation | Wirtschaft, Freiheit | Religion | überlässt Religion in jeder Koalition den Ultraorthodoxen |
| Awoda | Wirtschaft, Sicherheit | Religion, Freiheit, Nation | keine | Lebenshaltungskosten und Trennung von den Palästinensern |
| Hatnua | Sicherheit, Freiheit | Religion, Nation | Wirtschaft | Verhandlungen und Justiz, Livni hat kein Wirtschaftsprofil |
| Hadash | Nation, Wirtschaft | Sicherheit, Religion, Freiheit | keine | Gleichstellung und Sozialstaat |
| Ra'am | Religion | Sicherheit, Nation | Wirtschaft, Freiheit | zählt vor allem über Kerninteressen, 2021 mit Bennett in der Regierung |
| Balad | Nation | Sicherheit, Wirtschaft, Freiheit | Religion | Staat aller Bürger, säkular, aber Religion ist kein Thema |
| Ta'al | Nation | Sicherheit, Wirtschaft | Religion, Freiheit | ganz auf Tibi und Gleichstellung zugeschnitten |
| Yesh Atid | Religion, Wirtschaft | Sicherheit, Freiheit, Nation | keine | „gleiche Last“ und Mittelschicht |
| Kulanu | Wirtschaft | Sicherheit, Nation, Freiheit | Religion | nur Lebenshaltungskosten, Kahlon schützte das Höchstgericht, Religion war ihm gleich |
| Jüdisches Heim | Sicherheit, Nation | Religion, Freiheit | Wirtschaft | Annexion und jüdische Identität |
| Tkuma | Sicherheit, Religion | Nation | Wirtschaft, Freiheit | Siedlungen und religiöser Zionismus |
| Shas | Religion, Wirtschaft | Sicherheit, Nation | Freiheit | Religion und die Armen |
| Yisrael Beiteinu | Religion, Sicherheit | Nation, Freiheit | Wirtschaft | Zivilehe und harte Linie, Renten für Einwanderer laufen über Kerninteressen |
| UTJ | Religion | Wirtschaft | Sicherheit, Nation, Freiheit | der klassische Fall, Sicherheit für Religion getauscht |
| Meretz | Sicherheit, Freiheit | Wirtschaft, Religion, Nation | keine | Frieden und Bürgerrechte |
| Otzma | Nation, Sicherheit | Religion, Freiheit | Wirtschaft | kahanistisch |
| Zehut | Wirtschaft, Freiheit | Sicherheit, Nation | Religion | Minimalstaat und Freiheit des Einzelnen, Trennung von Religion und Staat |

### Was je Szenario in den Daten steht

| Punkt | Beispiel |
| --- | --- |
| Sperrklausel | Startwert des Gesetzes, 1,5 % in 2003, 3,25 % in 2015 |
| Stimmteilungsabkommen der Startwahl | nur für den Rechentest, damit die Restsitze stimmen. 2015 Likud mit Jüdischem Heim, Yisrael Beiteinu mit Kulanu, Zionistische Union mit Meretz, Shas mit UTJ. Ohne Abkommen blieben die Vereinte Liste und Yesh Atid. Nach der Regel wäre Yisrael Beiteinu mit Kulanu unwahrscheinlich, das Abkommen beruhte eher darauf, dass Lieberman und Kahlon beide frühere Likud-Minister waren. Weil es nur um Restsitze geht, bleibt das ohne Ausnahme |
| Verfügbare Werbemittel | z. B. Internet erst ab einem bestimmten Jahr |
| Währung | Neuer Schekel für beide Szenarien |
| Gesetze auf der Agenda | manche Themen kommen erst später auf |
| Milieus und ihre Anteile | je Region und Startjahr |
| Parteien, Politiker, Sitze | fiktive Startdaten |
| Historische Ereignisse | Liste je Szenario |

### Historische Ereignisse

Neben den zufälligen Ereignissen gibt es je Szenario eine Liste äußerer Ereignisse mit festem Termin oder Zeitfenster. Innenpolitische Geschichte (Wahlen, Spaltungen, Koalitionen) ist nicht vorgegeben, sie entsteht im Spiel.

| Feld | Inhalt |
| --- | --- |
| Termin | festes Datum oder Zeitfenster |
| Bedingung | optional, z. B. nur wenn kein Abkommen besteht |
| Wirkung | Wichtigkeit und Stimmung auf den Achsen, Wirtschaft, Zufriedenheit der Lebenslagen |
| Entscheidung | optional eine Frage an die Regierung, z. B. Einsatz oder Zurückhaltung nach einem Angriff (siehe Verteidigung) |
| Modus | in den Optionen wählbar zwischen historisch (fester Termin), locker (Zeitfenster) und aus. Die Wahl in den USA behält immer ihren Termin, der Modus entscheidet nur, ob bis 2024 der echte Sieger gewinnt, ab 2028 gilt überall der Zufall (siehe Regierung in Washington) |

Die Liste für das Szenario 2015 steht unten unter Liste 2015 bis 2026 (Schritt 9 Ereignisse Prüfliste v1).

Beispiele 2003 sind der Irakkrieg 2003, der Libanonkrieg 2006, der Wahlsieg der Hamas in den palästinensischen Gebieten 2006 und ihre Machtübernahme in Gaza 2007, die Finanzkrise 2008, der Gaza-Krieg 2008/09 und die Sozialproteste 2011.

Sehr schwere Ereignisse werden nüchtern dargestellt, als Meldung mit Wirkung und ohne Punkte für irgendwen.

#### Klassen

Viele echte Ereignisse hingen an Entscheidungen Israels. Würden sie fest kommen, überschrieben sie den Spieler. Deshalb hat jedes Ereignis eine Klasse.

| Klasse | Bedeutung | im Modus historisch |
| --- | --- | --- |
| fest | hängt nicht an Israel | kommt immer zum Termin |
| mit Bedingung | hing an einer Lage, die im Spiel anders sein kann | kommt nur, wenn die Bedingung erfüllt ist |
| Entscheidung Israels | im Spiel Sache des Spielers oder des Computers | kein Ereignis, nur Vergleich im Verlaufstest (Schritt 11) |

Im Modus locker kommen feste Ereignisse und solche mit Bedingung in einem Zeitfenster um den echten Termin, die Bedingung gilt dort genauso.

#### Liste 2015 bis 2026

Stärken wie bei den roten Linien, 1 bewegt einen Wert um 5 Punkte, 2 um 15, 3 um 30 (S).

| Datum | Ereignis | Klasse | Wirkung im Spiel |
| --- | --- | --- | --- |
| 14.07.2015 | Atomabkommen mit dem Iran | fest | das Aufrüsten des Irans steht bis Oktober 2025 still, Hamas und Hisbollah rüsten 25 % schneller auf, solange es besteht. Schaltet das Gesetz Haltung zum Atomabkommen frei |
| 30.09.2015 | Russland greift in Syrien ein | fest | Russland entscheidet ab jetzt über die Kosten eines Einsatzes in Syrien, Syrien bleibt im Bürgerkrieg |
| ab 10.2015 | Welle von Messer- und Autoangriffen | Bedingung Bedrohung J&S ab 30 | Reiz +25 auf die Bedrohung J&S, das ergibt 24 Tote bis Dezember wie echt, Thema Todesstrafe für Terroristen |
| 11.11.2015 | EU kennzeichnet Siedlungswaren | Bedingung kein Baustopp in J&S | EU −1 |
| 16.01.2016 | Sanktionen gegen den Iran fallen | Bedingung Atomabkommen besteht | steckt im schnelleren Aufrüsten von Hamas und Hisbollah, kein eigener Reiz |
| 08.11.2016 | Wahl in den USA | fest | Regierung in Washington |
| 23.12.2016 | Resolution 2334 im Sicherheitsrat | Bedingung demokratische Regierung in Washington, keine Friedensverhandlungen | EU −1, Thema Siedlungen |
| 07.2017 | Krise um Metalldetektoren am Tempelberg nach dem Anschlag vom 14.07. | Bedingung Bedrohung J&S ab 30 | Anschlag der Stärke 20 in J&S, Ägypten und Jordanien −1, Entscheidung abbauen oder halten |
| 06.12.2017 | USA erkennen Jerusalem als Hauptstadt an | Bedingung republikanische Regierung | USA +1, Bedrohung J&S +1, Autonomiebehörde −1 |
| ab 30.03.2018 | Marsch der Rückkehr an der Grenze zu Gaza | Bedingung Abriegelung besteht | Reiz +15 auf die Hamas, die Runden kommen aus den Zwischenfällen |
| 08.05.2018 | USA steigen aus dem Atomabkommen aus | Bedingung republikanische Regierung | kein eigenes Ereignis, der Ausstieg kommt in allen Modi über die Zufallsregel unter Zwischenfälle. Danach läuft das Aufrüsten des Irans wieder, das schnellere Aufrüsten von Hamas und Hisbollah endet, das Gesetz Haltung zum Atomabkommen öffnet sich neu |
| 14.05.2018 | US-Botschaft zieht nach Jerusalem | Bedingung republikanische Regierung | wie 2017, am selben Tag Zwischenfälle der Hamas |
| 17.09.2018 | Russisches Flugzeug über Syrien abgeschossen | Bedingung Einsätze in Syrien laufen | Russland −2 |
| 25.03.2019 | USA erkennen den Golan als israelisch an | Bedingung republikanische Regierung | USA +1 |
| 03.01.2020 | USA töten Soleimani | Bedingung republikanische Regierung | Bedrohung durch den Iran +1 |
| 28.01.2020 | Friedensplan der USA | Bedingung republikanische Regierung | Ereignis Friedensinitiative (Schritt 9c) zum festen Termin, Thema Annexion |
| ab 02.2020 | Corona | fest | Weltwirtschaft Krise, Wichtigkeit der Wirtschaft steigt |
| 08.2020 | Annäherung der Golfstaaten (Abraham-Abkommen) | Bedingung keine Annexion | Golfstaaten +2, das Abkommen selbst kommt über den Kipppunkt über 60 |
| 03.11.2020 | Wahl in den USA | fest | Regierung in Washington |
| 24.02.2022 | Russland greift die Ukraine an | fest | große Einwanderungswelle aus Russland und der Ukraine (Schritt 9c), Weltwirtschaft Talfahrt |
| 2022 | Inflation weltweit | fest | Inflation +4 Punkte, Halbierung in einem Jahr, die Zentralbank reagiert über den Leitzins |
| 03 bis 05.2022 | Anschlagswelle | Bedingung Bedrohung J&S ab 30 | Reiz +20 auf die Bedrohung J&S, das ergibt etwa 20 Tote in drei Monaten, echt um 19 |
| 10.03.2023 | Saudi-Arabien und Iran nähern sich an | fest | Golfstaaten −1 |
| 07.10.2023 | Überfall der Hamas | Bedingung siehe unten | großer Anschlag der Hamas mit Stärke 100 und Entführung |
| 08.10.2023 | Hisbollah eröffnet eine zweite Front | Bedingung der Überfall kam, Bedrohung durch die Hisbollah ab 50 | Beschussrunde der Hisbollah ohne die Grenze von 4 Wochen. Sie endet erst, wenn Israel die Hisbollah angreift oder der große Einsatz in Gaza endet |
| ab 11.2023 | Huthis greifen Israel und Schiffe an | Bedingung der Überfall kam | kein eigenes Ereignis, die Regel unter Zwischenfälle bringt die Huthis während eines großen Einsatzes in Gaza |
| 26.01.2024 | Gerichtshof in Den Haag ordnet Maßnahmen an | Bedingung großer Einsatz in Gaza läuft | EU −1 |
| 28.05.2024 | Spanien, Irland und Norwegen erkennen Palästina an | Bedingung großer Einsatz in Gaza läuft | EU −1 |
| 19.07.2024 | Gutachten des Gerichtshofs zur Besatzung | fest | EU −1 |
| 05.11.2024 | Wahl in den USA | fest | Regierung in Washington |
| 21.11.2024 | Haftbefehle des Strafgerichtshofs gegen Ministerpräsident und Verteidigungsminister | Bedingung großer Einsatz oder Kontrolle in Gaza | EU −1 |
| 08.12.2024 | Sturz Assads | fest | Syrien verlässt den Bürgerkrieg (siehe Syrien unter Zustandsdaten 2015) |
| 02.04.2025 | Zölle der USA | fest | Weltwirtschaft Talfahrt |
| 07.2025 | Kämpfe in Sweida | fest | Thema Schutz der Drusen, Entscheidung Eingreifen |
| 09.2025 | Frankreich, Großbritannien, Kanada und Australien erkennen Palästina an | Bedingung großer Einsatz in Gaza läuft | EU −1 |
| 29.09.2025 | Plan der USA für Gaza | Bedingung Krieg in Gaza läuft | Ereignis Friedensinitiative (Schritt 9c) zum festen Termin |

Entscheidungen Israels ohne Ereignis sind unter anderem der Gaza-Krieg im Mai 2021 (Auslöser waren Tempelberg und Ostjerusalem, also rote Linien), die Kriege gegen den Iran ab dem 13.06.2025 und dem 28.02.2026 (die Hilfe der USA regelt der Militäreinsatz), der Wiedereintritt der Hisbollah am 02.03.2026 als Folge davon, die Todesstrafe im März 2026 und die Knessetwahl am 27.10.2026.

Der 7. Oktober kommt im Modus historisch, wenn die Bedrohung durch die Hamas mindestens 55 beträgt und die Aufklärung unter 75 liegt (S). Sonst verschiebt er sich um je 6 Monate, bis beides passt, und entfällt nach 2 Jahren. Im Modus locker gilt dieselbe Bedingung mit dem Zeitfenster 2022 bis 2025. So bleibt der Schock im Spiel, aber eine Regierung, die die Hamas klein hält, wird nicht bestraft.

---

<!-- Seite Wahlsystem -->
# Wahlsystem

## Knesset-Wahlsystem

Die Knesset-Wahl wird auf das israelische System umgestellt, mit Stimmteilungsabkommen, gemeinsamen Listen und Regierungsbildung über den Präsidenten.

| Regel | Umsetzung im Mod | Aufwand |
| --- | --- | --- |
| 120 Sitze, ein landesweiter Wahlkreis, Wahlperiode 4 Jahre | Daten | klein |
| Titel des Regierungschefs | Ministerpräsident | Daten |
| Sperrklausel 3,25 % | Gesetz mit festen Stufen und Startwert je Szenario (siehe Gesetzesliste) | klein |
| Sitzverteilung nach Bader-Ofer | Sitzberechnung im Parlamentsteil ersetzen | klein |
| Stimmteilungsabkommen | zwei Listen zählen bei den Restsitzen als eine, ein gewonnener Sitz wird intern wieder nach Bader-Ofer verteilt. Gilt nur, wenn beide die Hürde allein schaffen. Abschluss beim Ereignis Stimmteilungsabkommen 2 Wochen vor der Wahl (siehe Ablauf vor jeder Wahl), Computerparteien entscheiden selbst | mittel |
| Gemeinsame Listen | neue Ebene „Liste“ mit mehreren Parteien, Sitzaufteilung nach vereinbarter Reihenfolge (siehe Listenschlüssel), nach der Wahl Trennung in Fraktionen möglich | groß |
| Regierungsbildung | Präsident beauftragt nach Konsultationen einen Kandidaten, 28 Tage plus bis zu 14 Tage Verlängerung, dann ein zweiter Kandidat mit 28 Tagen, danach kann eine Knesset-Mehrheit jemanden für 14 Tage vorschlagen, sonst Neuwahl. Im Spiel als Verhandlungsversuche alle 2 Wochen (siehe Ablauf der Regierungsbildung) | mittel |

Quellen zu den Regeln siehe Tab Quellen.

### Ablauf vor jeder Wahl

Listen und Abkommen werden nicht laufend verhandelt, sondern bei zwei festen Ereignissen mit eigenem Bildschirm. Das gilt für die Knesset und für jede Kommunalwahl.

| Zeitpunkt | Ereignis |
| --- | --- |
| 16 Wochen vor der Wahl | Ereignis Listen. Alle Angebote zu gemeinsamen Listen werden dort verhandelt, danach stehen die Listen fest. Jede Partei entscheidet dort auch, ob sie überhaupt antritt (siehe Antreten oder verzichten). Es ersetzt die Anmeldung zur Wahl aus dem Original, bei der Computerparteien automatisch antreten |
| 14 Wochen vorher | Stichtag, der Wahlkampf beginnt. Erst ab hier gibt es Werbung und Agentur, die Ausgabengrenze richtet sich nach den Sitzen an diesem Tag, und der Vorschuss wird gezahlt. Der Computer plant ab hier nach seinem Plan. In Israel ist der Stichtag der 101. Tag vor der Wahl, also gut 14 Wochen |
| 2 Wochen vor der Wahl | Ereignis Stimmteilungsabkommen, nach den letzten Umfragen. Bei der Knesset ist die echte Frist 11 Tage vor dem Wahltag |
| vorgezogene Knessetwahl | die Wahl ist 18 Wochen nach der Auflösung. Die reguläre Knessetwahl ist 4 Jahre nach der letzten Wahl (S, Entscheidung vom 1. Dezember 2026), danach läuft alles wie vor einer regulären Wahl, also das Ereignis Listen nach 2 Wochen und der Stichtag nach 4 Wochen. In Israel lagen bei den vorgezogenen Wahlen seit 2019 zwischen 12 und 18 Wochen dazwischen. Kommunalwahlen haben feste Termine und werden nie vorgezogen |
| zwei Wahlen kurz nacheinander | ein gemeinsamer Bildschirm für beide |

Antreten oder verzichten. Im Original wird jede Computerpartei 26 Wochen vor einer Wahl automatisch angemeldet. Im Mod entscheidet sie beim Ereignis Listen selbst. Verzichten gibt es kommunal frei, national nur gegen eine Zusage.

| Wahl | Möglichkeiten beim Ereignis Listen | Begründung |
| --- | --- | --- |
| Knesset | allein antreten oder gemeinsame Liste, auch als kleiner Partner mit gesichertem Platz. Hat eine Partei eine echte Chance an der Hürde und findet keinen Partner, tritt sie allein an und riskiert das Scheitern. Liegt eine Computerpartei dagegen klar unter der Hürde (Chance zu scheitern ab 80 %, S) und hat nach den 3 Runden weder Liste noch Anschluss, Fusion oder Verzicht gegen Zusage, löst sie sich auf, statt anzutreten (siehe Dynamisches Parteiensystem). Liegt eine Partei klar unter der Hürde und macht ihr ein Partner aus dem eigenen Lager beim Ereignis Listen ein Angebot (Ministeramt, sichere Plätze für ihre Gruppen auf der Liste des Partners bei der nächsten Wahl, ein Gesetz), darf sie verzichten und besteht weiter. Bricht der Partner die Zusage, merkt sie sich das (Gedächtnis) | national ist ein Verzicht im Kern eine Auflösung. Wer klar unter der Hürde liegt und keinen Partner findet, gibt auf wie Hatnua 2019, Kadima 2015 und Telem 2021. Mit echter Chance gehört das Scheitern an der Hürde dagegen dazu (Yachad 2015 mit 2,97 %, die Neue Rechte im April 2019 mit 3,22 %), weil diese Stimmen verloren gehen und den anderen nützen. Otzma im September 2019 und das Jüdische Heim 2022 traten auch klar darunter an, das bleibt Ausnahme. Vorbild für den Verzicht gegen Zusage ist Zehut im September 2019, die Partei verzichtete gegen die Zusage eines Ministeramts in einer Likud-Regierung |
| Kommunal | antreten, lokales Bündnis oder verzichten, je Bezirk. Der Computer verzichtet, wenn er keine Aussicht auf einen Sitz hat (75 % einer Sitzquote) und keinen Bürgermeisterkandidaten mit Chance. Dann unterstützt er den Kandidaten seines Lagers und spart das Geld | die nationalen Parteien treten längst nicht überall an. Ra'am stellt in Bnei Brak keine Liste auf, und die ultraorthodoxen Parteien keine in Nazareth. So braucht es dort auch keine absurden Kandidaten aus der Stadt |

| Folge eines kommunalen Verzichts | Regel |
| --- | --- |
| Wähler | wählen unter den antretenden Parteien nach dem Wählermodell. Wer keine Partei innerhalb seiner Schmerzgrenze findet, bleibt zu Hause |
| Bindung | bleibt unberührt, sie wird je Gruppe landesweit geführt |
| Geld | wer nicht antritt, gibt nichts aus, bekommt aber auch kein Geld für den Wahlkampf |

### Listenschlüssel

Abgeordnete werden nicht einzeln simuliert. Eine Liste ist eine Reihenfolge von Plätzen, und jeder Platz gehört einer Partei (bei gemeinsamen Listen) und einem Flügel (Ausbaustufe). Holt die Liste N Sitze, bekommt jeder die Plätze unter den ersten N. Alle Plätze sind namenlose Abgeordnete ihres Flügels, Politiker stehen nicht auf der Liste.

Gemeinsame Listen verteilen ihre Plätze nach einer von drei Regeln, die Teil der Listenverhandlung ist.

| Regel | Typisch für |
| --- | --- |
| Nach Stärke (Standard), Plätze im Verhältnis zur erwarteten Stärke beim Abschluss, umgerechnet nach Bader-Ofer | die meisten Listen, auch für Computerparteien |
| Fester Schlüssel | etwa gleich starke Partner |
| Gesicherte Plätze für den kleinen Partner (z. B. jeden fünften) | große Partei mit kleinem Partner |

Innerhalb einer Partei setzt der Parteichef die Liste. Normalerweise verteilt er sie proportional nach Flügeln, damit niemand sauer ist. Weicht er ab, bekommen die Gruppen Groll wie bei jeder Entscheidung gegen sie (siehe Flügel und Listenaufstellung, Ausbaustufe). Eine eigene Regel für Vorwahlen gibt es nicht.

Wie viel ein Zugeständnis kostet, ergibt sich aus den Gruppen selbst. In einer Partei aus einem einzigen Milieu trifft es selten eine Gruppe auf einer Kernachse, im Likud mit Mitgliedern aus fünf Milieus fast immer eine, er ist eine große innerparteiliche Koalition. In Parteien mit einem religiösen Rat zählt der Groll der Gruppen gegen die eigene Partei halb, weil die Rabbiner entscheiden (S, siehe Chef).

Wie der Chef die Liste setzt, hängt an seinem Führungsstil. Der folgt aus seinem Typ (siehe Politiker) und wirkt auch bei gemeinsamen Listen, Koalitionen und der Verteilung der Ressorts.

| Führungsstil | Typ des Chefs | Liste | Folge |
| --- | --- | --- | --- |
| ausgleichend | Loyalist, Überzeugter, Strippenzieher | proportional nach Flügeln | niemand ist sauer |
| Gefolgsleute zuerst | Karrierist, Volkstribun | eigener Flügel bekommt mehr Plätze | eigener Flügel loyal, die anderen verärgert |
| hart | Egoist | Rivalen bekommen schlechte Plätze | eigene Macht sicher, hohes Risiko einer Abspaltung |

Einen eigenen Stil für Quereinsteiger gibt es nicht. Bekannte Neue kommen über die Anwerbung in die Partei, und neue Parteien bestehen ohnehin fast nur aus ihnen.

Nach der Wahl wird verglichen, wie viele Wähler der Liste zu jeder Partei oder jedem Flügel gehören und wie viele Sitze sie bekommen haben. Einen eigenen Ärger darüber gibt es nicht. Ob eine gemeinsame Liste hält, entscheidet die Verhandlung vor der nächsten Wahl, dort zählt jeder Platz unter dem eigenen Anteil nach der aktuellen Umfrage −5. Wer zu kurz käme, verhandelt härter oder tritt allein an, wie Ta'al im Januar 2019 nach gescheiterten Versuchen, mehr Plätze zu bekommen. Eine Abspaltung nimmt die Sitze ihrer Gruppen mit (siehe Abspaltung).

## Kommunalwahlen und Regionen

Statt Landtagswahlen gibt es Kommunalwahlen, mit direkt gewähltem Bürgermeister, der danach selbst die Koalition im Stadtrat bildet.

| Punkt | Entscheidung |
| --- | --- |
| Regionen | Städte statt Bundesländer, Parlament heißt Stadtrat, Regierungschef heißt Bürgermeister (Aufbau siehe Landesaufbau) |
| Zwei Stimmen | eine für den Bürgermeister, eine für eine Stadtratsliste |
| Bürgermeisterwahl | gewählt ist, wer mindestens 40 % hat, sonst Stichwahl der beiden Besten 2 Wochen später. Die Wahl ist eine Wahl zwischen Personen und noch personenlastiger als die Wahl zum Rat. Der Nutzen eines Kandidaten für eine Wählergruppe ist ln(Anteil seiner Partei in der Gruppe) plus 2 mal Kandidatenwert wie bei der Knessetwahl (Beliebtheit und Bekanntheit, nach Anteil gewichtet), dazu ein Amtsbonus von 0,5. Antreten der Amtsinhaber und je ein Kandidat jeder Partei mit mindestens 10 % im Rat, Herausforderer vor Ort mit Bekanntheit 40 und Beliebtheit 50 (alles S, Entscheidung vom 1. Dezember 2026). Die Stichwahl läuft mit 0,88 der Beteiligung der ersten Runde (siehe Knappheit bei Wahlbeteiligung und Mobilisierung). Die Stichwahl hat eine eigene Frist vom ersten Wahlgang bis zur Stichwahl, werben dürfen nur die Listen der beiden Kandidaten. Beide bekommen 10 kommunale Einheiten Staatsgeld, das ist auch ihre Ausgabengrenze (S), wie in echt, wo das Geld für den zweiten Wahlgang zu gleichen Teilen an beide geht (\[IDI\](https://en.idi.org.il/publications/6571)). Der Wahlkampf der ersten Runde klingt normal ab, die Agentur läuft bis zur Stichwahl weiter, und der Computer plant am Abend der ersten Runde neu |
| Stadtrat | Sitze proportional zum Stimmenanteil, Logik der heutigen Landtage |
| Koalition | in den Großstädten führt der gewählte Bürgermeister die Verhandlungen, nicht die stärkste Partei. In den Restregionen gibt es keinen Bürgermeister, dort führt die stärkste Partei. Bürgermeister und Ratsmehrheit können aus verschiedenen Lagern kommen |
| Posten in Stadtregierungen | nur Vize-Bürgermeister, einer je Stadt, damit es nicht zu viele Ämter und Politiker gibt, als einzige kommunale Verhandlungsmasse (in Restregionen nur der Vorsitz des Regionalrats, Stellvertreter gibt es nur in den Städten). Sie laufen wie die Ressortwünsche, nur einfacher, ohne politische Wirkung, und bringen dem Politiker Bekanntheit und der Partei Zufriedenheit mit der Koalition. In israelischen Städten sind sie die Hauptwährung von Ratskoalitionen |
| Hürde im Stadtrat | 75 % der Stimmen, die man für einen Sitz braucht, hängt also an der Größe des Rats |
| Stimmteilungsabkommen | erlaubt, gleiche Regel wie bei der Knesset (siehe Wahlsystem), Abschluss beim Ereignis Stimmteilungsabkommen 2 Wochen vor der Kommunalwahl. Spielentscheidung, die echte Rechtslage zählt nicht |
| Gemeinsame Listen kommunal | eigene Entscheidung je Bezirk beim Ereignis Listen (siehe Ablauf vor jeder Wahl), nach denselben Auslösern wie national (eine Partei liegt dort knapp an der Hürde, oder das Bürgermeisteramt ist nur gemeinsam erreichbar). Mit oder ohne Fraktion wie national (siehe Verhandlungen zwischen Parteien). Nationale Partner werden zuerst gefragt, ein Automatismus ist es aber nicht. Wer in einer Region stark ist, tritt allein an und sammelt Verhandlungsmasse für die Ratskoalition. Vorbild sind die arabischen Parteien, national gemeinsam und in arabischen Gemeinden Konkurrenten. Konkurrenz vor Ort schadet der nationalen Beziehung nicht. Regel (S, Entscheidung vom 1. Dezember 2026): Liegt eine Partei vor Ort unter dem Anderthalbfachen der Hürde, fragt sie zuerst ihre nationalen Partner, dann die nächste Partei im selben Lager mit Beziehungswert ab 20 zu jedem Mitglied, höchstens 3 Parteien je Liste. Die Liste entsteht, wenn sie zusammen über der Hürde liegt und der Partner selbst knapp ist oder nationaler Partner. Die Sitze teilen sie nach Stimmenanteil |
| Stimmteilungsabkommen kommunal | nach derselben Regel beim Ereignis Stimmteilungsabkommen, sofern das Recht sie heute erlaubt (prüfen bei Schritt 10) |
| Ratskoalitionen | dasselbe Verhandlungssystem wie bei der Knesset (siehe Ein System für alle Ebenen), der Computer spielt es allein durch, wo der Spieler nicht beteiligt ist |
| Spieler | verhandelt selbst nur dort, wo er den Bürgermeister stellt, wo er die Mehrheit entscheidet oder wo er ein lokales Bündnis eingehen will. Überall sonst bekommt er das Ergebnis als Nachricht |
| Lokale Listen | keine. Alle Parteien sind national, ob sie in einer Region antreten, entscheiden sie beim Ereignis Listen (siehe Antreten oder verzichten) |
| Schwerpunkte | über die Startverteilung der Sitze je Stadtrat, wie heute bei den Landtagen. Reine Dateneingabe |
| Termin | gestaffelt nach Bezirk, jeder Bezirk mit eigenem festen Termin, unregelmäßig verteilt wie die Landtagswahlen in Deutschland und Österreich (siehe Wahltermine der Bezirke). Großstädte und Restregion eines Bezirks wählen zusammen, Amtszeit 5 Jahre. Bewusste Spielentscheidung, Israel wählt kommunal an einem Tag. Technisch sind das reine Daten, weil das Original Wahltermin und Wahlperiode je Region im Editor führt. So gibt es überlappende Wahlkämpfe, und der Spieler muss entscheiden, wo er Geld einsetzt und welches Zielmilieu er anspricht. In den Optionen wählbar „verteilt“ (Standard) oder „an einem Tag wie in Israel“, dann am echten Termin im Oktober 2018 und danach alle 5 Jahre |
| Heimat der Politiker | neues Feld Heimatstadt. Kandidaten für Stadtrat und Bürgermeister kommen aus der Stadt, für die Knesset aus dem ganzen Land. Ausweichregel, wenn eine Partei in einer Stadt niemanden hat |

Ob eine Partei in einer Stadt antritt, wird je Wahl beim Ereignis Listen festgelegt, wie im Original über die Anmeldung zur Wahl. Startsitze von 0 sind deshalb kein Problem.

### Landesaufbau

17 Regionen decken das ganze Land ab, 10 Großstädte und je eine Restregion für die übrigen Gemeinden jedes Bezirks. So ergibt die Summe aller Regionen das nationale Ergebnis.

| Bezirk | Großstädte | Restregion |
| --- | --- | --- |
| Jerusalem | Jerusalem | Jerusalemer Berge, übrige Gemeinden Bezirk Jerusalem |
| Tel Aviv | Tel Aviv-Jaffa, Bnei Brak | Gusch Dan, übrige Gemeinden Bezirk Tel Aviv |
| Zentrum | Rischon LeZion, Petach Tikwa, Netanja | Scharon und Schefela, übrige Gemeinden Bezirk Zentrum |
| Haifa | Haifa | Karmel, übrige Gemeinden Bezirk Haifa |
| Nord | Nazareth | Galiläa und Golan, übrige Gemeinden Bezirk Nord |
| Süd | Aschdod, Be'er Scheva | Negev, übrige Gemeinden Bezirk Süd |
| Judäa und Samaria | keine | israelische Gemeinden in Judäa und Samaria |

| Regionstyp | Rat | Regierungschef | Koalitionsrunde |
| --- | --- | --- | --- |
| Großstadt | Stadtrat | direkt gewählter Bürgermeister, führt die Verhandlungen | ja |
| Restregion | zusammengefasster Regionalrat (Spielvereinfachung, gibt es so in Israel nicht) | kein Bürgermeister, die stärkste Partei führt die Verhandlungen | ja |

Die Regionen wählen gestaffelt nach Bezirk, Großstädte und Restregion eines Bezirks zusammen (siehe Kommunalwahlen).

Ratsgrößen. Die Größe jedes Rats ist fest und ändert sich im Spiel nicht. Die Großstädte haben ihre echte Größe von 2013, die Restregionen bekommen den gesetzlichen Schlüssel auf ihre ganze Einwohnerzahl (über 100.000 Einwohner 21 bis 31 Sitze, über 300.000 Einwohner 31). Die Hürde liegt bei 75 % der Stimmen für einen Sitz.

| Rat | Sitze | Hürde | Beleg |
| --- | --- | --- | --- |
| Jerusalem | 31 | 2,4 % | seit 1969 31 Mitglieder (JIIS) |
| Tel Aviv-Jaffa | 31 | 2,4 % | 31 auch 2013 (Statistik der Stadt) |
| Haifa | 31 | 2,4 % | 31 zur Wahl 2023 (Innenministerium), 2013 (S) |
| Rischon LeZion | 27 | 2,8 % | Summe der Listen 2013, heute 29 |
| Petach Tikwa | 27 | 2,8 % | Summe der Listen 2013, heute 29 |
| Netanja | 25 | 3,0 % | 2013 (S) nach dem Schlüssel der übrigen Städte, heute 29 |
| Aschdod | 27 | 2,8 % | 2013 (S) nach dem Schlüssel der übrigen Städte, heute 29 |
| Be'er Scheva | 27 | 2,8 % | 27, auch 2023 trotz Wachstum |
| Bnei Brak | 25 | 3,0 % | 25 nach der Wahl 2013 (Oberstes Gericht) |
| Nazareth | 19 | 3,9 % | 19 Mitglieder |
| Gusch Dan, Scharon und Schefela, Karmel, Galiläa und Golan, Negev | 31 | 2,4 % | Schlüssel, je über 300.000 Einwohner |
| Judäa und Samaria | 31 | 2,4 % | Schlüssel, über 300.000 Einwohner |
| Jerusalemer Berge | 27 | 2,8 % | Schlüssel, etwa 200.000 Einwohner, so groß wie Be'er Scheva (S) |

Wahltermine der Bezirke. Jeder Bezirk hat einen festen Termin, der sich alle 5 Jahre wiederholt, weil Kommunalwahlen nie vorgezogen werden. Manche Jahre haben mehrere Wahlen mit sich überschneidenden Wahlkämpfen, manche keine, und zwei Bezirke können am selben Tag wählen. Die Räte starten mit den Ergebnissen von 2013, im Spiel gilt aber der fiktive letzte Wahltermin, also der erste Termin im Spiel minus 5 Jahre. Amtszeiten in den Startdaten, die mit dieser Wahl begannen, beginnen ebenfalls am fiktiven Termin.

| Bezirk | fiktive letzte Wahl | erste Wahl im Spiel | Anmerkung |
| --- | --- | --- | --- |
| Haifa | März 2011 | März 2016 | am selben Tag wie Nord |
| Nord | März 2011 | März 2016 | am selben Tag wie Haifa |
| Jerusalem | Juni 2012 | Juni 2017 | allein im Jahr |
| Süd | Februar 2013 | Februar 2018 | |
| Zentrum | September 2013 | September 2018 | Wahlkämpfe überschneiden sich mit Tel Aviv |
| Tel Aviv | November 2013 | November 2018 | |
| Judäa und Samaria | Oktober 2014 | Oktober 2019 | allein im Jahr, 2020 ohne Kommunalwahl |

Startsitze der Stadträte. Die Räte starten mit der echten Sitzverteilung der Kommunalwahl 2013. Stadtlisten gehen an die Startpartei, die ihnen am nächsten liegt, Listen von Bürgermeistern an die Partei des Bürgermeisters in den Startdaten. Die Zuordnung je Liste steht im Bericht Schritt 10 Stadträte 2013 v1. Gemeinsame Listen von 2013 starten als Fraktion, Segev in Tel Aviv (Shas, Jüdisches Heim, UTJ) und UTJ-Shas in Haifa, alle übrigen Parteien einzeln. Einzelne Sitze sind geschätzt (S), in Tel Aviv 6, in Haifa 3, in Netanja 6 und in Aschdod 6. Mit dem Wählermodell gewählt, wechseln bei der ersten Wahl etwa ein Viertel der Sitze, vor allem von Personenlisten zu den Parteien (Schritt 10 Kommunalwahl-Simulation v2).

| Rat | Likud | Kulanu | Yesh Atid | Awoda | Meretz | Jüd. Heim | Otzma | Shas | UTJ | Yisr. Beit. | Hadash | Balad | Ra'am |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jerusalem (31) | 6 | 2 | 4 | | 2 | 1 | 2 | 5 | 9 | | | | |
| Tel Aviv-Jaffa (31) | 5 | 2 | 7 | 4 | 7 | 1 | | 1 | 1 | | 3 | | |
| Bnei Brak (25) | | | | | | | | 6 | 19 | | | | |
| Rischon LeZion (27) | 4 | 9 | 7 | 3 | | 1 | | 2 | | 1 | | | |
| Petach Tikwa (27) | 7 | 3 | 8 | | | 3 | | 3 | 2 | 1 | | | |
| Netanja (25) | 10 | 5 | | 1 | | 2 | | 4 | 1 | 2 | | | |
| Haifa (31) | 2 | 5 | 7 | 4 | 2 | 1 | | 2 | 2 | 3 | 2 | 1 | |
| Nazareth (19) | | | | | | | | | | | 10 | 2 | 7 |
| Aschdod (27) | 5 | 7 | 2 | 1 | | | | 4 | 4 | 4 | | | |
| Be'er Scheva (27) | 5 | 14 | | | | 2 | | 3 | | 3 | | | |

Startsitze der Regionalräte. In den Restregionen gibt es keine echten Ergebnisse, die Sitze kommen aus dem Wählermodell mit denselben Regeln wie bei Kommunalwahlen im Spiel (Ausgangswert nach Listenschlüssel geteilt und halb, Spitzenkandidaten aus den Startdaten mit Heimat in der Region, ohne Amt und mit Bekanntheit bis 50, gemeinsame Listen nach dem Auslöser Hürde). Die gemeinsamen Listen starten als Fraktion, ihre Sitze sind nach d'Hondt auf die Parteien verteilt. Hatnua bekommt so nirgends einen eigenen Sitz und ist nur über die Fraktion mit Awoda vertreten. Bericht Schritt 10 Restregionen Start v1.

| Rat | Fraktionen | Likud | Kulanu | YA | Awoda | Meretz | Jüd. Heim | Otzma | Shas | UTJ | Yisr. Beit. | Hadash | Ra'am | Balad | Ta'al |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jerusalemer Berge (27) | Awoda + Hatnua + Meretz, Hadash + Ra'am + Balad | 6 | 2 | 3 | 3 | 1 | 2 | 2 | 3 | 3 | 1 | 1 | | | |
| Gusch Dan (31) | Awoda + Hatnua, Jüd. Heim + Otzma, Shas + UTJ | 6 | 3 | 5 | 7 | 2 | 1 | 1 | 3 | | 3 | | | | |
| Scharon und Schefela (31) | Awoda + Hatnua, Shas + UTJ, Hadash + Ra'am + Balad | 6 | 3 | 5 | 6 | 2 | 1 | 1 | 2 | 1 | 2 | 2 | | | |
| Karmel (31) | Awoda + Hatnua, Jüd. Heim + Otzma, Shas + UTJ, Hadash + Ta'al | 6 | 3 | 4 | 5 | 1 | 1 | | 2 | 1 | 3 | 3 | 1 | 1 | |
| Galiläa und Golan (31) | Awoda + Hatnua + Meretz, Jüd. Heim + Otzma, Shas + UTJ, Hadash + Ta'al | 6 | 3 | 3 | 3 | | 1 | | 2 | | 2 | 6 | 2 | 2 | 1 |
| Negev (31) | Awoda + Hatnua + Meretz, Shas + UTJ, Hadash + Ta'al, Ra'am + Balad | 8 | 3 | 3 | 3 | | 1 | 1 | 3 | | 3 | 4 | 1 | 1 | |
| Judäa und Samaria (31) | Awoda + Hatnua + Meretz | 6 | 2 | 2 | 3 | | 5 | 3 | 3 | 5 | 2 | | | | |

Startkoalitionen nach den Kommunalwahlen 2013, gerechnet mit den Regeln aus Kommunale Koalitionen (Schritt 10 Startkoalitionen v3, häufigster Ausgang aus 200 Läufen). Die Amtsinhaber sind fiktiv und per Bedarf erzeugt, weil die Startpolitiker aus den Orten 2015 Abgeordnete oder Kandidaten waren. Start-Groll gibt es keinen, die Koalitionen von 2013 sind Vorgeschichte.

| Rat | Kopf | Koalition | Sitze | Vize oder Vorsitz |
| --- | --- | --- | --- | --- |
| Jerusalem | Likud | Likud, Kulanu, UTJ | 17 von 31 | Yitzhak Rosenberg (UTJ) |
| Tel Aviv-Jaffa | Yesh Atid | Yesh Atid, Kulanu, Meretz | 16 von 31 | Amit Barak (Meretz) |
| Bnei Brak | UTJ | UTJ allein | 19 von 25 | Yisrael Goldstein (UTJ) |
| Rischon LeZion | Kulanu | Kulanu, Awoda, Shas | 14 von 27 | Ofer Yemini (Shas) |
| Petach Tikwa | Kulanu | Kulanu, Likud, Yesh Atid | 18 von 27 | Hila Eldar (Yesh Atid) |
| Netanja | Likud | Likud, Shas | 14 von 25 | Chaim Halberstam (Shas) |
| Haifa | Yesh Atid | Yesh Atid, Likud, Awoda, Yisrael Beiteinu | 16 von 31 | Ron Weiss (Awoda) |
| Nazareth | Ra'am | Ra'am, Hadash | 17 von 19 | Youssef Khatib (Hadash) |
| Aschdod | Kulanu | Kulanu, Shas, Yisrael Beiteinu | 15 von 27 | Yisrael Halberstam (Shas) |
| Be'er Scheva | Kulanu | Kulanu allein | 14 von 27 | Yosef Yemini (Kulanu) |
| Jerusalemer Berge | Likud | Likud, Kulanu, Jüdisches Heim, Shas, Yisrael Beiteinu | 14 von 27 | Yossi Gabay (Likud) |
| Gusch Dan | Awoda | Awoda, Yesh Atid, Kulanu, Yisrael Beiteinu | 18 von 31 | Amit Rosen (Awoda) |
| Scharon und Schefela | Awoda | Awoda, Yesh Atid, Kulanu, Yisrael Beiteinu | 16 von 31 | Shira Segal (Awoda) |
| Karmel | Likud | Likud, Yesh Atid, Kulanu, Yisrael Beiteinu | 16 von 31 | Zion Ben-Shimon (Likud) |
| Galiläa und Golan | Likud | Likud, Shas, Yesh Atid, Kulanu, Yisrael Beiteinu | 16 von 31 | Nissim Amar (Likud) |
| Negev | Likud | Likud, Shas, Kulanu, Yisrael Beiteinu | 17 von 31 | Zion Yemini (Likud) |
| Judäa und Samaria | Likud | Likud, Kulanu, Shas, UTJ | 16 von 31 | Hagit Ben-David (Likud) |

| Name | Milieu, Anteil | Typ, nachtragend | Jahrgang | Bekanntheit, Beliebtheit |
| --- | --- | --- | --- | --- |
| Yitzhak Rosenberg | Ultraorthodoxe, prinzipientreu | Überzeugter, normal | 1967 | 3, 49 |
| Amit Barak | Säkulares Zentrum, prinzipientreu | Loyalist, normal | 1973 | 1, 58 |
| Yisrael Goldstein | Ultraorthodoxe, prinzipientreu | Loyalist, versöhnlich | 1979 | 3, 52 |
| Ofer Yemini | Traditionelle, prinzipientreu | Loyalist, versöhnlich | 1975 | 7, 45 |
| Hila Eldar | Säkulares Zentrum, pragmatisch | Karrierist, normal | 1970 | 8, 60 |
| Chaim Halberstam | Ultraorthodoxe, prinzipientreu | Karrierist, normal | 1978 | 7, 52 |
| Ron Weiss | Säkulares Zentrum, kompromisslos | Überzeugter, nachtragend | 1977 | 7, 44 |
| Youssef Khatib | Arabische Bürger, pragmatisch | Egoist, nachtragend | 1973 | 4, 43 |
| Yisrael Halberstam | Ultraorthodoxe, prinzipientreu | Karrierist, normal | 1974 | 8, 56 |
| Yosef Yemini | Traditionelle, prinzipientreu | Karrierist, versöhnlich | 1967 | 2, 53 |
| Yossi Gabay | Säkulare Peripherie, prinzipientreu | Karrierist, versöhnlich | 1967 | 2, 51 |
| Amit Rosen | Säkulares Zentrum, kompromisslos | Loyalist, nachtragend | 1972 | 8, 58 |
| Shira Segal | Säkulares Zentrum, prinzipientreu | Loyalist, versöhnlich | 1973 | 4, 51 |
| Zion Ben-Shimon | Traditionelle, prinzipientreu | Überzeugter, versöhnlich | 1971 | 3, 45 |
| Nissim Amar | Säkulare Peripherie, prinzipientreu | Überzeugter, normal | 1975 | 9, 42 |
| Zion Yemini | Traditionelle, prinzipientreu | Loyalist, versöhnlich | 1973 | 2, 57 |
| Hagit Ben-David | Säkulare Peripherie, pragmatisch | Volkstribun, nachtragend | 1970 | 6, 60 |

Positionen der Amtsinhaber stehen in den Daten (b10/amtsinhaber_start.json). Echt anders war Nazareth, wo Sallam ohne Hadash regierte. Mit den Startsitzen hat Ra'am mit Balad keine Mehrheit. Echte Ratskoalitionen sind meist übergroß, im Spiel gibt es nur einen Vize-Posten.

---

<!-- Seite Originalspiel und Politiker -->
# Originalspiel und Politiker

## So arbeitet das Originalspiel heute

Jede Partei hat in jeder Region einen Wählerbestand, der sich Woche für Woche ändert, und die Wahl zählt nur diesen Bestand aus. Änderungen wirken in allen Regionen prozentual, deshalb bleiben Hochburgen erhalten.

### Wöchentliche Ereignisse

| Ereignis | Häufigkeit | Wirkung | Betrifft |
| --- | --- | --- | --- |
| Werbung der Computerparteien | je Partei 10 % pro Woche | Werbeart zufällig, zu einem Drittel landesweit, sonst zufällige Region, kostenlos | Computer |
| Skandal | 1 zu 14 pro Woche für irgendeine Partei | Wählerverlust | alle |
| Politische Strömung | je 1 % pro Woche für konservativ, sozial, liberal, ökologisch | Gewinn nach Achsenwert, kleine Parteien relativ stärker | alle |
| Zufriedenheit | jede Woche | Mittel aus 7 Gruppen (Arbeitslose, Rentner, Arbeitnehmer, Studenten, Schüler, Eltern, Soldaten). Fällt sie, verliert die Regierung bis 0,5 %, steigt sie, gewinnt sie wenig | Regierung |
| Wirtschaftsschock | etwa 1 zu 100 pro Woche | Boom bis Krise, wirkt über die Zufriedenheit | Regierung |
| Super-GAU | 1 zu 500 pro Woche, nur mit Atomkraft | Regierung minus 15 %, Befürworter minus 12 %, Gegner plus 7 % | alle |
| Haushaltsdefizit | Jahresende | Regierungsparteien minus 4 % und minus 20 Punkte | Regierung |
| Gescheiterte Koalition | bei Neuwahl nach 6 Monaten | jede Computerpartei zufällig bis plus oder minus 12 %, im Mod gestrichen (Schritt 9f) | Computer |
| Parteiwechsel von Politikern | bei Ein- und Austritt | Wähler wandern mit | alle |

Das Spiel läuft in Wochen. Prüfungen, die im Doc alle 4 Wochen stehen, laufen jede Woche mit umgerechneten Werten, damit es keine Stichtage gibt, an denen plötzlich viel passiert. Abbau und Zuwachs zählen je Woche ein Viertel, Chancen so, dass sie im Jahr gleich bleiben (aus 5 % alle 4 Wochen werden knapp 1,3 % je Woche). Wahlen sind immer der letzte Schritt der Woche, was in der Wahlwoche noch geschieht, zählt also, und das Spiel zeigt in der Wahlwoche an, dass es noch wirkt (Entscheidung vom 1. Dezember 2026).

Im Mod (Schritt 9f). Die gescheiterte Koalition fällt weg. Die Neuwahl nach gescheiterter Regierungsbildung steht unter Wege zur vorgezogenen Neuwahl, den Ärger darüber trägt der Verdruss, der beim Ereignis Listen abrechnet. Die Neujahrsmeldung des Originals (Woche 1) bleibt als reine Meldung ohne Wirkung, aber zu Rosch ha-Schana. Das Datum wird jedes Jahr nach der Formel von Gauß für den jüdischen Kalender berechnet, die Meldung kommt in der Woche, in die es fällt.

### Spieler und Computer im Vergleich

| Regel | Spieler | Computer |
| --- | --- | --- |
| Bonus oder Malus durch Spitzenkandidat (bis 2 %) | ja | nein |
| Strafe für Neutralität bei allen aktuellen Themen (bis 2 % pro Woche) | ja | nein |
| Geld (Wahlkampfkostenerstattung, Spenden) | ja | nein |
| Werbung kostet Geld | ja | nein |
| Spionage | ja | nein |
| Bedeutungsstufe | ja | nein |

### Wahl und Koalition

- Bei der Wahl kaum Zufall. Wähler nicht antretender Parteien werden verteilt, 10 bis 20 % davon bleiben zu Hause. Die Wahlbeteiligung wird zwischen etwa 50 und 80 % gehalten.
- Verlorene Wähler gehen an alle Parteien nach deren Größe, nicht nach politischer Nähe.
- Das nationale Ergebnis ist die Summe aller Regionen.
- Die Koalition wird fast per Zufall gewählt, Ressorts danach nach Sitzanteil. Im Code läuft das so ab (Tabelle unter der Liste).
- Die Parteienliste ist für das ganze Spiel fest, Parteien entstehen und verschwinden nicht.

| Schritt | Original |
| --- | --- |
| Zeitpunkt | 3 bis 4 Wochen nach der Wahl, ein Ereignis mit eigenem Bildschirm |
| mögliche Koalitionen | alle Koalitionen aus 2 bis 4 Parteien mit Mehrheit, sortiert nach Übereinstimmung bei den Themen |
| Spieler | klickt an, an welchen Koalitionen er teilnehmen würde, und muss mindestens eine wählen, wenn es ohne ihn keine gibt |
| Entscheidung | Zufall nach Reihenfolge, die erste 50 %, die zweite 30 %, jede weitere 10 %, so lange, bis eine getroffen ist |
| Scheitern | ohne gültige Koalition (höchstens 4 Parteien) gibt es Neuwahlen in etwa einem halben Jahr, bis dahin ist das Parlament handlungsunfähig |

Die Grenze von 4 Parteien muss fallen. Die Regierung 2015 bestand aus 5 Listen (Likud, Kulanu, Jüdisches Heim, Shas, UTJ).

Vor jeder Wahl läuft im Original ein fester Zeitplan. Wahltermin und Wahlperiode stehen je Land und Region im Editor, die Regionen wählen also schon heute zu eigenen Terminen.

| Zeitpunkt | Original |
| --- | --- |
| 26 Wochen vorher | die Wahl wird angelegt |
| 12 Wochen vorher | staatliche Wahlkampfpauschale |
| 8 Wochen vorher | Umfrage in der Zeitung |
| 6 Wochen vorher | Erinnerung an Spieler, die ihre Partei noch nicht zur Wahl gemeldet haben |
| Wahlwoche und Woche danach | Wahl und Ergebnis |
| 3 bis 4 Wochen danach | Koalitionsverhandlungen, wenn niemand eine absolute Mehrheit hat |
| nach gescheiterter Koalition | Neuwahl nach 28 Wochen |

Update 1.02 hat behoben, dass das Spiel hängen blieb, wenn keine Regierung mit höchstens 4 Parteien möglich war.

Geld kommt heute aus 0,50 € pro Wählerstimme, Mitgliedsbeiträgen, Bankgeschäften, Spendenversprechen, die an Ministerien hängen, und aus Einnahmegebäuden (Kiosk, Karussell, Achterbahn, Schwimmbad, Miethäuser).

### Politiker

| Wert im Original | Was er heute macht | Im Mod |
| --- | --- | --- |
| Name, Geschlecht, Bild | Anzeige | bleibt |
| Alter mit Geburtstagswoche | altert jedes Jahr, das Sterberisiko steigt mit dem Alter (Unfall, Krankheit, ab 65 natürlicher Tod), neue Politiker kommen mit 18 bis 27 | bleibt, Tod und Ruhestand siehe Zugang und Abgang |
| Land | Heimat-Bundesland für Kandidaturen | wird zur Heimatregion (Stadt oder Restregion) |
| Partei | Zugehörigkeit | bleibt |
| Bekanntheit (0 bis 99) | wirkt beim Spitzenkandidaten, wächst jede Woche ein wenig, im Amt schnell (unter 10 etwa 26 Punkte im Jahr, ab 50 etwa 9, ab 90 nur noch 2), ohne Amt 1 Punkt im Jahr, sinkt nie | bleibt als ein landesweiter Wert, wächst aber nur bis zur Obergrenze des Postens und sinkt darüber leicht (siehe Bekanntheit und Beliebtheit) |
| Beliebtheit | wirkt beim Spitzenkandidaten, ändert sich nur bei Spielerparteien über Zufallsereignisse (Skandal −5 bis −15, gute Tat +5 bis +15) | bleibt als ein Wert, steht aber für das Ansehen statt für Sympathie, bewegt sich aber nach Leistung und Ereignissen statt nach Zufall (siehe Bekanntheit und Beliebtheit) |
| Politikerwert | 3 mal Bekanntheit plus 2 mal Beliebtheit, zum Sortieren (im Original fehlerhaft programmiert) | Grundlage für Listenplätze und Nachfolge |
| konservativ, sozial, liberal, ökologisch (0 bis 100) | Werte auf den alten Achsen | ersetzt durch die 5 neuen Achsen (−100 bis +100) |
| im Amt | Amtsträger lassen sich nicht abwerben | bleibt |
| gesprochen | höchstens ein Abwerbegespräch pro Woche | bleibt |

Neu kommen Milieu, Anteil (pragmatisch, prinzipientreu oder kompromisslos, daraus der Flügel), Typ und der Lebenslauf dazu. Eigene Werte für Kompetenz, Integrität oder eine Beliebtheit je Milieu gibt es nicht, die Beliebtheit fasst die Eignung als Ansehen in einem Wert zusammen. Ziel ist eine eigene Persönlichkeit mit wenigen Werten.

Bekanntheit sagt, wie viele ihn landesweit kennen. Die Beliebtheit steht im Mod für sein Ansehen, also ob ihn die Leute für fähig halten und glauben, dass er liefert. Sympathie zählt nicht, gewählt wird nach Politik und Eignung. Wie gut er in einem einzelnen Milieu ankommt, ergibt sich schon aus den Milieu-Verhältnissen und dem Abstand auf den Achsen. Ein eigener Wert je Milieu würde das doppelt zählen. Seine Herkunft zählt nur in einem Milieu ohne eigene Partei und regional (siehe Kandidaten aus dem Milieu). Deshalb kann die Beliebtheit größer sein als die Wählerschaft, denn auch ein Gegner kann ihn für fähig halten und trotzdem nicht wählen, weil ihm die Politik nicht passt. Gemessen wird sie bei den Wählern, für die seine Partei in Frage kommt, weil sie nur dort wirkt. In der Wahlentscheidung wirkt die Beliebtheit des Spitzenkandidaten am stärksten bei Pragmatischen, schwächer bei Prinzipientreuen und kaum bei Kompromisslosen.

Jeder Politiker hat genau einen Typ. Ein Ruf aus Armee oder Sicherheitsdienst ist kein eigener Typ, er steckt in Bekanntheit, Position auf der Achse Sicherheit und Lebenslauf (eine eigene Vorgeschichte ist zurückgestellt, siehe Offene Punkte).

| Typ | Verhalten | Wirkt auf |
| --- | --- | --- |
| Loyalist | Parteisoldat, ihm geht es um die Partei als Organisation, nicht um ihre Ideologie und nicht um sich selbst | selten Abspaltung, schwer abzuwerben |
| Karrierist | geht dorthin, wo Ämter winken | leicht abzuwerben, wechselt für ein Ressort die Partei |
| Egoist | will selbst ganz nach oben | gründet bei Ärger eine eigene Partei, sägt am Chef |
| Überzeugter | folgt seinen Werten | rebelliert bei Zugeständnissen auf Kernachsen, kaum abzuwerben |
| Volkstribun | lebt von Auftritten und Polarisierung | verstärkt die Milieu-Verhältnisse, mehr Zuspruch bei verbündeten und mehr Ablehnung bei verfeindeten Milieus, stark im Wahlkampf |
| Strippenzieher | lebt von Deals und Netzwerken | gut in Verhandlungen, höheres Skandalrisiko |

#### Was die Typen tun (Entwurf für Schritt 5)

Jeder Typ wägt Inhalte, Ämter und Stimmen anders (Müller und Strøm 1999). Das gilt für den Chef, wenn er für die Partei entscheidet, und für jeden Politiker, wenn er für sich selbst entscheidet, also ob er bleibt, wechselt oder gründet. Alle Werte sind Startwerte für den Rechentest.

| Typ | Inhalte | Ämter | Stimmen |
| --- | --- | --- | --- |
| Loyalist | ×1 | ×1 | ×1. Dazu zählt er den Groll der Gruppen seiner Partei doppelt, weil er den Laden zusammenhalten will |
| Karrierist | ×0,5 | ×2 | ×1 |
| Egoist | ×0,5 | ×1,5, Ministerpräsident und Parteivorsitz ×3 | ×1,5 |
| Überzeugter | ×2 | ×0,5 | ×0,5 |
| Volkstribun | ×1 | ×0,5 | ×2 |
| Strippenzieher | ×1 | ×1,5 | ×1 |

Als Chef einer Partei

| Typ | in Verhandlungen | in der Koalition | Vorbild |
| --- | --- | --- | --- |
| Loyalist | macht, was die Partei nach ihrem Typ machen würde, ohne eigenes Ego, und meidet Zugeständnisse, die eine Gruppe verärgern | geht, wenn sonst die eigene Partei zerbricht, spätestens wenn ein eigener Flügel Groll 80 erreicht |  |
| Karrierist | gibt auf Kernachsen eher nach, weil er Zugeständnisse halb zählt, will lieber ein Ressort mehr als ein Gesetz | bleibt am längsten und geht erst, wenn sonst die eigene Partei bricht, bei der Zufriedenheit erst unter 5 |  |
| Egoist | pokert um Ministerpräsident oder Rotation, wenn es ohne ihn keine Mehrheit gibt (siehe Pokern) | geht, sobald er sich in einer anderen Mehrheit oder nach einer Neuwahl das Spitzenamt ausrechnet | Bennett 2021 |
| Überzeugter | gibt auf Kernachsen fast nie nach | geht, sobald ein Gesetz der eigenen Regierung eine Kernachse verletzt, auch gegen die Umfragen | Litzman 2017 |
| Volkstribun | will lieber das Koalitionsgesetz als ein Ressort mehr, weil die Wähler es sehen | geht, wenn er sich draußen mehr Stimmen ausrechnet, vor allem im letzten Jahr vor der Wahl | Lieberman 2018 |
| Strippenzieher | bekommt etwa ein Viertel mehr, als seine Sitze hergeben (Wert in Schritt 6) | bleibt, solange er etwas durchbekommt, seine eigenen Gesetze zählen bei der Zufriedenheit doppelt | Deri |

Als Politiker unter dem Chef

| Typ | Treue | Abwerben | Abspaltung | gegen den Chef |
| --- | --- | --- | --- | --- |
| Loyalist | loyal zu der Seite, die ihm näher ist, Partei oder Chef | kaum | folgt der Seite, die ihm näher ist (siehe Abspaltung) | nie |
| Karrierist | bleibt, solange Ämter winken | für ein Amt oder eine Kandidatur | geht mit, wenn ihm die neue Partei ein Amt bietet | fordert heraus, wenn er der Favorit ist, sonst stellt er sich auf die Seite des Stärkeren |
| Egoist | sägt am Chef | nur für das Spitzenamt | führt an oder gründet allein | fordert ihn heraus, wenn der Chef schwächer ist als er (Niederlage, geringere Beliebtheit) |
| Überzeugter | hält zur Sache, nicht zur Person | kaum | geht, wenn die Partei seine Kernachse aufgibt, und führt an, wenn er bekannt genug ist | nur aus inhaltlichen Gründen |
| Volkstribun | bleibt, solange er Bühne hat | für ein Amt, in dem man ihn sieht | führt an, wenn die Umfragen für ihn sprechen | nutzt jede Schwäche des Chefs öffentlich |
| Strippenzieher | bleibt, solange die Deals stimmen | für einen guten Deal | vermittelt und bleibt meist | fordert heraus, wenn er eine Mehrheit der Gruppen hinter sich bringt, sonst wartet er ab |

Vorbild für den Egoisten ist Sa'ar, der Netanyahu 2019 herausforderte, verlor und 2020 Neue Hoffnung gründete. Vorbild für die Karrieristin ist Silman, die 2022 die Koalition verließ, laut Ynet für ein versprochenes Ministeramt. Vorbild für den Strippenzieher ist Peres, der Rabin 1977 um den Vorsitz der Arbeitspartei herausforderte und knapp verlor. Wie eine Herausforderung des Chefs ausgeht, steht unter Chef.

Abspaltung

| Punkt | Regel |
| --- | --- |
| Flügel | bilden sich aus verärgerten Gruppen, also Verbindungen aus Milieu und Anteil unter den Mitgliedern der Partei (siehe Flügel und Listenaufstellung). Die Russischsprachigen im Likud können so allein gehen, ohne den Rest des pragmatischen Anteils |
| Auslöser | Groll des Flügels gegen die eigene Partei. Ab 40 ist der Flügel sichtbar und hat einen Anführer, ab 80 hat er alle 4 Wochen eine Chance, sich abzuspalten. Sie liegt bei 5 % je Punkt über 79, also 5 % bei 80, 55 % bei 90 und sicher ab 100 |
| Anführer | der Flügel bekommt sofort bei seiner Entstehung einen Anführer, den bekanntesten Politiker der Partei aus einer seiner Gruppen vom Typ Egoist, Überzeugter oder Volkstribun. In der Parteizentrale sieht man Flügel, Gruppen und Anführer. Gibt es keinen passenden Politiker, wird der nächste Nachwuchs der Partei sein Anführer, auch über der Obergrenze des Bestands, mit den Werten wie beim Bedarf unten. Kommt die Abspaltung vorher, spaltet sich der Flügel trotzdem ab, und den Chef der neuen Partei liefert sofort der Bedarf, als Politiker aus einer ihrer Gruppen mit Bekanntheit 30 bis 50, Beliebtheit 45 bis 65 und Mindestalter 35 |
| wer mitgeht | die Gruppen des Flügels, keine anderen. Ihre Politiker gehen nach ihrem Typ (siehe oben), Loyalisten folgen der Seite, die ihnen näher ist, gemessen am gewichteten Abstand auf den Achsen zur alten und zur neuen Partei. Gehört ihre Gruppe zum Flügel, zählt das 20 Punkte näher zur neuen. Geht nur der Chef, vergleichen sie den Abstand zu ihm mit dem zur Partei, und teilt er ihr Milieu, zählt das 20 Punkte näher zu ihm |
| Gründer | der Anführer wird Chef, der Typ der Partei folgt der Reihenfolge unter Parteitypen. Ist er mindestens doppelt so bekannt wie der Zweite, gilt er als einzelner Gründer, und es entsteht eine Personenpartei |
| neue Partei | besteht aus genau den Gruppen des Flügels. Ihre Position ist das gewichtete Mittel dieser Gruppen, ihre Zielmilieus sind deren Milieus. Der Groll der Gruppen gegen die neue Partei beginnt bei 0, gegen die alte bleibt er und baut wie immer ab |
| Wähler | der Flügel nimmt seinen Teil der Parteibindung mit, in seinen Gruppen wandert die Hälfte (siehe Parteiidentifikation neuer Parteien) |
| während der Legislatur | die Sitze des Flügels sind der Anteil seiner Gruppen an den Mitgliedern, umgelegt auf die Fraktion, gerundet nach dem größten Rest. Er nimmt sie mit und bildet eine eigene Fraktion, wenn es mindestens 4 Sitze sind oder ein Drittel der Fraktion, je nachdem was weniger ist, nie aber unter 2. Das entspricht dem echten Recht. Darunter bleiben die Sitze bis zur Wahl bei der alten Partei, und nur die Politiker gehen. Bei gemeinsamen Listen gilt die Grenze nicht, eine Partei der Liste kann immer gehen. Hat der Flügel weniger als 10 % der Mitglieder, gründet er keine Partei, seine Politiker treten einzeln aus wie Levy-Abekasis 2016 (S, Entscheidung vom 3. Dezember 2026) |

Vorbild für einen einzelnen Austritt mit späterer Gründung ist Levy-Abekasis, die 2016 Yisrael Beiteinu allein verließ und später Gesher gründete.

Gründung durch Parteilose

| Punkt | Regel |
| --- | --- |
| wer | Parteilose, also Ausgetretene, Politiker aufgelöster Parteien und bekannte Quereinsteiger aus Armee, Medien und Wirtschaft (siehe Quereinsteiger) |
| Bedingung | Bekanntheit ab 60 (Startwert), allein oder als Gruppe zusammen, eine Wählergruppe, in deren Spanne er liegt, und Platz in der Grenze von 1 bis 2 Neugründungen je Legislatur |
| Abwägung | Gewinn gegen Kosten wie beim Computer. Er vergleicht seine geschätzte Stärke aus eigenen Umfragen mit den Angeboten der Parteien. Den Wert der eigenen Partei rechnet er wie die Summe beim Beitritt, mit Nähe voll, Milieu +10 und der Aussicht als Chef, dazu die Spitze mit +20 mal Ämtergewicht, beim Egoisten dreifach, mal der Chance, über die Hürde zu kommen. Das Ganze zählt mal seiner Gründungsneigung (S). Er gründet, wenn das mehr ist als das beste Angebot und seine jetzige Partei. Eine Lücke braucht er nicht, bei einer Personenpartei ist die Person selbst die Lücke. Das gilt für jede Neugründung, die eine Personenpartei wird (Entscheidung vom 1. Dezember 2026). Egoisten und Volkstribune gründen eher, Karrieristen nehmen das beste Angebot, Überzeugte gründen nur, wenn ihre Kernachse sonst niemand vertritt, Loyalisten gründen nie |
| Zeitpunkt | im letzten Jahr vor einer Wahl oder sofort, wenn eine vorgezogene Neuwahl ansteht |
| Gruppe | mehrere Parteilose, die zueinander passen (jeder liegt in den Schmerzgrenzen der anderen, ihre Milieus stehen nicht bei −1 oder −2), gründen zusammen. Chef wird der Bekannteste |
| Ergebnis | eine Personenpartei, wenn einer allein gründet oder mindestens doppelt so bekannt ist wie der Zweite der Gruppe. Sonst folgt der Typ der Reihenfolge unter Parteitypen |

Vorbilder sind Lapid vor der Wahl 2013, Kahlon vor 2015 und Gantz vor 2019. Woher bekannte Quereinsteiger kommen, steht unter Quereinsteiger.

Neugründung aus einem Milieu

| Punkt | Regel |
| --- | --- |
| Lücke | je Milieu und Anteil (ohne Boykott) zählen die Wähler, für die keine Partei innerhalb ihrer Schmerzgrenzen liegt und die deshalb zu Hause bleiben, umgerechnet in Sitze. Nahe Gruppen zählen zusammen, also andere Anteile desselben Milieus und Milieus mit Verhältnis +1 oder +2, wenn sie in den Schmerzgrenzen der jeweils anderen liegen |
| Druck | ab einer Lücke von 4 Sitzen, also etwa der Hürde, jedes Jahr eine Chance von 25 % je 4 Sitze Lücke, höchstens 75 % |
| Gründer | zuerst ein Parteiloser aus der Lücke mit Bekanntheit ab 40, dann ein Politiker aus der Lücke mit Groll ab 30 gegen seine Partei, sonst entsteht ein neuer Quereinsteiger aus dem Milieu (Bekanntheit 40 bis 60, Typ eher Volkstribun oder Überzeugter). Die Bekanntheit von 60 wie bei der Gründung durch Parteilose gilt hier nicht, die Lücke ersetzt sie |
| Position | die Mitte der Lücke, damit die neue Partei sie schließt |
| Typ | nach der Reihenfolge unter Parteitypen, meist Protest (Stufe 2) oder Personen, wenn der Gründer allein steht oder doppelt so bekannt ist wie der Zweite |
| Grenzen | wie immer 1 bis 2 Neugründungen je Legislatur, im letzten Jahr vor einer Wahl oder bei vorgezogener Neuwahl |

Vorbilder sind Shas 1984 für die mizrachischen Ultraorthodoxen, Yisrael BaAliyah 1996 für die Einwanderer aus der früheren Sowjetunion und Gil 2006 für die Rentner.

#### Werte je Typ (Entwurf)

Alle Werte sind Startwerte für den Verlaufstest. Die Faktoren kommen zu denen des Anteils dazu und werden mit ihnen multipliziert. Ein kompromissloser Überzeugter bekommt für ein Gesetz gegen seine Kernachse also 30 × 2 × 1,5 = 90 Groll.

Groll und Austritt

| Typ | übergangen | Entscheidung gegen seine Position | Austritt mit Alternative | Austritt ohne Alternative |
| --- | --- | --- | --- | --- |
| Loyalist | ×0,5 | ×0,5 | ab 80 | nie |
| Karrierist | ×1,5 | ×0,5 | ab 60 | ab 90 |
| Egoist | ×1,5 | ×1 | ab 50 | ab 70 |
| Überzeugter | ×0,5 | ×1,5 | ab 60 | ab 80 |
| Volkstribun | ×1 | ×1 | ab 50 | ab 80 |
| Strippenzieher | ×1 | ×0,5 | ab 70 | ab 90 |

Eintritt, Anwerben, Gründung, Ruhestand und Skandale

| Typ | Eintritt als Parteiloser | Bindung beim Abwerben | Gründungsneigung | Ruhestand | Skandalrisiko |
| --- | --- | --- | --- | --- | --- |
| Loyalist | sofort in die nächste passende Partei | ×2 | gründet nie | ×1 | ×0,5 |
| Karrierist | in die passende Partei mit der besten Aussicht auf ein Amt, also lieber groß und in der Regierung | ×0,5 | ×0,5 | ×1 | ×1 |
| Egoist | ohne Angebot nur, wenn er nicht gründen kann, mit Angebot erst ab Ministeramt oder Spitzenkandidatur | ×1, ihn lockt nur das Spitzenamt | ×2 | ×0,5 | ×1,5 |
| Überzeugter | in die passende Partei, die ihm auf seinen Kernachsen am nächsten ist | ×2 | ×1, aber nur, wenn seine Kernachse sonst niemand vertritt | ×1 | ×0,5 |
| Volkstribun | ohne Angebot nur, wenn er nicht gründen kann, mit Angebot ab einem Amt, in dem man ihn sieht | ×1 | ×1,5 | ×0,5 | ×1,5 |
| Strippenzieher | in die nächste passende Partei, bei Gleichstand in eine Regierungspartei | ×1 | ×0,5 | ×1 | ×2 |

Die Bindung multipliziert die Schwelle, die ein Angebot beim Abwerben überspringen muss. Die Gründungsneigung multipliziert den Gewinn, den er sich von einer eigenen Partei verspricht. Ruhestand und Skandalrisiko multiplizieren die Grundchancen.

Gegen den Chef (wie die Herausforderung ausgeht, steht unter Chef)

| Typ | fordert heraus, wenn | Chance alle 4 Wochen |
| --- | --- | --- |
| Egoist | seine Bekanntheit mindestens 80 % der des Chefs erreicht und der Chef schwach ist, also bei der letzten Wahl Sitze verloren hat oder weniger beliebt ist als er | 25 % |
| Volkstribun | seine Beliebtheit mindestens 10 Punkte über der des Chefs liegt | 10 % |
| Überzeugter | sein Groll gegen die eigene Partei mindestens 60 ist und seine Bekanntheit mindestens 50, dann fordert er heraus, statt auszutreten | 10 % |
| Karrierist | der Chef schwach ist und er selbst der Favorit, also nach dem Chef den höchsten Politikerwert hat und mindestens 80 % von dessen Politikerwert erreicht. Ist er nicht der Favorit, stellt er sich hinter den, der vorne liegt | 15 % |
| Strippenzieher | Gruppen mit Groll ab 40 gegen die Partei zusammen mindestens die Hälfte der Partei ausmachen (gewichtet wie bei den Gruppen) und seine Bekanntheit mindestens 40 ist, er also eine Mehrheit organisieren kann. Sonst wartet er ab | 15 % |
| Loyalist | nie |  |

Sperren für Herausforderungen

| Regel | Wirkung |
| --- | --- |
| Ruhe nach einer Herausforderung | nach jeder Herausforderung ist ein Jahr lang Ruhe in der Partei, egal wie sie ausging |
| Verlierer wartet | wer verloren hat, darf erst nach der nächsten Knesset-Wahl wieder antreten |
| Schonfrist nach Wahlsieg | hat die Partei bei der letzten Wahl Sitze gewonnen, gibt es im ersten Jahr danach keine Herausforderung |

In einer Personenpartei kann der Chef nicht herausgefordert werden, die Partei gehört ihm. Wo sonst eine Herausforderung käme, verlangt der Herausforderer eine Wahl des Vorsitzes, und der Chef lehnt ab. Hat der Herausforderer eine Alternative oder kann er gründen, tritt er aus. Sonst bleibt er mit +30 Groll gegen den Chef, gerechnet mit seinen Faktoren für übergangen. Vorbild ist Shelah, der 2020 von Lapid eine Wahl des Vorsitzes bei Yesh Atid verlangte, abgewiesen wurde und Tnufa gründete.

Wahlkampf und Verhandlung

| Typ | als Spitzenkandidat im Wahlkampf | in Verhandlungen |
| --- | --- | --- |
| Loyalist | keine Besonderheit | Zugeständnisse, die eine Gruppe der eigenen Partei verärgern, zählen doppelt |
| Karrierist | keine Besonderheit | zählt Zugeständnisse auf Kernachsen halb. Verteidigung, Finanzen und Äußeres zählen für ihn als Angebot so viel wie das stärkste Wunschressort der Partei |
| Egoist | keine Besonderheit | wie der Karrierist, dazu verlangt er Ministerpräsident oder Rotation, wenn es ohne ihn keine Mehrheit gibt |
| Überzeugter | keine Besonderheit | Zugeständnisse auf Kernachsen zählen dreifach |
| Volkstribun | Milieu-Verhältnisse wirken bei ihm anderthalbfach, in beide Richtungen, und die Mobilisierung in den Zielmilieus steigt um 10 % | das Koalitionsgesetz zählt doppelt so viel wie ein Ressort |
| Strippenzieher | keine Besonderheit | holt mehr heraus und nimmt erst ab +5 an statt ab 0 (siehe Angebote und Antworten) |

Einbringen und Abstimmen, vorerst in Worten

| Typ | was er als Chef einbringt | wie seine Partei abstimmt |
| --- | --- | --- |
| Loyalist | Gesetze, die alle Gruppen der Partei mittragen | nach der Parteilinie, bei Partnern meidet er Rot und Schwarz |
| Karrierist | was die Koalition zusammenhält und Ämter sichert | mit der Regierung, solange er dort Ämter hat |
| Egoist | sichtbare Gesetze, die sein Profil schärfen | so, dass Rivalen geschwächt werden |
| Überzeugter | zuerst Gesetze auf seinen Kernachsen | nie gegen seine Kernachse, auch nicht als Partner |
| Volkstribun | polarisierende Gesetze zu den Kerninteressen seiner Milieus, vor Wahlen gern symbolische | laut dagegen, wenn das seinen Milieus gefällt |
| Strippenzieher | Gesetze als Tauschmasse für Deals | für Deals, auf Randachsen auch gegen die eigene Position |

#### Personal, Anwerben und Austritt (Entwurf für Schritt 5)

Politiker sind wie im Original das Führungspersonal einer Partei und kein Abbild der Fraktion. Abgeordnete bleiben namenlose Plätze ihres Flügels (siehe Listenschlüssel).

| Punkt | Original | Mod |
| --- | --- | --- |
| Bestand | jede Partei hat ihren eigenen Bestand, kleine Parteien oft nur 1 bis 2 | bleibt. Zum Start zählen Spitzenkandidat, Minister 2015, Bürgermeister und bekannte Rivalen, kleine Parteien haben 1 bis 2 (Daten in Schritt 5) |
| Bedarf | fehlt einer Regierungspartei freies Personal für ein Ministerium, erzeugt das Spiel einen neuen Politiker mit 18 bis 27 Jahren und Bekanntheit 1 bis 10 | bleibt, das Alter steht unter Zugang und Abgang |
| Spitzenkandidat | nur Spielerparteien stellen einen. Wer ein Amt hat, kann nicht antreten, außer dem amtierenden Regierungschef. Ohne Kandidat verliert die Partei 2 %, mit einem schwachen bis 1 %, ein starker bringt bis 2 % | gilt für alle Parteien und läuft über Bekanntheit und Beliebtheit im Wählermodell. National ist immer der Chef Spitzenkandidat, auch mit Amt, kommunal gilt Kandidat bei Kommunalwahlen |
| Ämter | ein Politiker hat ein Amt oder keines (Regierungschef, Minister, Bürgermeister, Vize) | bleibt, dazu der Oppositionsführer, in Israel ein gesetzliches Amt für den Chef der größten Oppositionspartei |
| Posten des Chefs | gibt es nicht, Ministerien bekommt der Erstbeste ohne Amt, mit etwas Zufall nach Alter | der Chef will Chef sein und nimmt immer den besten Posten, den die Partei gerade bekommen kann, also Ministerpräsident, sonst Verteidigung, Finanzen oder Äußeres, wenn die Partei eines davon bekommt (bei mehreren das, das in ihrer Rangfolge der Ressorts vorne liegt), sonst das stärkste Wunschressort der Partei. Das gilt für jeden Chef, egal welchen Typs, in der Opposition den Oppositionsführer. Kommunale Ämter übernimmt er nie. Die übrigen Posten verteilt er nach seinem Führungsstil (siehe Übergangen) |
| Kandidat bei Kommunalwahlen | der Spieler wählt frei aus seinem Personal ohne Amt | kandidieren kann, wer kein Amt hat, aus der Stadt kommt und höchstens Bekanntheit 50 hat, damit keine Spitzenleute in die Kommunalpolitik gehen. Dazu kommt der amtierende Bürgermeister in seiner Stadt, auch wenn er bekannter ist. Im Wählermodell zählt der Kandidat wie ein Spitzenkandidat, aber mit lokalen Werten. Der amtierende Bürgermeister hat in seiner Stadt Bekanntheit 100 und Beliebtheit +10 (Amtsbonus, S), alle anderen ihre normalen Werte. Ebenso der amtierende Vorsitz des Regionalrats in seiner Restregion. Mit nationalen Werten zog ein Bürgermeister mit Beliebtheit 50 gar nicht, im Kommunaltest fiel Tzurs Liste in Rischon von 9 auf 2 Sitze. Der Chef kandidiert nie. In den Restregionen gibt es keine Bürgermeisterwahl, der Kandidat wirkt dort wie im Original bei Landtagswahlen, und den Vorsitz des Regionalrats bestimmt die Koalition. Jeder kandidiert nur in einer Stadt, weil alle Städte am selben Tag wählen. Bei Konkurrenz entscheidet der Chef beim Ereignis Listen nach seinem Führungsstil (siehe Übergangen). Die Grenze bei der Bekanntheit gilt auch für Vize und den Vorsitz des Regionalrats. Bekommt der Kandidat vor der Wahl ein Amt, rückt der Nächste nach. Kleine Parteien haben so nicht überall einen Kandidaten und verzichten dort eher (siehe Antreten oder verzichten) |
| Entlassen | der Spieler kann jeden ohne Amt entlassen | bleibt, ärgert aber den Flügel des Entlassenen, und der Entlassene hat Groll gegen den Chef (siehe Groll gegen Personen) |

Übergangen

Wer übergangen wird, bekommt Groll gegen den Chef seiner Partei (siehe Groll gegen Personen). Übergangen werden kann man nur in der eigenen Partei. Der Chef wird nie übergangen, er nimmt sich vorher den besten Posten. Wer ihn übergehen will, muss ihn stürzen (siehe Chef).

| Schritt | Regel |
| --- | --- |
| Rang | alle, die den Posten haben dürfen, nach Politikerwert (3 × Bekanntheit + 2 × Beliebtheit), ohne den Chef. Haben dürfen heißt ohne Amt, alt genug und bei kommunalen Ämtern aus der Stadt oder Restregion |
| Plätze | so viele Plätze, wie die Partei erwartet, also ihr Sitzanteil an der Koalition mal 10 Ressorts, gerundet. Gibt der Verhandler Ressorts ab, um eine Koalition zu retten, sind seine Leute deshalb übergangen. Die Plätze sind die Ressorts der Partei, sortiert nach ihrer Rangfolge der Ressorts, fehlende Ressorts sind leere Plätze am Ende (siehe Wunschressorts). Für Karrieristen und Egoisten stehen Verteidigung, Finanzen und Äußeres gleichwertig vor allen anderen, auch vor dem ersten Wunschressort der Partei, weil sie auf Macht und Sichtbarkeit aus sind. Bekommt einer von ihnen das erste Wunschressort, während ein Rangniedrigerer eines der drei bekommt, kann er also übergangen sein. Danach kommt kein Amt. Bürgermeister, Vize und der Vorsitz des Regionalrats haben je Stadt oder Restregion nur einen Platz |
| Anspruch | Rang 1 hat Anspruch auf Platz 1, Rang 2 auf Platz 2 und so weiter, verschoben um die Toleranz seines Typs |
| Vergabe | der Chef verteilt nach seinem Führungsstil, bei Ämtern und Kandidaturen gleich. Ausgleichend nach Rang. Gefolgsleute zuerst zieht die Politiker seiner eigenen Gruppe (gleiches Milieu und gleicher Anteil) nach vorn. Hart schiebt Rivalen ans Ende, Rivale ist, wer einen Flügel anführt oder mindestens 80 % vom Politikerwert des Chefs hat und ihm nicht loyal ist. Loyal zum Chef ist nur ein Loyalist, dem der Chef näher ist als die Partei, er ist deshalb keine Bedrohung. Zusagen aus der Anwerbung werden zuerst erfüllt, wer dafür nach hinten rückt, kann übergangen sein. Minister werden wie im Original nie entlassen. Umgebildet wird nur bei einer Nachverhandlung (siehe Verhandlungen), und wer dabei sein Amt verliert, obwohl er nach Rang noch Anspruch hätte, ist übergangen |
| Groll | landet er hinter seinem Anspruch, bringt bei Ressorts jeder Platz +10, höchstens +20. Kein Amt trotz Anspruch bringt +30, keine Kandidatur trotz Anspruch +15. Dazu kommen die Faktoren von Typ und Anteil (siehe Werte je Typ) |
| gebrochene Zusage | +60 bei einem Amt, +30 bei einer Kandidatur, egal wo er im Rang steht. Gebrochen ist sie nur, wenn die Partei den Posten hatte und ihn einem anderen gab. Kommt sie gar nicht in die Regierung, verfällt die Zusage ohne Groll |

| Typ | Toleranz | heißt |
| --- | --- | --- |
| Loyalist | 1 | erwartet einen Platz weniger, als ihm nach Rang zusteht |
| Überzeugter | 1 | wie der Loyalist, ihm geht es um Inhalte |
| Strippenzieher | 1 | wie der Loyalist, seinen Teil holt er sich über Deals |
| Volkstribun | 0 | erwartet genau seinen Platz |
| Karrierist | 0 | erwartet genau seinen Platz |
| Egoist | −1 | erwartet einen Platz mehr, als ihm nach Rang zusteht. Sein Faktor für übergangen liegt deshalb bei ×1,5 statt ×2, sonst zählte seine Empfindlichkeit doppelt |

Beispiele für eine prinzipientreue Partei mit 3 Ressorts nach dem Chef

| Fall | Groll |
| --- | --- |
| Loyalist auf Rang 2 bekommt kein Ressort | Anspruch Platz 3, kein Amt, 30 × 0,5 = 15 |
| Loyalist auf Rang 2 bekommt Platz 3 | keiner |
| Karrierist auf Rang 1 bekommt Platz 3 | 2 Plätze, 20 × 1,5 = 30 |
| Egoist auf Rang 4 bekommt kein Ressort | Anspruch Platz 3, kein Amt, 30 × 1,5 = 45 |
| Egoist auf Rang 2 bekommt Platz 2 | Anspruch Platz 1, ein Platz, 10 × 1,5 = 15 |

Groll gegen Personen

Neben dem Groll gegen Parteien gibt es Groll gegen Parteichefs, und zwar gegen alle, nicht nur gegen den eigenen. Gegen andere Politiker gibt es keinen, mit zwei Ausnahmen. Ein Chef hat Groll gegen jeden, der ihn herausgefordert hat, und der wirkt, sobald der Herausforderer irgendwo selbst Chef wird. Dazu kommt der Groll beim Pokern (siehe Pokern), der zwischen Verhandler, Pokerndem und Verlierer liegt, auch kommunal. Er zählt in kommunalen Koalitionen wie national und bleibt an den Personen hängen, trifft man sich später national wieder, zählt er dort weiter. Hört einer als Chef auf, bleibt der Groll gegen ihn erhalten, bis er von selbst abgebaut ist. Neuer Groll kommt gegen ihn erst wieder dazu, wenn er erneut Chef wird.

| Punkt | Regel |
| --- | --- |
| Wirkung | wo Groll gegen eine Partei zählt (Austritt, Eintritt, Abwerben, Gründung), zählt der Groll gegen die Partei plus der Groll gegen ihren Chef. Wird ein früherer Chef woanders wieder Chef, zählt der alte Groll gegen ihn dort sofort mit |
| Koalition | hat ein Chef ab 60 Groll gegen den Chef einer anderen Partei, koaliert er nicht mit ihr, solange der dort Chef ist |
| Höhe | mit den Faktoren von Typ und Anteil für übergangen (siehe Werte je Typ) |
| Abbau | Grundwert −0,5 alle 4 Wochen, also etwa −6,5 im Jahr, weil persönliche Feindschaften länger halten als Groll gegen eine Partei. Ein Groll von 90 fällt damit erst nach gut 4,5 Jahren unter 60, also nach mehr als einer Wahlperiode. Noch längere Feindschaften wie die zwischen Lieberman und Netanyahu seit 2019 halten sich durch neue Kränkungen, die immer wieder dazukommen. Dazu kommt der Faktor dafür, wie nachtragend er ist (Tabelle unten), Pragmatische bauen doppelt so schnell ab, Kompromisslose halb so schnell |

| Anlass | Groll | gegen |
| --- | --- | --- |
| übergangen | +10 je Platz, +30 ohne Amt, +15 ohne Kandidatur (siehe Übergangen) | den eigenen Chef |
| gebrochene Zusage | +60 bei einem Amt, +30 bei einer Kandidatur | den Chef, der sie gegeben hat |
| aus der Partei entlassen, das geht wie im Original nur durch den Spieler und nur ohne Amt | +40 | den eigenen Chef |
| Herausforderung | +30 | der Verlierer gegen den Chef, der gewonnen hat, und der Chef gegen den Herausforderer, auch wenn der verloren hat |
| Abspaltung oder Neugründung durch einen früheren Parteifreund | +30 | der alte Chef gegen den Chef der neuen Partei. Bricht eine Partei die Koalition aus Kalkül, +30 beim Chef der Regierungspartei gegen ihren Chef (S, Entscheidung vom 3. Dezember 2026) |
| Entscheidung gegen eine Kernachse durch die eigene Partei oder eine Partei aus dem eigenen Lager | +15, zusätzlich zu den +30 gegen die Partei | deren Chef. Vom Gegner erwartet man nichts anderes, dort zählt nur der Groll gegen die Partei. Neben- und Randachsen zählen nie persönlich |
| Koalition mit einer Partei, die für sein Milieu verhasst ist (siehe Gegenreaktion), auch als Unterstützung einer Minderheitsregierung | +30 gegen die Partei und +30 gegen den Chef | jeden Chef, der mit ihr koaliert |

Wie nachtragend einer ist, ist eine eigene Eigenschaft jedes Politikers. Sie wird beim Zugang ausgewürfelt wie der Typ, und die Chancen hängen am Typ. Für echte Politiker wird sie in den Startdaten gesetzt, samt bekannter Feindschaften als Startwert. Lieberman wäre nachtragend und hätte 2015 schon Groll gegen Netanyahu.

| Stufe | Abbau | Rest, der bleibt |
| --- | --- | --- |
| versöhnlich | ×2 | nichts |
| normal | ×1 | nichts |
| nachtragend | ×0,5 | 50 % des Höchstwerts gegen diesen Chef, solange beide leben. Er bleibt damit immer nur eine Kränkung von der Koalitionssperre entfernt |

| Typ | versöhnlich | normal | nachtragend |
| --- | --- | --- | --- |
| Loyalist | 50 % | 40 % | 10 % |
| Strippenzieher | 50 % | 40 % | 10 % |
| Karrierist | 40 % | 50 % | 10 % |
| Überzeugter | 20 % | 50 % | 30 % |
| Volkstribun | 10 % | 40 % | 50 % |
| Egoist | 10 % | 30 % | 60 % |

Beim Karrieristen halbiert ein Amt von diesem Chef den Groll gegen ihn sofort, egal wie nachtragend er ist. Das Amt muss aber besser sein als sein Anspruch in der Partei, die es vergibt (siehe Übergangen). Hatte er dort nach Rang keinen Anspruch auf ein Amt, reicht jedes. Bekommt er nur, was ihm ohnehin zusteht, ändert sich nichts, denn sonst wäre er übergangen worden.

Vorbilder sind Scharon nach dem Abzug aus Gaza 2005 und Bennett nach der Koalition mit Raam 2021. Beide haben sich viele rechte Politiker persönlich zu Feinden gemacht, und das blieb an ihnen hängen, auch über die Partei hinaus. Für den Start 2015 werden bekannte Feindschaften als Startwerte eingetragen (Schritt 5, Startdaten).

Anwerben

| Punkt | Original | Mod |
| --- | --- | --- |
| Nähe | Summe der Abstände auf den 4 alten Achsen, ab 130 lehnt er ab | Abstand auf den 5 Achsen, gewichtet nach den Stufen seines Milieus (Kern 3, Neben 2, Rand 1) |
| Milieu | spielt keine Rolle | Verhältnis seines Milieus zu den Zielmilieus der Partei. Bei +2 und +1 leicht, bei 0 schwerer, bei −1 und −2 kommen nur Pragmatische |
| Anteil | spielt keine Rolle | Pragmatische gehen über größere Abstände als Prinzipientreue, Kompromisslose nur zu einer Partei in der Spanne ihres Milieus |
| Größe | ein Wert aus 5 × Bekanntheit plus Beliebtheit, geteilt durch 6, sperrt über der Grenze der Bedeutungsstufe der Partei, 30 bei Stufe 0 bis 70 bei Stufe 4, ab Stufe 5 keine Sperre. Die Stufe zählt +1 je Parlament mit Sitzen und +1 je Regierung | fällt weg, an ihre Stelle tritt die Aussicht (siehe Summe beim Beitritt) |
| Angebot | Zufall von 10 bis 40 % oder Geld, die Parteizentrale erhöht die Chance | statt Geld ein Amt oder eine Kandidatur, sofort oder als Zusage für nach der Wahl (gebrochene Zusage siehe Übergangen), bewertet nach der Gewichtung seines Typs. Die Parteizentrale bleibt ein kleiner Bonus |
| Bindung | wer schon in einer Partei ist, kommt schwerer | was er aufgibt, also Kandidatur, Aussicht auf ein Amt und die Treue seines Typs. Wer ein Amt hat, lässt sich wie im Original nicht abwerben, Parteilose haben keine Bindung |
| Ergebnis | Würfel | kein Würfel. Antwort wie in Block 1 aus der Summe beim Beitritt, der Spieler sieht vorher die Farbe |
| Wirkung | zieht die Position der Partei zu ihm, ein beliebter bringt landesweit bis etwa 1 % | keine Verschiebung und kein pauschaler Gewinn. Er mobilisiert die Anhänger der Partei in seinem Milieu und seiner Heimatregion (siehe Wahlbeteiligung und Mobilisierung) und wirkt über sein Milieu (siehe Kandidaten aus dem Milieu) |
| Computer | wirbt nie. Jede Woche tritt jeder ohne Amt mit 1 zu 1600 ohne Grund aus, Parteilose treten mit derselben Chance einer zufälligen Computerpartei bei, wenn die Nähe bis 70 ist | wirbt nach denselben Regeln (siehe Summe beim Beitritt) |

Zwei Seiten beim Beitritt

| Seite | wann | wie |
| --- | --- | --- |
| Politiker sucht selbst | Parteilose alle 4 Wochen, Mitglieder erst ab ihrer Grollschwelle (siehe Austritt) | er rechnet die Summe für jede Partei, die er auch wählen würde, und bewirbt sich bei der besten ab 0. Der Computer nimmt ihn, wenn er mehr bringt, als er an Groll der Übergangenen kostet, der Spieler entscheidet selbst |
| Partei wirbt | der Spieler jederzeit, je Politiker einmal pro Woche wie im Original. Der Computer, wenn er weniger Politiker hat als die Hälfte seiner Sitze oder ein bekannter Politiker passt | Angebot, Antwort und Gegenangebot wie in Block 1 |

Summe beim Beitritt

| Teil | Punkte |
| --- | --- |
| Nähe | Abstand auf den 5 Achsen, gewichtet nach den Stufen seines Milieus (Kern 3, Neben 2, Rand 1). Abstand 0 volles Plus, 50 nichts, ab 100 volles Minus, zusammen −20 bis +20, mal Inhaltegewicht seines Typs, wie Programm je Ressort |
| Milieu | Verhältnis seines Milieus zu den Zielmilieus der Partei mal 5, also −10 bis +10 (S). Bei −1 und −2 kommen nur Pragmatische |
| Aussicht | was er dort nach seinem Rang erwarten kann, Rang nach Politikerwert wie unter Übergangen. Die Partei erwartet in der Regierung ihren Sitzanteil an 61 mal das Gesamtgewicht von 20, im Schnitt 2 je Ressort, mal der Chance zu regieren. Ihr Chef nimmt eins, außer er wird Ministerpräsident. Ein Amt zählt +20, eine Kandidatur bei einer Kommunalwahl +10 (siehe Kandidat bei Kommunalwahlen), mal Ämtergewicht seines Typs. Knessetplätze bleiben namenlos und zählen nicht. So steht ein bekannter Politiker in einer kleinen Partei gleich hinter dem Chef und bekommt ihr erstes Ressort, in einer großen steht er weit hinten. Ohne Sitze und ohne echte Chance an der Hürde gibt es keine Aussicht |
| Angebot | Kandidatur bei einer Kommunalwahl +10, Amt sofort +20, als Zusage für nach der Wahl +20 mal der Chance zu regieren, mal Ämtergewicht seines Typs. Es ersetzt die Aussicht auf denselben Posten und zählt nicht zusätzlich |
| Bindung | nur bei der eigenen Partei, Treue +10 mal Bindung seines Typs (siehe Werte je Typ). Was er dort an Aussicht hat, steht schon in ihrer Summe |
| Groll | gegen die Partei und ihren Chef geteilt durch 4 als Minus, ab 30 kommt er nicht (siehe Eintritt) |
| Parteizentrale | kleiner Bonus wie bisher |
| Chance zu regieren | aus Block und Empfehlung. Vor einer Wahl ist es die Chance aus dem Messfehler der Umfrage wie bei der Hürde, dass die Parteien, die einen Kandidaten empfehlen würden, zusammen auf 61 Sitze kommen (siehe Wen der Präsident beauftragt). Sie gilt für seine eigene Partei und für jede Partei in seiner ersten Wahl, wer in der ersten Wahl beider Kandidaten steht, zählt beide Chancen zusammen. Nach einer Wahl, solange keine Regierung steht, zählen die echten Empfehlungen, dann ist es die Erfolgschance der ersten Wahl des Kandidaten mit dem ersten Auftrag |

| Ablauf | Regel |
| --- | --- |
| Vorauswahl | nur Parteien, die er auch wählen würde (Schmerzgrenzen seines Milieus und Anteils), Klientelparteien nur aus ihren Zielmilieus, dazu die Wünsche der Typen, etwa der Egoist, der ein Ministeramt vorzieht. Die Sperre des Originals nach Bekanntheit und Bedeutungsstufe fällt weg |
| Antwort | wie in Block 1, ja ab 0, Gegenangebot von −15 bis 0, sonst nein, der Strippenzieher erst ab +5. Dazu ein verdeckter Wert je Paar aus Politiker und Chef. Im Gegenangebot verlangt er ein besseres Amt, eine Kandidatur oder das Amt sofort statt als Zusage. Hat er mehrere Angebote, nimmt er das beste |
| Farbe | der Spieler sieht vorher die Farbe aus der Summe ohne verdeckten Wert. Grün heißt, es wäre seine beste Wahl, gelb, er käme, ginge aber lieber woandershin, rot, er kommt nicht |
| Computer | bietet das Kleinste, das ihn grün macht. Nimmt der Neue einem eigenen Politiker mindestens einen halben Posten weg, wirbt er ihn nur, wenn er mehr bringt, als es kostet. Er bringt seine erwarteten Sitze aus der Mobilisierung mal 5 wie in Block 3 und kostet den Groll des Übergangenen geteilt durch 4 (siehe Übergangen). Eine Zusage gibt er nur für einen Posten, auf den keiner seiner Leute Anspruch hat |

Chef und Rivalen beim Anwerben

Ob die Partei einen Rivalen holt, also einen, der mindestens 80 % vom Politikerwert des Chefs hätte und ihm nicht loyal ist (siehe Übergangen), entscheidet der Typ des Chefs. Inhaltlich nahe heißt dabei mindestens die halbe Nähe wie beim Beitritt, also +10 von +20, gewichtet nach den Stufen des Milieus des Chefs (S).

| Typ des Chefs | holt einen Rivalen |
| --- | --- |
| Egoist | nie, er will keine Konkurrenz |
| Volkstribun | nie, er will die Bühne allein |
| Karrierist | nur, wenn der Neue der Partei mehr bringt, als ihn die Spitze kosten könnte. Der Neue bringt seine Sitze aus der Mobilisierung mal 5, die Spitze kostet +20 mal Ämtergewicht, mal der Chance, dass der Neue ihn herausfordert und gewinnt (siehe Gegen den Chef) |
| Strippenzieher | wie der Karrierist, er rechnet den Deal |
| Überzeugter | ja, wenn der Neue ihm inhaltlich nahe steht, sonst nicht |
| Loyalist | ja, ohne Abzug für die Konkurrenz. Ist der Neue deutlich bekannter, hat also einen höheren Politikerwert, und steht ihm inhaltlich nahe, bietet er ihm die Spitze an |

| Wechsel an der Spitze | Regel |
| --- | --- |
| Angebot | die Spitze zählt für den Neuen wie in Block 3, +20 mal Ämtergewicht, beim Egoisten dreifach |
| alter Chef | nimmt den besten Posten, den die Partei danach bekommen kann, und hat keinen Groll, weil er die Spitze freiwillig abgibt |
| Loyalität danach | er ist Loyalist, und der neue Chef steht ihm inhaltlich näher als die Partei. Damit gilt er als loyal zum Chef (siehe Übergangen), ist kein Rivale und fordert nie heraus. Verliert die Partei und driftet der neue Chef inhaltlich weg, endet die Loyalität nach derselben Regel von selbst |

So bremsen die Egos von beiden Seiten. Egoistische Chefs holen keine Stars, und Stars mit eigenem Ego gehen nicht unter einen anderen. Vorbild für einen Chef, der sich einem Bekannteren unterordnet, ist Ya'alon, der 2019 mit Telem zu Gantz ging und sich hinter ihm einordnete.

Vorbild ist Galant. Ende 2014 ging er als Nummer 2 zu Kulanu und wurde Bauminister, im Likud hätte er weit hinten gestanden. Anfang 2019 brach Kulanu in den Umfragen ein, seine Aussicht dort war weg, und er wechselte zum Likud. Im Original hätte die Sperre ihn gar nicht zu Kulanu gelassen, eine neue Partei hat dort Bedeutungsstufe 0.

Austritt

| Punkt | Original | Mod |
| --- | --- | --- |
| Auslöser | jede Woche 1 zu 1600 für jeden ohne Amt, also etwa 3 % im Jahr, laut Meldung "aus noch ungeklärten Gründen" | kein Zufall. Ausgetreten wird nur mit gutem Grund, also wenn sich Groll angesammelt hat |
| Groll | gibt es nicht | ein Wert von 0 bis 100 gegen jede Partei, nicht nur gegen die eigene, dazu Groll gegen einzelne Politiker (siehe Groll gegen Personen). Übergangen werden kann er nur in der eigenen Partei (siehe Übergangen). Eine Entscheidung einer Partei gegen seine Position (Abstimmung, Zugeständnis in einer Verhandlung, neue Haltung) bringt Groll gegen diese Partei, +30 auf einer Kernachse seines Milieus, +15 auf einer Nebenachse und +5 auf einer Randachse. Über die Achsen eines Gesetzes stapelt sich das nicht, die stärkste Achse zählt voll und jede weitere ein Viertel, wie bei roten Linien und Stimmung. Das gilt auch für den Groll gegen den Chef und für den Groll der Gruppen (Entscheidung vom 4. Dezember 2026). Bringt eine Partei das Gesetz selbst ein, zählt schon das Einbringen gegen sie voll (Kernachse +30), und die Abstimmung zählt danach noch einmal voll. Ein Prinzipientreuer geht damit nach der Abstimmung, wenn ihm eine andere Partei passt. So führt eine große Entscheidung allein zum Austritt, kleinere erst zusammen. Sein Anteil wirkt wie beim Ärger (pragmatisch ×0,5, prinzipientreu ×1, kompromisslos ×2) |
| Abklingen | gibt es nicht | alle 4 Wochen −5, bei Pragmatischen doppelt so schnell, bei Kompromisslosen halb so schnell |
| Austritt | sofort parteilos | ab Groll 60 gegen die eigene Partei (je Typ anders, siehe Werte je Typ), wenn ihm eine andere Partei passt (siehe Eintritt) oder er gründen kann. Ab Groll 80 tritt er auch ohne Alternative aus, wird parteilos und sucht später nach den Regeln für den Eintritt eine neue Partei. Unter 80 und ohne Alternative bleibt er und kommt als Anführer in Frage, wenn seine Gruppe Teil eines Flügels wird. Für die alte Partei gilt danach dieselbe Regel wie für alle anderen (siehe Eintritt) |
| Parteilose | treten mit derselben Chance einer zufälligen nahen Computerpartei bei | siehe Eintritt |
| Meldung | Streit als Grund | die Meldung nennt den Grund, also die Entscheidung oder den Posten |

Eintritt

| Punkt | Original | Mod |
| --- | --- | --- |
| Wer | Parteilose treten mit 1 zu 1600 je Woche einer zufälligen nahen Computerpartei bei | jeder Parteilose sucht eine Partei, sonst wäre er kein Politiker. Geprüft wird alle 4 Wochen, aber nur in den 26 Wochen vor dem Ereignis Listen einer Knessetwahl, weil Quereinsteiger vor Wahlen kommen. Parteien werben jederzeit (siehe Anwerben) |
| welche Partei passt | Summe der Abstände auf den alten Achsen bis 70 | eine Partei, die von seiner eigenen Position aus innerhalb der Schmerzgrenzen liegt, die für sein Milieu und seinen Anteil gelten (siehe Gewichte und Schmerzgrenzen) und gegen die sein Groll unter 30 liegt. Eine Partei mit Rat nimmt niemanden auf, der schon in einer anderen Partei war (siehe Chef). Pragmatische finden so leichter eine Partei als Kompromisslose |
| Wahl | die erste passende nach Zufall | die Partei mit der höchsten Summe ab 0 (siehe Summe beim Beitritt), bei ihr bewirbt er sich. Der Computer nimmt ihn, wenn er mehr bringt, als er an Groll der Übergangenen kostet. Ein Angebot beim Anwerben kann die Wahl verschieben |
| Spielerpartei |  | er bewirbt sich, und der Spieler nimmt ihn an oder lehnt ab |
| keine passt |  | er bleibt parteilos und kommt für eine Gründung in Frage (siehe Gründung durch Parteilose) |

Wie die Typen das verändern, etwa ein Egoist, der lieber auf ein gutes Angebot wartet, kommt mit den Typen.

#### Zugang und Abgang (Entwurf für Schritt 5)

Geprüft wird alle 4 Wochen. Alle Werte sind Startwerte, im Verlaufstest wird geprüft, ob der Bestand stabil bleibt.

Zugang

| Weg | Wann | Wer entsteht |
| --- | --- | --- |
| Milieu | jedes Milieu hat in jeder Region jedes Jahr eine Chance nach seiner Größe dort, etwa ein neuer Politiker je 2,5 Mio. Menschen, landesweit also etwa 3 im Jahr | ein Parteiloser aus diesem Milieu mit dieser Heimatregion, jeder Dritte davon ein bekannter Quereinsteiger (siehe Quereinsteiger). Er sucht sich eine Partei oder wird angeworben (siehe Anwerben) |
| Partei | jede Partei hat jedes Jahr eine Chance von 2 % je Sitz (ohne Sitze nach Umfrage), solange sie weniger Politiker hat als die Hälfte ihrer Sitze, mindestens 1. Der Likud mit 30 Sitzen kommt so auf höchstens 15, Meretz mit 5 auf 2. Vorläufig, abgeglichen wird mit dem Bestand der großen Parteien im Original | Parteinachwuchs, Heimatregion nach der Stärke der Partei in den Regionen, Milieu und Anteil nach ihren Wählern dort. Hat die Partei einen Flügel ohne Anführer, wird der nächste Nachwuchs dessen Anführer (siehe Abspaltung) |
| Bedarf | wie im Original, wenn die Partei einen Posten gewinnt und niemand ihn übernehmen kann | ein Mitglied für den Posten, bei kommunalen Posten aus der Stadt oder Restregion, sonst wie beim Weg Partei. In den Restregionen gilt das auch für den Vorsitz des Regionalrats, weil ihn dort die Koalition bestimmt. Einen Bürgermeister erzeugt der Bedarf nie, weil man ohne Kandidaten keine Bürgermeisterwahl gewinnt |

Kandidaturen lösen keinen Bedarf aus, sonst hätte jede Partei überall einen Kandidaten.

Quereinsteiger

Jeder dritte Neue auf dem Weg Milieu ist ein bekannter Quereinsteiger, landesweit also etwa einer im Jahr. Dazu kommt der Generalstabschef, der in zwei von drei Fällen in die Politik geht. Bekanntheit, Alter und Lebenslauf richten sich nach der Herkunft, Position, Anteil und Typ wie bei allen anderen.

| Herkunft | Chance | Mindestalter | Bekanntheit | Besonderheit | Vorbild |
| --- | --- | --- | --- | --- | --- |
| Armee und Sicherheitsdienste | 40 % | 50 | 30 bis 60 | nur aus Milieus mit Wehrdienst, also nicht Ultraorthodoxe und arabische Bürger. 3 Jahre Abkühlung, in der er weder eintreten noch gründen darf | Ashkenazi, Ya'alon |
| Medien | 30 % | 35 | 40 bis 80 |  | Lapid, Yachimovich |
| Wirtschaft | 30 % | 40 | 20 bis 50 |  | Gabbay |
| Generalstabschef | alle 4 Jahre, mit einer Chance von zwei Dritteln | 55 | 70 bis 80 | 3 Jahre Abkühlung nach dem Amtsende. Zum Start 2015 ist Gantz in der Abkühlung bis Februar 2018 | Gantz, Eisenkot |

Das Alter ist wie bei allen das Mindestalter plus zwei Würfe von je 0 bis 7 Jahren. Quereinsteiger starten mit einer Beliebtheit von 45 bis 65, weil sie bekannt sind, aber noch keinen politischen Ballast haben. Protestführer kommen nicht auf diesem Weg, sondern nach einem großen Protest. Sie werden mit den Protesten bei den Ereignissen in Schritt 9 gebaut.

| Wert | Regel |
| --- | --- |
| Alter | Mindestalter plus zwei Würfe von je 0 bis 7 Jahren, im Mittel also 7 Jahre darüber und höchstens 14. Mindestalter 35 für Regierungsposten aus dem Bedarf, also Minister, Vize-Bürgermeister und Vorsitz eines Regionalrats, sonst 21, weil man erst ab 21 in die Knesset gewählt werden kann. Neue Minister sind damit im Mittel 42 (Bennett, Shaked, Sa'ar, Kahlon und Lapid waren beim ersten Ministeramt im Mittel 44) |
| Anteil | nach der Verteilung im Milieu, beim Weg Partei nach ihren Wählern im Milieu, ohne Gewichtung. Pragmatisch heißt gemäßigt im eigenen Milieu und nicht unideologisch, ein pragmatischer Ultraorthodoxer bleibt in der Spanne seines Milieus. Boykott zählt nicht |
| Position | Weg Milieu per Zufall in der Spanne seines Milieus (siehe Spannen je Milieu), Pragmatische nahe der Mitte der Spanne, Kompromisslose an dem Ende, das weiter von 0 weg liegt. Weg Partei und Bedarf die Position der Partei plus je Achse zwei Würfe von je −15 bis +15, zusammen also höchstens ±30 und meist nahe an der Partei, begrenzt auf die Spanne seines Milieus. So liegt gut die Hälfte innerhalb von ±10 und neun von zehn innerhalb von ±20, bei den Startpolitikern sind es zwei Drittel und neun von zehn. Gleichmäßig ±25 wie im Original gäbe nur 40 % innerhalb von ±10. Parteinachwuchs ist nie Ausreißer (siehe Ausreißer). Danach bleibt die Position eines Politikers fest, wie im Original, wo sie nur der Editor ändert |
| Typ | Chance nach seinem Anteil (siehe Typ nach Anteil unten). Karrieristen sind meist pragmatisch, Überzeugte und Volkstribune meist kompromisslos |
| Bekanntheit, Beliebtheit | Bekanntheit 1 bis 10 wie im Original, bei Quereinsteigern nach Herkunft. Beliebtheit 40 bis 60 statt 1 bis 99, bei Quereinsteigern 45 bis 65, weil ein Unbekannter weder beliebt noch verhasst ist. Im Amt steigt die Bekanntheit wie im Original schnell, der Bedarf braucht deshalb keinen höheren Startwert. Wie sich beide danach entwickeln, kommt mit Bekanntheit, Beliebtheit und Skandale |
| Geschlecht | Anteil der Frauen je Milieu (siehe Namen und Frauenanteil), bei den Ultraorthodoxen 0, weil ihre Parteien keine Frauen aufstellen |

Ausreißer

Jeder zehnte Neue auf dem Weg Milieu ist ein Ausreißer. So entstehen Figuren, die es in jedem Milieu gibt, aber selten, etwa ein russischsprachiger Siedler oder ein jüdischer Kommunist. Parteinachwuchs ist nie Ausreißer, er wächst in der Partei auf und liegt nahe an ihr.

| Punkt | Regel |
| --- | --- |
| fremdes Milieu | per Zufall ein anderes Milieu aus seiner Region, gewichtet nach dessen Größe dort |
| Position | auf den Kern- und Nebenachsen des fremden Milieus in dessen Spanne, auf den übrigen Achsen in der Spanne seines eigenen. Ein Russischsprachiger aus Judäa und Samaria bekommt so meist die Nationalreligiösen, wird bei Sicherheit, Nation und Religion zum Siedler und bleibt bei Wirtschaft und Freiheit russischsprachig. Ein Neuer aus dem Zentrum in Haifa bekommt manchmal die arabischen Bürger, übernimmt deren Positionen bei Nation, Sicherheit und Wirtschaft und bleibt bei Religion und Freiheit säkular und liberal. Bekäme er alle Achsen aus der fremden Spanne, landete er meist bei Ta'al oder Raam statt bei Hadash, weil die Spanne der arabischen Bürger bei Religion von −50 bis +50 reicht |
| Lager | beim Eintritt zählt für die Vorauswahl das fremde Milieu. Sonst käme der jüdische Kommunist als Prinzipientreuer nie zu Hadash, weil Zentrum und arabische Bürger bei −1 stehen |
| eigenes Milieu | bestimmt wie bei allen, welche Achsen ihm wichtig sind, seine Schmerzgrenzen, Kandidaten aus dem Milieu und seine Gruppe |
| Partei | sucht er sich wie alle nach dem Abstand auf den Achsen |
| Start | Elkin mit der Spanne der Nationalreligiösen, Khenin mit der der arabischen Bürger. Feiglin ist die einzige Ausnahme, weil Zehut außerhalb aller Spannen liegt und ihr Chef zu ihr passen muss |

Typ nach Anteil

| Typ | pragmatisch | prinzipientreu | kompromisslos |
| --- | --- | --- | --- |
| Loyalist | 30 % | 35 % | 20 % |
| Karrierist | 40 % | 20 % | 5 % |
| Egoist | 10 % | 10 % | 10 % |
| Überzeugter | 5 % | 25 % | 40 % |
| Volkstribun | 5 % | 5 % | 20 % |
| Strippenzieher | 10 % | 5 % | 5 % |

Gezogen wird erst der Anteil, dann der Typ. Über alle Neuen gemittelt bleiben die Typen etwa so häufig wie vorher (Loyalist etwa 30 %, Karrierist 24 %, Überzeugter 21 %, Egoist 10 %, Volkstribun 8 %, Strippenzieher 7 %).

#### Namen und Frauenanteil (Schritt 11)

Beim Spawn wird erst das Geschlecht nach dem Anteil des Milieus gezogen, dann Vorname nach Milieu und Geschlecht und Nachname nach Milieu. Je Milieu gibt es drei Pools (Vornamen Männer, Vornamen Frauen, Nachnamen), bei den Ultraorthodoxen zwei. Entspricht eine Kombination einem bekannten echten Politiker, wird neu gezogen. Die Anteile sind (S) aus den Fraktionen der Knesset abgeleitet, nach Sitzen gemittelt ergeben sie etwa 25 %, 2015 waren es 30 von 120 (Schritt 11 Namen und Frauenanteil v1).

| Milieu | Anteil Frauen | Grundlage |
| --- | --- | --- |
| Säkulares Zentrum | 40 % | Yesh Atid 2015 4 von 11, 2022 9 von 24, Awoda 2022 3 von 4 ([IDI](https://en.idi.org.il/articles/46412)) |
| Säkulare Peripherie | 25 % | Likud 2015 mit Nachrückern 8 von 30, Kulanu 4 von 10 |
| Traditionelle | 20 % | Likud 2026 4 von 27, Shas 0 ([IDI](https://en.idi.org.il/articles/67113)) |
| Nationalreligiöse | 15 % | Jüdisches Heim 2015 mit Shaked und Mualem |
| Ultraorthodoxe | 0 % | Shas und UTJ stellen keine Frauen auf |
| Russischsprachige | 30 % | Yisrael Beiteinu 2015 mit 2 Frauen bei 6 Sitzen |
| Arabische Bürger | 12 % | Vereinte Liste 2015 mit 2 Frauen bei 13 Sitzen |
| Drusen | 5 % | erste drusische Abgeordnete 2019 |

Ein Politiker bekommt Vorname nach Milieu und Geschlecht und Nachname nach Milieu. Eine Kombination, die einem bekannten echten Politiker entspricht, wird neu gezogen (Prüfliste in den Daten). Je Pool 15 Vornamen je Geschlecht und 20 Nachnamen, das ergibt je Milieu 300 Kombinationen je Geschlecht.

##### Säkulares Zentrum

| Pool | Namen |
| --- | --- |
| Männer | Yoav, Itai, Omer, Noam, Amit, Gil, Ron, Tal, Uri, Eyal, Nadav, Assaf, Ido, Yonatan, Erez |
| Frauen | Noa, Michal, Tamar, Yael, Shira, Maya, Dana, Keren, Inbal, Hila, Noga, Efrat, Sivan, Lior, Ayelet |
| Nachnamen | Ben-Ami, Goldberg, Shapira, Katz, Levin, Barak, Golan, Harel, Segal, Rosen, Friedman, Ofer, Carmeli, Bar-On, Weiss, Alon, Peled, Tamir, Sharon, Eldar |

##### Säkulare Peripherie

| Pool | Namen |
| --- | --- |
| Männer | Moshe, Avi, Eli, Yossi, Shlomo, Haim, Meir, Kobi, Ronen, Shimon, Asher, Moti, Dudu, Nissim, Yaakov |
| Frauen | Orly, Sigal, Limor, Ortal, Moran, Revital, Sarit, Galit, Merav, Liat, Hagit, Osnat, Shiri, Rinat, Tali |
| Nachnamen | Cohen, Levi, Peretz, Biton, Dahan, Ohayon, Azulay, Amsalem, Vaknin, Malka, Ohana, Elbaz, Hadad, Gabay, Edri, Amar, Abutbul, Swisa, Ben-David, Mizrahi |

##### Traditionelle

| Pool | Namen |
| --- | --- |
| Männer | David, Yosef, Avraham, Yitzhak, Ofer, Amir, Itzik, Benny, Shai, Rafi, Nir, Zion, Raz, Elad, Liran |
| Frauen | Rachel, Sarah, Ilana, Esti, Anat, Miri, Sima, Yafit, Hadas, Adi, Shoshana, Ruti, Ofra, Karin, Orna |
| Nachnamen | Zohar, Shitrit, Ben-Hamo, Buskila, Turgeman, Ifergan, Atias, Harush, Yemini, Damari, Tzadok, Sasson, Shaul, Nahum, Avraham, Yehuda, Elmaliah, Ben-Shimon, Saban, Kadosh |

##### Nationalreligiöse

| Pool | Namen |
| --- | --- |
| Männer | Elyashiv, Yehuda, Akiva, Avishai, Hillel, Netanel, Yedidya, Amichai, Ariel, Matan, Uriel, Shmuel, Yair, Neria, Itamar |
| Frauen | Orit, Tehila, Avital, Yifat, Chana, Moriya, Hodaya, Emuna, Naama, Tzofia, Shlomit, Elisheva, Ayala, Racheli, Hallel |
| Nachnamen | Levinstein, Ben-Zion, Amitai, Kaplan, Weinberg, Halevi, Elboim, Neeman, Ben-Nun, Hirsch, Klein, Yaari, Rapaport, Sela, Ben-Yishai, Zilberman, Wolpe, Rubinstein, Elitzur, Hecht |

##### Ultraorthodoxe

| Pool | Namen |
| --- | --- |
| Männer | Yaakov, Moshe, Yisrael, Menachem, Aharon, Meir, Yitzhak, Shmuel, Eliezer, Pinchas, Yehoshua, Baruch, Mordechai, Chaim, Nachman |
| Frauen | keine, Anteil 0 % |
| Nachnamen | Halberstam, Horowitz, Goldstein, Stern, Wolf, Gutman, Feldman, Reich, Kahana, Schneider, Rosenberg, Teitelbaum, Breuer, Lerner, Kornfeld, Abergel, Toledano, Ben-Tzur, Mazuz, Elbaz |

##### Russischsprachige

| Pool | Namen |
| --- | --- |
| Männer | Dmitri, Alexander, Sergei, Vladimir, Yevgeny, Igor, Mikhail, Oleg, Pavel, Andrei, Boris, Leonid, Roman, Konstantin, Ilya |
| Frauen | Yulia, Elena, Natalia, Olga, Svetlana, Irina, Anna, Tatiana, Marina, Ksenia, Alina, Ekaterina, Sofia, Victoria, Larisa |
| Nachnamen | Kogan, Rabinovich, Shteinberg, Zaltsman, Gorelik, Leibovich, Polyakov, Kaminsky, Brodsky, Gurevich, Fridman, Levitan, Orlov, Volkov, Novikov, Shulman, Berkovich, Margolin, Kuznetsov, Gelfand |

##### Arabische Bürger

| Pool | Namen |
| --- | --- |
| Männer | Mohammed, Ahmad, Mahmoud, Youssef, Ibrahim, Khaled, Sami, Walid, Jamal, Bassam, Fadi, Ayman, Nasser, Tarek, Issa |
| Frauen | Aida, Rania, Samah, Nour, Hiba, Lina, Maysa, Abeer, Suha, Reem, Nadia, Iman, Hanan, Amal, Salwa |
| Nachnamen | Masarwa, Jabareen, Mahajna, Ghanem, Khatib, Agbaria, Abu Ras, Haj Yahya, Diab, Kassem, Awad, Hamdan, Saadi, Abu Arar, Shehadeh, Darawshe, Taha, Yassin, Sabbagh, Haddad |

##### Drusen

| Pool | Namen |
| --- | --- |
| Männer | Akram, Ayoob, Salah, Majalli, Hamad, Fares, Nabil, Shakib, Rafik, Kamal, Saleh, Hamza, Wahib, Jaber, Fuad |
| Frauen | Gadeer, Rim, Hiyam, Suad, Najwa, Fida, Wafa, Samira, Ibtisam, Afaf, Lamis, Rana, Shirin, Wijdan, Nisreen |
| Nachnamen | Halabi, Kheir, Hasson, Amer, Tarif, Kabalan, Asad, Mansour, Abu Rukun, Kheireddine, Marai, Faraj, Salameh, Mullah, Abu Shah, Nasr ad-Din, Zaher, Hamoud, Sweid, Badr |

Abgang

| Punkt | Original | Mod |
| --- | --- | --- |
| Tod | jede Woche eine Chance nach Alter, im Jahr von 0,3 % unter 30 bis 11,5 % ab 100. Für Junge zu hoch, für Alte zu niedrig | nach der Tabelle unten. Liegt die Lebenserwartung seines Milieus ein Jahr unter dem Schnitt des Landes, steigt die Chance um 10 %, liegt sie darüber, sinkt sie um 10 % |
| Todesart | unter 65 Unfall, Krankheit oder Mord, danach natürlich | unter 65 zu 85 % Krankheit und zu 15 % Unfall (S), danach natürlich. Mord gibt es nicht mehr aus Zufall, nur als Anschlag auf einen Politiker (siehe Proteste und Unruhen unter Zustandsdaten 2015) |
| Ruhestand | gibt es nicht | ab 70 und nur ohne Amt, Chance nach der Tabelle unten, für Parteilose doppelt |
| nach dem Ruhestand |  | lebt weiter und tut nichts mehr. Kein Amt, keine Kandidatur, kein Anwerben, zählt nicht zum Bestand der Partei. Stirbt er, kommt eine Nachricht, Lebenslauf und Chronik bleiben |

| Alter | Tod im Jahr, Original | Tod im Jahr, Mod | Ruhestand je 4 Wochen | Ruhestand im Jahr etwa |
| --- | --- | --- | --- | --- |
| unter 30 | 0,3 % | 0,05 % |  |  |
| 30 bis 39 | 0,6 % | 0,1 % |  |  |
| 40 bis 49 | 0,9 % | 0,2 % |  |  |
| 50 bis 59 | 1,5 % | 0,4 % |  |  |
| 60 bis 69 | 2,4 % | 1 % |  |  |
| 70 bis 74 | 3 % | 2 % | 1 % | 12 % |
| 75 bis 79 | 3,6 % | 3,5 % | 2 % | 23 % |
| 80 bis 84 | 4,5 % | 6 % | 4 % | 41 % |
| 85 bis 89 | 5,9 % | 11 % | 4 % | 41 % |
| ab 90 | 8,8 bis 11,5 % | 20 % | 4 % | 41 % |

Die Sterbewerte im Mod folgen grob westlichen Sterbetafeln und werden bei den Startdaten mit den Zahlen des israelischen Statistikamts abgeglichen. Die 10 % je Jahr Lebenserwartung passen dazu, weil sich das Sterberisiko mit dem Alter etwa alle 8 Jahre verdoppelt.

#### Bekanntheit und Beliebtheit (Entwurf für Schritt 5)

Bekanntheit

Wie im Original hat die Bekanntheit jede Woche eine Chance auf +1, je bekannter einer schon ist, desto seltener (Tabelle unten). Dazu hat jeder jede Woche eine Chance von 1 zu 52 auf +1. Neu ist, dass jeder Posten eine Obergrenze hat, bis zu der er wächst. Mit Posten gelten beide Chancen bis zur Grenze des Postens, ohne Posten nur die Chance von 1 zu 52 bis 30. Der Parteichef zählt dafür wie ein Amt. Großveranstaltungen bringen zusätzliche Wochen, für den Chef zwei je Veranstaltung, für den Kandidaten vor Ort höchstens eine halbe (siehe Zugkraft bei Großveranstaltungen).

| Bekanntheit | Chance je Woche | Punkte im Jahr | mit Propaganda Center Stufe 1 | mit Propaganda Center Stufe 2 |
| --- | --- | --- | --- | --- |
| unter 10 | 1 zu 2 | 26 | 32,5 | 39 |
| 10 bis 29 | 1 zu 3 | 17,3 | 21,7 | 26 |
| 30 bis 49 | 1 zu 4 | 13 | 16,3 | 19,5 |
| 50 bis 69 | 1 zu 6 | 8,7 | 10,8 | 13 |
| 70 bis 79 | 1 zu 8 | 6,5 | 8,1 | 9,8 |
| 80 bis 89 | 1 zu 10 | 5,2 | 6,5 | 7,8 |
| 90 bis 98 | 1 zu 30 | 1,7 | 2,2 | 2,6 |
| für jeden dazu | 1 zu 52 | 1 | 1,25 | 1,5 |

| Posten | wächst bis |
| --- | --- |
| Ministerpräsident, Wechsel-Ministerpräsident | 99 |
| Staatspräsident | 95 |
| Oppositionsführer, Minister für Finanzen, Verteidigung oder Äußeres | 90 |
| übrige Minister | 80 |
| Bürgermeister von Jerusalem, Tel Aviv oder Haifa, Parteichef ohne Amt nach Sitzen (siehe unten) | 70 |
| Bürgermeister der übrigen Städte | 55 |
| Vorsitz eines Regionalrats | 45 |
| Vize-Bürgermeister | 35 |
| ohne Amt | 30 unter der Grenze des Chefs nach Parteistärke, mindestens 30. In einer Partei ohne Sitz und ohne Partei 20. Dazu +1 im Jahr wie im Original (Entscheidung vom 4. Dezember 2026) |

Liegt einer über der Grenze seines jetzigen Postens, sinkt seine Bekanntheit um 2 im Jahr, aber nie unter 80 % seines Höchstwerts. Der Parteichef ohne Amt wächst nach den Sitzen seiner Partei in der Knesset, ab 15 bis 80, ab 10 bis 70, ab 7 bis 60, ab 4 bis 50, mit 1 bis 3 bis 40, ohne Sitz bis 30 wie ohne Amt (S, Entscheidung vom 4. Dezember 2026). Vorher wuchs jeder Parteichef bis 70, auch Marzel als Chef von Otzma ohne Sitz. Ein früherer Ministerpräsident mit 99 bleibt so bei mindestens 79, ein früherer Minister mit 80 bei mindestens 64.

Beliebtheit

Die Beliebtheit bleibt ein landesweiter Wert, einen Wert je Milieu gibt es weiter nicht. Statt des Zufalls aus dem Original bewegt sie sich nach dem, was ein Politiker tut und erlebt, und kehrt danach langsam zu seinem Ruhewert zurück. Der Ruhewert selbst wandert langsam mit, bleibt aber in festen Grenzen. So kann sie nicht eskalieren.

| Punkt | Regel |
| --- | --- |
| Ruhewert | der Startwert beim Zugang (40 bis 60, Quereinsteiger 45 bis 65), für echte Politiker aus den Startdaten. Ist kurz vor dem Start etwas passiert, haben echte Politiker neben dem Ruhewert einen eigenen aktuellen Startwert, etwa Lieberman mit Ruhewert 65 und Startwert 50 nach den Ermittlungen gegen Yisrael Beiteinu im Dezember 2014 (S). Er steht für seinen Ruf und wandert mit. Ein Viertel jedes Stoßes aus der Tabelle unten geht dauerhaft in den Ruhewert, der Rest klingt ab. Der Ruhewert bleibt zwischen 20 und 80. Eine Wahlniederlage mit −10 kostet also dauerhaft 2,5, und wer immer wieder gewinnt oder immer wieder in Skandale gerät, verändert seinen Ruf |
| Rückkehr | alle 4 Wochen schließen sich 5 % des Abstands zum Ruhewert, ein Ausschlag halbiert sich also in gut einem Jahr. Mit Propaganda Center der Stufe 1 oder 2 schließen sich unter dem Ruhewert 7,5 % oder 10 % (siehe Gebäude) |
| Grenzen | 1 bis 99, und nie mehr als 40 Punkte vom Ruhewert entfernt |

| Anlass | wen es trifft | Wirkung |
| --- | --- | --- |
| Wahlergebnis | den Spitzenkandidaten | +1 je Sitz über der Erwartung, −1 je Sitz darunter, höchstens 10 in jede Richtung. Erwartung ist der Schnitt der letzten 3 öffentlichen Umfragen, bei gemeinsamen Listen nach dem Anteil der Partei an den Sitzen der Liste. Ein erwarteter Verlust steckt schon in der Beliebtheit, Lapid lag 2015 schon im Januar bei 9 Sitzen, Netanyahu holte 30 statt der 22 aus der letzten Umfrage. Gegen die alten Sitze gerechnet verlor Lapid nach der Startwahl 9 Punkte und Kahlon gewann 10 (Entscheidung vom 4. Dezember 2026) |
| Kommunalwahl | den Kandidaten | +5, wenn er Bürgermeister wird, −3, wenn er verliert |
| neuer Chef | wer eine Herausforderung gewinnt oder als Nachfolger Chef wird | +5 als Vertrauensvorschuss |
| Regierungsbilanz alle 4 Wochen | den Ministerpräsidenten | +1, wenn die Zufriedenheit der Milieus im Schnitt (nach Größe gewichtet) um mindestens 2 Punkte gestiegen ist, −1, wenn sie um mindestens 2 gefallen ist |
| Gesetz aus seinem Ressort beschlossen | den Minister | +2, wenn es die Zufriedenheit der Milieus im Schnitt hebt, −2, wenn es sie senkt |
| Koalition mit einer Partei, die für eigene Zielmilieus verhasst ist (siehe Gegenreaktion), auch als Unterstützung einer Minderheitsregierung | den Chef | −10 |
| Abnutzung | den Ministerpräsidenten | je volles Jahr im Amt sinkt sein Ruhewert um 1, höchstens um 10. Ohne das Amt erholt er sich um 1 im Jahr |
| Ereignisse | jeden Politiker, auch ohne Amt | gute und schlechte, etwa ein starker Auftritt, eine gute Tat oder ein Skandal. Skandale siehe Skandale (Schritt 9d), gute Taten und PR-Aktionen siehe Gute Taten und PR-Aktionen (Schritt 9e), beim Volkstribun wirken sie anderthalbfach |
| Gebäude | Politiker jeder Partei mit Propaganda Center | Bekanntheit wächst schneller, Rückkehr zum Ruhewert von unten schneller (siehe Gebäude) |

Nachwuchs wird so über Ereignisse beliebter, über einen Sieg bei der Kommunalwahl und über gute Arbeit als Minister. Eine Bilanz für Bürgermeister gibt es nicht, weil Stadtregierungen keine politische Wirkung haben (siehe Kommunalwahlen und Regionen). Wer kein Amt hat, bleibt meist nahe an seinem Ruf, das passt zu Hinterbänklern, die kaum jemand kennt.

#### Skandale (Schritt 9d)

Der Skandal des Originals (1 zu 14 je Woche, bloßer Wählerverlust) fällt weg. Skandale treffen Politiker, nicht Parteien, und ein Korruptionsfall zieht sich über Jahre. Seit 1993 muss ein Minister nach der Anklage gehen, wie Deri unter Rabin, der Ministerpräsident erst nach rechtskräftigem Urteil ([Jerusalem Post](https://m.jpost.com/israel/background-aryeh-deri-precedent-could-hurt-hanegbi)). Alle Zahlen (S).

| Stufe | Chance | Wirkung |
| --- | --- | --- |
| Fehltritt | je Politiker 2 % im Jahr mal Bekanntheit durch 50 mal Skandalrisiko seines Typs, etwa 3 bis 4 im Jahr im ganzen Spiel | Beliebtheit −5 bis −15, sonst nichts |
| Ermittlung | je Politiker 0,5 % im Jahr mal Amt (Minister und Ministerpräsident mal 4, Bürgermeister mal 2) mal Skandalrisiko, dazu nach einer gefundenen Großspende | Meldung, Beliebtheit −5, Koalitionszufriedenheit der Partner −10. Etwa 1 bis 2 im Jahr |
| Ende der Ermittlung | nach 1 bis 3 Jahren | zur Hälfte eingestellt, Beliebtheit +5, zur Hälfte Anklage |
| Anklage | | ein Minister muss gehen (Deri-Regel), der Ministerpräsident nicht. Beliebtheit −10, Partner wieder −10 |
| Vergleich | jederzeit nach der Anklage wählbar, der Computer nach seinem Typ | das Verfahren endet, der Politiker ist 7 Jahre gesperrt, wie Deri 2022 |
| Urteil | 2 bis 4 Jahre nach der Anklage | Freispruch zu 30 %, Beliebtheit +10. Verurteilung zu 70 %, 7 Jahre Sperre, die Haft steckt darin |
| Volkstribun | bei Anklage und Urteil | verliert nur die Hälfte an Beliebtheit, seine Zielmilieus bekommen Freude 5, ihre Gegner Ärger 5. Vorbild ist Shas, die nach Deris Verurteilung 1999 von 10 auf 17 Sitze stieg |

| Sperre | Regel |
| --- | --- |
| darf nicht | Minister, Ministerpräsident, Chef der Partei und damit Spitzenkandidat, Bürgermeister oder Kandidat bei der Kommunalwahl, Präsident |
| zählt nicht | als bekannteste Person aus dem Milieu in ihrem Personal, als Kandidat vor Ort bei Großveranstaltungen |
| darf | Mitglied bleiben, Bekanntheit und Beliebtheit laufen weiter. Nach der Sperre ist er wieder voll da, wie Deri 2013 |
| Anzeige | im Profil und in der Übersicht der Politiker „gesperrt, noch N Wochen“, im Lebenslauf mit Grund und Datum |

| Begnadigung | Regel |
| --- | --- |
| Antrag | beim Präsidenten. Der Computer stellt ihn als Egoist oder Volkstribun immer, sonst erst nach dem Urteil |
| Chance | 20 % nach dem Urteil, 5 % vorher, doppelt, wenn der Präsident aus demselben Lager kommt. Vor dem Urteil gab es noch nie eine Begnadigung, Herzog stellte Netanyahus Antrag vom November 2025 im April 2026 zurück |
| Wirkung | Verfahren oder Sperre enden, Ärger 7,5 beim Säkularen Zentrum, Freude 5 bei den Zielmilieus des Begnadigten |

| Großspende | Regel |
| --- | --- |
| Angebot | je Partei etwa einmal im Jahr, Regierungsparteien doppelt, zufällig 0,2 bis 1 Einheit (etwa 0,3 bis 1,4 Mio. Schekel). Für kleine Parteien sind das ein bis drei Monatsgelder, für große nur Wochen |
| Annehmen | bringt das Geld. Der Computer nimmt an, wenn sein Chef Egoist oder Strippenzieher ist |
| Staatskontrolleur | prüft einmal im Jahr und findet eine angenommene Spende zu 30 %. Dann streicht er bis 15 % der Staatsfinanzierung eines Jahres, und mit 30 % folgt eine Ermittlung gegen den Chef |

#### Gute Taten und PR-Aktionen (Schritt 9e)

| Ereignis | wer | Chance (S) | Wirkung (S) |
| --- | --- | --- | --- |
| gute Tat oder starker Auftritt | jeder Politiker | 2 % im Jahr mal Bekanntheit durch 50, das Gegenstück zum Fehltritt, etwa 3 bis 4 im Jahr im ganzen Spiel | Beliebtheit +5 bis +15, beim Volkstribun anderthalbfach |
| PR-Aktion | jeder Volkstribun, auch in der Partei des Spielers, er handelt auf eigene Faust. Ein Unbekannter macht das, um bekannt zu werden. Bekanntheit bringt sie nur bis zur Grenze seines Postens, darüber wirkt sie nur als Thema (Entscheidung vom 4. Dezember 2026, vorher bis 99, Marzel kam so auf 90) | 2 im Jahr, in den 16 Wochen vor einer Wahl doppelt so oft (S) | Bekanntheit +2. Seine Zielmilieus Freude 1, verfeindete Milieus Ärger 1, über die Verhältnisse anderthalbfach, beides gilt seiner Partei. Mit 4 Aktionen im Jahr und Freude 3 setzten 8 Tribune im Test 70 von 112 Themen (Entscheidung vom 3. Dezember 2026) |
| ab Bekanntheit 60 | | | dazu wird das Gesetz auf seiner Kernachse, das am weitesten vom Stand entfernt ist, für 4 Wochen Thema, höchstens ein Thema aus PR-Aktionen zugleich. Darunter erreicht er kein Thema im ganzen Land, bekommt aber Bekanntheit +3 statt +2 |
| als Minister auf den Achsen Nation oder Sicherheit | | | dazu die rote Linie Tempelberg mit Stärke 1 bei Jordanien und Hamas. Vorbild sind Ben-Gvirs Besuche ab 2023 |

PR-Aktionen unter Bekanntheit 60 stehen nur in der Monatsbilanz, außer bei der eigenen Partei, sonst gäbe es zu viele Meldungen.

Wie ein Politiker bei einzelnen Milieus ankommt, ergibt sich weiter aus den Milieu-Verhältnissen und dem Abstand auf den Achsen. Dass Bennett nach der Koalition mit Raam 2021 rechte Wähler verlor, läuft deshalb über den Ärger der Wähler über Koalitionen und die Gegenreaktion, dazu kommt hier sein Verlust an Beliebtheit.

#### Chef (Entwurf für Schritt 5)

Ämter innerhalb der Partei gibt es wie im Original keine. Die einzige Rolle ist der Chef, dazu kommt der Flügelführer (siehe Abspaltung). Der Chef ist immer Spitzenkandidat, nimmt sich den besten Posten (siehe Personal) und führt nach seinem Typ (siehe Listenschlüssel). Wann er herausgefordert wird, steht unter Werte je Typ.

| Punkt | Regel |
| --- | --- |
| Ausgang einer Herausforderung | die Gruppen der Partei stimmen ab, jede mit ihrem Anteil an den Mitgliedern (siehe Mitglieder). Jede Gruppe gibt ihren Anteil dem Kandidaten mit der höheren Zustimmung. Zustimmung ist Politikerwert durch 10, dazu +20 für dasselbe Milieu und +10 für denselben Anteil wie die Gruppe. Beim Chef wird der halbe Groll der Gruppe gegen die Partei abgezogen. Ein Strippenzieher als Herausforderer bekommt +10 in jeder Gruppe, weil er vorher seine Deals gemacht hat. Je Gruppe bleiben ±5 Zufall. Wer mehr als die Hälfte hat, gewinnt |
| Nachfolge | stirbt der Chef, tritt er zurück oder stürzt er über einen Skandal, treten die beiden mit dem höchsten Politikerwert an, und die Gruppen stimmen nach derselben Regel ab, nur ohne Abzug. Der Verlierer bekommt +15 Groll gegen den Sieger. In einer Personenpartei wird Chef, wer den höchsten Politikerwert hat, und ihr Typ wird neu bestimmt (siehe Parteitypen) |
| Rücktritt nach einer Niederlage | nur ein Loyalist tritt freiwillig zurück, wenn die Partei bei einer Knesset-Wahl mindestens ein Drittel ihrer Sitze verliert. Alle anderen bleiben und gelten als schwach, das kann eine Herausforderung auslösen |
| Ämter beim Wechsel | der neue Chef übernimmt das Amt des alten. Ist er Bürgermeister, gibt er das Amt ab und geht ganz in die nationale Politik, weil der Chef nicht kommunal kandidiert (Entscheidung vom 1. Dezember 2026). Ist das der Ministerpräsident, löst das eine Nachverhandlung aus (siehe Verhandlungen), wie 1995, als Peres nach der Ermordung Rabins übernahm. Partner mit Koalitionssperre gegen den Neuen können dann gehen |
| Ruhestand | der Chef zählt als Amt und geht nicht in Ruhestand. Er hört nur durch Tod, Rücktritt, Sturz oder Niederlage auf |
| Rat | eine Partei hat einen religiösen Rat oder keinen, Standard ist keiner. Einen Rat haben zum Start Shas und UTJ. Neu bekommt ihn nur eine Protestpartei aus dem prinzipientreuen oder kompromisslosen Teil der Ultraorthodoxen. Eine Abspaltung von einer Partei mit Rat bekommt keinen, ihr Anführer bringt einen eigenen Rabbiner mit (siehe Rabbiner). Alle anderen Neugründungen starten ohne, auch Spielerparteien. Als Ausnahme hat auch Raam einen Rat, den Schura-Rat der Islamischen Bewegung. Im Editor lässt sich der Rat für jede Partei setzen |
| Wähler | prinzipientreue und kompromisslose Ultraorthodoxe wählen nur Parteien mit geistiger Führung, also mit Rat oder mit einem Politiker, der einen eigenen Rabbiner hat, Pragmatische frei. Der Rat von Raam wirkt nicht auf Wähler. Ohne diese Regel holten neue Haredi-Parteien bis 7 Sitze und drängten UTJ aus der Knesset, mit ihr bleiben sie unter 2 % (Szenarien Spielerpartei v4). Vorbild sind Yachad 2015, eine Abspaltung von Shas mit Rabbi Meir Mazuz als geistigem Führer und 2,97 %, und Haredi Public 2026, eine Neugründung mit beratenden Rabbinern und 0,18 % (siehe Quellen). Wer einer geistigen Führung folgt, wechselt zwischen ihnen nur über die Bindung. Laune, Kandidat, Wahlkampf und Ausgangswert verschieben ihn nicht von einer zur anderen, vorher wanderten Ultraorthodoxe aus Ärger über Shas zu Yachad (Entscheidungen vom 4. Dezember 2026) |
| Partei mit Rat | es gibt keine Herausforderung, wer herausfordern würde, verhält sich wie in einer Personenpartei. Nach jeder Knesset-Wahl setzt der Rat den mit dem höchsten Politikerwert an die Spitze, und die Nachfolge bestimmt er genauso. Dazu zählt der Groll der Gruppen gegen die eigene Partei halb (siehe Listenschlüssel). Vorbild ist Deri, den der Rat 2013 wieder an die Spitze von Shas setzte, worauf Yishai ging und 2014 Yachad gründete. Wer schon Mitglied einer anderen Partei war, wird von einer Partei mit Rat weder aufgenommen noch angeworben, weil der Rat für die feste Bindung an eine Gemeinschaft steht. Neue kommen dort nur über die Wege Milieu, Partei und Bedarf. Wer Shas verlässt, geht deshalb nicht zu UTJ, sondern gründet selbst wie Amsalem 2012 mit Am Shalem und Yishai 2014 mit Yachad oder geht zu einer Partei ohne Rat |
| Rabbiner | hängt an einer Person, nicht an der Partei. Seine Anhänger sind ein Teil der Bindung der Partei, in der dieser Politiker ist, die Basis ist also klein. Wechselt er die Partei, geht der Rabbiner mit und mit ihm diese Bindung, höchstens so viel, wie die alte Partei dort noch hat. Ohne Partei hält er sie, bis er wieder in einer ist. Hört er auf oder stirbt er, fällt der Rabbiner weg und seine Anhänger sind ungebunden. Einen Rabbiner bringt mit, wer sich von einer Partei mit Rat abspaltet, in den Gruppen des Flügels wandert dann 1/5 der Bindung statt der Hälfte (S, Yachad 2015 mit 0,2 gegen Shas 0,7 bei den Ultraorthodoxen). Zum Start hat Eli Yishai (Yachad) Rabbi Meir Mazuz. Für die Wähler zählt ein Rabbiner wie ein Rat (geistige Führung), für die Partei nicht. Sie bleibt eine normale Partei, ihr Chef wird nicht eingesetzt, sie nimmt Wechsler auf und kann sich anschließen. Vorbild sind Mazuz bei Yishai und die beratenden Rabbiner von Haredi Public 2026 (Entscheidung vom 4. Dezember 2026) |
| Spielerpartei | der Spieler bestimmt den Chef selbst. Wechseln kann er, wenn die Sperre von einem Jahr nach der letzten Herausforderung oder dem letzten Wechsel abgelaufen ist. Der Abgesetzte bekommt +40 Groll wie bei einer Entlassung, dazu kommen die +15 der Gruppen, die weder Milieu noch Anteil des Neuen teilen. Fordert einer den Chef heraus, wird das zum Ereignis, und der Spieler nimmt an oder lehnt ab. Lehnt er ab, verhält sich der Herausforderer wie in einer Personenpartei |

Beispiel ist der Likud 2019. Netanyahu kommt aus dem Politikerwert auf etwa 42 Zustimmung, Sa'ar auf etwa 33. Damit gewinnt Netanyahu die meisten Gruppen, so wie er die Urwahl mit 72 % gewann.

Rat ablegen

| Punkt | Regel |
| --- | --- |
| Spieler | kann den Rat seiner Partei jederzeit ablegen |
| Computer | nur über ein Zufallsereignis mit 2 % je Jahr (S) für jede Computerpartei mit Rat, zu deren Zielmilieus die Ultraorthodoxen nicht gehören. Parteien der Ultraorthodoxen trifft keins von beiden, denn dort setzt der Rat den Chef ein und nicht umgekehrt |
| Folgen | die Vorteile des Rats fallen weg, also der halbe Groll der Gruppen, kein Sturz und Nachfolge durch den Rat, ab dann gilt die normale Herausforderung. Ausgetretene aus anderen Parteien dürfen eintreten und angeworben werden, wie Segalovitz im August 2026 bei Raam. Politiker der Partei aus den Zielmilieus bekommen Groll wie bei einer Entscheidung gegen eine Kernachse, prinzipientreue und kompromisslose Wähler der Zielmilieus verlieren ein Viertel ihrer Bindung an die Partei (S) |
| Partei der Ultraorthodoxen | legt der Spieler den Rat ab, gründet der Rat sofort eine neue Partei mit Rat, gleicher Position und denselben Zielmilieus. Bei den Ultraorthodoxen wandern 98 % der Bindung der alten Partei zu ihr, die alte behält 2 % (S), in den übrigen Milieus den Teil, der zum Flügel passt, wie bei einer Abspaltung. Alle Politiker aus dem ultraorthodoxen Milieu gehen mit, nur der Chef bleibt. Chef der neuen Partei wird wie immer beim Rat der mit dem höchsten Politikerwert. Die Gründung zählt nicht gegen die Grenze von 1 bis 2 Neugründungen je Legislatur. Die Wähler folgen den Rabbinern, wie sie es bei Wahlen ohnehin tun. Belege sind Amsalem, der 2013 ohne Rabbiner bei den Ultraorthodoxen kaum Stimmen holte, und Yachad, das 2015 in Bnei Brak trotz Yishai und mit Unterstützung einzelner Rabbiner nur 4.323 Stimmen bekam, UTJ und Shas zusammen 65.504. Eine Partei, die den Rat ganz ablegt, steht noch schlechter da als ein Abtrünniger mit eigenem Rabbiner |
| neuer Rat | im Spiel setzt niemand einen Rat ein, auch kein Spieler, das geht nur im Editor vor Spielstart. Eine neue Partei bekommt ihn nur bei der Gründung nach der Regel oben, so auch die Partei, die der Rat selbst gründet. Wer den Rat abgelegt hat, bekommt ihn nie zurück |

#### Startdaten Personen 2015 (Entwurf für Schritt 5)

Die Startdaten Personen 2015 stehen im Tab Startdaten Personen 2015.

## Laufbahn und Chronik

Jeder Politiker bekommt einen Lebenslauf, und Parteien, Regierungen und Ämter bekommen Chroniken. So entsteht im Lauf des Spiels sichtbare Geschichte. Heute merkt sich das Spiel nur, ob ein Politiker gerade ein Amt hat, aber nicht welches und seit wann.

### Lebenslauf eines Politikers

| Eintrag | Inhalt |
| --- | --- |
| Ämter | Amt, Parlament oder Stadt, Partei, von und bis (Woche und Jahr), z. B. Finanzminister, Bürgermeister, Präsident, Parteivorsitz |
| Spitzenkandidaturen | Wahl, Partei, Ergebnis |
| Parteiwechsel | wann, von wo nach wo, Grund (Anwerbung, Abspaltung, Fusion, Auflösung) |
| Skandale und gute Taten | wann und was, mit Wirkung auf Beliebtheit |
| Flügel | zu welchem Flügel er gehörte (Ausbaustufe) |
| Karriereende | Ruhestand, Abwahl oder Tod, mit Jahr |

Einfache Abgeordnete werden nicht einzeln simuliert, deshalb führt der Lebenslauf Ämter und Kandidaturen, aber keine einzelnen Mandate.

### Chroniken

| Chronik | Inhalt |
| --- | --- |
| Partei | Gründung, Vorsitzende, Wahlergebnisse, Regierungsbeteiligungen, Fusionen, Abspaltungen, Auflösung |
| Regierungen | jedes Kabinett mit Ministerpräsident, Koalitionsparteien, Ministern, Dauer und Art des Endes (Wahl, Austritt, Misstrauensvotum, Haushalt) |
| Ämterlisten | alle Präsidenten, alle Ministerpräsidenten, alle Bürgermeister je Stadt |
| Wahlen | wie heute im Statistikarchiv, ergänzt um Abkommen und gemeinsame Listen |

Die Einträge werden nur angehängt und nie geändert, der Aufwand ist klein. Bei echten Politikern kann die Zeit vor dem Startjahr in den Startdaten vorbefüllt werden.

---

<!-- Seite Wählermodell -->
# Wählermodell

## Wählermodell mit Wählergruppen

Jede Stadt bekommt eine Bevölkerung aus Wählergruppen, und jede Gruppe verteilt ihre Stimmen nach Nähe zu den Parteien. Damit wandern Wähler nach Nähe statt nach Größe, und Hochburgen entstehen von selbst.

### Achsen

Parteien, Politiker, Milieus und Gesetze haben Werte auf fünf Achsen von −100 bis +100. Die Achsen sind zeitlos und passen zu jedem Startjahr.

| Achse | Pol −100 | Pol +100 | Themen (Beispiele) |
| --- | --- | --- | --- |
| Wirtschaft | Sozialstaat | freier Markt | Steuern, Sozialleistungen, Privatisierung |
| Religion und Staat | säkular | religiös | Schabbat, Zivilehe, Konversion, Wehrdienst für Ultraorthodoxe, gesellschaftliche Fragen |
| Sicherheit und Konflikt | Verhandlungslösung | harte Linie | Militäreinsätze, Siedlungen, Verhandlungen |
| Freiheit und Ordnung | liberal (Bürgerrechte, Gewaltenteilung, Pressefreiheit, Minderheitenschutz) | Ordnung (starke Führung, Einschränkungen im Namen von Sicherheit und Mehrheit, im Extrem autoritär) | Justiz, Medien, Polizei, Demonstrationsrecht |
| Nation (Zionismus) | antizionistisch | jüdischer Nationalstaat | Nationalstaatsgesetz, Einbürgerung, Gleichstellung der arabischen Bürger, Staatssymbole, Pflichtdienst für alle |

- Religiöse und gesellschaftliche Fragen (z. B. Zivilehe, Schabbat, Ehe für alle) laufen nur über Religion und Staat. Das gilt in Israel ausdrücklich auch für die Ehe für alle, weil sie am religiösen Monopol über die Ehe scheitert und fast nur religiöse Parteien dagegen sind. Ein Verbot von Diskriminierung kann zusätzlich auf Freiheit und Ordnung liegen (Minderheitenschutz). Freiheit und Ordnung betrifft das Verhältnis von Staat und Bürgern in allen anderen Fragen (Justiz, Medien, Polizei, Notstandsrechte, Überwachung, Demonstrationen). Im Spiel heißen die Pole liberal und Ordnung, autoritär ist nur das äußerste Ende.
- Ökologie ist keine Achse mehr, sondern Thema über Gesetze.
- Nation trennt Parteien, die sonst nah beieinander liegen. Eine konservativ-religiöse arabische Partei und die große rechte Partei liegen bei Religion und Staat nah und bei Nation weit auseinander, die arabische und die jüdische Linke umgekehrt. Gemeint ist allein die Frage, ob Israel ein jüdischer Nationalstaat sein soll. Die religiös begründete Distanz der Ultraorthodoxen zum Zionismus läuft über Religion und Staat, auf dieser Achse stehen sie auf der Seite des jüdischen Nationalstaats. Ihre Ablehnung des Wehrdienstes ist ein Kerninteresse (siehe Kerninteressen) und keine Position auf dieser Achse. Gesetze können auf bis zu zwei Achsen liegen, der Wehrdienst für Ultraorthodoxe z. B. auf Religion und Staat und auf Nation.
- Die Achsen hängen nicht fest zusammen. Typische Kombinationen (sehr religiös geht selten mit sehr liberal zusammen, harte Linie oft mit Ordnung) ergeben sich aus den Startdaten. Zufallsgeneratoren für neue Politiker und Parteien halten sich an diese Plausibilität.
- Ereignisse verschieben die Stimmung, z. B. ein Anschlag Richtung harte Linie und Ordnung.
- In den Startdaten auf Parteien achten, die von den typischen Kombinationen abweichen, sonst fallen Achsen praktisch zusammen.

Alle Achsen haben feste Stufen als Ankerpunkte. Sie legen fest, was ein Wert bedeutet, und gelten gleich für Parteien, Politiker, Milieus und Gesetze. Dazwischen sind alle Werte erlaubt. Bei Nation decken die Stufen zugleich den radikalen Rand ab.

| Wert | Haltung | Beispiele |
| --- | --- | --- |
| −100 | antizionistisch, lehnt Israel als jüdischen Staat grundsätzlich ab, oft auch die Teilnahme an Wahlen | nördliche Islamische Bewegung, Abna al-Balad |
| −60 | Staat aller Bürger, Israel ohne jüdischen Charakter, kollektive Rechte für die arabische Minderheit | Balad, Hadash |
| −20 | Gleichstellung im bestehenden Staat wichtiger als Symbole | pragmatische arabische Parteien, Teile der Drusen |
| +20 | jüdisch und demokratisch, gleiche Bürgerrechte für alle | linke und liberale zionistische Parteien |
| +60 | jüdischer Nationalstaat mit Vorrang für Juden bei Land, Einwanderung und Symbolen | große rechte Partei, Nationalreligiöse |
| +100 | ethnonational bis zum Ausschluss der arabischen Bürger | kahanistische Parteien |

Am Pol −100 sitzen die Kompromisslosen und der Boykottanteil der arabischen Bürger, am Pol +100 die Kompromisslosen der Nationalreligiösen.

Stufen der übrigen Achsen. Bei Religion und Staat sind sie bewusst allgemein formuliert, damit auch islamisch-konservative und säkulare arabische Parteien darauf Platz finden.

| Wert | Wirtschaft | Religion und Staat | Sicherheit | Freiheit und Ordnung |
| --- | --- | --- | --- | --- |
| −100 | Verstaatlichung, Planwirtschaft | strikte Trennung, kein Oberrabbinat, kein Staatsgeld für religiöse Einrichtungen | Rückzug ohne Bedingungen, Rückkehrrecht | Bürgerrechte vor allem, kein Notstandsrecht |
| −60 | starker Sozialstaat, hohe Steuern für Reiche | Zivilehe auch für gleichgeschlechtliche Paare, Verkehr am Schabbat, Wehrdienst für alle, Anerkennung nichtorthodoxer Strömungen | Grenzen von 1967 mit Gebietstausch, Jerusalem geteilt | starke unabhängige Justiz, Schutz von Presse und Minderheiten |
| −20 | soziale Marktwirtschaft, gezielte Hilfen gegen hohe Preise | Status quo vorsichtig lockern, etwa eingetragene Partnerschaft statt Zivilehe | zwei Staaten mit Sicherheitsvorbehalt, Siedlungsblöcke bleiben | Gewaltenteilung, mit Einschränkungen im Namen der Sicherheit |
| +20 | Markt mit Sicherheitsnetz, Wettbewerb gegen Monopole | Status quo erhalten, Tradition im öffentlichen Raum | Status quo verwalten, Jerusalem ungeteilt | Regierung gegenüber den Gerichten stärken |
| +60 | Steuersenkungen, Privatisierung, weniger Regeln | mehr Religion im öffentlichen Leben, Oberrabbinat stärken | kein palästinensischer Staat, Siedlungsausbau | Gericht per Gesetz überstimmen, Auflagen für Organisationen und Medien |
| +100 | Minimalstaat | religiöses Recht über staatlichem Recht | Annexion von allem, keine Verhandlungen | autoritär, Herrschaft per Notstand |

### Strömungen und Ereignisse (Entwurf)

Statt der vier alten Wellen (konservativ, sozial, liberal, ökologisch) wirken Ereignisse auf zwei Dinge, die Wichtigkeit einer Achse und die Stimmung auf ihr. Die Wichtigkeit bestimmt, wie stark Sachfragen gegenüber Bindung und Kandidat zählen.

| Ereignis | Wichtigkeit steigt bei | Stimmung verschiebt sich Richtung | Sonstiges |
| --- | --- | --- | --- |
| Anschlag oder Raketenangriff | Sicherheit | harte Linie und Ordnung |  |
| Krieg oder größerer Militäreinsatz | Sicherheit | harte Linie | kurz Sammlung hinter der Regierung, danach Bewertung nach Verlauf |
| Friedensinitiative von außen | Sicherheit | Verhandlungslösung |  |
| Proteste gegen Lebenshaltungskosten | Wirtschaft | Sozialstaat | trifft vor allem die Regierung |
| Wirtschaftsboom oder Krise | Wirtschaft | je nach Lage | Weltwirtschaft, bewegt das Wachstum und wirkt so über den Druck (siehe Wachstum und Wirtschaftslage). Wie die Sprünge im Original, jede Art mit 1 zu 400 pro Woche (Schritt 9c), Talfahrt und Aufwind ±0,5 Punkte, Krise −4 (im ersten Jahr etwa −3 wie 2009 mit 0,7 %), Boom +2 (2004 bis 2007 5,0 bis 5,4 %) (S) |
| Streit um Religion und Staat (z. B. Wehrdienst, Schabbat) | Religion und Staat | keine feste Richtung, Polarisierung | Lager rücken auseinander |
| Streit um Nationalstaatsgesetz oder Gleichstellung | Nation | keine feste Richtung, Polarisierung | trifft arabische Bürger und Drusen besonders |
| Massenproteste um Justiz oder Bürgerrechte | Freiheit und Ordnung | keine feste Richtung, Polarisierung | Mobilisierung steigt bei beiden Lagern |
| Korruptionsskandal in der Regierung | Freiheit und Ordnung | liberal | Beliebtheit der Betroffenen sinkt |
| Einwanderungswelle | Wirtschaft | Sozialstaat | Milieu der Einwanderer wächst (siehe Zufallsereignisse unten) |

Ereignisse kommen teils zufällig, teils als Folge von Politik (z. B. Proteste nach Gesetzen, die eine Gruppe stark treffen). Anschläge, Krieg und Proteste kommen über Zwischenfälle und Proteste (Schritt 9a und 9b), Korruption über die Skandale. Die übrigen Zufallsereignisse stehen unten. Wem ein Ereignis nützt, hängt nur daran, wie Partei, Politiker und Milieu auf der betroffenen Achse stehen. Eine eigene Ebene wie Kompetenz für Sicherheit gibt es nicht. Zum Start 2015 ist die Wichtigkeit der Sicherheit doppelt so hoch wie sonst (Gazakrieg 2014, Iran im Wahlkampf), so ist sie im Rechentest eingestellt.

Zufallsereignisse (S, Schritt 9c)

| Ereignis | Chance je Woche | Wirkung | Vorbild |
| --- | --- | --- | --- |
| Weltwirtschaft Talfahrt oder Aufwind | je 1 zu 400 | Wachstum ±0,5, der Ausschlag halbiert sich in einem Jahr | |
| Weltwirtschaft Krise | 1 zu 400 | Wachstum −4 | 2008, 2020 |
| Weltwirtschaft Boom | 1 zu 400 | Wachstum +2 | 2004 bis 2007 |
| Friedensinitiative von außen | 1 zu 180, etwa alle 3,5 Jahre | Entscheidung. Annehmen heißt Friedensverhandlungen aufnehmen, mit deren roten Linien. Ablehnen kostet USA −1 | Kerry 2013, Trump 2020 und 2025 |
| Einwanderungswelle | 1 zu 400 | Antisemitismus oder Krieg in einem Land, 12 Monate lang Zuzug zusätzlich zum normalen, je Monat klein 250 (60 %), mittel 800 (30 %) oder groß 2.500 (10 %). Rückkehrgesetz und Eingliederungshilfe wirken wie beim normalen Zuzug, ohne Enkelklausel halbiert sich eine Welle aus der früheren Sowjetunion | Frankreich 2015, Ukraine und Russland 2022 |
| Urteil des Höchstgerichts | 1 zu 26, zweimal im Jahr | ein Gesetz zu Religion und Staat oder zu Freiheit und Ordnung, dessen Stand weit von der Linie des Gerichts liegt, wird Thema. Das Gericht kippt nichts selbst | Wehrdienst der Ultraorthodoxen 2017 und 2024 |

Eine Welle bringt Leute, die sonst geblieben wären, deshalb ist sie breiter gemischt als der normale Zuzug, der vor allem Überzeugte bringt. In Frankreich sind 53 % der Juden religiös, von ihnen wollten 69 % nach Israel, von den Säkularen 29 % ([Ynet](https://www.ynetnews.com/jewish-world/article/4760077)), so sind etwa drei Viertel einer Welle religiös oder traditionell.

| Herkunft der Welle | Anteil | Milieu |
| --- | --- | --- |
| Frankreich | 25 % | drei Viertel Traditionelle, ein Viertel Säkulares Zentrum |
| übriges Westeuropa | 5 % | Säkulares Zentrum |
| Russland, Ukraine, Belarus | 30 % | Russischsprachige |
| USA, Großbritannien, Kanada | 20 % | drei Viertel Säkulares Zentrum, ein Viertel Nationalreligiöse. Normal kommen vor allem Modern Orthodox, bei den Familien 65 bis 70 % orthodox, bei den Jungen 68 bis 70 % nicht ([JTA](https://www.jta.org/?p=1776659)) |
| Argentinien, Lateinamerika | 10 % | Säkulares Zentrum |
| Äthiopien | 10 % | Traditionelle |

### Aktuelle Themen (Entwurf)

Wie im Original gibt es immer 3 aktuelle Themen. Ein Thema ist ein Gesetz, über das gerade gesprochen wird. Was in den Nachrichten ist, zählt bei der Bewertung von Parteien stärker (Priming, Iyengar und Kinder 1987), so kommt über die aktuelle Lage Bewegung ins Spiel.

| Punkt | Original | Mod |
| --- | --- | --- |
| Auswahl | 3 Gesetze, zufällig, jede Woche wird mit Chance 1 zu 8 eins ausgetauscht | Ereignisse setzen ein passendes Gesetz als Thema, etwa ein Anschlag die Todesstrafe für Terroristen oder ein Urteil des Höchstgerichts den Wehrdienst der Ultraorthodoxen. Proteste setzen ihr Gesetz als Thema. Ein eingebrachtes Gesetz, das bei einem Milieu auf einer Kernachse liegt oder ein Kerninteresse trifft, ist Thema bis zur Abstimmung, wie die Justizreform 2023. Sonst Zufall wie im Original. Ein neues Thema verdrängt zuerst ein Zufallsthema, erst wenn keins mehr da ist, das älteste aus Ereignis, Protest oder Einbringen. Ein Thema aus einem Ereignis bleibt mindestens 4 Wochen je Stärkestufe, aus einem Protest so lange, wie er läuft. Der wöchentliche Zufallstausch trifft nur Themen ohne diesen Schutz (S). Druck durch schlechte Kennzahlen nimmt keinen der drei Plätze weg (siehe dort) |
| Haltung der Gruppen | gibt es nicht | je Milieu +1 oder −1, je nachdem, ob das Gesetz zur Mitte seiner Spanne hin oder von ihr weg führt, 0, wenn die Mitte nah am Status quo liegt. Spürt eine Lebenslage das Gesetz direkt, zählt sie mit ihrem Anteil a, Haltung gleich (1 minus a) mal Achse plus a mal Lebenslage (S) |
| Wirkung | landesweit, nur über Abstimmungen (+0,4 %, wenn die Partei ihrer Haltung treu bleibt, −1 % bei Bruch) | je Milieu und Partei ein Bonus bei gleicher Haltung und ein Abzug bei gegenteiliger, solange das Gesetz Thema ist. 0,1 im Nutzen, wenn das Gesetz beim Milieu auf einer Kernachse liegt oder ein Kerninteresse ist, 0,05 auf einer Nebenachse, 0,02 auf einer Randachse, mal der Stärke der Haltung. Pragmatische zählen voll, Prinzipientreue halb, Kompromisslose ein Viertel (S). Stimmt eine Partei gegen ihre eigene angezeigte Haltung, gibt es Ärger gegen sie bei den Milieus mit dieser Haltung, 7,5 auf einer Kernachse, 2,5 auf einer Nebenachse, 1 auf einer Randachse, bei einem Kerninteresse das gebrochene Versprechen mit 15 (siehe Laune und Tempo). Treue bringt nichts extra, die +0,4 % und −1 % des Originals fallen weg |
| neutrale Haltung | wer bei allen drei Themen neutral ist, verliert jede Woche bis zu 2 % | weder Bonus noch Abzug, denn Wähler bestrafen unklare Haltungen kaum (Tomz und Van Houweling 2009) |
| Haltung ändern | nur bei aktuellen Themen möglich, verschiebt die Ideologie der Partei | jederzeit über den Politikbildschirm (siehe Was der Spieler sieht). Eine Änderung wirkt, sobald sie einen Wochenwechsel übersteht, bei den Milieus nach der Stufe der Achse, bei aktuellen Themen und Kerninteressen stärker, und verschiebt die Position auf der Achse des Gesetzes. Abstimmungen in der Knesset wirken zusätzlich, das Einbringen eines Gesetzes noch einmal stärker. Gesperrt ist nichts, auch nicht für Computerparteien (siehe Typ des Chefs). Ein Wechsel bei einem Kerninteresse zählt als gebrochenes Versprechen, eine Klientelpartei verliert damit meist ihr Milieu. Wechselt eine Partei in der Regierung die Haltung gegen das Kerninteresse eines Partners, der die alte Haltung will, sinkt dessen Zufriedenheit um 15, halb so viel wie eine verlorene Bedingung (Ü). Der Computer rechnet das als Kosten von 15 je Partner wie ein gebrochenes Versprechen (Ü, Entscheidung vom 4. Dezember 2026) |

- Der Bonus bleibt klein. Die Haltung einer Partei folgt meist aus ihrer Position, und der Abstand auf der Achse zählt schon. Neu ist die konkrete Haltung, mit der eine Partei von ihrer Position abweichen kann. Zum Vergleich, 0,1 im Nutzen kosten den Likud etwa 1,7 Punkte. Am Start lässt sich die Größe nicht eichen, der Rechentest kam auf 0, weil die Politik von 2015 im Ausgangswert steckt. Prüfpunkt im Verlaufstest ist Yisrael Beiteinu im September 2019, die mit dem Streit um den Wehrdienst von 5 auf 8 Sitze kam (Codereife 8b Wählermodell v8).
- Die Lebenslagen zählen hier ausnahmsweise direkt. Eigeninteresse wirkt, wenn die Folgen klar und sichtbar sind (Sears und Funk 1991), und ein aktuelles Thema macht sie sichtbar. Ist das Renteneintrittsalter Thema, sind die Russischsprachigen mit 33 % Rentnern stark dagegen, auch wenn sie bei der Wirtschaft eher in der Mitte stehen.

### Eigenschaften einer Gruppe

| Eigenschaft | Wofür |
| --- | --- |
| Anteil an der Bevölkerung je Stadt | ergibt die Hochburgen |
| Spanne je Achse (intern Mitte und Streuung) | Nähe zu den Parteien |
| wichtigste Themen | Reaktion auf Themen und Gesetze |
| Wahlbeteiligung | manche Gruppen müssen erst mobilisiert werden |
| Treue | wie leicht die Gruppe die Partei wechselt |
| eigene Zufriedenheit | kommt aus den Lebenslagen (siehe Zwei Ebenen), Wirtschaft oder Sicherheit treffen jede Gruppe anders |
| Prioritäten | Gewicht je Achse, entscheidet über Wechsel auch über Lagergrenzen (siehe Prioritäten, Lager und Streuung) |
| Kerninteressen | wenige Gesetze, die das Milieu direkt treffen, mit sehr hohem Gewicht (siehe Kerninteressen) |

Jeder Wähler steckt in genau einer Gruppe, sonst wird doppelt gezählt. Die Gruppen gelten nur für Israel, Deutschland und Österreich bleiben im Mod draußen.

### Gruppen für Israel (8 Gruppen)

| Gruppe | Wer dazugehört |
| --- | --- |
| 1. Säkulares Zentrum | Zentrum im Sinne der Zentrum-Peripherie-Konfliktlinie (Achusalim nach Kimmerling), säkulare Juden in wohlhabenden Städten und Vierteln wie in Tel Aviv, Haifa und der Scharonebene, dazu Kibbuzim und viele ländliche Gemeinden, eher gebildet und gut verdienend. Gemeint ist das alte Establishment, nicht nur die Lage |
| 2. Säkulare Peripherie | Peripherie im Sinne derselben Konfliktlinie, säkulare Juden in Entwicklungsstädten und ärmeren Vierteln, oft mizrachischer Herkunft |
| 3. Traditionelle (Masortim) | alle Juden, die sich als traditionell bezeichnen, egal wo sie wohnen |
| 4. Nationalreligiöse | religiöse Juden (Dati) einschließlich des streng religiösen Flügels |
| 5. Ultraorthodoxe | Haredim aller Strömungen, aschkenasisch wie sefardisch |
| 6. Russischsprachige | in der früheren Sowjetunion Geborene, die ab 1989 eingewandert sind, auch Nichtjuden. Ihre in Israel geborenen Kinder zählen zu den anderen jüdischen Gruppen |
| 7. Arabische Bürger | Muslime, Christen und Beduinen mit israelischer Staatsbürgerschaft |
| 8. Drusen | Drusen mit Staatsbürgerschaft in Galiläa und am Karmel |

Gruppe 2 hieß im ersten Entwurf „Säkulare und Traditionelle in der Peripherie“. Die Traditionellen stehen jetzt ganz in Gruppe 3, sonst würden sie doppelt gezählt. Arabische Einwohner Ostjerusalems und Drusen auf dem Golan haben meist keine Staatsbürgerschaft und zählen nur, soweit sie wahlberechtigt sind.

### Verteilung der Gruppen 2015

Die Anteile beziehen sich auf die Wahlberechtigten, nicht auf die Einwohner, weil ultraorthodoxe und arabische Familien viele Kinder haben und Ostjerusalem großteils nicht wählen darf. Alle Werte in Prozent, je Zeile 100.

| Region | Wahlberechtigte (Tsd.) | Säk. Zentrum | Säk. Peripherie | Traditionelle | Nationalrel. | Ultraorth. | Russischspr. | Arab. Bürger | Drusen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jerusalem | 368 | 13 | 3 | 23 | 18 | 33 | 7 | 3 | 0 |
| Tel Aviv-Jaffa | 337 | 54 | 3 | 22 | 4 | 2 | 12 | 3 | 0 |
| Bnei Brak | 94 | 1 | 1 | 4 | 5 | 88 | 1 | 0 | 0 |
| Rischon LeZion | 189 | 31 | 6 | 34 | 7 | 4 | 18 | 0 | 0 |
| Petach Tikwa | 176 | 26 | 5 | 34 | 13 | 7 | 15 | 0 | 0 |
| Netanja | 159 | 13 | 9 | 41 | 11 | 6 | 20 | 0 | 0 |
| Haifa | 211 | 27 | 7 | 27 | 4 | 3 | 23 | 9 | 0 |
| Nazareth | 45 | 0 | 0 | 0 | 0 | 0 | 0 | 100 | 0 |
| Aschdod | 163 | 5 | 10 | 34 | 11 | 12 | 28 | 0 | 0 |
| Be'er Scheva | 156 | 4 | 13 | 39 | 10 | 6 | 28 | 0 | 0 |
| Jerusalemer Berge | 133 | 15 | 10 | 25 | 17 | 20 | 6 | 7 | 0 |
| Gusch Dan | 586 | 37 | 7 | 30 | 7 | 4 | 15 | 0 | 0 |
| Scharon und Schefela | 1038 | 29 | 7 | 29 | 11 | 5 | 9 | 10 | 0 |
| Karmel | 507 | 15 | 10 | 25 | 5 | 4 | 15 | 22 | 4 |
| Galiläa und Golan | 884 | 6 | 10 | 21 | 6 | 3 | 10 | 38 | 6 |
| Negev | 569 | 4 | 12 | 32 | 8 | 4 | 15 | 25 | 0 |
| Judäa und Samaria | 268 | 10 | 15 | 7 | 33 | 25 | 10 | 0 | 0 |
| Israel gesamt | 5882 | 20 | 8 | 26 | 10 | 9 | 13 | 13 | 1 |

Der Rechenweg in Kürze.

- Einwohner je Bezirk und Großstadt Ende 2015 und arabische Bevölkerung je Bezirk nach CBS
- Religiosität der jüdischen Erwachsenen 2015 bis 2017 für Jerusalem, Tel Aviv und Haifa nach JIIS, für die übrigen Regionen geschätzt und so angepasst, dass das ganze Land stimmt
- Anteil der Russischsprachigen je Region geschätzt nach den Einwandererzahlen der Städte, am höchsten in Aschdod, Be'er Scheva und Haifa
- Aufteilung der Säkularen in Zentrum und Peripherie je Region als Annahme, in Tel Aviv fast alle Zentrum, in Galiläa und Golan und im Negev überwiegend Peripherie, Kibbuzim und ländliche Gemeinden zählen zum Zentrum
- Umrechnung auf Wahlberechtigte über den Erwachsenenanteil (Ultraorthodoxe etwa 45 %, arabische Bürger 55 %, Drusen 62 %, übrige 73 %), danach Hochrechnung auf die 5.881.696 Wahlberechtigten von 2015

Zur Kontrolle ergeben sich auf alle jüdischen Wahlberechtigten umgerechnet 44 % säkular, 34 % traditionell, 12 % religiös und 10 % ultraorthodox, das JIIS nennt für 2015 bis 2017 44, 35, 11 und 10 %. Arabische Bürger und Drusen kommen zusammen auf 15 % der Wahlberechtigten, das passt zu den damals genannten etwa 15 %. Einzelne Regionen können um einige Prozentpunkte danebenliegen. Es sind Startwerte, die in Schritt 14 mit Testläufen an den echten Ergebnissen geeicht werden.

### Wie Gruppen wachsen und schrumpfen

| Weg | Einfluss | Tempo |
| --- | --- | --- |
| Erstwähler | jedes Jahr wird ein Jahrgang wahlberechtigt und kommt im Milieu der Eltern an (Herkunftstabelle), bei den Ultraorthodoxen startet ein Teil schon außerhalb (siehe Wechsel über die Lage im Land). Kinder der Russischsprachigen gehen vor allem ins Säkulare Zentrum und in die Säkulare Peripherie. Die Jahrgänge bis 2033 sind 2015 schon geboren, Geburten im Spiel und Familienleistungen wirken also erst 18 Jahre später | langsam |
| Sterbefälle | je Milieu nach dem Rentneranteil und der Lebenserwartung, bei den Russischsprachigen (33 %) am höchsten | langsam |
| Zuwanderung | Einwanderungs- und Eingliederungsgesetze und Ereignisse wie die Einwanderungswelle nach 2022 (siehe Wanderung unter Zustandsdaten 2015) | mittel |
| Abwanderung | Laune des Milieus, darin Wohnkosten, Sicherheitslage und Beschlüsse (siehe Wanderung) | mittel |
| Wechsel zwischen Gruppen | nur zwischen den jüdischen Milieus, arabische Bürger und Drusen wechseln nicht, die Russischsprachigen schrumpfen über die Generation. 2024 hatten 22 % der Juden seit der Kindheit die Gruppe gewechselt, vor allem von religiös und traditionell zu säkular, die Ultraorthodoxen bleiben am treuesten (Pew). Die Raten hängen an den Kennzahlen, die Gesetze bewegen (siehe Wechsel über die Lage im Land) | sehr langsam |
| Umzug zwischen Regionen | Wanderungsbilanz von 2015 je Region, dazu das Baubudget in Judäa und Samaria und Räumungen (siehe Wanderung) | mittel |

#### Wechsel über die Lage im Land

Wer sich sicher fühlt, gut ausgebildet ist und gut verdient, wird im Schnitt weniger religiös, unsichere Zeiten wirken umgekehrt. Zugleich wachsen religiöse Gruppen über mehr Kinder (Norris und Inglehart 2004). Gesetze wirken hier über Umwege. Sie bewegen Kennzahlen, und die Kennzahlen bewegen über Jahre die Raten.

| Kennzahl | Richtung | Gesetze dahinter (Beispiele) |
| --- | --- | --- |
| Bildungsstand, Kernfächer | weg von ultraorthodox und religiös, hin zu traditionell und säkular, aus der Peripherie ins Zentrum | Schulbudget, Hochschulbudget, Kernfächer an ultraorthodoxen Schulen |
| Arbeitslosigkeit, Einkommen | eine gute Lage stärkt den Aufstieg aus der Peripherie ins Zentrum, Krisen bremsen ihn | Steuern, Mindestlohn, Forschung und Innovation |
| Wehrdienst der Ultraorthodoxen | etwas mehr Wechsel aus dem Milieu, aber nur schwach, weil die meisten ultraorthodoxen Rekruten das Milieu schon vor dem Dienst verlassen hatten. Der Dienst ist eher Folge als Ursache. Der Widerstand der Rabbiner läuft über das Kerninteresse | Wehrdienst für Ultraorthodoxe |
| Sicherheitslage, Bedrohung | schwere Zeiten bremsen den Wechsel zu säkular und stärken traditionell und religiös | Militäreinsatz, Friedensverhandlungen, Abriegelung über die Bedrohung |
| Geburtenrate | mehr oder weniger Kinder, mit 18 Jahren Verzögerung bei den Erstwählern | Kindergeld (Cohen, Dehejia und Romanov 2013) |

- Der stärkere Weg sind die Erstwähler. Ihre Herkunftstabelle verschiebt sich mit der Schule, die sie besucht haben, eine Reform der Kernfächer zeigt sich also erst nach acht bis zwölf Jahren an der Urne. Erwachsene wechseln nur mit einer kleinen Rate je Jahr (Grundraten unten).
- Israel ist auch ein Gegenbeispiel. Das Land ist reich, aber der säkulare Anteil wächst kaum, weil religiöse Milieus mehr Kinder haben. Die Stärke wird deshalb im Verlaufstest so geeicht, dass die Anteile 2015 bis 2023 zu den Zahlen des Statistikamts passen.
- Umzüge wegen teurer Wohnungen im Zentrum sind kein Milieuwechsel, sie laufen über den Umzug zwischen Regionen.
- Wechsel nach [Pew](https://www.pewresearch.org/short-reads/2025/03/26/4-facts-about-religious-switching-within-judaism-in-israel/).

Grundraten für Erwachsene

Die Lebenszeitwerte von Pew enthalten viel Wechsel älterer Jahrgänge, heute wechseln Junge deutlich seltener. Die Raten sind deshalb vorsichtig.

| von | nach | Rate je Jahr (S) | Anker |
| --- | --- | --- | --- |
| Ultraorthodoxe | 40 % Nationalreligiöse, 25 % Traditionelle, 35 % säkular | 0,5 % | etwa 3.000 im Jahr bei gut 500.000 Erwachsenen, zwei Drittel der Aussteiger bleiben religiös oder traditionell |
| Nationalreligiöse | Traditionelle | 0,5 % | 7 % aller Juden wuchsen religiös auf und sind heute traditionell |
| Nationalreligiöse | Ultraorthodoxe | 0,05 % | nur 1 % wurde ultraorthodox |
| Traditionelle | säkular | 0,4 % | 7 % aller Juden wuchsen traditionell auf und sind heute säkular |
| Traditionelle | Nationalreligiöse | 0,15 % | 3 % wurden religiöser |
| säkular | Traditionelle | 0,1 % | 3 % der säkular Aufgewachsenen wurden religiöser |
| Säkulare Peripherie | Säkulares Zentrum | 0,3 % | Aufstieg, keine direkte Zahl |
| Säkulares Zentrum | Säkulare Peripherie | 0,1 % | Abstieg, keine direkte Zahl |

| Regel | Inhalt (S) |
| --- | --- |
| Takt | einmal im Jahr, zusammen mit Erstwählern, Sterbefällen und dem Lebenslagen-Profil |
| säkular | wer säkular wird, geht ins Säkulare Zentrum und in die Säkulare Peripherie im Verhältnis der beiden in seiner Region |
| Anteile | Wechsler und Erstwähler kommen im aktuellen Mix der Anteile (pragmatisch bis Boykott) der Zielgruppe in ihrer Region an, die Bindung bringen sie wie unter Parteiidentifikation mit |
| Spanne | alle Faktoren einer Rate zusammen liegen zwischen 0,5 und 2 |

Erstwähler

| Regel | Inhalt (S) |
| --- | --- |
| Grundsatz | Kinder kommen im Milieu der Eltern an, Kinder der Russischsprachigen im Säkularen Zentrum oder der Säkularen Peripherie. Ein Jahrgang hat etwa 150.000 Kinder (S). Aus den Ankern unter Bevölkerung sind 71,3 % jüdisch, 25,7 % arabisch, davon 85 % mit Wahlrecht (ohne Ostjerusalem, S), 1,6 % Drusen (S), 18 % ultraorthodox. Die übrigen jüdischen Kinder verteilen sich nach Wahlberechtigten mal Anteil der Eltern im Lebenslagen-Profil (Entscheidung vom 1. Dezember 2026) |
| Ausnahme Ultraorthodoxe | 5 % der Kinder starten als Erwachsene schon außerhalb, verteilt wie bei den Grundraten |
| Schule | dieser Anteil hängt an den Kernfächern, die der Jahrgang erlebt hat, mit 10 Jahren Verzögerung. Pflicht ×1,5, Förderung nach Kernfächern ×1,25, Teilförderung ohne Kernfächer ×1 (Start), volle Förderung ohne Kernfächer ×0,8 |

Faktoren je Kennzahl

Jede Rate ist Grundrate mal Faktoren. Alle Faktoren sind beim Start 1, so bleibt 2015 genau. Fähigkeit und Gelegenheit werden multipliziert (siehe Indirekte Verschiebungen im Tab Gesetze und Ressorts).

| Weg | Fähigkeit | Gelegenheit | Bremse |
| --- | --- | --- | --- |
| Ultraorthodoxe gehen | Bildungsstand der Ultraorthodoxen durch Start | Anteil der Arbeitnehmer und Selbstständigen im Lebenslagen-Profil der Ultraorthodoxen durch Start, Kinderbetreuung und Arbeitspflicht wirken darüber. Dazu der Wehrdienst, Freistellung oder Berufsarmee ×0,95, Quoten ohne Strafen ×1 (Start), Pflicht mit Strafen ×1,1 | Förderung religiöser Einrichtungen, (Start durch jetzt) hoch 0,5 |
| religiös zu traditionell, traditionell zu säkular | | Armut des Milieus, (Start durch jetzt) hoch 0,5 | Sicherheitslage der Region, 1 minus 0,5 mal Anstieg seit Start durch 100 |
| Richtung religiöser | | | umgekehrt, 1 plus 0,5 mal Anstieg der Sicherheitslage seit Start durch 100 |
| Aufstieg aus der Peripherie | Bildungsstand der Säkularen Peripherie durch Start | Arbeitslosenquote, 5,3 durch jetzt, mal Zustand von Straßen und Bahn durch Start | |

Bildungsstand

| Regel | Inhalt (S) |
| --- | --- |
| Wert | je Milieu ein Index, 100 beim Start |
| Ziel | 60 mal Schulbudget je Schüler durch Start plus 40 mal Hochschulbudget je Einwohner durch Start, bei den Ultraorthodoxen zusätzlich mal Faktor der Kernfächer wie bei den Erstwählern |
| Tempo | jedes Jahr ein Zehntel des Wegs zum Ziel, weil Schule über Jahre wirkt |
| weitere | Kinderbetreuung hebt ihn früh, Studiengebühren senken ihn leicht, die Stärke folgt der Hebelregel (siehe Wirkungen je Gesetz) |

Probe für die Ultraorthodoxen 2015 bis 2022. Über die Erstwähler kommen etwa 0,48 Punkte im Jahr dazu, Sterbefälle und Wechsel nehmen etwa 0,08. Ihr Anteil an den erwachsenen Juden steigt damit von etwa 9 auf gut 10 %, 2022 waren es 10 %. Trotz des Austritts wachsen sie, weil etwa ein Viertel der jüdischen Kinder ultraorthodox ist (Geburtenrate 6,9 gegen 2,2 bei Säkularen und Traditionellen, siehe Zustandsdaten 2015). Geeicht wird im Verlaufstest an den Anteilen des Statistikamts 2015 bis 2023 und an Pew 2025 (von den säkular Aufgewachsenen bleiben 93 % säkular).

Gesetze wirken sofort auf die Zufriedenheit und damit auf die Wahl, auf die Gruppengröße nur über Jahre. So lässt sich die Bevölkerung nicht in einer Legislatur umbauen. Wie stark ein Milieu in einer Region ist, ändert sich also nur über Politik und ihre Folgen, vor allem über Umzüge zwischen den Regionen.

Das Lebenslagen-Profil wird jedes Jahr nachgerechnet, jede Lebenslage über einen Treiber aus Politik und Kennzahlen (Tabelle unten). Erstwähler kommen als Studierende und Arbeitnehmer dazu, Sterbefälle gehen bei den Rentnern ab. Wer das Milieu wechselt oder als Erstwähler dazukommt, bringt einen Teil der Bindung seiner Herkunftsgruppe mit (siehe Parteiidentifikation).

| Lebenslage | Treiber | Regel je Jahr (S) |
| --- | --- | --- |
| Arbeitslose | Arbeitslosenquote, dahinter unter anderem die Arbeitspflicht in der Grundsicherung | Anteil 2015 mal Quote durch 5,3, sofort |
| Arbeitnehmer und Selbstständige | Rest der Erwerbstätigen | was bei den Arbeitslosen dazukommt, geht hier ab und umgekehrt. Das Verhältnis zwischen beiden bleibt wie 2015, weil es keinen eigenen Treiber gibt |
| Rentner | Renteneintrittsalter für Männer und Frauen, Lebenserwartung | Zugang je 1/90 der Arbeitnehmer und Selbstständigen für Männer und für Frauen (S, die Profile kennen kein Geschlecht). Steigt eines der beiden Rentenalter um ein Jahr, fällt diese Hälfte in diesem Jahr aus, sinkt es um ein Jahr, kommt sie in diesem Jahr doppelt. Abgang über die Sterbefälle, die mit der Lebenserwartung zurückgehen (siehe Gesundheit) |
| Studierende | Hochschulbudget und Studiengebühren, bei den Ultraorthodoxen Kernfächer und Wehrdienst | Zugang über die Erstwähler, der Anteil der Studierenden unter ihnen ist der von 2015 mal Hochschulbudget je Einwohner durch den Wert von 2015. Abgang mit einer festen Rate je Milieu, beim Start so gesetzt, dass die Anteile 2015 ohne Politik gleich bleiben. Studiengebühren wirken mit (Gebühren durch Start) hoch −0,1 auf diesen Anteil. Der Abgang der Ultraorthodoxen aus Jeschiwa und Kollel in die Arbeit ist die Rate vom Start mal Bildungsstand durch Start, mal dem Faktor des Wehrdienstes und mal der Bremse durch die Förderung religiöser Einrichtungen wie beim Austritt (siehe Faktoren je Kennzahl), ohne den Anteil der Arbeitnehmer, der hier erst entsteht. Zusammen zwischen 0,5 und 2 (Codereife 8b Lage im Land v2) |
| Eltern | Geburtenrate des Milieus (Kindergeld) | Zielwert ist der Anteil 2015 mal Geburtenrate durch Geburtenrate 2015, der Anteil geht jedes Jahr ein Achtzehntel des Wegs dorthin, weil Kinder 18 Jahre Kinder bleiben |
| Soldaten und Reservisten | Wehrdienstdauer, Berufsarmee, Zahl der Berufssoldaten, Wehrdienst für Ultraorthodoxe | Zielwert ist der Anteil 2015 mal Dienstmonate der Männer durch 32, der Anteil geht jedes Jahr ein Fünftel des Wegs dorthin. Bei einer Berufsarmee ist der Zielwert die Zahl der Berufssoldaten durch die Wahlberechtigten, auf die Milieus verteilt wie 2015. Bei den Ultraorthodoxen gilt 0 bei Freistellung, 2 bei Quoten ohne Strafen (Start) und 10 bei Pflicht mit Strafen |
| nicht erwerbstätig | Kinderbetreuung, Arbeitspflicht in der Grundsicherung | der Rest des Profils, 2015 etwa ein Drittel bei arabischen Bürgern und ein Fünftel bei Ultraorthodoxen. Der Abgang in Arbeit ist die Rate vom Start mal (Kinderbetreuung durch Start) hoch 0,25, mal 1,05 bei Arbeitspflicht in der Grundsicherung (S) |

Die Russischsprachigen sind als Milieu eine Generation. Ihre in Israel geborenen Kinder gehören nicht mehr dazu, ohne Zuwanderung schrumpft und altert das Milieu also. Das ist gewollt und die eigentliche Aufgabe für Parteien, die von ihm leben.

| Punkt | Wirkung |
| --- | --- |
| lohnt sich jetzt | 2015 noch 13 % der Wahlberechtigten, mit vielen Rentnern, die häufiger wählen. Auf wenige Städte konzentriert und über eigene Medien günstig zu erreichen. Über eine Legislatur schrumpft das Milieu nur wenig |
| auf Dauer eine Falle | Yisrael Beiteinu fiel von 15 Sitzen 2009 auf 6 im Jahr 2015. Im September 2019 kam sie auf 8 zurück, als Lieberman mit dem Streit um den Wehrdienst auch säkulare Wähler außerhalb der Russischsprachigen gewann. Diese Entscheidung soll das Spiel verlangen |
| Erbe der Bindung | wer heute bei den Russischsprachigen stark ist, fängt bei ihren Kindern im Zentrum und in der Peripherie nicht bei null an |
| Zuwanderung als Hebel | Eingliederungshilfe, Einwanderungsgesetze und Ereignisse füllen das Milieu wieder auf. Eine Partei kann ihr Milieu also über Politik stärken und nicht nur über Wahlkampf |

### Zwei Ebenen

Jeder Wähler gehört zu genau einem Milieu. Die Gruppen des Originalspiels werden als Lebenslagen weiterverwendet, an Israel angepasst und um die Selbstständigen ergänzt, aber nicht als feste Zuordnung, sondern als Profil je Milieu.

| Ebene | Was sie bestimmt | Gruppen |
| --- | --- | --- |
| Milieu (neu) | Identität, langfristige Parteibindung, Werte | die 8 Gruppen oben |
| Lebenslage (aus dem Original) | Interessen, Zufriedenheit mit Gesetzen und Wirtschaft. Als Profil mit Anteilen je Milieu, die sich überschneiden dürfen (ein arbeitender Vater ist Arbeitnehmer und Elternteil) | Arbeitnehmer, Selbstständige, Arbeitslose, Rentner, Studierende, Eltern, Soldaten und Reservisten. Schüler wählen nicht und fließen nur in die Zufriedenheit der Eltern ein |

Die Profile werden pro Milieu landesweit festgelegt, nur die Milieus pro Region. Ein Gesetz wirkt mit den Anteilen des Profils auf das Milieu. Gerechnet wird damit auf 8 Milieus mal 4 Anteilen mal 17 Regionen.

Lebenslagen-Profile 2015 (Entwurf) in Prozent der Wahlberechtigten, Überschneidungen sind erlaubt. Anker sind die Beschäftigungsquoten je Gruppe. Bei den Ultraorthodoxen zählen Jeschiwa- und Kollel-Schüler als Studierende, bei den Selbstständigen auch Bauern in Moschawim und kleine Ladenbesitzer.

| Milieu | Arbeitnehmer | Selbstständige | Arbeitslose | Rentner | Studierende | Eltern | Soldaten und Reservisten |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Säkulares Zentrum | 59 | 9 | 3 | 18 | 8 | 35 | 12 |
| Säkulare Peripherie | 54 | 8 | 6 | 15 | 5 | 40 | 12 |
| Traditionelle | 56 | 8 | 5 | 17 | 5 | 42 | 11 |
| Nationalreligiöse | 58 | 8 | 3 | 9 | 10 | 55 | 18 |
| Ultraorthodoxe | 41 | 4 | 3 | 6 | 25 | 70 | 2 |
| Russischsprachige | 51 | 4 | 5 | 33 | 4 | 22 | 6 |
| Arabische Bürger | 41 | 7 | 6 | 7 | 6 | 60 | 0 |
| Drusen | 48 | 7 | 6 | 9 | 6 | 52 | 12 |

Die Konfliktlinie zwischen Arbeit und Kapital steckt damit zweimal im Modell. Das Weltbild läuft über die Achse Wirtschaft, das Eigeninteresse über die Lebenslagen Arbeitnehmer und Selbstständige. Ein Handwerker in der Peripherie kann also für den Sozialstaat sein und trotzdem über einen höheren Mindestlohn schimpfen.

Insgesamt gibt es drei Wege zur Wahlentscheidung.

| Weg | worauf er wirkt | Beispiel |
| --- | --- | --- |
| Achsen (Weltbild) | wen man wählt | ein Selbstständiger wählt Zehut, weil er für den Minimalstaat ist, nicht weil er selbstständig ist |
| Kerninteressen | wen man wählt, über die Haltung der Parteien zu wenigen Gesetzen mit sehr viel Gewicht | Wehrdienst für Ultraorthodoxe |
| Lebenslagen | Zufriedenheit mit der Regierung, Wahlbeteiligung, Zielmilieus der Protestparteien | eine Rentenkürzung trifft die Russischsprachigen mit 33 % Rentnern am härtesten |

Die Lebenslagen reagieren auf Gesetze, Wirtschaftslage und Ereignisse. Verliert die Regierung dadurch, entscheiden wieder die Achsen, wohin die Stimmen gehen. Unzufriedene Russischsprachige gehen zur nächsten Partei innerhalb ihrer Schmerzgrenze, etwa Yisrael Beiteinu in der Opposition, oder bleiben zu Hause. Dass die Lebenslage nicht direkt bestimmt, wen man wählt, ist Absicht. Eigeninteresse erklärt Wahlverhalten erstaunlich schlecht, das Weltbild viel besser (Sears und Funk 1991). Ausnahmen sind große, klare und sofort spürbare Folgen, dafür gibt es die Kerninteressen und die aktuellen Themen. Auch bei der Wirtschaft urteilen Wähler eher nach der Lage des Landes als nach dem eigenen Geldbeutel (Kinder und Kiewiet 1981).

Die Zufriedenheit mit einem Gesetz geht an die ganze Regierung. Die Partei, die das Gesetz einbringt, bekommt dazu einen kleinen Bonus bei den Milieus, denen es auf einer Kern- oder Nebenachse oder bei einem Kerninteresse gefällt. Klein bleibt er, weil kleine Partner für Erfolge kaum belohnt werden, den Großteil bekommt die Partei des Regierungschefs (Duch und Stevenson 2008). Erhöht Yisrael Beiteinu als Partner die Renten, gewinnt sie bei russischsprachigen Rentnern etwas mehr als der Rest der Regierung. Prüffall im Verlaufstest ist Kulanu, die 2019 trotz ihrer Preispolitik von 10 auf 4 Sitze fiel.

Laune bei der Wahl

| Regel | Inhalt |
| --- | --- |
| Partei des Regierungschefs | ihr Nutzen ändert sich bei jeder Teilgruppe um 0,03 mal deren Laune gegenüber der Regierung (S, siehe Laune und Tempo). In den Zielmilieus einer Klientelpartei in der Koalition ist es umgekehrt, sie bekommt den vollen Wert und der Regierungschef ein Viertel, weil ihre Wähler den Erfolg der Partei zuschreiben, die ihn heimgebracht hat (Entscheidung vom 2. Dezember 2026) |
| Partner | ein Viertel davon |
| einbringende Partei | bei Freude über ihr Gesetz ein Viertel zusätzlich |
| gegen eine Partei | Ärger über ein gebrochenes Versprechen zählt bei ihr voll |
| Ergebnis | zählt als Änderung gegen den Bezugswert, Wähler urteilen danach, ob es besser oder schlechter wird. Eine dauerhaft schlechte Lage kostet nach der Gewöhnung nichts mehr |
| Umrechnung | 0,1 weniger Nutzen kostet den Likud 1,7 Punkte und 2 Sitze, alle fünf Regierungslisten 2015 zusammen 1,4 Punkte und 3,5 Sitze. Eine Laune von minus 4 am Wahltag kostet die Regierung so gut 2 Punkte (Codereife 8b Wählermodell v3) |
| Eichung | im Verlaufstest an den Kosten des Regierens, Regierungsparteien verlieren im Schnitt 2 bis 3 Punkte je Legislatur (Nannestad und Paldam 1999, Cuzán 2022), dazu Kulanu 2019 und Yesh Atid 2015 |
| Startbild | die Laune beim Start ist nicht 0 (Dauerwirkung, Kindergeld). Die Ausgangswerte werden mit ihr neu geeicht wie im Rechentest 8b, die Startwahl bleibt genau. Die Laune am Wahltag kommt aus der Dauerwirkung von Ausnahmezustand, Militärzensur und religiösen Gerichten und aus drei Reizen vor dem Start, der Kürzung des Kindergelds 2013 (Ärger 15) und dem Wehrdienstgesetz 2014 (ein Viertel davon) bei den Ultraorthodoxen und dem Juli 2014 bei den arabischen Bürgern (Diskriminierung durch ein Ereignis, 7,5). Der Ärger der harten Linie über die Waffenruhe 2014 zählt nicht, bis zum Start hatte sich die Regierung erholt. Die Laune liegt beim Säkularen Zentrum bei −3, bei Ultraorthodoxen und arabischen Bürgern bei −7, sonst knapp über 0. Nachgeeicht ändern sich die Ausgangswerte um höchstens 0,008, der Fehler über die zehn Städte bleibt bei 0,055 (Codereife 8b Startbild v1) |

### Wahlentscheidung nach dem Ann-Arbor-Modell

Die Wahlentscheidung folgt der Trias aus Parteiidentifikation, Kandidatenorientierung und Sachfragen ([bpb](https://www.bpb.de/themen/politisches-system/wahlen-in-deutschland/335668/parteiidentifikation-kandidatenorientierung-und-politische-streitfragen/)). Die pauschalen 2 % für den Spitzenkandidaten fallen weg.

| Faktor | Im Spiel | Dauer |
| --- | --- | --- |
| Parteiidentifikation | Bindung vor allem an das Lager, an die einzelne Partei schwächer (siehe Parteiidentifikation). Wächst und schwindet langsam | langfristig |
| Kandidatenorientierung | Eigenschaften des Spitzenkandidaten, jedes Milieu gewichtet anders. Die Beliebtheit gilt je Milieu plus 10 mal Verhältnis des Milieus zum Milieu des Kandidaten, Bennett liegt so bei Ultraorthodoxen bei 50 statt 60 (S, Entscheidung vom 2. Dezember 2026). „Einer von uns“ (+0,4) gilt voll im Heimatmilieu des Kandidaten und in jedem anderen Milieu nach seiner Lage in dessen Spannen auf den Kern- und Nebenachsen (Gewicht ab 20), 1 in der Mitte, 0 am Rand, das kleinste Maß zählt, unter 0,25 nichts (S). Es zählt also nicht nur, woher er kommt, sondern ob er politisch zur Gruppe passt (Entscheidung vom 4. Dezember 2026). Am stärksten bei Bürgermeisterwahl und Personenparteien | kurzfristig |
| Sachfragen | Abstand auf den Achsen, gewichtet nach den Prioritäten des Milieus und der aktuellen Wichtigkeit der Themen (Ereignisse, Medien), dazu die Laune gegenüber der Regierung (siehe Laune bei der Wahl) und die Haltung der Parteien zu den aktuellen Themen | kurzfristig |
| Mobilisierung | Wahlbeteiligung je Gruppe, siehe Wahlbeteiligung und Mobilisierung | kurzfristig |

Eigenschaften der Spitzenkandidaten

1. Bekanntheit
2. Beliebtheit
3. Typ (z. B. Volkstribun im Wahlkampf)
4. Herkunft, aber nur in Milieus ohne eigene Partei und regional (siehe Kandidaten aus dem Milieu)

Stammwähler hängen an ihrem Lager, oft an mehreren Parteien darin zugleich, und reagieren nur schwach auf Kurzfristiges. Sind Kandidat und Themen klar gegen ihre Partei, wechseln sie zuerst zu einer anderen Partei ihres Lagers, je nach Bindung und Nähe. Zu Hause bleiben drei Gruppen. Erstens, wer keine Partei innerhalb seiner Schmerzgrenze findet. Zweitens die Boykottierer, außer Empörung holt einen Teil von ihnen an die Urne. Drittens, wer nicht mobilisiert wird, denn wie viele einer Gruppe wählen, regeln Grundwert, Empörung und Wahlkampf (siehe Wahlbeteiligung und Mobilisierung). Wechselwähler entscheiden nach Kandidat und Themen. Werbung wirkt über Zuspruch und Mobilisierung statt als pauschale Prozente (siehe Wahlkampf nach Regionen).

Technisch ersetzt das den heutigen Wählerbestand. Das Spiel rechnet jede Woche eine Wahlabsicht pro Milieu, Anteil und Region. Eine eigene Trägheit hat sie nicht, träge sind schon Bindung, Anteile und Lebenslagen, und Reize klingen von selbst ab, so bleiben späte Wechsel möglich (Codereife 8b Wählermodell v1). Umfragen lesen daraus mit Messfehler, die Wahl ist die Absicht am Wahltag plus Zufall (siehe Zufall am Wahltag).

Zufall am Wahltag

Echte Umfragen lagen in den letzten Tagen je Liste meist etwa 1 Sitz neben dem Ergebnis, die Blöcke aber gemeinsam 2 bis 4 Sitze, 2022 bei Netanyahus Lager etwa 3 zu niedrig und im September 2019 etwa 4 zu hoch (Madad, Jewlicious). Würfe nur je Liste gleichen sich beim Block aus, deshalb gibt es drei Würfe.

| Wurf | Größe | Wirkung |
| --- | --- | --- |
| je Liste auf den Nutzen | Streuung 0,1 (S) | etwa 1 Sitz je Liste |
| je Milieu auf die Beteiligung | Streuung 5 % ihres Werts (S) | Überraschungen wie die arabische Beteiligung 2026 |
| Stimmung der Achse Sicherheit | ein gemeinsamer Wurf mit Streuung 5 Punkte (S), er verschiebt die Lage aller Milieus auf der Achse | die Blöcke liegen 2 bis 3 Sitze daneben |
| Ergebnis 2015 | 100 gerechnete Wahlen | der Likud in 2 von 3 bei 28 bis 32 Sitzen, Meretz in etwa 85 % drin, Yachad in etwa 35 % (Codereife 8b Wählermodell v1) |

### Kandidaten aus dem Milieu

Gerechnet wird nicht mit jedem Politiker einzeln. Je Partei und Milieu zählt nur die bekannteste Person aus dem Milieu in ihrem Personal. Milieu und Heimatregion hat jeder Politiker ohnehin.

| Fall | Wirkung |
| --- | --- |
| Milieu ohne eigene Partei (für keine Partei Zielmilieu, 2015 die Drusen) | hat die Partei einen Politiker aus dem Milieu mit Bekanntheit ab 10, egal auf welchem Platz, öffnet sich ihre Liste dort auch jenseits der Schmerzgrenze, und sie bekommt bei allen Gruppen des Milieus einen festen Bonus von 1,0 im Nutzen (S, Rechentest). Der Bonus wächst nicht mit der Bekanntheit, denn 2015 brachte der bekannteste Druse (Kara, Likud) seiner Liste die wenigsten drusischen Stimmen. Chef oder nicht ist egal. Spitzenkandidat und Ausgangswert der Partei zählen dort nicht, nur die Person. Gründet sich eine Partei für das Milieu, fällt die Regel von selbst weg |
| Milieu mit eigener Partei | kein Bonus für die Herkunft. Der Spitzenkandidat wirkt über Beliebtheit und Bekanntheit. Im Rechentest machte ein Herkunftsbonus für Spitzenkandidaten den Abgleich schlechter |
| Regionales Personal | wer Bürgermeister, Vizebürgermeister oder Spitzenkandidat bei der Kommunalwahl war, bringt bei der nächsten nationalen Wahl in seiner Heimatregion einen Bonus bei Wählern seines Milieus, auch ohne Regierungsbeteiligung. Er rechnet wie der lokale Kandidat bei Kommunalwahlen, nur in der Heimatregion, nur bei Wählern seines Milieus und solange er in der Partei ist. Der Bürgermeister zählt mal 0,5 (mit Bekanntheit 100 und Beliebtheit +10 wie in seiner Stadt), Vize, Vorsitz des Regionalrats und unterlegener Spitzenkandidat mal 0,25 mit ihren eigenen Werten (S). Ab Beliebtheit 50 bringt er etwas, von 30 bis 49 nichts, darunter schadet er, gerechnet ab 30 statt ab 50, sonst stellte eine Partei lieber niemanden auf. Mit den Bürgermeistern von 2015 verschiebt das keine Partei um mehr als 0,25 Sitze (Schritt 10 Regionales Personal v1) |

2015 hatten Zionistische Union, Kulanu, Yisrael Beiteinu, Vereinte Liste und Likud drusische Kandidaten (Saad auf Platz 26, Hasson, Amar, Abu Ma'aruf auf Platz 13 und Kara), und die drusischen Stimmen verteilten sich auf alle fünf, Zionistische Union 24 %, Kulanu 19 %, Yisrael Beiteinu 17 %, Vereinte Liste 16 % und Likud 7 % (Ergebnisse je Wahllokal aus dem Datensatz [Israel-Data](https://github.com/JacobWeinbren/Israel-Data)).

### Parteiidentifikation

Die Bindung wird für jede Gruppe aus Milieu und Anteil getrennt geführt (8 mal 4, Boykottierer haben per Definition keine). Jede Partei hat dort einen eigenen Wert von 0 bis 100, unabhängig von den anderen. Zwei Parteien können in derselben Gruppe also beide hoch liegen, und so ergibt sich die Lagerbindung von selbst. Pragmatische Nationalreligiöse hängen z. B. am Jüdischen Heim und am Likud zugleich, kompromisslose Ultraorthodoxe nur an UTJ. Eine Verteilung auf zusammen 100 wäre dagegen nur das Wahlergebnis der Gruppe noch einmal.

Die Bindung ist das Gedächtnis dafür, wie eine Gruppe bisher gewählt hat (laufende Bilanz). Nach jeder Wahl rückt jeder Wert etwa ein Viertel des Abstands auf ein Ziel zu. Die stärkste Partei der Gruppe bekommt als Ziel die Obergrenze, eine Partei mit halb so vielen Stimmen die Hälfte davon. Die Obergrenze hängt am Anteil.

| Anteil | Obergrenze der Bindung |
| --- | --- |
| pragmatisch | 50 |
| prinzipientreu | 80 |
| kompromisslos | 100 |
| Boykott | 0 |

Von Hand eingetragen wird nichts. Den Startwert rechnet der Rechentest aus. Er geht von der Wahlgeschichte vor 2015 aus und eicht die Bindung gegen die Ergebnisse 2015 im Land, in 10 Städten und 5 Sektoren. Die Hauptpartei jedes Milieus steht dabei fest auf der Obergrenze, die übrigen Werte bleiben höchstens ein Viertel der Obergrenze neben der Wahlgeschichte (bei den Drusen die Hälfte). Partner einer gemeinsamen Liste von 2015 bekommen eigene Wähler. Wer 2015 an eine gemeinsame Liste gebunden war, hing an der Liste und nicht an einem Partner, in jedem Zielmilieu, das mehrere Partner ansprechen, haben sie deshalb dieselbe Bindung wie der stärkste von ihnen. Innerhalb der Liste wählt jeder mit derselben Streuung wie zwischen Listen, mit dem Ausgangswert je Partei (siehe Ausgangswert). Der Wert der Liste bleibt der ihrer besten Partei, das Ergebnis 2015 bleibt gleich. Vorher bekam jeder Wähler ganz den nächsten Partner, Tkuma hatte auf der Liste 0 %, Otzma als eigene Liste über die Streuung 11 % der pragmatischen Nationalreligiösen, und Teil einer Liste zu sein war ein Nachteil. Jetzt wächst Tkuma mit der Härte, bei den Nationalreligiösen pragmatisch 8 %, prinzipientreu 13 %, kompromisslos 16 %, das Jüdische Heim führt aber in allen drei (Entscheidungen vom 4. Dezember 2026). Ein Gleichgewicht, in dem die Bindung dem Modell folgt, bis sie sich nicht mehr ändert, taugt dafür nicht. Es verfestigt dessen Fehler, im Test hingen so pragmatische Ultraorthodoxe am stärksten an Tkuma. Ausnahme ist Kulanu als frische Gründung mit wenig Bindung (siehe Parteiidentifikation neuer Parteien). Die Werte stehen im Rechentest Startbild. Eine gemeinsame Liste zählt in der Wahlgeschichte je Milieu für den Partner, dessen Zielmilieu es ist. Likud Beiteinu 2013 zählt bei den Russischsprachigen für Yisrael Beiteinu, die Bindung an den Likud liegt dort deshalb bei 0,35 (Ü nach 2006 und 2009, Likud 8 bis 17 %, Yisrael Beiteinu 35 bis 50 %, Entscheidung vom 4. Dezember 2026).

Die feste Hauptpartei gilt nur für den Startwert, danach gilt die Regel oben. Gewinnt eine neue Partei ein Milieu mit doppelt so vielen Stimmen wie die alte, ist sie nach etwa vier Wahlen dessen Hauptpartei. Verliert sie vorher wieder, ist ihre Bindung noch dünn, und sie stürzt schnell ab wie Kadima 2013.

Wer eine gemeinsame Liste wählt, zählt für die Bindung bei allen Parteien der Liste, nicht nur bei der nächstgelegenen. Sonst verliert etwa Hadash in der Vereinten Liste seine Wähler an Ra'am und Ta'al, nur weil die bei einem Teil der Wähler näher liegen.

Was das Modell für 2015 nicht erklärt, gleicht ein Ausgangswert je Partei aus, wie die Startwerte im Basegame. Er sorgt dafür, dass die Startwahl genau die Sitze von 2015 ergibt, und halbiert sich mit jeder Knessetwahl, Kommunalwahlen rechnen mit dem aktuellen Wert (gleicher Faktor wie beim Erbe der Bindung), danach übernimmt das Modell. Geeicht wird er mit dem Wahlkampf, den alle Computerparteien nach ihrem Plan führen, weil auch das echte Ergebnis 2015 einen Wahlkampf enthält, ebenso die Grundwerte der Wahlbeteiligung. Wer schlechter wirbt als der Computer, landet so unter 2015, wer besser wirbt, darüber. In Milieus ohne eigene Partei wirkt er nicht, dort zählt nur die Person. Die Werte 2015 reichen von −0,7 (UTJ) bis +0,9 (Zionistische Union), eine volle Bindung ist 0,9 wert. Hier landet auch die aktuelle Politik von 2015, denn bei einer einzigen Wahl lässt sie sich davon nicht trennen. Spaltet sich eine Partei, behalten beide Teile den Wert, wie bei der Bindung. Bei einer Fusion gilt das Mittel der beiden Werte nach Stimmen der letzten Wahl, bei einer gemeinsamen Liste bekommt jede Partei den Wert der Liste plus einen geeichten Versatz, der ihr auf der Liste ihren Anteil an Wählern gibt. Der Anteil kommt aus dem letzten getrennten Antritt der Partner und nicht aus dem Listenschlüssel, der nur über Plätze verhandelt wurde. Zionistische Union nach 2013 (Awoda 11,39, Hatnua 4,99), Vereinte Liste nach 2013 (Hadash 2,99, Ra'am und Ta'al 3,65 nach Schlüssel 3 zu 2, Balad 2,56), Jüdisches Heim nach 2009 (Mafdal 2,87, Tkuma 2,65 als etwa 80 % der Nationalen Union, S), Yachad nach 2013 (Otzma LeYisrael 1,76, Yachad der Rest von 2,97). Die Versätze ergeben zusammen genau den Wert der Liste. Geeicht wird wie gespielt, auf den Listen von 2015 wirkt für jeden Partner außer dem Kopf sein eigener Chef als Kandidat, vorher zog Uri Ariel Tkuma im Spiel um 0,67 herunter, in der Eichung aber nicht (Entscheidungen vom 4. Dezember 2026). Getrennt holen die Parteien so zusammen nicht mehr als vorher die Liste. Treten sie wieder gemeinsam an, rechnet die Liste mit ln der Summe von e hoch den Werten ihrer Parteien, das ergibt wieder den Listenwert. Beispiel Zionistische Union (+0,91, Schlüssel 19 zu 5), Awoda +0,68, Hatnua −0,65. Ohne die Teilung bekäme jede Partei den vollen Wert, im Kommunaltest holten Awoda und Hatnua getrennt in Tel Aviv so 16 statt 12 Sitze. Der Ausgangswert gilt je Partei und nicht je Liste. Wer eine neue gemeinsame Liste wählt, bekommt den Wert der Partei auf der Liste, die er wählt, die Listen von 2015 bleiben wie geeicht. Tritt eine Partei aus einer Liste von 2015 allein oder anders an, behält sie in ihren Zielmilieus den Wert der alten Liste, anderswo nur ihren eigenen. Sprechen mehrere Parteien der alten Liste dasselbe Milieu an, teilen sie sich den Wert dort nach dem Wähleranteil, zusammen also nie mehr als die Liste. Vorher bekamen Awoda und Hatnua im Zentrum beide den vollen Wert der Zionistischen Union, Hatnua war dort allein so stark wie Yesh Atid. Jetzt kommt Hatnua allein auf etwa 1 %, echt lag Livni 2019 allein unter der Hürde und gab auf (Entscheidung vom 4. Dezember 2026). Ebenso wirkt der Spitzenkandidat einer neuen Liste nur auf seine eigene Partei, bei den übrigen Mitgliedern wirkt ihr eigener Chef (Entscheidungen vom 2. Dezember 2026). Neue Parteien beginnen bei 0. Zehut beginnt bei 1,36, damit es beim Start bei etwa 1 % Wahlabsicht liegt (S, Codereife 8b Wählermodell v1). Das liegt über der Spanne der übrigen, weil Sichtbarkeit und Feiglins niedrige Beliebtheit stark ziehen. Die Stimmen kommen vor allem von Russischsprachigen, Peripherie und Traditionellen.

Wahl des Regierungschefs. Wähler stärken im eigenen Lager die Partei, die den Ministerpräsidenten stellen kann (strategisches Wählen, Cox 1997, Israel 2015). Eine Chance auf das Amt hat jede Liste der letzten öffentlichen Umfrage, und zwar Sitze zum Quadrat durch die Summe der Quadrate aller Listen (Ü). Jede Partei, die für eine Gruppe in Frage kommt (Vorauswahl, Verhältnis zum Milieu mindestens 0), bekommt dort 1,18 mal ihre Chance mal die Knappheit des Rennens (S, geeicht an den Nationalreligiösen 2015, Jüdisches Heim 54 %, Likud 22 %). Knappheit ist 4 mal a mal (1 minus a), a ist der Anteil der Ersten an den Quadraten der Sitze der beiden Stärksten, bei Gleichstand also 1. Strategisch gewählt wird vor allem in knappen Rennen (Cox 1997), liegt eine Partei weit vorn, zieht sie weniger fremde Wähler an (Entscheidung vom 4. Dezember 2026). Die stärkste Partei, die in Frage kommt, zieht so am meisten. Tauschen zwei Bewerber den Platz, springt nichts, weil keine Gruppe ihren ganzen Bonus auf einmal umlegt. Eine Grenze bei Platz 2 gibt es nicht. Strategisch gewählt wird nur im Wahlkampf (die 14 Wochen vor der Wahl), zwischen den Wahlen zeigen die Umfragen die aufrichtige Wahl. Die Chance kommt aus dem Schnitt der letzten 3 Umfragen (Entscheidung vom 4. Dezember 2026). Das hängt an Lage und Position, nicht an einer Partei. Ziel ist, dass das Modell selbst erklärt, was bisher der Ausgangswert ausglich, damit sein Abklingen nichts kippt (Entscheidung vom 4. Dezember 2026).

Wechseln Wähler das Milieu oder kommen Erstwähler dazu, bringen sie einen Teil der Bindung ihrer Herkunftsgruppe mit, als Startwert die Hälfte. Die Bindung der Zielgruppe ist danach das gewichtete Mittel aus beiden. Eltern geben ihre Parteibindung an die Kinder weiter, abgeschwächt (Jennings und Niemi 1968). Geeicht wird im Verlaufstest.

#### Erstwähler

Erstwähler unterscheiden sich in drei Punkten von Älteren. Eine feste Verschiebung in eine Richtung gibt es dabei nicht.

| Punkt | Regel | Beleg |
| --- | --- | --- |
| Bindung | sie bringen nur die halbe Bindung ihrer Herkunftsgruppe mit (siehe oben) | die Bindung an eine Partei wächst mit den Jahren (Converse 1969) |
| Beweglichkeit | Kandidat und Wahlkampf wirken bei ihnen bis zur nächsten Wahl anderthalbfach (S) | in jungen Jahren ändern sich Einstellungen leichter (Krosnick und Alwin 1989) |
| Prägung | jedes Jahr verschiebt sich die Spanne eines Milieus um den Anteil der Erstwähler mal der Stimmung der Achse in den Jahren davor (S). Bei Älteren klingt die Stimmung wieder ab, bei den Jungen bleibt ein Teil | danach verfestigen sich Einstellungen (Krosnick und Alwin 1989). In Israel sind jüngere Jahrgänge seit Anfang der 2000er deutlich falkenhafter als ältere |

- Junge stehen nicht automatisch liberaler. 2022 ordneten sich 73 % der 18- bis 24-Jährigen rechts ein (IDI), und junge Israelis zeigen weniger Bindung an Meinungsfreiheit und gleiche Rechte als ältere (Reichman-Universität). Dass Zehut bei jungen Rechten ankommt, ergibt sich aus geringer Bindung, Kandidat, Wahlkampf und dem Thema Cannabis.
- Der größere Teil des Abstands zwischen Jung und Alt ist Demografie. Unter den Jungen gibt es mehr Ultraorthodoxe und Nationalreligiöse, und das steckt schon in der Herkunftstabelle. Die Prägung wird erst danach geeicht und bleibt klein.
- Erstwähler nach [JNS](https://www.jns.org/news/poll-israelis-remain-proud-of-identity-youth-identify-more-as-right-wing), [Reichman-Universität](https://www.runi.ac.il/en/research-institutes/government/libres/research/democratic-values-and-challenges-to-democracy/young-israelis-are-drifting-away-from-democracy) und [Research and Politics](https://journals.sagepub.com/doi/full/10.1177/20531680241258512).

### Parteiidentifikation neuer Parteien

| Entstehung | Bindung zum Start |
| --- | --- |
| Abspaltung | in den Gruppen des Flügels wandert sofort die Hälfte der Bindung an die Mutterpartei zur neuen Partei, die Mutter behält die andere Hälfte (S). Aus einer Partei mit Rat wandert nur 1/5, weil nur die Anhänger des eigenen Rabbiners mitgehen (siehe Rabbiner). Wer mitgeht, löst sich von der alten Partei und hängt gleich an der neuen, aber in einer Gruppe geht nie jeder mit. In den übrigen Gruppen hat die neue Partei 0 und die Mutter bleibt gleich. Legt der Spieler bei einer Partei der Ultraorthodoxen den Rat ab, wandern dort 98 % (siehe Rat ablegen) |
| Fusion | je Gruppe b1 plus b2 minus b1 mal b2 durch die Obergrenze, nie darüber (S). Wer an einer der beiden hing, hängt an der neuen Partei, wer an beiden hing, zählt einmal, z. B. pragmatisch 40 und 30 ergibt 46 von 50. Einen eigenen Abzug bei der Bindung gibt es nicht. Wähler, die nur eine der beiden mochten, gehen über die Vorauswahl und die gemittelte Position verloren, wie bei Likud Beiteinu 2013 (42 auf 31 Sitze). Beim Anschluss gilt dasselbe |
| Neugründung um eine bekannte Person | Bindung 0, wie bei Gründungen durch Parteilose und beim Spieler. Sie wächst nach der normalen Regel, ein Viertel des Wegs je Wahl, also nur, wenn die Partei sich hält. Tragen müssen Kandidat und Sichtbarkeit |
| Neugründung aus einem unvertretenen Milieu | unvertreten heißt, keine andere Partei hat das Milieu als Zielmilieu, zum Start trifft das nur die Drusen. Ist es ihr Zielmilieu und kommt ihr Chef daraus, rückt die Bindung dort bei den ersten zwei Wahlen nach der Gründung die Hälfte statt ein Viertel des Wegs zum Ziel (S). Das Ziel bleibt dasselbe, schnelle Bindung gibt es also nur, wenn sie das Milieu auch gewinnt. Vorbild ist Yisrael BaAliyah, 1996 mit 7 Sitzen bei erwarteten 3 bis 4, 1999 mit 6, 2003 mit 2 |
| Gemeinsame Liste | Bindung bleibt bei den Einzelparteien |

- Löst sich eine Partei auf, fällt ihre Bindung weg. Ihre Wähler suchen über Position, Kandidat und Vorauswahl eine neue Partei und bauen dort nach der normalen Regel neu auf (S).
- Die geerbte Bindung entscheidet bei der ersten Wahl wenig, dort zählen Position, Kandidat und die Teilung ähnlicher Parteien. Ihr Gewicht liegt danach. Wandert sie, bleiben die Wähler bei der neuen Partei, statt schnell zurückzukehren.
- Prüfpunkt im Verlaufstest. Spalten sich Bennett und Shaked Ende 2018 vom Jüdischen Heim ab, soll die neue Partei ohne Abzug an der Hürde bei etwa 3 % landen und das Jüdische Heim bei 3,5 bis 4 % (echt April 2019 3,22 % und 3,70 % mit Tkuma und Otzma). Im Test der Startwahl lag sie bei 1,7 %, mit Bennetts Beliebtheit bei 70 statt 60 bei 2,7 %, ob die Hälfte oder alles an Bindung wandert, änderte nur 0,1 Punkte. Reicht der Kandidat im Verlauf nicht, wird dort geeicht, wie stark er bei Neugründungen zieht (Codereife 8b Wählermodell v7).

### Wahlbeteiligung und Mobilisierung

Die Wahlbeteiligung wird je Milieu und Anteil berechnet (8 mal 4, der Boykottanteil liegt immer bei 0 %). Dazu kommen ein Faktor je Wahlart und Milieu und Regionalfaktoren nur als Ausnahme, z. B. für die Beduinen im Negev, die deutlich seltener wählen als die Araber in Galiläa. Die Gesamtbeteiligung ergibt sich daraus. Die feste Spanne des Originals (etwa 50 bis 80 %) fällt weg. Die Obergrenze ist für alle Gruppen gleich, 95 % der Wahlberechtigten im Land nach dem Faktor außerhalb der Großstädte (S), auf Basis der Großstädte also 95 in den Großstädten und 86,4 außerhalb. Wer nie wählt, steckt im Boykottanteil. Die Grenze eines ganzen Milieus ist deshalb 95 mal (1 minus Boykottanteil), bei den arabischen Bürgern 85,5, bei den Ultraorthodoxen 87,4, und sie wächst, wenn Boykottierer zurückkommen (siehe Wie sich die Anteile verschieben). Die Untergrenze hat jedes Milieu in den Daten, sie braucht nur der Verdruss.

Wie stark das schwanken kann, zeigt die arabische Beteiligung bei Knesset-Wahlen. Sie lag 2015 bei 63,5 %, im April 2019 bei 49,2 %, 2020 bei 64,8 %, 2021 bei 44,6 %, 2022 bei 53,2 % ([INSS](https://www.inss.org.il/wp-content/uploads/2022/11/No.-1661.pdf)) und 2026 nach ersten Angaben bei etwa 80 %, während die Gesamtbeteiligung bis 2022 nur zwischen 67 und 72 % lag ([Jewish Virtual Library](https://www.jewishvirtuallibrary.org/israeli-central-elections-committee)) und 2026 bei 77,7 %. Die Gründung der gemeinsamen Liste 2015 hob die Beteiligung ([Doha Institute](https://www.dohainstitute.org/en/PoliticalStudies/Pages/Arab-Israeli-Voting-Patterns-and-their-Ramifications-in-the-24th-Knesset-Elections.aspx)), Spaltung und Streit zwischen den Parteien 2021 senkten sie ([Times of Israel](https://www.timesofisrael.com/low-voter-turnout-projected-among-arab-israelis-amid-frustration-party-squabbles/amp/)).

| Einfluss | Wirkung |
| --- | --- |
| Grundneigung | eigener Wert je Milieu und Anteil, dazu ein Faktor je Wahlart (Knesset, Kommunal). Arabische Bürger wählen in ihren Gemeinden eher als bei der Knesset, in Tel Aviv ist es umgekehrt |
| Lebenslage | Milieus mit vielen Rentnern wählen häufiger, mit vielen Studierenden seltener. Damit 2015 genau herauskommt, zählt nur die Veränderung seit dem Start, Beteiligung plus 0,15 mal (Rentneranteil minus Anteil 2015) minus 0,15 mal (Studierendenanteil minus Anteil 2015), alles in Prozentpunkten (S). Die Anteile kommen aus dem jährlich nachgerechneten Profil (siehe Wie Gruppen wachsen und schrumpfen) |
| Passendes Angebot | wer keine Partei innerhalb seiner Schmerzgrenze findet, bleibt zu Hause (siehe Ablauf vor jeder Wahl), eine eigene Zahl gibt es nicht |
| Wirksamkeit | wirkt nicht auf die Beteiligung, sondern auf die Wahl. Ihr Nutzen sinkt bei allen Wählern um 0,4 mal die Chance, an der Hürde zu scheitern, nach dem Schnitt der letzten 3 öffentlichen Umfragen und ihrem Messfehler (S, im Test 1 Punkt), wie beim Regierungschef. Eine einzelne Umfrage mit Messfehler kippte sonst Wähler einer Partei knapp über der Hürde, Shas schwankte 2017 bei den Haredim von Woche zu Woche zwischen 16 und 27 %. Wer einer geistigen Führung folgt (prinzipientreue und kompromisslose Ultraorthodoxe), wählt ihre Partei auch an der Hürde, sie ist für ihn die einzige in Reichweite (Entscheidungen vom 4. Dezember 2026). Stufen von 0,4 und 0,2 ergaben eine zweite Hürde, an der eine neue Partei je nach den ersten Umfragen ganz drin oder ganz draußen war (Szenarien Spielerpartei v4). Wer wechselt, hängt an den Alternativen in seiner Schmerzgrenze, Prinzipientreue und Kompromisslose haben weniger davon, wer nur eine Partei in Reichweite hat, bleibt bei ihr |
| Einigkeit des eigenen Lagers | über den Verdruss (siehe unten), Spaltungen und enttäuschte Hoffnungen drücken die Beteiligung, eine neue gemeinsame Liste baut Verdruss ab |
| Betroffenheit | Gesetze oder Kampagnen, die eine Gruppe stark treffen, mobilisieren sie dagegen (siehe Gegenreaktion) |
| Knappheit | kein eigener Einfluss bei der Knesset, knappe Rennen wie im April 2019 hoben die Beteiligung nicht. In der Stichwahl wählen 0,88 der Beteiligung des ersten Wahlgangs (S), in Jerusalem waren es 2018 39,9 % im ersten Wahlgang und 35 % in der Stichwahl, der erste Wahltag war allerdings ein Feiertag |
| Wahlkampf | Mobilisierung über die 4 Werbearten (siehe Wahlkampf nach Regionen) |
| Politiker der Partei | jeder Politiker der Partei, der Chef eingeschlossen, hebt die Beteiligung der Anhänger seiner Partei in seinem Milieu und in seiner Heimatregion, um 0,015 mal seine Zugkraft im eigenen Milieu vom Abstand zur Obergrenze (S, Rechentest). Die Zugkraft ist dieselbe wie bei Großveranstaltungen, Bekanntheit/100 mal Ansehen/50 mal Milieufaktor, in der Heimatregion mal 1,2. Mehrere Politiker derselben Partei in derselben Gruppe zählen wie Aktionen in derselben Woche, der stärkste voll, jeder weitere halb so viel wie der vorige, zusammen nie mehr als das Doppelte des stärksten. Wer kommunal ein Amt hatte, wirkt in seiner Heimatregion stärker (siehe Kandidaten aus dem Milieu). Dass eine Partei nicht alle Stars sammelt, regeln die Egos, es gibt nur einen Chef (siehe Übergangen und Werte je Typ) |

| Werkzeug | Wirkung |
| --- | --- |
| Werbung (nach Regionen, Internet nach Milieus) | wirkt über Zuspruch und Mobilisierung, auch die eigenen Anhänger an die Urne zu bringen ist Werbung (siehe Wahlkampf nach Regionen) |
| Netzwerkstärke | Datenwert je Milieu, wie gut sich eine Gruppe über ihre Gemeinschaftsstrukturen mobilisieren lässt. Er bleibt fest, weil sich Gemeinden, Familienverbände und Jeschiwot über Jahrzehnte ändern und nicht innerhalb einer Legislatur |
| Gegenmobilisierung | wer ein Kerninteresse einer Gruppe bedroht und Macht hat, treibt deren Wähler an die Urne, um das Gesetz zu verhindern (siehe Gegenreaktion) |

Zum Eichen dienen die echten Werte. 2015 lag die Beteiligung bei 72,3 % aller Eingetragenen (darunter etwa eine halbe Million im Ausland) und bei 63,5 % der arabischen Wähler, bei der Kommunalwahl 2013 bei 51,9 % landesweit, 85 bis 90 % in den arabischen Gemeinden und 28,7 % in Tel Aviv.

#### Gegenreaktion

Ein Milieu geht nicht nur wählen, weil die eigene Partei etwas erreicht hat, sondern auch, um einem Gegner zu zeigen, dass es noch da ist. Dafür hat jedes Milieu einen Wert Empörung von 0 bis 100. Gegen wen sie sich richtet, muss das Spiel für die Wahl nicht wissen. Bei Koalitionen zählt sie als Unmut über die alte Regierung (siehe Bewertung durch den Partner). Das Milieu wählt wie sonst auch, es gehen nur mehr Leute hin, und so gewinnen die Parteien, die das Milieu vertreten, von selbst. Die Regel gilt für alle Milieus gleich.

| Auslöser | Stärke | Beispiel |
| --- | --- | --- |
| verhasstes Gesetz beschlossen, es verletzt ein Kerninteresse | 3 | Wehrpflicht für Ultraorthodoxe, Räumung von Außenposten für die Nationalreligiösen |
| verhasstes Gesetz beschlossen, auf einer Kernachse jenseits der Schmerzgrenze | 2 | Öffnung der Abriegelung von Gaza für die rechten Milieus |
| verhasstes Gesetz beschlossen, auf einer Nebenachse jenseits der Schmerzgrenze | 1 |  |
| Diskriminierung durch ein Gesetz, das sich gegen das Milieu als Gruppe richtet | 3 | Kaminitz-Gesetz 2017 für arabische Bürger |
| Diskriminierung durch ein Ereignis | 2 | Polizeigewalt, Abriss von Häusern |
| Drohung gegen ein Kerninteresse, je Monat, in dem ein Gesetz dagegen aktuelles Thema ist | bis 1, nach Schärfe und Macht | Wehrpflicht als Thema für die Ultraorthodoxen 2019, Otzma im Block von Netanyahu für die arabischen Bürger 2022 |
| verhasste Partei kommt in die Regierung | 2 | Raam 2021 für die rechten Milieus, Otzma 2022 für die arabischen Bürger |

- Stärke 3, 2 und 1 heben die Empörung um 30, 15 und 5 wie bei den roten Linien, mehr als 100 geht nicht.
- Verhasst ist ein Gesetz, wenn es ein Kerninteresse verletzt oder seine Stufe jenseits der Schmerzgrenze der Prinzipientreuen liegt. Verhasst ist eine Partei, die für die Prinzipientreuen gar nicht in Frage kommt. Beides steht schon in den Daten. Kommt eine verhasste Partei in die Regierung, zählt nur die am meisten verhasste. Ihre Stärke hängt davon ab, wie weit ihre Position auf den Achsen mit Gewicht ab 20 außerhalb der Spanne des Milieus liegt, ab 100 Punkten steigend bis 30 bei 140 (S), so wirkt Bennett schwächer als Ben-Gvir. Steuern und Budgets empören nur, wenn sie ein Kerninteresse verletzen. Wird dasselbe Gesetz erneut beschlossen, ersetzt die neue Empörung den Rest der alten (Entscheidungen vom 2. Dezember 2026). Ob sich ein Gesetz gegen eine Gruppe richtet, ist ein Feld im Gesetz als Datensatz.
- Drohung. Ein Milieu reagiert schon, bevor ein Gesetz beschlossen ist, um es zu verhindern (Miller und Krosnick 2004). In jedem Monat, in dem ein Gesetz gegen ein Kerninteresse aktuelles Thema ist, steigt die Empörung des Milieus um 5 mal Drohung (S). Die Drohung ist der höchste Wert aus Schärfe mal Macht über alle Parteien, Parteien desselben Blocks zählen also nicht doppelt. Die Schärfe liegt zwischen 0 und 1 und misst nach den Stufen des Gesetzes, wie weit die Haltung der Partei das Gesetz vom heutigen Stand weg vom Wunsch des Milieus bewegen würde. Wer den heutigen Stand halten will, droht nicht. Die Macht ist die Chance zu regieren (siehe Summe beim Beitritt), bei Parteien der Regierung 1. Wie laut oder grob eine Partei auftritt, zählt nicht. Ein liberaler Wahlkampf für die Wehrpflicht wirkt bei den Ultraorthodoxen wie einer von Lieberman. Eine radikale Partei unter der Hürde steht in keiner Koalition und droht deshalb nicht. In einem Block mit Aussicht auf die Mehrheit droht sie fast voll, wie Otzma 2022 für die arabischen Bürger.
- Abbau. Die Empörung halbiert sich in etwa zwei Jahren, also rund 3 % je Monat (S). So zählt die ganze Legislatur und nicht nur der Wahlkampf. Solange eine verhasste Partei mitregiert, fällt sie nicht unter 20 (S). Auf die Größe der Partei kommt es dabei nicht an, Raam hatte 2021 nur 4 Sitze.

| Wirkung | Wie sie skaliert |
| --- | --- |
| Wahlbeteiligung | Abstand zur Obergrenze (95 %, für alle gleich) mal Empörung durch 100. Wer viel Luft nach oben hat, legt viel zu, wer schon fast vollzählig wählt, kaum |
| Boykott | die Hälfte des Boykottanteils mal Empörung durch 100 wählt bei dieser Wahl mit (S) |
| Anteile | keine eigene Regel. Dieselben Auslöser erzeugen Ärger mit der Hälfte der Punkte, und der schiebt die Anteile (siehe Laune und Tempo). Die Empörung treibt vor allem an die Urne |

- Beispielrechnung. Die arabischen Bürger lagen 2022 bei 53 %. Ohne die 10 % Boykottierer sind das 58,9 % der übrigen, deren Obergrenze 95 % ist. Mit Empörung 70 (S) kommen sie auf 58,9 plus 36,1 mal 0,7, also 84,2 %, für das ganze Milieu 75,8 %. Dazu wählt die Hälfte der Boykottierer mal 0,7 mit, 3,5 Punkte, zusammen rund 79 %, 2026 waren es etwa 80 %. Ein rechtes Milieu mit 75 % Beteiligung und Empörung 40 legt nur 4 Punkte zu, das passt grob zu 2022.
- Der Ärger über Koalitionen bleibt für die Wähler der Partner und verschiebt Stimmen. Die Empörung hebt nur die Beteiligung, beides zählt also nicht doppelt.
- Harte Linien werden dadurch teuer. Wer ein Milieu hart angeht, holt die Gegenseite an die Urne. Ob sich das lohnt, hängt an der Größe der Milieus und daran, wie viele dort vorher zu Hause geblieben sind.
- Geeicht wird an zwei Wahlen. 2022 stieg die Beteiligung von 67,4 auf 70,6 %, vor allem bei rechten Wählern, und die Liste Religiöser Zionismus wuchs von 6 auf 14 Sitze. 2026 stieg die arabische Beteiligung von 53,2 % auf etwa 80 %, die arabischen Parteien holten 19 Sitze. Raam als Partei fürs Mitregieren wuchs dabei von 5 auf 8 Sitze, die Empörung hat also vor allem mobilisiert und kaum radikalisiert. Dazu prüft der Verlaufstest, dass die Drohung die arabische Beteiligung von 2015 bis 2022 nicht über die echten Werte treibt.
- Gegenreaktion 2026 nach [JNS](https://jns.org/analysis/decoding-israels-vote-electorate-divided-netanyahu-resilient-arabs-rising) und [Jerusalem Post](https://jpost.com/israel-election-2026/article-913383), 2022 nach [INSS](https://www.inss.org.il/?p=108769).

Wahlbeteiligung 2015 (Entwurf) in Prozent der Wahlberechtigten, die im Land leben, in den zehn Großstädten. Außerhalb der Großstädte gilt der Faktor 1,1, dort wird deutlich häufiger gewählt (2015 in den zehn Großstädten 66,7 %, im übrigen Land 75,4 % aller Eingetragenen). Der Gesamtwert eines Milieus enthält den Boykottanteil mit 0 %. Die Grundwerte sind mit dem Wahlkampf aller Computerparteien geeicht (Rechentest 8b, Szenarien Spielerpartei v4). Mit ihm ergibt das landesweit 71,4 % aller Eingetragenen bei der Knesset-Wahl (echt 72,3 %), ganz ohne Wahlkampf wären es 68,0 % (siehe Ausgangswert). Der Faktor für Kommunalwahlen wird in Schritt 10 neu geprüft. Für arabische Bürger im Negev (Beduinen) gilt zusätzlich der Faktor 0,8. Nach demselben Muster gibt es eine Ausnahme für den Boykott der Ultraorthodoxen. Die boykottierenden Gruppen (Edah Haredit, Jerusalemer Fraktion) sitzen vor allem in Jerusalem, dort liegt der Boykottanteil höher, in den übrigen Regionen niedriger. Ausgewanderte bleiben außerdem im Wählerverzeichnis und wählen nicht, 2015 waren es etwa eine halbe Million. Wie viele es je Region sind, steht unter Zustandsdaten 2015. Im Rechentest lagen die großen Städte ohne diese Regeln 3 bis 10 Punkte zu hoch und die ultraorthodoxen Städte 8 Punkte zu niedrig. Mit den Ausgewanderten, dem Boykott je Region und dem Faktor außerhalb der Großstädte liegt die Beteiligung in den 10 Städten und 5 Sektoren im Mittel 2,3 Punkte neben den echten Werten, vorher waren es 5,1. Die Spalten sind dafür mit einem Faktor je Milieu angepasst (Säkulares Zentrum 1,12, Traditionelle 1,03, Arabische Bürger 1,02, Säkulare Peripherie 0,96, Nationalreligiöse 0,98, Drusen 0,96, übrige 1,0).

| Milieu | pragmatisch | prinzipientreu | kompromisslos | Milieu gesamt | Faktor Kommunal | Untergrenze | Netzwerkstärke |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Säkulares Zentrum | 75,4 | 88,0 | 80,3 | 81,2 | 0,45 | 60 | 50 |
| Säkulare Peripherie | 56,9 | 66,1 | 59,6 | 61,5 | 0,7 | 50 | 40 |
| Traditionelle | 69,9 | 80,5 | 73,8 | 74,7 | 0,65 | 55 | 55 |
| Nationalreligiöse | 71,0 | 81,6 | 74,9 | 76,8 | 0,85 | 65 | 80 |
| Ultraorthodoxe | 77,4 | 88,2 | 81,4 | 78,4 | 0,9 | 65 | 95 |
| Russischsprachige | 52,8 | 63,0 | 56,6 | 56,6 | 0,55 | 45 | 45 |
| Arabische Bürger | 59,6 | 69,5 | 63,2 | 58,2 | 1,35 | 40 | 75 |
| Drusen | 47,7 | 56,8 | 51,3 | 51,3 | 1,45 | 45 | 85 |

#### Verdruss

Verdruss ist das Gegenstück zur Empörung. Er steht für „bringt doch eh nix“ und drückt die Beteiligung, Empörung hebt sie. Jedes Milieu hat einen nationalen Verdruss und je Bezirk einen kommunalen, beide von 0 bis 100, Start 0.

| Teil | Regel (S) |
| --- | --- |
| Bilanz | beim Ereignis Listen einer Knesset-Wahl plus 30 mal den Stimmenanteil des Milieus, der an Parteien ging, die bei der letzten Wahl Sitze gewonnen haben und danach nicht in der Regierung saßen. Gilt nur, wenn die letzte Wahl mindestens 6 Monate her ist. Das ist die enttäuschte Hoffnung, man hat sie stark gemacht und nichts kam dabei heraus |
| Zerfall | tritt eine Partei einer gemeinsamen Liste der letzten Wahl getrennt an, plus 30 mal den Stimmenanteil des Milieus, den die ganze alte Liste hatte |
| Vereinigung | bilden Parteien, die zuletzt getrennt antraten, eine gemeinsame Liste, minus 15 mal ihren gemeinsamen Anteil im Milieu, nicht unter 0 |
| Kommunal | dieselben drei Auslöser je Bezirk mit den Listen im Stadtrat, die Bilanz für Listen, die Sitze gewonnen haben und nicht in der Ratskoalition sitzen |
| Abbau | wie die Empörung, halbiert in etwa zwei Jahren |
| Wirkung | Beteiligung = Grundwert minus (Grundwert minus Untergrenze) mal Verdruss durch 100, danach Empörung, Politiker und Wahlkampf von diesem Wert aus. Der nationale Verdruss wirkt bei Knesset- und Kommunalwahlen, der kommunale nur bei Kommunalwahlen in seinem Bezirk, zusammen höchstens 100 |

- Belege. Im Juli 2019 nannten 34,2 % der arabischen Nichtwähler vom April als Grund, dass ihre Stimme nichts bewirkt, nur 7 % boykottierten aus Überzeugung, und eine neue gemeinsame Liste hätte etwa ein Viertel zum Wählen bewegt ([Abraham Initiatives](https://abrahaminitiatives.org/new-poll-a-third-of-israels-arab-citizens-still-undecided-about-voting/)). Über die Auflösung der Vereinten Liste enttäuscht waren 12 % ([ISPI](https://www.ispionline.it/en/publication/israel-2019-how-will-arab-citizens-vote-22772)).
- Probe mit den arabischen Bürgern, ohne Empörung gerechnet. April 2019 52,4 % (echt 49,2), September 2019 56,7 (59,2), 2020 57,9 (64,8), 2021 47,1 (44,6), 2022 50,9 (53,2). Die Lücken 2020 und 2022 füllt die Empörung.
- Empörung überdeckt Verdruss, weil sie danach rechnet und den Abstand zur Obergrenze schließt. 2026 bleibt nach vier Jahren Abbau ein Verdruss von etwa 14. Ohne Empörung wählten so rund 61 %, mit Empörung 70 wie in der Beispielrechnung rund 82 % auf Basis der Großstädte, die Boykottierer eingerechnet, echt waren es etwa 80 %.
- Risiko. Die Bilanz gilt für alle Milieus, also auch für Wähler einer Oppositionspartei, die Sitze gewonnen hat. Ob das gegen die Empörung zu stark ist, zeigt der Testlauf über die Wahlen 2019 bis 2026.

### Pragmatisch, prinzipientreu und kompromisslos

Neben der Position (wo steht jemand) bekommt jede Gruppe eine Kompromissbereitschaft (wie viel Abweichung sie mitmacht). Jedes Milieu wird in drei Anteile geteilt, pragmatisch, prinzipientreu und kompromisslos, z. B. 50, 35 und 15 %.

| Anteil | Reaktion auf Kompromisse der eigenen Partei | Wechsel |
| --- | --- | --- |
| Pragmatisch | belohnt Regierungsbeteiligung und Ergebnisse, nimmt Zugeständnisse hin | nach den eigenen Prioritäten zur passendsten Partei, auch über Lagergrenzen hinweg |
| Prinzipientreu | duldet Kompromisse, bestraft Koalitionen mit Gegnern und Zugeständnisse bei Kernthemen | innerhalb des eigenen Lagers, eher zu einer härteren Partei |
| Kompromisslos | lehnt Koalitionen mit Gegnern und eigene Zugeständnisse grundsätzlich ab | nur zu radikaleren Parteien, nie Richtung Mitte |

Die Teilung bestimmt auch die Wahlbeteiligung und gehört deshalb zum Kern des Wählermodells. Nur die Flügel in den Parteien bleiben eine Ausbaustufe.

| Anteil | geht wählen, wenn | bleibt zu Hause, wenn |
| --- | --- | --- |
| Pragmatisch | Grundwert der Tabelle, dazu Mobilisierung durch Wahlkampf und Politiker | keine Partei in der Schmerzgrenze liegt oder Verdruss da ist, etwa weil seine Partei Sitze gewann und nichts erreichte (siehe Verdruss). Wirkt die eigene chancenlos, wechselt er zu einer mit Chancen (siehe Wirksamkeit) |
| Prinzipientreu | dazu Empörung, wenn Identität oder Werte bedroht sind (siehe Gegenreaktion) | wie bei den Pragmatischen. Macht seine Partei zu viele Kompromisse, wechselt er über den Ärger zu einer härteren Partei seines Lagers und bleibt nur ohne Partei in der Schmerzgrenze zu Hause |
| Kompromisslos | dazu Empörung wie bei den Prinzipientreuen | keine Partei in seiner engen Schmerzgrenze liegt, also keine radikal genug ist. Wer Wahlen grundsätzlich ablehnt, steckt im Boykottanteil, einem Wert je Milieu |

Boykott ist ein echtes Phänomen, in der arabischen Gesellschaft führten Enttäuschungen zu sinkender Beteiligung und Boykottaufrufen gegen Knesset-Wahlen ([IDI](https://en.idi.org.il/articles/46056)). Radikale Abspaltungen von Parteien kommen aus dem kompromisslosen Flügel.

### Anteile je Milieu 2015

Die Anteile gelten landesweit, nicht je Region. Boykott ist ein Teil der Kompromisslosen und gibt an, wie viel Prozent des ganzen Milieus Wahlen grundsätzlich ablehnen. Wer aus anderen Gründen nicht wählt, ergibt sich aus Grundneigung und Mobilisierung.

| Milieu | pragmatisch | prinzipientreu | kompromisslos | davon Boykott | Anhaltspunkt |
| --- | --- | --- | --- | --- | --- |
| Säkulares Zentrum | 42 | 40 | 18 | 0 | sehr wechselfreudige Mitte (Yesh Atid fiel von 19 Sitzen 2013 auf 11 Sitze 2015), harter Kern bei linken und strikt antiklerikalen Parteien. Im Rechentest brauchte Meretz einen größeren harten Kern |
| Säkulare Peripherie | 40 | 45 | 15 | 0 | treue Stammwähler der großen rechten Partei, ein Teil ging 2015 zu Kulanu |
| Traditionelle | 45 | 42 | 13 | 0 | pendeln zwischen großer rechter Partei, Kulanu und Shas |
| Nationalreligiöse | 25 | 50 | 25 | 1 | 71 % für die Ausweisung von Arabern (Pew), Jewish Home verlor 2015 vier Sitze vor allem an den Likud, dazu Stimmen für Yachad |
| Ultraorthodoxe | 15 | 65 | 20 | 8 | wählen meist nach Anweisung der Rabbiner, die Jerusalemer Fraktion mit bis zu 30.000 Stimmen rief 2015 zum Boykott auf, die Edah Haredit boykottiert jede Wahl |
| Russischsprachige | 50 | 35 | 15 | 0 | Yisrael Beiteinu fiel von 15 Sitzen 2009 auf 6 Sitze 2015, im Januar 2015 wollten nur 30 % sie wählen und 32 % waren unentschlossen |
| Arabische Bürger | 35 | 40 | 25 | 10 | in arabischen und drusischen Orten 82 % für die gemeinsame Liste, ohne die drusischen Orte etwa 88 %, dazu je etwa 3 % für Zionistische Union und Meretz und 5 % für rechte und religiöse Parteien über Familien und Patronage (INSS), Boykottaufrufe der nördlichen Islamischen Bewegung |
| Drusen | 55 | 35 | 10 | 0 | wählen überwiegend jüdische und zionistische Parteien, oft nach Familie und Patronage |
| Israel gesamt (gewichtet) | 39 | 43 | 18 | 2 |  |

Die Werte sind Schätzungen aus Wahlergebnissen und Umfragen, keine Messung. Weil jede Region ihre eigene Mischung der Milieus hat, unterscheiden sich die Kompromisslosen trotzdem je Region, ohne dass man sie dort eintragen muss. In Judäa und Samaria sind es so etwa 19 %, in Tel Aviv-Jaffa etwa 17 % und in Nazareth 25 %.

### Wie sich die Anteile verschieben

Die Aufteilung eines Milieus ist nicht fest. Politik und Ereignisse verschieben Wähler zwischen Boykott, kompromisslos, prinzipientreu und pragmatisch. Das geht langsam und nur Schritt für Schritt, vom Boykott geht es also zuerst zu den Kompromisslosen und nicht direkt zu den Pragmatischen.

| Richtung | Was sie auslöst | Beispiele |
| --- | --- | --- |
| Richtung pragmatisch | sichtbare Ergebnisse für das Milieu, die eigene Partei regiert erfolgreich mit, Wohlstand und Sicherheit, Integration über Bildung und Arbeit, lange ruhige Zeiten, das Gefühl, vom Staat gleich behandelt und ernst genommen zu werden, Kriminalität im eigenen Ort, wenn eine Partei des Milieus mitregieren will und Polizei und Budgets verspricht | Förderprogramm für arabische Gemeinden, mehr Arbeitsplätze für Ultraorthodoxe, Raam 2021 mit Polizei und Budgets gegen die Mordwelle |
| Richtung prinzipientreu und kompromisslos | Gesetze gegen die Kern- und Nebenachsen des Milieus, gebrochene Versprechen der eigenen Partei, Gewalt von außen und Anschläge, Diskriminierung, Drohungen gegen ein Kerninteresse | Wehrdienstpflicht für Ultraorthodoxe, Räumung von Siedlungen für Nationalreligiöse |
| vom Boykott zu den Kompromisslosen | eine Partei, die das Milieu als seine eigene ansieht und die Chancen hat, dazu viel Aufwand über längere Zeit mit Wahlkampf in den Regionen des Milieus und im Internet, Mobilisierung über Gemeinden und Autoritäten und spürbaren Ergebnissen | arabische Boykotteure gehen wieder wählen, wenn eine gemeinsame Liste Chancen hat und Politik etwas bringt |
| von den Kompromisslosen zum Boykott | Enttäuschung über das ganze System (Verdruss), Boykottaufrufe von Autoritäten | Boykottaufruf der Jerusalemer Fraktion 2015 |

- Welche Gesetze in welche Richtung wirken, ergibt sich wie bei der Zufriedenheit aus dem Abstand auf den Kern- und Nebenachsen des Milieus und muss nicht einzeln eingetragen werden. Ein Gesetz, das das Milieu auf einer Kern- oder Nebenachse hart trifft, schiebt Richtung kompromisslos, eines, das ihm dort etwas bringt, Richtung pragmatisch.
- Im Normalfall verschieben sich nur wenige Prozentpunkte im Jahr, große Ereignisse wie ein Krieg oder eine Räumung sorgen für Sprünge. Zahlen, Ruhelage und Boykott stehen unter Laune und Tempo.
- Aufwand heißt Geld und Zeit. Mobilisierung wirkt nur, wenn sie über mehrere Wahlkämpfe läuft, einer allein reicht nicht.
- Die Verschiebung gilt landesweit. Regionen unterscheiden sich weiter über die Mischung der Milieus.
- Neben einzelnen Gesetzen wirken die Kennzahlen über Jahre, etwa Bildungsstand, Arbeit und Einkommen eines Milieus, die Gewalt in seinen Orten und wie es vom Staat behandelt wird. Wer sich ernst genommen fühlt, hält Regeln und Entscheidungen eher für gerecht und wird kompromissbereiter (Tyler 1990). Solche Umwege sucht Teil 3 für jede Kennzahl mit Beleg. Eine Messlatte für den Verlaufstest sind die arabischen Bürger. 2021 wollten 65 % eine Rolle der arabischen Parteien in der Regierung, 2026 waren 77 % für eine arabische Partei in der nächsten Regierung.
- Kriminalität und Gewalt von außen wirken entgegengesetzt. Anschläge, Drohungen und Diskriminierung schieben Richtung kompromisslos, Kriminalität im eigenen Ort schiebt eher Richtung pragmatisch, wenn das Milieu eine Partei hat, die mitregieren will (Hoffnung, siehe Laune und Tempo). Rund ein Jahr nach Kriegsbeginn nannten 65,8 % der arabischen Bürger ihre persönliche Sicherheit schwach, zugleich wollten 71,8 % eine arabische Partei in der nächsten Regierung (Dayan Center).

#### Laune und Tempo

Jede Teilgruppe (Milieu und Anteil) hat eine Laune in Punkten wie die Zufriedenheit, Freude zählt plus, Ärger minus. Sie ist nicht die Stimmung einer Achse. Die Stimmung sagt, wohin ein Milieu auf einer Achse rückt, etwa nach einem Anschlag Richtung harte Linie, und ändert so, welche Partei am nächsten liegt. Die Laune sagt nur, wie zufrieden es mit dem ist, was passiert, und trifft die Regierung und die Anteile. Sie hat drei Teile, Ergebnis (Lebenslagen und Kennzahlen gegen ihren Bezugswert), Reize (Beschlüsse, Zusagen und Ereignisse, sie klingen ab) und Dauerwirkung (solange ein Gesetz gilt). Sie wirkt auf die Wahl (siehe Laune bei der Wahl) und auf die Anteile. Ärger ist die Hälfte der Empörungspunkte desselben Auslösers, so gibt es nur eine Tabelle der Stärken. Freude ist halb so groß wie Ärger bei gleich großem Schritt, wie bei Dauerwirkung und Bezugswert (Codereife 8b Wählermodell v3).

| Auslöser | Ärger (Freude halb) | zählt als | bei der Wahl gegen |
| --- | --- | --- | --- |
| Beschluss zu einem Kerninteresse, voller Schritt | 15 | Haltung | Regierung |
| Beschluss auf einer Kernachse, voller Ausschlag | 7,5 | Haltung | Regierung |
| Beschluss auf einer Nebenachse | 2,5 | Haltung | Regierung |
| Beschluss auf einer Randachse | 1 | Haltung | Regierung |
| Diskriminierung durch ein Gesetz | 15 | Haltung | Regierung |
| Diskriminierung durch ein Ereignis | 7,5 | Ereignis | Regierung |
| verhasste Partei kommt in die Regierung | 7,5 | Haltung | Regierung |
| Drohung gegen ein Kerninteresse | 0,5 je Monat mal Drohung | Haltung | niemand, nur Anteile |
| gebrochenes Versprechen der eigenen Partei | 15 | Haltung | diese Partei |
| Anschlag, Krieg, Gewalt von außen | Stärke des Ereignisses, 2,5 bis 15 | Ereignis | keine direkte Wirkung. Ein Anschlag schiebt die Stimmung auf Sicherheit Richtung harte Linie, Ärger gegen die Regierung entsteht erst über ihre Antwort, jedes Milieu bewertet die Entscheidung über den Militäreinsatz wie einen Beschluss auf der Achse Sicherheit (siehe Verteidigung). Zurückhaltung ärgert so die harte Linie, ein großer Einsatz bringt Sammlung hinter der Regierung (Entscheidung vom 1. Dezember 2026). Ein begrenzter Einsatz zählt dabei wie bei den roten Linien eine Stärke schwächer und halb so stark, Razzien und Luftschläge sind Alltag, gerieben haben sich die Wähler an den Kriegen (Entscheidung vom 3. Dezember 2026). Ausnahme ist der große Anschlag (Stärke 50 bis 100). Ihn hätte die Regierung verhindern müssen, er bringt als Versagen Ärger von 0,15 mal Stärke gegen die Regierung, der sich in einem Jahr halbiert, egal wie sie danach antwortet. Kleine Anschläge und Raketen gelten als kaum zu verhindern. Die Stimmung wirkt als Radikalisierung, die Spanne jedes Milieus auf der Achse Sicherheit rückt am rechten Rand um die volle Stimmung nach rechts, am linken um ein Viertel, danach rechnet das Wählermodell normal (S, Entscheidung vom 2. Dezember 2026). Die Stimmung stapelt sich nicht, wie bei der Sicherheitslage zählt der stärkste Reiz voll und jeder weitere ein Viertel, sonst triebe eine Anschlagswelle alle Spannen um 60 bis 95 Punkte nach rechts (Entscheidung vom 3. Dezember 2026). Die Radikalisierung läuft je Milieu. Anschläge und Kriege schieben die jüdischen Milieus und die Drusen Richtung harte Linie. Die arabischen Bürger haben eigene Auslöser und rücken Richtung Verhandlungslösung, am linken Rand voll und am rechten um ein Viertel. Ihre Auslöser sind große Einsätze gegen Hamas, Hisbollah und Judäa und Samaria (15), rote Linien der palästinensischen Seite mit ihrer Stärke (etwa Annexion, Tempelberg, Gesetze gegen arabische Bürger), die Krise am Tempelberg (15 beim Festhalten, 5 beim Abbau) und Diskriminierung durch ein Ereignis (5). Vorbilder sind Oktober 2000 und Mai 2021 (Ü, Entscheidung vom 4. Dezember 2026) |
| Lebenslagen und Kennzahlen | Zufriedenheit minus Bezugswert, eins zu eins | Ergebnis | Regierung |
| Dauerwirkung | höchstens 3 (siehe Wirkungen je Gesetz) | Haltung | Regierung |
| Hoffnung bei Gewalt im eigenen Ort | Freude 5 mal Druck der Gewalt im Milieu | Ergebnis | niemand, nur Anteile |

| Regel | Inhalt (S) |
| --- | --- |
| voller Schritt und Ausschlag | wie bei Gesetzen mit Stufen die Differenz der quadratischen Abstände vorher und nachher. Bei Achsen geteilt durch 100 zum Quadrat, höchstens 1. Quoten statt Freistellung sind für die Ultraorthodoxen ein Viertel, Pflicht mit Strafen voll |
| Betrag | Ärger 15 mal Kürzung unter den Bezugswert durch 20 % des Bezugswerts, höchstens 15. Freude 7,5 mal x durch (x plus 0,2), x ist die Erhöhung über den Bezugswert als Anteil. Am Anfang freut sie halb so stark, wie eine Kürzung ärgert, und flacht dann ab wie der Zuspruch |
| Abklingen | Reize halbieren sich in einem Jahr, bei Pragmatischen in einem halben, bei Kompromisslosen in zwei (siehe Freude und Ärger nach Anteilen) |
| Drohung | baut sich Monat für Monat auf. Mit 0,5 erreicht eine dauernde Drohung etwa 60 % eines echten Beschlusses, mit der halben Empörung (2,5) läge sie nach einem Jahr darüber |
| gebrochenes Versprechen | eine Partei wechselt ihre Haltung zu einem Kerninteresse oder stimmt gegen sie, Ärger bei den Milieus mit diesem Kerninteresse |
| Ereignisse | tragen in ihren Daten eine Stärke 1 bis 3 je getroffenem Milieu, wie bei der Empörung |
| Hoffnung | solange die Gewalt im Milieu über ihrer Schwelle liegt und eine Partei mit dem Milieu als Zielmilieu einen Regierungswillen über 0 hat. Es ist Hoffnung auf die eigene Partei und kein Dank an die Regierung. Die Größe ist Freude 5 mal Druck der Gewalt im Milieu (siehe Druck durch schlechte Kennzahlen), bei den arabischen Bürgern 2015 also etwa 1,5, 2021 fast 5 |
| radikale Parteien | ihr Erfolg schiebt die Anteile nicht. Nach dem Einzug ins Parlament zeigen Anhänger ihre Unterstützung nur offener, ihre Haltung bleibt (Valentim 2021). Das leisten schon Sichtbarkeit und Wirksamkeit |

| Verschiebung | Regel (S) |
| --- | --- |
| Tempo | jede Woche wechselt von jedem Anteil der Bruchteil 0,4 % je Punkt Laune und Jahr zum Nachbarn, bei Ärger Richtung kompromisslos, bei Freude Richtung pragmatisch, immer nur ein Schritt. Maßgeblich ist die Laune des Milieus, der Mittelwert der Anteile nach Größe mit ihren Faktoren, Boykott zählt mit 0 |
| Start | Dauerwirkung zählt hier nur, soweit sie sich seit dem Start geändert hat, sonst rutschte jedes Milieu ab dem ersten Tag. Andere Reize beim Start, etwa der Ärger der Ultraorthodoxen über das Kindergeld, wirken normal |
| Ruhelage | beim Start die Mischung 2015. Die Anteile laufen immer zu ihr zurück, die Lücke halbiert sich in etwa 4 Jahren, also in einer ruhigen Legislatur. Die Ruhelage folgt den Anteilen mit dem Anteil der Erstwähler je Jahr, etwa 2 bis 3 %. Wer in einer harten Zeit erstmals wählt, bleibt härter, die Älteren beruhigen sich wieder, wie bei der Prägung der Spannen (Krosnick und Alwin 1989) |
| weicher | aktiv durch Freude, passiv durch Ruhe, ein Teil bleibt über die Jungen. Ein Milieu, das nur durch Ergebnisse weich wurde, fällt ohne weitere Ergebnisse langsam zurück. Ein verhasstes Gesetz, das dauernd gilt, hält ein Milieu auf einem festen härteren Stand, statt es immer weiter zu schieben |

Boykotteure lehnen Wahlen grundsätzlich ab und reagieren auf keine Laune, deshalb haben sie eigene Wege.

| Boykott | Regel (S) |
| --- | --- |
| zu kompromisslos | je Knessetwahl 10 % der Boykotteure mal s mal (1 minus Chance, an der Hürde zu scheitern). s ist W durch (W plus 50) der stärksten Liste mit dem Milieu als Zielmilieu, gemittelt über seine Regionen, W wie beim Zuspruch. Ein starker Wahlkampf holt etwa 6 %, drei hintereinander etwa 17 % |
| zum Boykott | je Jahr 5 % der Kompromisslosen mal Verdruss durch 100 |
| Boykottaufruf | als Ereignis einer Autorität, ein Zehntel der Kompromisslosen des Milieus. Bei Ultraorthodoxen (Rat) und arabischen Bürgern vor jeder Knessetwahl beim Ereignis Listen mit Chance Verdruss durch 100 (S, Schritt 9e) |

| Test, Kompromisslose ohne Boykott in % | vorher | 4 Jahre | 12 Jahre |
| --- | --- | --- | --- |
| Ultraorthodoxe, ein Jahr Drohung, Wehrpflicht mit Strafen, ein Jahr später Quoten | 12 | 17,6 | 14,9 |
| Nationalreligiöse, Räumung mit Kerninteresse und Kernachse Sicherheit | 24,1 | 32,0 | 28,1 |
| Säkulares Zentrum, Justizreform in zwei Schritten | 18 | 21,1 | 19,6 |
| Säkulares Zentrum, ein verhasstes Gesetz gilt dauernd mit Ärger 3 | 18 | 19,5 | 20,9 |
| Peripherie, normale Legislatur mit vier Gesetzen dafür, zwei dagegen und einer kleinen Delle | 15 | 15,5 | 15,3 |
| Arabische Bürger, Raam regiert mit Förderprogramm, dann Otzma in der Regierung und Krieg, ohne Hoffnung | 15 | 17,0 | 16,3 |
| dasselbe mit Hoffnung | 15 | 15,1 | 14,0 |

- Gerechnet mit eigener Testmechanik (Codereife 8b Skripte v5). Ohne Ruhelage blieben die Nationalreligiösen nach 12 Jahren bei 35,3, das dauernde Gesetz schöbe immer weiter.
- Prüffälle im Verlaufstest. Bei den arabischen Bürgern darf der pragmatische Anteil 2021 bis 2026 nicht sinken, die Zustimmung zu einer arabischen Partei in der Regierung lag im September 2022 bei 69,5 % (IDI), im Mai 2023 bei 63,7 % und danach bei 68,7 bis 77,2 % (Dayan Center). Dazu die Ultraorthodoxen 2014 und 2015 und die Nationalreligiösen nach 2005, die kritischer gegenüber dem Staat wurden, sich aber nicht abwandten (IDI).

#### Freude und Ärger nach Anteilen

Die vier Anteile reagieren verschieden stark auf Freude und Ärger. Die Mischung eines Milieus beschleunigt oder bremst also beides, bei Beschlüssen, Kerninteressen und Dauerwirkung.

| Anteil | Freude | Ärger | klingt ab | zählt vor allem |
| --- | --- | --- | --- | --- |
| Pragmatisch | ×1 | ×0,5 | in der halben Zeit | Ergebnisse, also Lebenslagen und Kennzahlen, ×1,5, Haltung ×0,5 |
| Prinzipientreu | ×1 | ×1 | normal | Ergebnisse und Haltung je ×1 |
| Kompromisslos | ×0,5 | ×2 | in der doppelten Zeit | Haltung, also Achsen, Kerninteressen und Dauerwirkung, ×1,5, Ergebnisse ×0,5 |
| Boykott | 0 | 0 |  | nichts aus der Politik, nur Empörung und Ereignisse, die das ganze System betreffen |

| Milieu, Mischung 2015 | Freude | Ärger |
| --- | --- | --- |
| Säkulares Zentrum | 0,91 | 0,97 |
| Säkulare Peripherie | 0,93 | 0,95 |
| Traditionelle | 0,94 | 0,91 |
| Nationalreligiöse | 0,87 | 1,11 |
| Ultraorthodoxe | 0,86 | 0,97 |
| Russischsprachige | 0,93 | 0,90 |
| Arabische Bürger | 0,83 | 0,88 |
| Drusen | 0,95 | 0,83 |

- Jeder Anteil rechnet seine Freude oder seinen Ärger mit beiden Faktoren, das Milieu ist der Mittelwert nach den Anteilen. Die Tabelle zeigt nur den Faktor für Freude und Ärger, ohne die Gewichtung nach Ergebnis und Haltung.
- Die Nationalreligiösen ärgern sich am schnellsten, die Drusen am wenigsten. Bei arabischen Bürgern und Ultraorthodoxen dämpft der Boykottanteil beides, ihre Boykotteure erreicht Politik nur über die Empörung.
- Ärger schiebt Anteile Richtung kompromisslos, und die ärgern sich dann stärker. Freude schiebt Richtung pragmatisch. So schaukelt sich ein Milieu hoch oder beruhigt sich, gebremst wird das, weil sich die Anteile nur um wenige Punkte im Jahr verschieben.
- Dass Kompromisslose auf Haltung statt auf Ergebnisse reagieren, passt zu den heiligen Werten. Bei Siedlern und Palästinensern machten materielle Angebote für einen Kompromiss die Ablehnung sogar stärker (Ginges und andere 2007).
- Normal heißt, ein Reiz halbiert sich in einem Jahr (siehe Laune und Tempo). Alle Faktoren sind geschätzt (S) und werden im Verlaufstest geeicht.

### Prioritäten, Lager und Streuung

Israel wählt zwischen den Lagern relativ starr und innerhalb der Lager sehr wechselfreudig, aber nicht völlig dicht. Ob jemand wechselt, entscheidet nicht das Lager, sondern was ihm am wichtigsten ist. Jedes Milieu hat dazu ein Gewicht je Achse (seine Prioritäten), und Ereignisse verschieben diese Gewichte zeitweise.

| Baustein | Wirkung |
| --- | --- |
| Prioritäten | Abstand zählt vor allem auf den Achsen, die dem Milieu wichtig sind. Auf unwichtigen Achsen darf eine Partei weit weg liegen |
| Bindung vor allem an das Lager | die Bindung an das Lager ist stark, an die einzelne Partei schwächer. Deshalb wird innerhalb der Lager oft und zwischen ihnen selten gewechselt |
| Lagerbindung je Anteil | stark bei Prinzipientreuen und Kompromisslosen, schwach bei Pragmatischen (Obergrenzen siehe Parteiidentifikation) |
| Streuung | jedes Milieu hat auf jeder Achse eine Mitte und eine Streuung. Ein Teil des Milieus liegt deshalb deutlich neben der Mitte. Wie breit sie ist, hängt an der Art des Milieus (siehe unten) |
| Kandidaten | ein sehr beliebter Spitzenkandidat kann Pragmatische aus mehreren Milieus gewinnen, solange die Partei innerhalb ihrer Schmerzgrenzen liegt |
| Lagerübergreifende Parteien | Brückenparteien und Parteien, die den Rand eines anderen Milieus ansprechen |

So bleiben typische Wechsel plausibel. Ein pragmatischer säkularer linker Wähler wechselt nie zu einer ultraorthodoxen Partei, weil Religion und Staat für ihn hohe Priorität hat und die Partei dort weit weg liegt. Ein pragmatischer ultraorthodoxer Wähler kann je nach Priorität aber zu einer großen rechten Partei, zu einer neuen Partei, die mehrere Milieus anspricht, zu einer anderen ultraorthodoxen Partei oder sogar zu einer radikalen Partei wechseln.

Ein Beispiel für Streuung ist das ultraorthodoxe Milieu. Eine radikal rechte Partei kann dort auf Platz drei landen, ohne eine ultraorthodoxe Partei zu sein, weil ein Teil des Milieus auf der Sicherheitsachse sehr weit rechts steht und Sicherheit bei ihm hohe Priorität hat.

Wie breit die Streuung ist, folgt aus der Art des Milieus. Wo die Lebensweise entscheidet, wer dazugehört, verlässt ein Abweichler das Milieu, ein Haredi, der links wählen würde, ist meist schon kein Haredi mehr. Wo die Herkunft entscheidet, bleibt er als Ausnahme im Milieu (Abwanderung nach Hirschman 1970).

| Streuung | Milieus | Streuung der Positionen | Ausnahmen | Wirkung |
| --- | --- | --- | --- | --- |
| eng | Ultraorthodoxe, Nationalreligiöse | 0,8 | 0,5 % | Abweichler wechseln das Milieu, das läuft über den Milieuwechsel |
| mittel | Säkulares Zentrum, Säkulare Peripherie, Traditionelle | 1,0 | 1 % |  |
| weit | Arabische Bürger, Drusen, Russischsprachige | 1,2 | 5 % | Abweichler bleiben im Milieu |

Ausnahmen wählen nach Person, ohne Rücksicht auf Positionen, Vorauswahl, Bindung und das Bild der Partei. In Herkunftsmilieus sind das vor allem Familien und Patronage, etwa bei Beduinen oder über Stimmenvermittler. Die Werte folgen den echten Stimmen über Lagergrenzen 2015, in ultraorthodoxen Städten 0,6 %, in Siedlungen 0,8 % und in arabischen Orten 4,8 % für rechte und religiöse Parteien (INSS). Die Streuung der Positionen ist ein Faktor auf die normale Streuung. Im Rechentest hat sie keine messbare Wirkung und ist deshalb vorsichtig gewählt, wichtig wird sie im Spielverlauf, etwa wenn eine Partei wie der Likud 2021 um arabische Stimmen wirbt.

Bei Parteien ergeben sich die Flügel aus ihren Wählern nach Anteil, jeder Politiker gehört zu einem Flügel (siehe Flügel und Listenaufstellung).

### Vom Wähler zur Partei

Jedes Milieu bekommt auf jeder Achse eine Spanne, die zeigt, wo seine Wähler stehen. Daraus wird berechnet, welcher Teil des Milieus zu welcher Partei neigt. Die Spanne allein reicht aber nicht, weil sich ein großer Abstand auf einer Achse sonst durch Nähe auf den anderen ausgleichen ließe. Deshalb kommen weitere Regeln dazu.

| Baustein | Umsetzung | Warum |
| --- | --- | --- |
| Spanne als Verteilung | die Spanne wird intern in Mitte und Streuung umgerechnet. Die meisten Wähler liegen in der Mitte, wenige am Rand, ein kleiner Rest knapp außerhalb | bei einer harten Spanne springen Stimmen, sobald eine Partei die Grenze um einen Punkt überschreitet. Außerdem braucht es Ausreißer wie ultraorthodoxe Wähler einer radikal rechten Partei |
| Teilgruppen in der Spanne | auf den Kernachsen des Milieus liegen die Pragmatischen am gemäßigten Ende der Spanne (näher an der Mitte der Achse), die Kompromisslosen am äußeren Ende, die Prinzipientreuen dazwischen. Auf den Nebenachsen stehen die Kompromisslosen auf der Seite, zu der ihre Kernachsen sie ziehen (Bündelregel), denn harte Linie, Nation, Religion und Ordnung gehören in Israel zusammen. Bei der Wirtschaft, die nicht dazugehört, stehen alle Anteile in der Mitte. Ziehen die Kernachsen in keine oder in verschiedene Richtungen, gilt auf den übrigen Nebenachsen das äußere Ende. Auf den Randachsen gilt für alle die ganze Spanne | so landen Kompromisslose automatisch bei radikaleren Parteien. Die Bündelregel verhindert, dass ein Milieu auf jeder Achse am Rand radikal ist. Der harte Kern der Peripherie ist bei Sicherheit und Nation hart, bei Religion aber eher traditionell und wählt deshalb Likud. Auf Randachsen sind auch Kompromisslose nicht unbedingt extrem, nicht jeder radikale Ultraorthodoxe ist ein Falke |
| Schmerzgrenze | je Milieu auf Kern- und Nebenachsen ein Abstand (auf Kernachsen enger), ab dem eine Partei gar nicht mehr in Frage kommt, egal wie gut Kandidat oder Wirtschaftsprogramm sind. Bei Pragmatischen weiter, bei Kompromisslosen enger | sorgt für harte Ausschlüsse, z. B. wählen Ultraorthodoxe nie eine streng säkulare Partei |
| Wahrscheinlichkeit statt nächster Partei | jede Teilgruppe verteilt ihre Stimmen auf alle Parteien innerhalb der Schmerzgrenze, je näher, desto mehr. Pragmatische verteilen breiter, Kompromisslose gehen fast geschlossen zur nächsten passenden Partei | bekäme immer nur die nächste Partei alles, würden ganze Gruppen bei kleinen Verschiebungen auf einmal kippen |
| Vorauswahl | Pragmatische schließen Parteien verhasster Milieus aus, Prinzipientreue und Kompromisslose wählen nur im eigenen Lager, Klientelparteien nur in ihren Zielmilieus (siehe Lager und Unvereinbarkeiten). Eine gemeinsame Liste sehen die Wähler als Ganzes, die Vorauswahl gilt gegen jede Partei auf ihr | Ultraorthodoxe wählen keine arabische Liste, auch wenn sie bei Wirtschaft und Sicherheit nah liegt, und auch nicht Tkuma, obwohl sie bei Religion nah liegt |
| Gemeinsame Liste | eine Teilgruppe bewertet die Liste über die Partei der Liste, die ihr am nächsten liegt | wer die Vereinte Liste wählt, sucht sich in ihr die passende Partei, gewählt wird trotzdem die ganze Liste |
| Kandidaten aus dem Milieu | in einem Milieu ohne eigene Partei öffnet ein bekannter Kandidat seine Liste auch jenseits der Schmerzgrenze (siehe Kandidaten aus dem Milieu) | Drusen wählen Personen |

Die Wahlabsicht entsteht jede Woche in vier Schritten.

1. Für jede Teilgruppe (Milieu, Anteil, Region) wird der Abstand zu jeder Partei auf allen Achsen gemessen und mit den Prioritäten gewichtet. Abstände zählen quadratisch, ein großer Abstand wiegt also mehr als mehrere kleine.
2. Parteien jenseits einer Schmerzgrenze fallen für diese Teilgruppe heraus, ebenso Parteien, die nicht in der Vorauswahl sind. Ausnahme ist ein bekannter Kandidat aus einem Milieu ohne eigene Partei. Prinzipientreue und kompromisslose Ultraorthodoxe wählen nur Parteien mit geistiger Führung, Rat oder Rabbiner (siehe Rat und Rabbiner).
3. Zum Abstand kommen Parteiidentifikation (vor allem die Lagerbindung), Kandidat, Laune gegenüber Regierung und eigener Partei, Wahlkampf und der Abzug nach der Chance, an der Hürde zu scheitern (siehe Wirksamkeit bei Wahlbeteiligung und Mobilisierung sowie Wahlentscheidung nach dem Ann-Arbor-Modell).
4. Daraus ergeben sich Anteile je Partei. Ähnliche Parteien teilen sich dabei ihre Wähler, und neue zählen nur so weit, wie man sie kennt (siehe Neue und ähnliche Parteien). Die Mobilisierung entscheidet, wie viele davon wirklich wählen gehen.

Ein Beispiel mit den Ultraorthodoxen. Sie liegen auf Religion und Staat bei +70 bis +100 (religiös ist +100), die Achse ist ihre wichtigste, die Schmerzgrenze liegt bei 80 für Pragmatische und 60 für Prinzipientreue. Eine streng säkulare linke Partei bei −60 ist mindestens 130 entfernt und fällt für alle heraus. Eine große rechte Partei bei +20 ist für die Pragmatischen am gemäßigten Ende etwa 50 entfernt und bekommt dort Stimmen, für die Prinzipientreuen um +85 ist sie zu weit weg. Eine radikal rechte Partei bei +40 bekommt Stimmen von dem Teil, der auf der Sicherheitsachse am harten Ende steht und Sicherheit hoch gewichtet.

#### Neue und ähnliche Parteien

Eine neue Partei soll machbar sein, aber nicht geschenkt. Im Test der Spielerpartei holten zwei gleiche Parteien zusammen fast doppelt so viel wie eine, und eine unbekannte neue Partei kam ohne Wahlkampf auf 5,3 %. Alle Listen außerhalb der Knesset kamen 2015 zusammen auf 1,5 % (Szenarien Spielerpartei v1 bis v4). Zwei Regeln beheben das.

| Regel | Inhalt |
| --- | --- |
| Ähnliche Parteien | sie teilen sich ihre Wähler. Das Gewicht einer Partei bei einer Teilgruppe wird geteilt durch 1 plus die Ähnlichkeit zu jeder Partei in Reichweite, die dort mindestens so stark ist wie sie. Ähnlichkeit ist 1 minus mittlerer Abstand auf den 5 Achsen durch 30, ab 30 Punkten 0 (S). Die Stärke zählt weich, eine ähnliche Partei zählt im Verhältnis ihrer Stärke zur eigenen, höchstens voll. Geteilt wird nur der ungebundene Teil der Gruppe (1 minus Bindung durch Obergrenze), und zwei Parteien mit eigener geistiger Führung (Rat oder Rabbiner) sind keine Ersatzparteien füreinander, ihre Wähler folgen verschiedenen Rabbinern. Ohne das zog UTJ über die Jahre die ultraorthodoxen Wähler von Shas ganz zu sich (Befund 125, 4. Dezember 2026). Die harte Schwelle „mindestens so stark“ ließ UTJ vor der Wahl 2015 von 5,9 auf 2 % kippen (Entscheidung vom 4. Dezember 2026). Zwei gleiche, gleich starke Parteien zählen zusammen wie eine, eine schwache neue Partei schwächt eine starke ähnliche kaum. Ohne diese Einschränkung kippten Dritte über die Hürde, im Test Yachad auf 6 Sitze |
| Sichtbarkeit | eine Partei ohne Sitz in der Knesset zählt bei den Wählern nur zum Anteil v. v ist b plus (1 minus b) mal W durch W plus 50, höchstens 1 (S), b ist die Bekanntheit ihres bekanntesten Politikers durch 85, höchstens 1. W ist der Wahlkampfwert im Feld wie beim Zuspruch. Die Bekanntheit allein trägt, der Wahlkampf füllt nur die Lücke. Über eine Partei um einen bekannten Politiker berichten die Medien auch ohne Sitz, über eine Gründung von Unbekannten nicht. Vorher galt auch Kahlon ohne großen Wahlkampf nur als halb sichtbar. Die Strafe steckte dann in der Eichung und fiel nach der Startwahl weg, Kulanu sprang von 7,5 auf 13 % (Entscheidung vom 4. Dezember 2026). Fehlende Bindung heißt, keiner hängt an ihr, fehlende Sichtbarkeit heißt, keiner kennt sie. Doppelte Bindung statt Sichtbarkeit ließe jede neue Partei bei 2,3 bis 3,5 % landen, egal wie bekannt der Chef ist und ob sie wirbt |
| Ziel | mit Bekanntheit 70 und einer echten Marktlücke 4,5 bis 4,8 %, also 5 bis 6 Sitze, mit Bekanntheit 50 an derselben Stelle draußen, unbekannt ohne Wahlkampf 0,8 %. Zwei gleiche Parteien je 2,2 % statt je 6 % |
| Ergebnis 2015 | die Startwahl bleibt genau. Marktlücken gibt es nur säkular bis traditionell Mitte-rechts zwischen Kulanu, Likud und Yisrael Beiteinu. Extreme und absurde Parteien bleiben unter 2 % |

### Spannen je Milieu (Entwurf)

Werte von −100 bis +100. Kernachsen sind fett, Nebenachsen kursiv (siehe Gewichte und Schmerzgrenzen). Die Werte werden zusammen mit den Startpositionen der Parteien an 2015 geeicht, Stand nach dem Rechentest.

| Milieu | Wirtschaft (−100 Sozialstaat, +100 Markt) | Religion und Staat (−100 säkular, +100 religiös) | Sicherheit (−100 Verhandlung, +100 harte Linie) | Freiheit und Ordnung (−100 liberal, +100 Ordnung) | Nation (−100 antizionistisch, +100 jüdischer Nationalstaat) |
| --- | --- | --- | --- | --- | --- |
| Säkulares Zentrum | *−60 bis +70* | *−100 bis −40* | −70 bis +40 | *−90 bis −20* | +10 bis +70 |
| Säkulare Peripherie | −60 bis +60 | *−60 bis −10* | **0 bis +80** | −20 bis +60 | *+50 bis +100* |
| Traditionelle | −60 bis +60 | *−10 bis +40* | **−20 bis +90** | 0 bis +70 | *+50 bis +100* |
| Nationalreligiöse | −20 bis +70 | *+30 bis +80* | **+50 bis +100** | +10 bis +80 | **+70 bis +100** |
| Ultraorthodoxe | *−80 bis −20* | **+70 bis +100** | +10 bis +90 | +20 bis +90 | +40 bis +90 |
| Russischsprachige | *−30 bis +70* | **−90 bis −25** | **+5 bis +100** | +10 bis +80 | +40 bis +100 |
| Arabische Bürger | *−90 bis −30* | −50 bis +50 | *−100 bis −50* | −90 bis −20 | **−100 bis −40** |
| Drusen | **−70 bis −10** | −30 bis +30 | *−50 bis +90* | −20 bis +60 | *−55 bis +60* |

Bei den Drusen reicht die Spanne auf der Achse Sicherheit bis +90, weil viele in Kampfeinheiten und bei der Grenzpolizei dienen und es einen sehr patriotischen Teil gibt. Am anderen Ende stehen Drusen, die Hadash oder Balad wählen und den Wehrdienst ablehnen, deshalb reicht die Spanne bei Sicherheit bis −50 und bei Nation bis −55. Im Rechentest stieg die Vereinte Liste bei den Drusen damit von 6 auf 14 % (echt 19 %).

Bei der Wirtschaft reichten die Spannen anfangs nur bis +10 bei der Peripherie, +20 bei den Traditionellen, +30 beim Zentrum und +50 bei Nationalreligiösen und Russischsprachigen. Damit lagen nur etwa 3 % der Wähler bei +40 oder mehr. Im Israeli Democracy Index 2014 wollten aber 18,6 % das kapitalistische Modell, 33 % ein gemischtes und 34,5 % das sozialdemokratische. Mit den weiteren Spannen liegen etwa 17 % bei +40 oder mehr, so finden marktliberale Rechte und Zehut eher Wähler. Im Rechentest steigt das Fehlermaß dadurch nur um 0,002, die Sitze bleiben genau. Weil die Wirtschaft bei Peripherie und Traditionellen Randachse ist, ändert sich ihre Wahl kaum.

### Gewichte und Schmerzgrenzen (Entwurf)

Jedes Milieu verteilt 100 Punkte auf die 5 Achsen. Fertige Zahlen für unsere Milieus gibt es nicht, geschätzt wird aus Umfragen zum wichtigsten Problem (Israel Democracy Institute, Wahlstudien), geeicht wird im Rechentest. Aus den Punkten ergibt sich die Stufe jeder Achse. Kernachse ist eine Achse ab 30 Punkten (höchstens 2 je Milieu), Nebenachse eine mit 20 bis 29 Punkten, Randachse eine mit weniger als 20 Punkten. Kernachsen sind fett, Nebenachsen kursiv. Die frühere Schwelle von 25 Punkten für Kernachsen ergab bis zu 3 Kernachsen je Milieu und schaltete eine harte Regel schon bei 5 Punkten Eichung an oder aus.

| Milieu | Wirtschaft | Religion und Staat | Sicherheit | Freiheit und Ordnung | Nation |
| --- | --- | --- | --- | --- | --- |
| Säkulares Zentrum | *20* | *25* | 15 | *25* | 15 |
| Säkulare Peripherie | 15 | *20* | **35** | 5 | *25* |
| Traditionelle | 15 | *20* | **40** | 5 | *20* |
| Nationalreligiöse | 10 | *25* | **30** | 5 | **30** |
| Ultraorthodoxe | *25* | **45** | 10 | 5 | 15 |
| Russischsprachige | *20* | **30** | **30** | 5 | 15 |
| Arabische Bürger | *25* | *20* | *20* | 5 | **30** |
| Drusen | **30** | 5 | *25* | 15 | *25* |

| Milieu | Kern | Neben | Rand |
| --- | --- | --- | --- |
| Säkulares Zentrum | keine | Religion, Freiheit, Wirtschaft | Sicherheit, Nation |
| Säkulare Peripherie | Sicherheit | Religion, Nation | Wirtschaft, Freiheit |
| Traditionelle | Sicherheit | Religion, Nation | Wirtschaft, Freiheit |
| Nationalreligiöse | Sicherheit, Nation | Religion | Wirtschaft, Freiheit |
| Ultraorthodoxe | Religion | Wirtschaft | Sicherheit, Freiheit, Nation |
| Russischsprachige | Religion, Sicherheit | Wirtschaft | Freiheit, Nation |
| Arabische Bürger | Nation | Wirtschaft, Religion, Sicherheit | Freiheit |
| Drusen | Wirtschaft | Sicherheit, Nation | Religion, Freiheit |

| Punkt | Anmerkung |
| --- | --- |
| Säkulares Zentrum ohne Kernachse | gewollt, es ist das Wechselmilieu von Kadima über Yesh Atid bis Kachol Lavan. 2015 zählten die Preise genauso wie Religion, danach der Rechtsstaat. Ereignisse wie der Streit um den Wehrdienst 2019 heben das Gewicht zeitweise an |
| Name und Stufe | der Name sagt, wo ein Milieu auf der Achse steht, die Stufe, wie wichtig ihm die Achse ist. „Säkular“ ist die Selbstbezeichnung (hiloni), die die Statistikbehörde mit haredi, dati, masorti und hiloni abfragt. Ohne sie wäre die Peripherie nicht von den Traditionellen zu unterscheiden, die oft in denselben Städten leben |
| Peripherie und Traditionelle nach dem Rechentest | Sicherheit ist bei beiden die einzige Kernachse, bei den Traditionellen mit 40 ihr wichtigstes Thema, das trägt den Likud (Mr. Security). Die Wirtschaft ist bei beiden nur Randachse, Identität vor Wirtschaft |
| Religion bei Peripherie und Traditionellen Neben | als Randachse wählten Säkulare im Rechentest UTJ, weil dort keine Schmerzgrenze gilt. Mit 20 Punkten und weiter Schmerzgrenze verliert der Likud diese Wähler trotzdem nicht, wenn er mit den Ultraorthodoxen koaliert |
| Religion bei arabischen Bürgern Neben | als Randachse ohne Schmerzgrenze konnte das Spiel Islamisten nicht von säkularen Arabern unterscheiden, islamisch wählende Araber landeten genauso bei Balad wie bei Ra'am. Religion ist die eigentliche Spaltung im Milieu (Ra'am gegen Hadash, Balad und Ta'al) und deshalb Nebenachse mit 20 Punkten, dafür gibt Freiheit 10 und Sicherheit 5 ab. Über die Bündelregel stehen die Kompromisslosen (Nation) am säkularen Ende, die Pragmatischen am religiösen. Ein kompromissloser Islamist findet so nur Ra'am oder keine Partei. Im Rechentest bleiben alle Sitze 2015 gleich, das Fehlermaß sinkt von 0,112 auf 0,110 |

Die Schmerzgrenzen folgen einer einzigen Regel und gelten auf Kern- und Nebenachsen, auf Kernachsen enger. Je wichtiger einem Milieu eine Achse ist, desto größer ist der Bereich, den es ablehnt (Sherif und Hovland 1961). So müssen nur die Gewichte geeicht werden.

|  | pragmatisch | prinzipientreu | kompromisslos |
| --- | --- | --- | --- |
| Kernachse | 80 | 60 | 40 |
| Nebenachse | 90 | 70 | 50 |
| Randachse | keine | keine | keine |

Die frühere Sonderzeile für Achsen ab 40 Punkten entfällt. Die Ultraorthodoxen bleiben trotzdem geschlossen, weil ihre 45 Punkte bei Religion und Staat quadratisch zählen. Die Werte für Kernachsen sind gleich geblieben, die bisherigen Prüfungen bei den Positionen gelten also weiter.

### Kerninteressen

Neben der Position auf den Achsen hat jedes Milieu wenige Kerninteressen. Das sind Gesetze, die es direkt treffen und die deshalb mit sehr hohem Gewicht zählen, unabhängig vom Weltbild (Eigeninteresse statt symbolischer Politik). Bei der Wahl vergleicht das Milieu die Haltung der Parteien zu diesen Gesetzen, beschlossene Gesetze wirken auf seine Zufriedenheit und auf die Verschiebung der Anteile. Die Liste steht fest je Szenario, höchstens 3 je Milieu. Für den Spieler ist ein Kerninteresse ein ganz normales Gesetz im Ressort, es schlägt bei den betroffenen Milieus nur viel stärker aus.

| Milieu | Kerninteressen (Haltung des Milieus) |
| --- | --- |
| Säkulares Zentrum | Richterwahl und Gerichte (gegen mehr Macht der Politik), Staatliche Aufsicht über öffentliche Medien (dagegen), Öffentlicher Verkehr am Schabbat (dafür) |
| Säkulare Peripherie | Wohnungsbau, Zuweisungen an die Städte (beide dafür) |
| Traditionelle | Wohnungsbau, Zuweisungen an die Städte (beide dafür) |
| Nationalreligiöse | Baubudget für israelische Gemeinden in Judäa und Samaria, Förderung religiöser Einrichtungen (beide dafür) |
| Ultraorthodoxe | Wehrdienst für Ultraorthodoxe (dagegen), Förderung religiöser Einrichtungen, Kindergeld (beide dafür) |
| Russischsprachige | Zivilehe (dafür), Konversion (für offenere Stufen), Rentenzuschlag für Einwanderer (dafür) |
| Arabische Bürger | Förderprogramm für arabische und drusische Gemeinden, Bebauungspläne für arabische und drusische Orte (beide dafür), Zivildienst für arabische Bürger (dagegen) |
| Drusen | Förderprogramm für arabische und drusische Gemeinden, Bebauungspläne für arabische und drusische Orte (beide dafür), Nationalstaatsgesetz (dagegen) |

So bleibt z. B. eine offenere, zionistischere Abspaltung der Ultraorthodoxen klein. Bei Religion und Staat liegt sie nah am Milieu, beim Wehrdienst steht sie aber auf der falschen Seite, und es gibt bei den Ultraorthodoxen nur wenige Pragmatische, denen das egal ist.

|  | normales Gesetz | Kerninteresse |
| --- | --- | --- |
| Wie das Milieu dazu steht | ergibt sich automatisch aus seiner Position auf der Achse | steht fest in den Daten |
| Gewicht | wie die Stufe der Achse beim Milieu | sehr hoch, auch für Pragmatische |
| Wirkung bei der Wahl | über den Abstand auf der Achse, als aktuelles Thema zusätzlich direkt | das Milieu vergleicht immer die Haltung jeder Partei dazu |
| Wirkung nach dem Beschluss | Zufriedenheit über Achse und Lebenslagen | starke Zufriedenheit oder starker Ärger, schiebt die Anteile Richtung pragmatisch oder kompromisslos |
| In Koalitionen | normal | Klientelparteien zählen es doppelt und verlassen die Regierung, wenn es verletzt wird |

Ein Kerninteresse kann auch gegen das Weltbild wirken. Ein patriotischer Druse steht bei Nation vielleicht bei +50 und müsste das Nationalstaatsgesetz nach seiner Position gut finden. Es trifft aber den Status seiner Gemeinschaft direkt, deshalb gingen 2018 auch drusische Likud-Wähler dagegen auf die Straße.

Im Gesetzesfenster steht, für welche Milieus ein Gesetz Kerninteresse ist und wie sie dazu stehen, etwa „Kerninteresse der Ultraorthodoxen (wollen Freistellung)“. Wie stark der Ärger am Ende ausfällt, zeigen erst Umfragen und Zeitungsmeldungen.

Zustände wie Inflation oder Gewalt sind keine Kerninteressen, weil sie keine Gesetze sind und sonst doppelt zählen würden. Sie laufen über Kennzahlen, die Werte stehen unter Zustandsdaten 2015.

| Kennzahl | Ebene | warum |
| --- | --- | --- |
| Gewalt, Armut | je Milieu | unterscheiden sich stark nach Gruppe, etwa Gewalt bei den arabischen Bürgern oder Armut bei den Ultraorthodoxen. Arbeitslosigkeit steckt im Lebenslagen-Profil |
| Erstwähler, Sterbefälle, Zuwanderung | je Milieu | siehe Wie Gruppen wachsen und schrumpfen |
| Wohnpreise, Sicherheitslage | je Region | hängen am Ort und nicht an der Gruppe, Mieten in Tel Aviv, Raketen im Süden |
| Haushalt, Wachstum, Arbeitslosenquote, Inflation, Sicherheit, Beziehungen, Lebenserwartung, Versorgungsqualität | Land | gelten für alle gleich |

- Eine schlechte Kennzahl senkt die Zufriedenheit über die Lebenslagen.
- Die Gesetze, die auf diese Kennzahl wirken, werden für das betroffene Milieu wie ein aktuelles Thema behandelt. Bei hoher Gewalt in arabischen Städten zählt für die arabischen Bürger also die Haltung jeder Partei zum Polizeibudget. Ein neues Feld braucht es nicht, im Gesetz als Datensatz steht schon, auf welche Kennzahlen es wirkt.
- Ereignisse wirken auf die Kennzahlen und nicht auf die Kerninteressen. Die Gewaltwelle in arabischen Städten ab 2019 erhöht dort die Kriminalität, der Rest folgt von selbst. Dass echte Zustände bestimmen, welche Themen wichtig sind, ist gut belegt (Behr und Iyengar 1985).

#### Druck durch schlechte Kennzahlen

Jede Kennzahl bekommt eine Schwelle und einen Wert, ab dem der Druck voll ist (S, Tabelle unten). Liegt sie schlechter, entsteht Druck auf alle Gesetze, die auf sie wirken, egal ob Budget, Steuer oder Verbot. Welches Gesetz auf welche Kennzahl wirkt, steht schon im Datensatz.

| Wer | Reaktion |
| --- | --- |
| Wähler | die Gesetze werden für alle Milieus, die die Kennzahl trifft, wie ein aktuelles Thema auf einer Kernachse, bei Kennzahlen des Landes für alle, bei Kennzahlen einer Region für die Wähler dort. Bonus oder Abzug ist 0,1 mal Druck im Nutzen, Pragmatische voll, Prinzipientreue halb, Kompromisslose ein Viertel (S). Die Haltung der Partei ist je Kennzahl der Saldo ihrer Haltungen zu den Gesetzen, die sie verbessern, dafür +1, dagegen −1, geteilt durch die Zahl dieser Gesetze. So zählt eine Kennzahl einmal, egal wie viele Gesetze auf sie wirken. Das läuft neben den drei aktuellen Themen, die Laune über die Lage selbst läuft getrennt über Lebenslagen und Bezugswert |
| Parteien | Umschwenken bringt Stimmen bei denen, die die Lage trifft, und kostet wie jeder Programmwechsel bei denen, die die alte Haltung wollen, also gebrochenes Versprechen, Ärger der Milieus und Ärger der Flügel bis zur Abspaltung (siehe Typ des Chefs). Unterm Strich kann das mehr kosten, als es bringt, wie bei der Agenda 2010 der SPD, aus deren Protest die WASG entstand, oder bei Gantz, dessen Eintritt in die Notstandsregierung 2020 Blau-Weiß spaltete. Eine Computerpartei rechnet vorher nach Gewinn und Kosten, der Typ des Chefs gewichtet |
| Regierung | für den Computer zählt ein Gesetz, das die Kennzahl verbessert, in der Reihenfolge des Einbringens bei den getroffenen Zielmilieus mit 6 mal Druck, eine Kernachse zählt 3 (S). Ab halbem Druck steht es also neben den Prioritäten, bei vollem darüber, dann greift der Notfall. Der Minister im Ressort rechnet alle getroffenen Milieus, nicht nur seine Zielmilieus. So handelt ein Minister auch ohne passende Haltung, und sogar gegen die eigene, wenn ihm Lage und Amt mehr wert sind als die Kosten bei den eigenen Wählern |
| Haushalt | hier gelten die Zeilen Wähler und Parteien nicht, denn Schulden spürt kein Milieu direkt. Ein Defizit über 3 % des BIP bestraft am Jahresende die Regierung insgesamt, das passt zu Brender und Drazen 2008. Wer die Lücke schließt, ärgert die Getroffenen, bei der Mehrwertsteuer alle, bei Kürzungen die Lebenslagen dahinter. Weil der Druck so nie reicht, gibt es eine Pflicht. Liegt das Defizit über 4 % des BIP, muss der Finanzminister die Lücke im nächsten Haushalt mindestens halbieren (S). Die Mischung bestimmen Typ des Chefs und Position, links eher Steuern aus der Gruppe links gegen rechts, rechts eher Kürzungen. Wer schnell viel braucht, nimmt die Mehrwertsteuer |

| Kennzahl schlecht | Druck zum Beispiel auf |
| --- | --- |
| Gewalt in einem Milieu | Polizeibudget, Strafmaß |
| Sicherheitslage, Zustand der Armee | Verteidigungsbudget, Nachrichtendienste, Militäreinsatz |
| Zustand von Straßen und Bahn | Straßen und Bahn |
| Wohnpreise | Wohnungsbau, Grunderwerbsteuer für Investoren, Mietrecht |
| Armut | Arbeitslosengeld und Grundsicherung, Kindergeld, Mindestlohn |
| Haushaltsdefizit | Steuern und alle Budgets |
| Wachstum, Ausstoß | Forschung und Innovation, Förderung erneuerbarer Energien |

- So entstehen auch Erhöhungen, die keine Partei will. Lapid hob 2013 Mehrwertsteuer und Einkommensteuer an und kürzte das Kindergeld, um das Defizit zu senken, danach stürzte er in den Umfragen ab. Smotrich erhöhte die Mehrwertsteuer 2025 wegen der Kriegskosten. Ohne Druck senkt der Computer nur, wie Kahlon 2015 mit Überschüssen im Haushalt. Spielraum hat er unter 1,5 % Defizit (S). Dasselbe Gesetz bringt er unter Druck höchstens einmal im Jahr ein, und ein Budget erhöht er unter Druck nur, wenn es bezahlt ist, also bei einem Defizit unter 3 %. Mehr ist nur besser, wenn es etwas bringt und bezahlt werden kann (S, Entscheidung vom 1. Dezember 2026). Dann senkt eine Partei mit Marktlinie (Wirtschaft ab 0) Steuern, eine mit Sozialstaatslinie erhöht Budgets (Entscheidung vom 1. Dezember 2026).
- Wo noch eine Kennzahl fehlt, etwa für die Versorgung im Gesundheitswesen oder den Ausstoß, kommt sie in Schritt 2 dazu.

Stärke des Drucks

Druck = (Wert minus Schwelle) durch (voll minus Schwelle), in schlechter Richtung, zwischen 0 und 1 (S). Die Gesetze dahinter stehen in der Gegenprobe unter Gesetze und Ressorts, Spalte, die die Kennzahl verbessert.

| Kennzahl | Ebene | Start 2015 | Druck ab | voll bei | Anker |
| --- | --- | --- | --- | --- | --- |
| Arbeitslosenquote | Land | 5,3 % | 6 % | 10 % | 2003 lag sie bei 10,7 % |
| Inflation | Land | −1,0 % | 3 % | 8 % | 3 % ist die Obergrenze des Ziels der Zentralbank |
| Wachstum | Land | 2,5 % | 1 % | −2 % | 1 % wie beim Rating |
| Armut | Milieu | 5 bis 53 % | Start plus 2 Punkte | Start plus 8 Punkte | die Höhe ist je Milieu sehr verschieden und lange gewohnt, Druck macht erst der Anstieg |
| Gewalt | Milieu | 0,7, arabische Bürger 3,5, Drusen 1,5 | 2 je 100.000 | 7 je 100.000 | arabische Bürger 2019 89 Tote, 2021 126, 2023 244. Druck 2015 etwa 0,3, 2021 fast voll, wie bei Ra'am 2021 |
| Wohnpreise | Region | Tabelle 2015 | 90 % des Preises 2015 | 120 % | 2015 war Wohnen schon ein Hauptthema, Druck beim Start etwa 0,33, steckt im Ausgangswert |
| Sicherheitslage | Region | 0 bis 100 | 30 | 70 | 100 ist Krieg |
| Werte von 0 bis 100 (Zustand der Armee, Straßen und Bahn, Universitäten, Versorgung) | Land | Armee 70,8, Versorgung 60 | 50 | 30 | eine Regel für alle |
| Rating | Land | A+ | unter A | drei Stufen unter A | |
| Innere Spannung | Land | 35 | 60 | 70 | 60 gibt einen Minuspunkt beim Rating, 70 Unruhen |
| Ausstoß | Land | Start | 110 % des Starts | 130 % | |

- Kein Druck kommt von Lebenserwartung, Bildungsstand, Geburtenrate, Zu- und Abwanderung, sie wirken zu langsam und keiner spürt sie direkt. Beziehungen und Autonomiebehörde haben Kipppunkte, der Haushalt eigene Regeln (Codereife 8b Wählermodell v10).

#### Gesetze mit Stufen

Hat ein Gesetz Stufen, etwa der Wehrdienst für Ultraorthodoxe, bekommt jedes Milieu und jede Partei statt dafür oder dagegen eine Wunschstufe. Die Richtung ergibt sich aus dem aktuellen Stand, die Stärke aus dem Abstand zur Wunschstufe. Der Abstand zählt quadratisch wie beim Beziehungswert (Enelow und Hinich 1984), ein Beschluss wirkt mit der Differenz der Abstände vorher und nachher. Das ist das räumliche Modell der Achsen (Downs 1957), angewandt auf das einzelne Gesetz.

| Stand | Abstand für die Ultraorthodoxen, die Freistellung wollen | Ärger |
| --- | --- | --- |
| Freistellung | 0 von 2 | keiner |
| Quoten ohne Strafen | 1 von 2 | ein Viertel |
| Pflicht mit Strafen | 2 von 2 | voll |

Das passt zur Geschichte. Gegen die Strafen gingen im März 2014 Ultraorthodoxe zu Hunderttausenden in Jerusalem auf die Straße, mit Quoten ohne Strafen saßen ihre Parteien ab 2015 wieder in der Regierung.

| Stelle | Regel |
| --- | --- |
| Wahl | das Milieu vergleicht die Wunschstufe jeder Partei mit seiner eigenen |
| Beschluss | Differenz der Abstände vorher und nachher |
| Abstimmung | treu ist, wer für einen Schritt in Richtung seiner Wunschstufe stimmt |
| Koalition | die Koalitionszufriedenheit einer Klientelpartei sinkt nach dem Abstand, bei Quoten also wenig, bei der Pflicht mit Strafen bis zum Austritt |
| normale Gesetze | jede Stufe hat im Datensatz einen Wert auf ihrer Achse, das Milieu will die nächstgelegene |

- Bei ja/nein-Gesetzen ändert sich nichts, der Abstand ist dort 0 oder 1. Für Beträge gilt eine eigene Regel (siehe Kerninteressen mit Betrag).
- Eine Partei, der das Gesetz egal ist, hat keine Wunschstufe und zählt für die Wähler als mittlere Stufe.
- Möglichkeiten ohne Reihenfolge brauchen keine eigene Regel. Jede Möglichkeit hat im Datensatz ihren Wert auf der Achse, liegen sie auf zwei Achsen, zählt der Abstand auf beiden wie beim Beziehungswert. Stufen sind nur der Fall, in dem die Werte der Reihe nach liegen. In der Oberfläche sehen beide gleich aus, ein Auswahlfeld mit Namen wie das Feld für die Haltung im Spielmenü des Originals.

#### Kerninteressen mit Betrag

Die meisten Kerninteressen sind Beträge, etwa Kindergeld, Rentenzuschlag, Baubudget in Judäa und Samaria, Förderung religiöser Einrichtungen, Förderprogramm für arabische und drusische Gemeinden, Wohnungsbau und Zuweisungen an die Städte. Einen festen Zielwert gibt es dafür nicht, mehr ist immer besser. Wie stark Milieu und Partei reagieren, rechnet sich auf zwei Ebenen.

| Ebene | Regel |
| --- | --- |
| Milieu | Der Bezugswert ist der Wert, an den das Milieu gewöhnt ist. Er folgt dem aktuellen Wert langsam, die Lücke halbiert sich in etwa einem Jahr wie bei den Reizen der Sicherheitseinheiten. Eine Kürzung unter den Bezugswert ärgert etwa doppelt so stark, wie eine gleich große Erhöhung freut (Kahneman und Tversky 1979). Erhöhungen über den Bezugswert freuen immer weniger, die Größen stehen unter Laune und Tempo. Bei Pragmatischen folgt der Bezugswert doppelt so schnell, bei Kompromisslosen halb so schnell. Daran hängt, wie sehr die Partei bei der Wahl belohnt wird |
| Partei | will immer mehr, weil der Betrag auf ihrer Kernachse oder bei einem Kerninteresse ihrer Zielmilieus liegt. Dieser Wunsch flacht nicht ab |
| Computer | entscheidet wie beim Programmwechsel nach Gewinn und Kosten (siehe Typ des Chefs). Gewinn sind Stimmen, über dem Bezugswert nur noch wenige, und Inhalt, den Programmparteien und Überzeugte doppelt zählen. Kosten sind der Ärger der Partner in der Koalition, Geld aus dem Haushalt und Reize über rote Linien, etwa beim Siedlungsbau gegenüber USA und EU. Sind die Kosten gering, erhöht eine Partei auch dann, wenn der Grundwunsch längst erfüllt ist |
| Prioritäten | ein Kerninteresse unter dem Bezugswert steht vorn, eines darüber rutscht nach hinten, bleibt aber auf der Liste |
| Koalition | für Klientelparteien zählt eine Kürzung unter den Bezugswert als verletztes Kerninteresse, eine Erhöhung als geliefert |
| Wahl | wie bisher über die Haltung der Parteien, also erhöhen, egal oder senken |

Beim Kindergeld liegt der Bezugswert zum Start über 140 Schekel, weil Lapids Kürzung von 2013 erst zwei Jahre zurückliegt (S). So sind die Ultraorthodoxen beim Start noch sauer und fordern die Rücknahme, wie in den Koalitionsverhandlungen 2015. Die Zufriedenheit der Lebenslagen übernimmt den Mechanismus des Originals, nicht seine Zahlen (feste Schwellen in Euro je Gesetz). Jede Lebenslage startet mit dem Wert des Originals, Arbeitnehmer 63,3, Arbeitslose 32,1, Rentner 71,5, Studierende 63,4, Soldaten und Reservisten 55,7, dazu Selbstständige 57,5 und Eltern 61,6 (S). Je Woche ändert sie sich um 0,02 mal log2(Betrag durch Start) je Gesetz, das sie trifft, bei Stufen 0,02 je Stufe, dazu ihre Kennzahlen (Arbeitslosigkeit bei Arbeitnehmern und Selbstständigen, Inflation über 3 % bei Rentnern, Arbeitslosen und Arbeitnehmern, Versorgung bei Rentnern, Verluste großer Einsätze bei Soldaten) und ein Zug zum Start von 0,1 % der Lücke je Woche (S). Der Teil Ergebnis der Laune ist je Milieu die Summe über die Lebenslagen aus Anteil im Profil mal (Zufriedenheit minus Bezugswert), der Bezugswert folgt mit Halbierung in einem Jahr (Entscheidung vom 1. Dezember 2026).

### Haltung der Parteien zu den Kerninteressen

Stand 2015, + dafür, o egal, - dagegen. Richterwahl und Überstimmung sind inzwischen ein Gesetz mit Stufen (siehe Justiz). Beim Wehrdienst für Ultraorthodoxe mit seinen drei Stufen heißt + Pflicht mit Strafen und - Freistellung, o zählt für die Wähler als Quoten ohne Strafen (siehe Gesetze mit Stufen). Bei der Konversion heißt + strenger bis zum Oberrabbinat und - offener, bei Zivilehe und öffentlichem Verkehr am Schabbat heißt + mehr davon.

| Gesetz | Milieu (Haltung) | Lik | Awo | Hat | Had | Raam | Bal | Taal | YA | Kul | JH | Tku | Shas | YB | UTJ | Mer | Otz | Zeh |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Richterwahl und Gerichte | Zentrum (-) | + | - | - | - | - | - | - | - | - | + | + | + | + | + | - | + | + |
| Staatliche Aufsicht über öffentliche Medien | Zentrum (-) | + | - | - | - | - | - | - | - | - | + | + | + | + | + | - | + | - |
| Öffentlicher Verkehr am Schabbat | Zentrum (+) | o | + | + | + | o | o | o | + | o | - | - | - | + | - | + | - | o |
| Wohnungsbau | Peripherie, Traditionelle (+) | + | + | + | + | + | + | + | + | + | + | + | + | + | + | + | + | - |
| Zuweisungen an die Städte | Peripherie, Traditionelle (+) | + | + | + | + | + | + | + | o | + | + | + | + | + | + | + | + | - |
| Kindergeld | Ultraorthodoxe (+) | o | + | o | + | + | + | + | - | + | o | + | + | - | + | + | + | - |
| Baubudget für Gemeinden in Judäa und Samaria | Nationalreligiöse (+) | + | - | - | - | - | - | - | - | o | + | + | + | + | + | - | + | + |
| Förderung religiöser Einrichtungen | Nationalreligiöse, Ultraorthodoxe (+) | o | - | - | - | o | o | o | - | o | + | + | + | - | + | - | + | - |
| Wehrdienst für Ultraorthodoxe | Ultraorthodoxe (-) | o | + | + | o | o | o | o | + | o | o | o | - | + | - | + | - | - |
| Zivilehe | Russischsprachige (+) | o | + | + | + | - | o | o | + | o | - | - | - | + | - | + | - | + |
| Konversion | Russischsprachige (-) | o | - | - | o | o | o | o | - | o | o | + | + | - | + | - | + | - |
| Rentenzuschlag für Einwanderer | Russischsprachige (+) | o | + | o | o | o | o | o | o | + | o | o | o | + | o | + | o | - |
| Förderprogramm für arabische und drusische Gemeinden | Arabische Bürger, Drusen (+) | + | + | + | + | + | + | + | + | + | o | - | o | o | o | + | - | - |
| Bebauungspläne für arabische und drusische Orte | Arabische Bürger, Drusen (+) | o | + | + | + | + | + | + | + | + | - | - | o | o | o | + | - | o |
| Zivildienst für arabische Bürger | Arabische Bürger (-) | + | o | o | - | - | - | - | o | o | + | + | o | + | o | - | + | - |
| Nationalstaatsgesetz | Drusen (-) | + | - | - | - | - | - | - | - | o | + | + | o | + | o | - | + | + |

| Punkt | Anmerkung |
| --- | --- |
| Likud bei Religion o | er gibt Religion in Koalitionen ab, passend zur Randachse |
| Likud und Kulanu beim Förderprogramm + | die Regierung Netanyahu beschloss im Dezember 2015 den Plan 922 für arabische Gemeinden, vorangetrieben von Kahlon als Finanzminister |
| Likud beim Zivildienst + | Netanyahu forderte 2012 nach dem Auszug von Yisrael Beiteinu aus der Plesner-Kommission öffentlich den Dienst auch für Araber |
| Yesh Atid beim Kindergeld - | Lapid kürzte es 2013 als Finanzminister |
| Hatnua bei der Konversion - | Elazar Stern aus der Hatnua brachte 2014 eine Reform der Konversion ein |
| Zehut beim Wehr- und Zivildienst - | will eine Berufsarmee ohne jede Dienstpflicht |
| Jüdisches Heim beim Wehrdienst o | Bayit Yehudi lehnte Strafen schon 2014 ab und stimmte nur in der Koalition mit Yesh Atid zu. Im November 2015 trug Bennett die Rücknahme der Strafen mit |
| Otzma beim Wehrdienst - | feste Haltung zum Start, weil 2015 Yishais ultraorthodoxe Wähler auf der Liste Yachad mitwählten |
| Otzma beim Wehrdienst - | kommt über Eli Yishai aus der Fusion mit Yachad |
| Kulanu beim Nationalstaatsgesetz o | stimmte 2018 mit der Koalition, ihr drusischer Abgeordneter Akram Hasson war aber dagegen |
| Nationalstaatsgesetz | der Streit darum trug Ende 2014 zum Bruch der Koalition bei, die Haltungen sind 2015 also klar |
| Wohnungsbau und Zuweisungen | fast alle sind dafür. Solche Kerninteressen trennen kaum zwischen den Parteien und wirken vor allem darüber, ob die Regierung liefert |
| Traditionelle | mit Kindergeld und Subventionen liefen sie im Rechentest zu Shas. Sie teilen jetzt die Kerninteressen der Peripherie, Subventionen ist für kein Milieu mehr Kerninteresse |
| Zivildienst für Araber | eigenes Gesetz und nicht mit dem Wehrdienst für Ultraorthodoxe zusammengelegt, weil die Parteien verschieden dazu stehen. Die Kopplung entsteht in den Koalitionsverhandlungen, die Ultraorthodoxen halten dagegen, dass dann auch die Araber dienen müssten, Yisrael Beiteinu fordert beides. Gemeint ist ein Zivildienst, die Debatte läuft seit der Plesner-Kommission 2012 |

### Haltung neuer Parteien

Für jedes Kerninteresse gilt der erste passende Schritt.

| Schritt | Regel | Beispiel |
| --- | --- | --- |
| 1. eigene Kernachse | liegt das Gesetz auf einer Kernachse der Partei, entscheidet ihre Position. Das Thema gehört ihr | die Neue Rechte 2018 ist für die Justizreform, obwohl sie säkulare Wähler aus dem Zentrum will, für die das Gegenteil ein Kerninteresse ist |
| 2. Zielmilieus | sonst übernimmt sie die Haltung ihrer Zielmilieus zu deren Kerninteressen. Widersprechen sich zwei Zielmilieus, entscheidet das größere | eine neue Partei für Russischsprachige ist ohne weiteres für die Zivilehe |
| 3. Position | sonst wie bei normalen Gesetzen aus ihrer Position auf der Achse, auf einer Randachse der Partei wird es o |  |
| Abspaltung | das Gesetz, an dem sie sich abgespalten hat, bekommt die Gegenhaltung zur Mutterpartei. Weil die Streitachse ihre Kernachse wird, landet es bei ihren Prioritäten oben |  |
| Fusion | bei Widerspruch gewinnt der Partner, für dessen Zielmilieus das Gesetz Kerninteresse ist, sonst der größere |  |

Schritt 1 steht vor Schritt 2, weil eine Partei bei ihrem eigenen Thema nicht der Meinung ihrer Wähler hinterherläuft (Issue Ownership). Später ändert sich eine Haltung nur wie bei allen Gesetzen über die aktuellen Themen. Bei einem Kerninteresse kostet ein Wechsel beim betroffenen Milieu viel, weil er als gebrochenes Versprechen zählt.

### Prioritäten der Parteien

Parteien gehen mit konkreten Gesetzen in Koalitionen. Eigene Kerninteressen als Datenwert brauchen sie dafür nicht, fast jede echte Forderung liegt auf einer ihrer Kernachsen, und Kernachse und Haltung machen ein Zugeständnis dort schon teuer. Gebraucht wird nur eine Reihenfolge, und die wird ausgerechnet. Das gilt genauso für neue Parteien und passt dazu, dass Politiker keine eigenen Vorlieben haben, nur die ihres Milieus.

| Wofür | ergibt sich aus |
| --- | --- |
| Prioritäten (die 3 wichtigsten Gesetze) | Gesetze auf den Kernachsen der Partei. Je weiter ein Gesetz den Status quo Richtung ihrer Position verschiebt, desto wichtiger, bei Beträgen zählen höchstens 30 Punkte (S), sonst gewinnt der Abstand zum Anker. Ist es Kerninteresse eines Zielmilieus, rückt es weiter nach oben, bei Klientelparteien immer ganz nach oben. Ebenso rückt ein Gesetz auf einer Kernachse nach oben, wenn es Kerninteresse eines Milieus ist, das die eigenen Zielmilieus nicht mögen (−1, −2), und die Partei dagegen steht (Gegnerschaft). So kommt bei Yesh Atid und Yisrael Beiteinu der Wehrdienst nach vorn |
| Verhandlungen | Zugeständnisse bei den Prioritäten sind am teuersten, hier scheitern Verhandlungen am ehesten. Wie viel trotzdem getauscht wird, entscheidet der Typ des Chefs |
| Wunschressorts | die Ressorts, in denen die meisten Prioritäten liegen |
| was die Partei einbringt | eine Reihenfolge für alle Gesetze, nach dem, was ein Gesetz der Partei bei den eigenen Zielmilieus bringt. Das ist, wie wichtig es ihnen ist (Stufe der Achse, Kerninteresse, aktuelles Thema oder Druck), mal wie weit es sie Richtung ihres Wunsches bewegt, dazu der Bonus für das Einbringen. In ruhiger Lage stehen so die Prioritäten oben. Liegt eine Kennzahl unter ihrer Schwelle, steigen die Gesetze darauf, je weiter darunter, desto höher, bis über die Prioritäten (siehe Druck durch schlechte Kennzahlen). Für den Minister im Ressort kommt der Gewinn für die bessere Kennzahl dazu, der Typ des Chefs gewichtet wie unter Einbringen und Abstimmen. Vorbild ist Ra'am 2021, nach der Gewaltwelle in arabischen Städten ab 2019 wurde der Kampf gegen die Kriminalität eine Hauptforderung in den Koalitionsverhandlungen |
| neue Parteien | dieselbe Rechnung, ohne Extradaten |

Im Editor gibt es wie beim Beziehungswert nur Ausnahmen. Eigenheiten wie die Todesstrafe für Terroristen als Bedingung von Yisrael Beiteinu 2016 braucht es nicht, das war eher Taktik. Heute fordert Lieberman vor allem den Dienst für alle und den Kampf gegen organisierte Kriminalität, und beim Dienst zeigte er sich nach der Wahl 2026 sogar kompromissbereit. Das Gesetz hat 2026 Ben Gvirs Otzma durchgesetzt, deren Kernachsen es auch trifft.

Die Tabelle ist eine Prüfliste für den Verlaufstest. Rechnet das Modell für eine Partei deutlich anderes aus, stimmt etwas nicht.

| Partei | erwartete Prioritäten 2015 |
| --- | --- |
| Likud | Nationalstaatsgesetz, Baubudget für Gemeinden in Judäa und Samaria |
| Awoda | Friedensverhandlungen aufnehmen, Wohnungsbau |
| Hatnua | Friedensverhandlungen aufnehmen |
| Hadash | Förderprogramm für arabische und drusische Gemeinden, Mindestlohn |
| Ra'am | Förderprogramm, Bebauungspläne, Zivildienst verhindern |
| Balad | Nationalstaatsgesetz verhindern |
| Ta'al | Förderprogramm, Bebauungspläne |
| Yesh Atid | Wehrdienst für Ultraorthodoxe, Wohnungsbau |
| Kulanu | Wohnungsbau, Mehrwertsteuer senken |
| Jüdisches Heim | Baubudget für Gemeinden in Judäa und Samaria, Richterwahl und Gerichte (für die Regierungsmehrheit) |
| Tkuma | Baubudget für Gemeinden in Judäa und Samaria, Förderung religiöser Einrichtungen |
| Shas | Kindergeld, Wehrdienst verhindern, Zuweisungen an die Städte |
| Yisrael Beiteinu | Zivilehe, Rentenzuschlag für Einwanderer, Wehrdienst für Ultraorthodoxe |
| UTJ | Wehrdienst verhindern, Förderung religiöser Einrichtungen, Kindergeld |
| Meretz | Friedensverhandlungen aufnehmen, Zivilehe |
| Otzma | Todesstrafe für Terroristen, Baubudget für Gemeinden in Judäa und Samaria |
| Zehut | Cannabis legal, Wehrdienstdauer senken |

### Eingetragen oder ausgerechnet

Was je Partei in den Startdaten steht und was das Spiel selbst ausrechnet. Die Prüflisten bei Prioritäten und Wunschressorts sind keine Daten, sie dienen nur den Tests.

| Wert | eingetragen oder ausgerechnet |
| --- | --- |
| Positionen auf den 5 Achsen | eingetragen |
| Stufen der Achsen (Kern, Neben, Rand) | eingetragen |
| Haltung zu den 15 Kerninteressen | eingetragen, bei neuen Parteien ausgerechnet |
| Parteityp und Zielmilieus | eingetragen, später neu bestimmt (siehe Parteitypen) |
| Startsitze und Listenschlüssel | eingetragen |
| Haltung zu allen übrigen Gesetzen | ausgerechnet aus den Positionen |
| Prioritäten | ausgerechnet aus Kernachsen, Positionen und Kerninteressen |
| Wunschressorts mit Stärke | ausgerechnet aus den Gesetzen der Ressorts, Ausnahmen im Editor |
| Beziehungswert | ausgerechnet aus Achsen, Lager und Gedächtnis, Ausnahmen im Editor |
| rote Linien | ausgerechnet aus Beziehungswert und Kerninteressen |
| Startbindung | ausgerechnet im Rechentest |

### Umfragen

Damit man die Milieus nicht raten muss, gibt es bezahlte Umfragen in mehreren Stufen. Alle Ergebnisse haben einen Messfehler und sind ein Schnappschuss mit Datum. Sie veralten von selbst, weil sich die Wahlabsicht danach weiterbewegt, einen eigenen Wert dafür gibt es nicht. Der Messfehler folgt aus der Zahl der Befragten, 1,4 mal der reine Stichprobenfehler (S), weil echte Umfragen durch Gewichtung und Auswahl ungenauer sind. Bei 2.000 Befragten sind das für eine große Partei etwa ±3 Punkte, für eine mit 4 % etwa ±1,2. Computerparteien zahlen dieselben Preise, was sie kaufen, regeln Rang und Topf (siehe Umfragen des Computers).

| Umfrage | zeigt | Befragte landesweit | Befragte Region | Preis |
| --- | --- | --- | --- | --- |
| Öffentliche Umfrage | Wahlabsicht landesweit, erscheint alle 4 Wochen in den Medien, in der Wahlkampffrist jede Woche (S). Nach ihr richtet sich die Wirksamkeit an der Hürde, weil die Wähler nur sie kennen | 500 | gibt es nicht | kostenlos |
| Wahlabsicht | die Wahlabsicht, sonst nichts | 1.000 | 500 | nach Befragten |
| Milieu | Wahlabsicht und Beteiligung eines Milieus | 1.000 | 500 | nach Befragten |
| Milieu im Detail | alles zu einem Milieu, auch je Anteil. Wahlabsicht und Beteiligung, Anteile von pragmatisch bis Boykott, Laune je Anteil, Empörung, Verdruss, Spannen, Wichtigkeit und Stimmung der Achsen, Prioritäten, wichtigste Themen, Zufriedenheit der Lebenslagen, Bild der Parteien und Kandidaten, Multiplikator fürs Internet | 2.000 | 1.000 | nach Befragten |
| Gesetz | Zustimmung zu einem Gesetz in jedem Milieu, gut zum Testen vor einer Abstimmung | 1.000 | gibt es nicht | nach Befragten |

| Befragte | Preis beim Start 2015 (S) |
| --- | --- |
| 500 | 25.000 Schekel |
| 1.000 | 40.000 Schekel |
| 2.000 | 70.000 Schekel |

- Der Messfehler gilt für das, was befragt wird. Bei einer Milieuumfrage mit 1.000 Befragten liegt er für einen Anteil von 50 % im Milieu bei etwa ±4,3 Punkten.
- In einer Region unterscheiden sich vor allem Wahlabsicht, Beteiligung und der kommunale Verdruss. Anteile, Laune und Empörung gelten landesweit und kommen dort nur ungenauer heraus.
- Eine Zusatzstichprobe für kleine Milieus braucht es nicht, ein kleines Milieu befragt man direkt.
- Die Preise sind feste Beträge und steigen jedes Jahresende mit der Inflation aus den Zustandsdaten. In Deutschland kosten 2.000 Befragte einen niedrigen fünfstelligen Eurobetrag, 70.000 Schekel sind etwa 16.000 €. Kleine Umfragen kosten je Befragtem mehr, weil Fragebogen, Gewichtung und Auswertung feste Kosten haben.
- Ergebnisse landen im Archiv, so sieht man Verläufe.

Umfragen des Computers

| Rang | Umfrage | wann |
| --- | --- | --- |
| 1 | Wahlabsicht landesweit | alle 4 Wochen, sie zeigt den Gesamtstand und die Lage an der Hürde |
| 2 | Milieu landesweit, das größte Zielmilieu zuerst. Als Detailumfrage, wenn der Topf reicht, sonst die einfache | am Stichtag und vor jeder Entscheidung, die auf Umfragen beruht (Ereignis Listen, Verhandlungen, Neuwahl), wenn die letzte älter als 8 Wochen ist |
| 3 | Milieu in einer Region, zuerst dort, wo die Partei am meisten Wahlkampfgeld ausgibt, Detail oder einfach wie bei Rang 2 | in der Wahlkampffrist alle 4 Wochen |
| 4 | Gesetz | bevor sie ein eigenes Gesetz einbringt, das eine Kernachse oder ein Kerninteresse eines Milieus trifft, aus dem mindestens 10 % ihrer Wähler kommen, das aber nicht ihr Zielmilieu ist, wenn das Bauchgefühl dort knapp ist |

| Regel | Inhalt (S) |
| --- | --- |
| Topf | 0,5 % der eigenen Ausgabengrenze je Jahr, im Wahljahr das Doppelte. Das Geld ist fest für Umfragen vorgesehen, Werbegeld geht nicht hinein und Umfragegeld nicht in Werbung. Der Likud hat so etwa 480.000 Schekel im Jahr, eine kleine Partei etwa 70.000. Der Likud zahlte über 300.000 Schekel an das Institut Direct Polls (JDN) |
| reicht | was vom Topf im Jahr übrig ist, deckt die Umfrage und alle Umfragen aus Rang 1 bis zum Jahresende. Sonst kauft er die einfachere oder keine |
| ohne Geld | ist das Konto leer oder gesperrt, kauft er nichts |
| warum ein Topf | eine Umfrage bringt keine Stimme, sie macht nur die Planung genauer. Diesen Wert kann der Computer nicht in Stimmen je Schekel umrechnen |
| Spieler | hat keinen Topf und wägt selbst ab, ob ihm eine Umfrage mehr wert ist als Werbung |

Bauchgefühl

| Regel | Inhalt (S) |
| --- | --- |
| was | wie stark ein Milieu auf ein Gesetz reagiert, für Spieler und Computer gleich. Der Spieler sieht es in Worten im Gesetzesfenster, der Computer rechnet damit |
| eigene Milieus | bei den Zielmilieus der Partei der echte Wert mit dem Fehler einer Umfrage mit 1.000 Befragten. Ein ultraorthodoxer Politiker weiß, dass ihm ein Ja zur Wehrpflicht schadet |
| andere Milieus | der Fehler einer Umfrage mit 250 Befragten, also doppelt so groß. Hier lohnt die Gesetzesumfrage |

---

<!-- Seite Parteien und Wahlkampf -->
# Parteien und Wahlkampf

## Computerwahlkampf und Parteitypen

Computerparteien machen Wahlkampf nach denselben Regeln, mit denselben Werkzeugen und denselben Budgets wie der Spieler. Wie sie ihn führen, bestimmt ihr Parteityp.

### Gleiche Regeln für alle

| Punkt | Umsetzung |
| --- | --- |
| Geld | gleiche Einnahmen und Kosten nach den Regeln im Abschnitt Parteienfinanzierung |
| Werkzeuge | Werbung mit den 4 Werbearten, Kampagnenagentur, Themen, Gebäude |
| Regeln | alle Regeln gelten für Spieler und Computer gleich. Den pauschalen Bonus für den Spitzenkandidaten und die Strafe für neutrale Haltungen gibt es nicht mehr, die Bedeutungsstufe des Originals gibt es nicht mehr (siehe Parteienfinanzierung) |
| Werbung | nach Regionen, das Internet nach Milieus, für Computer und Spieler gleich (siehe Wahlkampf nach Regionen) |
| Technik | Computerparteien rufen dieselben Funktionen auf wie die Knöpfe des Spielers. Dafür wird die Spiellogik von den Fenstern getrennt |

### Wie der Computer plant

| Bereich | Verhalten |
| --- | --- |
| Zeitpunkt | außerhalb der Frist wird Geld angespart, Wahlkampf gibt es in der Frist vom Stichtag bis zur Wahl. Wie viel in welche Woche geht, ergibt sich aus dem Plan (siehe Ort). Ziel ist immer die eigene Ausgabengrenze, denn auch die zweite Hälfte bringt noch Sitze, dem Likud 1,4, kleinen Listen 0,15 bis 0,6 (Rechentest 8b). Fehlt Geld, nimmt die Partei die Lücke als Kredit vom Staat (siehe Finanzfenster) |
| Ort | am Stichtag plant der Computer einmal den ganzen Wahlkampf und bucht alles mit Dauer, Großveranstaltungen als Termine. Angepasst wird nur bei einem Anlass, wenn die eigene Umfrage um mindestens einen Sitz von der abweicht, auf der der Plan beruht, wenn sich die Chance über die Hürde um mindestens 10 Punkte ändert, wenn ein Ereignis eintritt oder wenn Geld frei wird oder neu dazukommt (S). Dann plant er nur das noch nicht gebuchte Geld neu, Gebuchtes läuft weiter. Für jede mögliche Aktion (Art, Gebiet, Woche, auch eine weitere derselben Art) rechnet er aus, wie viele Stimmen aus seinen Zielmilieus sie je Schekel bringt, mit derselben Formel wie das Spiel und seiner letzten Umfrage, und zählt nur, was am Wahltag davon noch übrig ist. Dann nimmt er die besten, bis das Budget verplant ist. Alle Sitze zählen gleich, nur an der Hürde zählt, wie sehr eine Aktion die Chance hebt, über 3,25 % zu kommen, mit dem Messfehler wie bei der Hürde. Kommunal gilt dasselbe mit 75 % einer Sitzquote und der Stichwahl. Landesweit bucht er, wenn die Gebiete außerhalb seines Plans weniger als ein Fünftel des landesweiten Preises kosten (S), bei Großveranstaltungen über den Zeitraum gerechnet als landesweite Tour, den Rest bucht er lokal dazu |
| Werbeart | ergibt sich aus dem Plan. Flyer und Plakate bringen je Schekel am meisten, sind aber schnell ausgereizt, danach kommen Internet und Großveranstaltungen, bei Parteien mit wenigen Zielmilieus das Internet früh, bei Ultraorthodoxen kaum. Großveranstaltungen plant er nach der Zugkraft seiner Politiker zusammen (siehe wer zieht), wie er sie sieht. Liegt sie unter 1, hält die Partei sie für größer und plant auf halbem Weg zur 1, ein Egoist an der Spitze sieht sich mindestens bei 1 (S). Gewirkt wird mit der echten Zugkraft, die Pleite mit 20 Leuten kommt so von selbst. Die Bekanntheit, die Großveranstaltungen bringen, plant er nicht eigens ein. Die Agentur bucht er am Stichtag je Wahl in der höchsten Stufe, deren Wert „lohnt sich ab“ das geplante durchschnittliche Werbegeld je Woche dieser Wahl erreicht, kommunal mit den Schwellen im Verhältnis der Wahlberechtigten |
| Umfragen | weicht die eigene Umfrage ab, plant er das freie Geld neu (siehe Ort) |
| Themen | Stellung zu aktuellen Themen passend zum Profil, laufende Strömungen nutzen |
| Angriffe | gibt es nicht, weil Spione und Parteiskandale gestrichen sind. Werbung wirkt nur für die eigene Partei und nimmt anderen nie direkt Stimmen |
| Spitzenkandidat | national der Chef, kommunal nach der Regel unter Kandidat bei Kommunalwahlen |
| Gemeinsame Liste | wenn die Partei in Umfragen unter oder knapp über 3,25 % liegt, Partner im eigenen Lager mit ähnlichem Profil |
| Stimmteilungsabkommen | beim Ereignis 2 Wochen vor der Wahl mit einem Partner, der die Hürde sicher schafft. Ein Abkommen entsteht nur, wenn beide einander wollen. Gebildet wird nach dem höchsten gegenseitigen Beziehungswert, jede Partei hat höchstens einen Partner. Bei einer gemeinsamen Liste müssen alle Teile zustimmen, so blockierte Balad 2015 ein Abkommen der Vereinten Liste mit Meretz |
| Bürgermeisterwahl | Parteien ohne Chance unterstützen den Kandidaten des eigenen Lagers |
| Antreten | beim Ereignis Listen, siehe Antreten oder verzichten |

### Parteitypen

Jeder Parteityp richtet Positionen und Wahlkampf auf eine begrenzte Zahl von Zielmilieus aus. Alle Parteien wollen Stimmen, Ämter und Inhalte zugleich, der Typ sagt, wofür sie vor allem kämpfen und was sie opfern, wenn sich die Ziele widersprechen. Die Zahl der Zielmilieus ist nur eine Obergrenze.

| Typ | kämpft für | Zielmilieus | Wahlkampf | Koalition | Besonderheit |
| --- | --- | --- | --- | --- | --- |
| Klientel | Kerninteressen ihrer Milieus | 1 bis 2 | Mobilisierung der eigenen Leute, wenig Werbung außerhalb, früh gemeinsame Listen, wenn die Hürde wackelt, sonst keine, weil sie keine Kraft bündeln | offen in beide Richtungen, Kerninteressen doppelt, Achsen halb, Austritt bei verletztem Kerninteresse | Wähler verzeihen Partner eher, solange geliefert wird |
| Programm | Positionen auf den Achsen | 1 bis 2 | wirbt mit Themen, ändert Positionen kaum | lieber Opposition als Zugeständnisse bei Kernachsen | stabile, aber begrenzte Wählerschaft |
| Protest | die Unzufriedenen | bis 4, wo die Unzufriedenheit am größten ist | greift die Regierung an, nutzt Skandale von Politikern | geht nur rein, wenn sie stark ist | holt Nichtwähler anderthalbfach, verliert das beim Regieren, danach Typwechsel |
| Personen | den Chef | bis 4, folgen aus dem Chef | starker Kandidateneffekt | wie es der Typ des Chefs vorgibt | schnell oben und schnell unten, ohne Chef Typwechsel |
| Brücke | die Pragmatischen mehrerer Milieus | bis 4 mit Verhältnis 0 zueinander | Kandidaten und wenig polarisierende Themen (Wirtschaft, Regierungsfähigkeit) | will regieren, weil sie von Regierungsfähigkeit lebt | entsteht aus Fusion oder Gruppenabspaltung, verliert, wenn die Polarisierung steigt |

Klientelparteien kämpfen für die Kerninteressen ihrer Milieus, deshalb hat Shas mit Ultraorthodoxen und Traditionellen zwei, UTJ nur eines. Große Parteien gewinnen Wähler außerhalb ihrer Zielmilieus über breiten Wahlkampf, Positionen und Kandidat, ohne sie gezielt anzusprechen. Einen eigenen Typ Volkspartei gibt es deshalb nicht, und auch keinen für Parteien, die vor allem regieren wollen. Das kommt über den Typ des Chefs (siehe unten).

| Typ | Regel im Einzelnen | Vorbild |
| --- | --- | --- |
| Protest | Zielmilieus sind die bis zu 4 Milieus, deren Lebenslagen-Profile am unzufriedensten mit der Regierung sind (die Regel mit −1 und −2 gilt weiter). Ihre Mobilisierung wirkt bei Nichtwählern und Boykottierern dieser Milieus anderthalbfach, Boykott wird bei ihr also schneller zu kompromisslos. Sitzt sie in der Regierung, fällt der Bonus weg, und die Unzufriedenheit mit der Regierung trifft sie wie jeden Partner. Die Werte sind Startwerte für den Rechentest | Yesh Atid, groß geworden nach den Sozialprotesten 2011, nach der ersten Regierungsbeteiligung von 19 auf 11 Sitze |
| Klientel | In Koalitionsverhandlungen zählen ihre Kerninteressen doppelt und der Abstand auf den Achsen nur halb, im Beziehungswert zählen die Achsen aus ihrer Sicht zu 2/3 (S), der Wert gilt damit je Richtung (siehe Gedächtnis und Startwerte der Beziehungen). Verletzt ein Gesetz der eigenen Regierung ein Kerninteresse, sinkt ihre Koalitionszufriedenheit stark, bis zum Austritt. Ihre Wähler ärgern sich über Partner nur halb so stark, solange die Kerninteressen bedient werden | Litzman trat 2017 aus Protest gegen Bauarbeiten am Schabbat zurück, Ra'am wuchs nach der Regierung Bennett und Lapid 2022 von 4 auf 5 Sitze |
| Brücke | Ob Brücke oder Personen, entscheidet die Entstehung. Gründet ein einzelner Politiker, ist es eine Personenpartei. Entsteht sie aus einer Fusion oder aus der Abspaltung mehrerer Politiker und liegen ihre Zielmilieus bei 0 zueinander, ist es eine Brückenpartei. Als einzelner Gründer zählt auch, wer mindestens doppelt so bekannt ist wie der Zweite der Gruppe | Kadima nach Scharon |

Bei Personenparteien braucht es keinen eigenen Mechanismus, die Zielmilieus folgen aus dem Chef. Sein eigenes Milieu ist gesetzt, weitere kommen je nach seinem Anteil dazu. Die Bedingung mit der Spanne sortiert von selbst aus, z. B. könnte Tibi als Pragmatiker die Drusen nehmen (Verhältnis 0), seine Werte auf der Achse Nation liegen aber weit außerhalb ihrer Spanne.

| Anteil des Chefs | weitere Zielmilieus neben seinem eigenen (bis 3) |
| --- | --- |
| pragmatisch | Milieus mit Verhältnis ab 0 zu seinem, wenn seine Werte auf deren Kern- und Nebenachsen in ihrer Spanne liegen |
| prinzipientreu | nur befreundete Milieus (+1, +2), gleiche Bedingung |
| kompromisslos | nur Milieus mit +2, gleiche Bedingung |

Den größeren Teil des Wahlkampfs steckt eine Personenpartei in das Milieu des Chefs, die weiteren Zielmilieus teilen sich den Rest. Bei Yisrael Beiteinu ergibt das mit Lieberman als Prinzipientreuem einen klaren Fokus auf die Russischsprachigen, dazu höchstens die Drusen (+1). Sein Anteil wird beim Schritt Politiker endgültig festgelegt.

Der Typ des Chefs wirkt auf die Partei. Der Parteityp gibt die Grundlage, der Chef verschiebt sie, und was er seinen Gruppen zumutet, bringt ihnen Groll (siehe Austritt). Vorbild ist der Likud, unter Begin und Schamir eine ziemlich ideologische Partei. Flexibel war erst der Chef, und als Scharon 2005 mit dem Abzug aus Gaza gegen die Kernachsen großer Gruppen ging, verließ er die Partei und gründete Kadima.

| Typ des Chefs | Wirkung auf die Partei |
| --- | --- |
| Karrierist, Egoist, Strippenzieher | zählen Zugeständnisse auf Kernachsen in Verhandlungen halb und geben deshalb weiter nach, als der Parteityp erlaubt |
| Überzeugter | zählt Zugeständnisse auf Kernachsen mehrfach und gibt dort fast nie nach, strenger als der Parteityp |
| Loyalist, Volkstribun | keine Wirkung auf Positionen (der Volkstribun polarisiert im Wahlkampf) |

Jedes Zugeständnis gegen die Position einer Gruppe bringt ihr Groll wie bei Politikern, +30 auf einer Kernachse ihres Milieus, +15 auf einer Nebenachse, +5 auf einer Randachse, und ab Groll 80 droht die Abspaltung. Wie bei der Laune der Wähler zählt das nach dem Ausschlag. Die Lage bremst die Ideologie: Verbessert das Gesetz eine Kennzahl, die das Milieu drückt, zählt der Groll mal (1 minus Druck dieser Kennzahl im Milieu), bei vollem Druck also gar nicht. Wer die Mieten spürt, ärgert sich nicht über staatlichen Wohnungsbau. Das gilt für Gruppen und Politiker gleich (S, Entscheidung vom 1. Dezember 2026). Ein Schritt von 25 Punkten oder mehr weg von der Mitte ihrer Spanne bringt den vollen Wert, ein kleinerer Schritt den Anteil daran (S, wird im Verlaufstest geeicht, Entscheidung vom 1. Dezember 2026). Was jeder Typ im Einzelnen tut, steht unter Was die Typen tun.

Gesperrt ist dabei nichts, auch nicht für Computerparteien. Ein Computer ändert sein Programm oder gibt auf einer Kernachse nach, wenn er sich mehr davon verspricht, als es kostet. Programmparteien zählen den Inhalt dabei doppelt (S).

| Punkt | Regel |
| --- | --- |
| Gewinn | Ämter (Ministerpräsident, Ressorts, Rotation), Stimmen nach den eigenen Umfragen und Gesetze auf anderen Achsen |
| Kosten | dieselben wie beim Spieler, also gebrochenes Versprechen, Ärger der Milieus und Ärger der Flügel bis zur Abspaltung |
| Gewichtung | je nach Typ zählen Inhalte, Ämter und Stimmen verschieden (Müller und Strøm 1999). Programmparteien und Überzeugte zählen die Kosten auf Kernachsen mehrfach, Karrieristen und Egoisten zählen Ämter hoch (Werte unter Was die Typen tun) |
| Fehler | der Computer schätzt die Kosten aus seinen eigenen Umfragen, also mit Messfehler und veralteten Zahlen. Wer selten oder billig fragt, verschätzt sich. So entstehen auch dumme taktische Entscheidungen von selbst, ohne eigene Zufallsregel |

Vorbild ist Gantz 2020. Gegen sein Versprechen ging er für die Rotation als Ministerpräsident mit Netanyahu in eine Regierung. Blau-Weiß zerbrach, die Rotation kam nie, weil sich die Knesset im Dezember 2020 auflöste, und 2021 blieben 8 Sitze.

Computerparteien werben im Internet grundsätzlich nur in ihren Zielmilieus und vor Ort vor allem in Regionen, in denen ihre Zielmilieus stark sind. Andere Milieus erreichen sie nur nebenbei, über die Regionen, über Positionen und über den Kandidaten. Bei der Planung zählen sie auch nur die Stimmen, die sie in ihren Zielmilieus erwarten. Sitzen ihre Wähler inzwischen in anderen Milieus, werben sie trotzdem bei den Zielmilieus weiter, bis sich die Zielmilieus über den Druck der Mitglieder ändern (Zeile Wachsen). Für den Spieler gibt es keine Sperre, weit weg verpufft Wahlkampf aber, weil Werbung nur bei Wählern wirkt, für die die Partei in Frage kommt.

| Regel | Inhalt | Vorbild |
| --- | --- | --- |
| Ausnahme Stimmenfang | in den letzten Wochen vor der Wahl in einem Milieu, das zu einem eigenen Zielmilieu bei +1 oder +2 steht, wenn die Partei um Platz eins kämpft und dort schon nennenswert Wähler hat | Netanyahu 2015 bei den Wählern des Jüdischen Heims |
| Wachsen | vor jeder Knessetwahl, gleich nach einer Fusion und nach jedem Chefwechsel wird der Druck der Mitglieder geprüft. Druck entsteht, wenn ein Milieu, das kein Zielmilieu ist, mehr Mitglieder hat als das schwächste Zielmilieu. Ist im Typ Platz, kommt es dazu, außer es steht zu einem Zielmilieu bei −1 oder −2. Ist kein Platz, ersetzt es das schwächste Zielmilieu. Ein Chef, der Inhalte höher gewichtet als Stimmen (siehe Was die Typen tun), tauscht nie und nimmt nur dazu, solange der Typ Platz hat, nach den Gewichten ist das nur der Überzeugte. Gleich nach einem Chefwechsel darf ein Egoist, Volkstribun oder Karrierist schon tauschen, wenn das neue Milieu mehr Wähler der Partei hat als das schwächste Zielmilieu, auch wenn es noch nicht mehr Mitglieder hat. Wer verliert, bekommt +15 Groll gegen die Partei (S), also die Gruppen des übergangenen Milieus oder die des gestrichenen Zielmilieus. Ein Zielmilieu, in dem die Partei die stärkste Liste ist, wird nie aufgegeben, dort kommt ein neues Milieu nur dazu, wenn im Typ Platz ist. Sonst ersetzt das neue das schwächste der übrigen Zielmilieus (Entscheidung vom 4. Dezember 2026). Vorbild ist, dass der Likud unter keinem Chef seine Kernwähler aufgab. Druck und Gegendruck (Entscheidung vom 4. Dezember 2026, ersetzt den Druck vor jeder Wahl). Druck auf ein neues Milieu kommt vom Anteil der Mitglieder aus dem Milieu und von Politikern. Ein Egoist oder Volkstribun ab Bekanntheit 40 zieht dorthin, wo jemand mit seiner Position die meisten Wähler fände, die anderen zu ihrem eigenen Milieu, jeder mit 0,2 mal Bekanntheit durch 100 (S). Gegendruck sind 0,25 für das eigene Programm (S), die Anteile der Zielmilieus, die zum neuen bei −1 oder schlechter stehen, und das Milieu, das wegfallen würde, Überzeugte zählen doppelt. Druck minus Gegendruck läuft je Jahr auf ein Konto, bei 1 wechselt das Milieu, bei klarer Mehrheit (mindestens doppelt) doppelt so schnell. Ein aufgegebenes Milieu kommt 8 Jahre nicht zurück, ein neues geht 8 Jahre nicht (S). Schnell tauschen nach einem Chefwechsel dürfen nur Parteien, die jünger als zwei Legislaturen sind, und Personenparteien. Ziehen kann nur ein Egoist oder Volkstribun ab Bekanntheit 60, und nur zu einem Milieu, das zu seinem eigenen mindestens bei 0 steht und erreichbar mindestens 2 Sitze bringt (S). Er zieht nur zu Milieus, in deren Spannen er selbst liegt, auf den Kern- und Nebenachsen des Milieus wie bei „einer von uns“ (Entscheidung vom 4. Dezember 2026). Vorher zog Marzel (Religion +60) Otzma zu den Traditionellen (bis +40) und spaltete sich darüber ab. Gegendruck sind die Mitglieder der bisherigen Zielmilieus, voll bei −1 oder schlechter und beim Milieu, das wegfiele, halb bei 0, ein Viertel bei +1 und besser, dazu die Politiker aus den bisherigen Zielmilieus und alle, die in eine andere Richtung ziehen (Entscheidung vom 4. Dezember 2026, Machtkampf). Wer als Flügelführer oder Chef am Gegendruck hängen bleibt, bekommt je 4 Wochen 2 mal (Gegendruck durch Druck) Groll gegen die Partei, höchstens 6 (S). Weniger reicht nicht, weil ein Pragmatischer Groll schneller abbaut. Ab seiner Austrittsschwelle geht er mit seinem Flügel, den pragmatischen Gruppen seines Milieus und den Gruppen des umstrittenen Milieus, aber nur, wenn er mit der neuen Partei mehr Sitze erwartet, als die alte mit ihm im Schnitt der letzten 3 Umfragen hat. Das ist eine Rechnung wie bei Bennett 2018, keine Kränkung (Entscheidung vom 4. Dezember 2026). Seine Erwartung kommt aus einer Probeumfrage für die neue Partei mit seiner Position, seinen Wunschmilieus und ihm als Spitzenkandidat, höchstens alle 6 Monate (S, Entscheidung vom 4. Dezember 2026). Ein Egoist überschätzt sich dabei und rechnet seine neue Partei doppelt so stark (S). Bei einer gemeinsamen Liste zählt für die alte Partei nur ihr Teil nach den Sitzen der Fraktionen, und ein Chef zählt selbst schon als einer der Sitze, die mitgehen. Dazu müssen mindestens 2 Sitze mitgehen und die neue Partei mindestens 4 erwarten (S, ein Viertel der erreichbaren neuen Wähler). Im Verlaufstest sind das 4 Abgänge in 18 Läufen bis 2026. Die neue Partei bekommt genau die Zielmilieus, die er wollte. Auch ein Chef kann so gehen, außer in einer Personenpartei und ab 20 Sitzen (S), die alte Partei wählt dann einen neuen. Vorbild ist Bennett 2018. Der Spieler bekommt den Druck als Entscheidung mit denselben Folgen. Weil die Mitglieder den Wählern nur über Eintritte und Austritte folgen, ändern sich Zielmilieus langsam, wie bei Herut und Likud, Mapai und Shas über ein bis mehrere Jahrzehnte. Schnell geht es nur über Chefwechsel, Fusion oder Abspaltung, wie bei der Lega unter Salvini ab 2013 oder der AfD nach dem Austritt Luckes 2015. Manche verstehen ihre Arbeit eher als Mission denn als Dienst an ihren Wählern |  |

Zum Start ist der Typ ein Datenwert. Neu bestimmt wird er bei einer Neugründung, beim Wechsel des Chefs einer Personenpartei, nach der ersten Regierungsbeteiligung einer Protestpartei und nach jeder Fusion. Dann gilt diese Reihenfolge, gemessen an den Milieus ihrer Mitglieder (siehe Mitglieder). Beim Neubestimmen fallen die ersten beiden Stufen weg. Ob eine Personenpartei ohne Chef überlebt, zeigt dann ihre Parteiidentifikation.

| Stufe | Bedingung | Typ |
| --- | --- | --- |
| 1 | ein einzelner Gründer, oder einer ist mindestens doppelt so bekannt wie der Zweite | Personen |
| 2 | Auslöser ist eine unzufriedene, nicht vertretene Gruppe | Protest |
| 3 | Zielmilieus stehen bei 0 zueinander | Brücke |
| 4 | die Partei selbst gewichtet Kerninteressen höher als die Achsen (aus ihrer Haltung zu den Kerninteressen, bei Neugründung aus dem Auslöser) | Klientel |
| 5 | sonst | Programm |

So wird Kadima nach Scharon zur Brückenpartei und Yesh Atid ohne Lapid zur Programmpartei.

Bei einer Fusion gewinnt nicht automatisch der Größere. Meist kommt sein Typ trotzdem heraus, weil er die meisten Wähler mitbringt. Eine Personenpartei entsteht durch Fusion nie, Chef der neuen Partei wird der Chef des größeren Partners.

| Fusion | Ergebnis | Warum |
| --- | --- | --- |
| großer Partner und kleiner Partner aus befreundeten Milieus | Typ des Größeren | seine Wähler dominieren, z. B. Kulanu geht 2019 im Likud auf und es bleibt eine Programmpartei |
| zwei Programmparteien aus Milieus mit Verhältnis 0 | Brücke | die neue Wählerschaft überbrückt, so wie es die Regel zur Brückenpartei vorsieht |
| Klientel und Programm, die Partei gewichtet Kerninteressen höher | Klientel | z. B. Shas mit einer Abspaltung wie Yachad |

Der Parteityp ist zum Start ein Wert in den Parteidaten und im Editor einstellbar. Ein Rest Zufall bleibt, damit der Computer nicht berechenbar wird. Die ganze Logik kommt in einen eigenen Code-Baustein, der den heutigen Zufallsblock im Wochenablauf ersetzt.

### Wahlkampf nach Regionen

Wahlkampf zielt auf Regionen und trifft dort alle Milieus so, wie sie in der Region leben. Nur das Internet zielt auf ein Milieu im ganzen Land. Es bleiben die 4 Werbearten aus dem Original, Radio und Fernsehen werden aber durch Internet und Großveranstaltung ersetzt, weil man Wahlwerbung in Radio und Fernsehen in Israel nicht kaufen kann. Preise stehen in Schekel und richten sich immer nach den Leuten im Ziel, regional nach den Wahlberechtigten der Region wie im Original, beim Internet nach den Wahlberechtigten im Milieu. Sie steigen jedes Jahresende mit der Inflation. Werben kann man nur in der Frist vom Stichtag 14 Wochen vor jeder Wahl bis zur Wahl (siehe Ablauf vor jeder Wahl). Die Listen stehen dann schon fest, weil das Ereignis Listen 2 Wochen vorher liegt. Das Geld der übrigen Zeit geht in Gebäude, Umfragen und Schulden.

| Werbeart | Ziel | Preis je Woche (S) | Besonderheit | Stärke je Woche (S) |
| --- | --- | --- | --- | --- |
| Flyer | eine Region oder das ganze Land | 15.000 Schekel landesweit | am schwächsten | 1 |
| Plakate | eine Region oder das ganze Land | 70.000 Schekel landesweit | bringt etwas, aber keine Wunder | 4 |
| Internet | ein Milieu im ganzen Land oder alle Milieus auf einmal | 2,8 Millionen Schekel mal Anteil des Milieus an den Wahlberechtigten, von etwa 35.000 bei den Drusen bis 740.000 bei den Traditionellen | wirkt mal Multiplikator des Milieus | 15 |
| Großveranstaltung | eine Region oder alle Regionen auf einmal | 1,4 Millionen Schekel in einer Region mittlerer Größe (ein Siebzehntel der Wahlberechtigten) | stark, wirkt vor allem bei denen, die die Partei schon mögen, und hängt an der Zugkraft von Chef oder Kandidat (siehe Zugkraft bei Großveranstaltungen) | 40 |

Alle 4 Arten wirken auf dieselben zwei Wege, Zuspruch und Mobilisierung (siehe Tabelle unten), und unterscheiden sich nur in Preis, Ziel und Stärke. Werbung bringt nur dort Stimmen, wo die Partei zu den Wählern passt. Eine Splitterpartei, die mehr Plakate hängt als die großen Parteien, bleibt deshalb trotzdem bei 0,1 %. Jede Art lässt sich für ein Gebiet oder für alle auf einmal buchen, gesamt zum Preis aller Gebiete, damit ein landesweiter Wahlkampf nicht Gebiet für Gebiet angeklickt werden muss. Flyer, Plakate und Internet laufen mit Dauer jede Woche. Großveranstaltungen sind Termine, gebucht werden Gebiet, Zeitraum und Anzahl je Region, voreingestellt 1, und das Spiel verteilt die Termine gleichmäßig über den Zeitraum. Landesweit über 12 Wochen ist also eine Tour mit 17 Veranstaltungen, jede Region einmal, eine Schlusskundgebung bucht man lokal dazu. Dieselbe Art darf im selben Gebiet mehrfach laufen, jede weitere Aktion in derselben Woche bringt aber die Hälfte der vorigen (S), landesweit und lokal zugleich zählen also doppelt. Mehr als das Doppelte einer einzelnen Aktion geht nie, mit Flyern und Plakaten kommt man so höchstens auf 10 je Gebiet und Woche. Die billigen Arten bringen je Schekel am meisten, wer mehr will, muss zu Internet und Großveranstaltungen greifen. Das Internet bezahlt man nur für das Zielmilieu, es lohnt sich deshalb gerade für Parteien mit wenigen Zielmilieus früh. Großveranstaltungen lohnen sich vor allem dort, wo das eigene Milieu dicht lebt. Den Fehler des Originals, bei dem 52 Wochen landesweite Fernsehwerbung überall die absolute Mehrheit bringen, schließen die Frist, die Halbierung je weiterer Aktion in derselben Woche und der Abbau des Wahlkampfwerts. Eine eigene Abnutzung gibt es nicht, sie würde nur dazu verleiten, früh zu werben, dann zu pausieren und zum Schluss neu anzufangen. Die kostenlosen Wahlsendungen im Fernsehen bekommen alle Listen, sie sind deshalb keine Werbeart.

| Teil | Regel |
| --- | --- |
| Wahlkampfwert | je Partei, Region und Milieu ein Wert, bei einer gemeinsamen Liste je Liste (siehe Wahlkampf gemeinsamer Listen). Jede Woche kommt die Stärke jeder laufenden Aktion dazu, mal Agentur, beim Internet mal Multiplikator des Milieus. Der Wert halbiert sich jede Woche (S), denn Werbung wirkt stark, aber nur kurz (Gerber und andere 2011). Ein Zehntel jeder Woche bleibt aber bis zur Wahl und verfällt erst danach (S), weil ein kleiner Teil der Wirkung hält (Hill und andere 2013). So lohnt sich auch frühe Werbung etwas, und wer viel Geld hat, wirbt früher |
| Zuspruch | Zuspruchsstärke mal W durch (W plus Halbwert) geht als Bonus in den Nutzen der Partei bei den Wählern im Ziel, W ist der Wahlkampfwert der Partei im Feld, vor Ort und Internet zusammen. So zählen die ersten Schekel am meisten, weil man damit überhaupt sichtbar wird, jeder weitere bringt weniger. Bei W gleich Halbwert wirkt die Hälfte der vollen Wirkung, beim Dreifachen drei Viertel. Er hängt nicht am Kandidaten, Werbung kostet also nie Stimmen. Wo die Partei jenseits der Schmerzgrenze liegt, wirkt er nicht, wo sie schon Chancen hat, am meisten |
| Mobilisierung | die Beteiligung der eigenen Anhänger im Ziel steigt um Mobilisierungsstärke mal Wahlkampfwert, bei Flyern, Plakaten und Großveranstaltungen mal Netzwerkstärke des Milieus durch 50, beim Internet nicht, weil man Gemeinschaftsstrukturen vor Ort erreicht und nicht online, gerechnet als Anteil des Abstands zur Obergrenze wie bei der Empörung. Die neue Beteiligung ist Beteiligung plus (Obergrenze minus Beteiligung) mal das Kleinere aus 1 und Mobilisierungsstärke mal (Wahlkampfwert vor Ort mal Netzwerkstärke durch 50 plus Wahlkampfwert aus dem Internet). Den Teil aus dem Internet führt das Spiel dafür getrennt mit. Die Beteiligung gilt wie in der Tabelle für die Großstädte, die Obergrenze ist 95 in den Großstädten und 86,4 außerhalb, der Faktor 1,1 außerhalb kommt danach (siehe Wahlbeteiligung und Mobilisierung) |
| Eichung | Zuspruchsstärke 0,3 mit Halbwert 50 und Mobilisierungsstärke 0,00095 (S, Rechentest 8b). Ziel für den Zuspruch ist, dass eine große Partei, die nicht wirbt, während alle anderen werben, etwa ein Viertel ihrer Sitze verliert und eine kleine knapp über der Hürde darunter fällt. In Israel wechseln viele Wähler spät zwischen Parteien, die ihnen ohnehin nahestehen. 2015 entschieden 15 % auf dem Weg ins Wahllokal und 13 % in den letzten Tagen, in den USA 2012 nur 9 % so spät (JTA). Der Likud stieg 2015 von etwa 21 Sitzen in den letzten Umfragen auf 30, vor allem auf Kosten von Jüdischem Heim und Yisrael Beiteinu, und 2026 von 22 auf 27, während sein Block bei 53 blieb (Middle East Forum). Kalla und Broockman fanden 2018 in 49 Feldexperimenten kaum Überzeugungswirkung, gemessen haben sie aber zusätzliche Kontakte in US-Wahlen mit zwei Lagern, nicht das Fehlen einer Partei und nicht Wechsel zwischen Nachbarparteien. Im Rechentest 8b hat der Likud ohne eigenen Wahlkampf 22 statt 30 Sitze, die Zionistische Union verliert 19 %, Shas 31 %, Meretz fällt unter die Hürde, und 20 % mehr Geld bringen dem Likud nur 0,24 Sitze, aufschaukeln kann sich also nichts. Mit 0,4 hätte der Likud 30 % verloren und Shas 38 %. Ziel für die Mobilisierung ist, dass die Beteiligung der eigenen Anhänger in einem Milieu mit Netzwerkstärke 50 um 3 Punkte steigt, bei der Zionistischen Union im säkularen Zentrum sind es 3,0. Die 0,0015 aus Rechentest Wahlkampf v1 waren zu hoch, weil die Grundwerte jetzt niedriger liegen und mehr Abstand zur Obergrenze bleibt. Wahlkampf und Politiker zusammen heben die Beteiligung der Likud-Anhänger um 2,4 Punkte im säkularen Zentrum bis 7,9 in der säkularen Peripherie, am meisten, wo viele noch zu Hause bleiben. Am höchsten sind 11,3 Punkte bei den drusischen Wählern des Likud, weil Drusen wenig wählen und stark vernetzt sind. Vorbild sind etwa 1 Punkt je Hausbesuch in über 200 Feldexperimenten (Green, McGrath und Aronow 2013) und 7 bis 8 Punkte durch den ganzen Wahlkampf 2012 in den umkämpftesten Bundesstaaten der USA (Enos und Fowler 2018). Wirbt jede Partei voll, gleichen sich die Kampagnen nur zum Teil aus. Ganz ohne Wahlkampf läge die Beteiligung bei 68,0 statt 71,35 %, der Likud hätte 2,1 Sitze weniger, und Yachad käme mit 4 Sitzen über die Hürde, weil der Wahlkampf des Likud vor allem rechte Wähler holt (Rechentest 8b). Die Startwahl ist deshalb mit dem Wahlkampf aller Computerparteien geeicht (siehe Ausgangswert) |

#### Zugkraft bei Großveranstaltungen

Zu einer Großveranstaltung kommen die Leute wegen der Person, die dort auftritt. Ihre Stärke wird deshalb mit der Zugkraft malgenommen, beim Zuspruch, bei der Mobilisierung und später bei den neuen Mitgliedern. Bei Flyern, Plakaten und Internet zählt keine Person. Eine Großveranstaltung mit einem schwachen Zugpferd bringt wenig, aber nie Stimmen weg.

| Teil | Regel |
| --- | --- |
| Zugkraft im Milieu | Bekanntheit / 100 × Ansehen / 50 × Milieufaktor, in seiner Heimatregion noch × 1,2 (S) |
| Milieufaktor | im eigenen Milieu 1,5, sonst 1 + 0,15 × Verhältnis seines Milieus zu diesem Milieu, also 0,7 bis 1,3 (S). Beim Volkstribun wirkt der Abstand zu 1 anderthalbfach wie bei den Milieu-Verhältnissen, also 1,75 im eigenen Milieu und 0,55 bis 1,45 sonst |
| wer zieht | alle Politiker der Partei, bei einer gemeinsamen Liste die aller Parteien der Liste, kommunal dazu der Bürgermeisterkandidat. Je Region und Milieu werden sie nach ihrer Zugkraft sortiert, der stärkste zählt voll, jeder weitere halb so viel wie der vorige (S). Vier gleich starke ziehen so knapp doppelt so viel wie einer, zehn kaum mehr als vier, mehr als das Doppelte des stärksten geht nie. Meist ist der Chef der stärkste |
| Bekanntheit | jede Großveranstaltung zählt für den Chef beim Wachsen der Bekanntheit wie zwei zusätzliche Wochen, bis zur Grenze seines Postens (S, siehe Bekanntheit und Beliebtheit). So haben Großveranstaltungen auch für Parteien mit unbekanntem Chef einen Wert, und wegen der Grenzen lässt sich Bekanntheit nicht unbegrenzt kaufen. Der Kandidat vor Ort, der mit auftritt, bekommt nur wenig ab, eine halbe Woche mal Zugkraft der Veranstaltung, höchstens eine halbe Woche (S), weil sich die Leute vor allem an den erinnern, wegen dem sie gekommen sind |
| Eichung | wie steil die Zugkraft wirkt, kommt aus dem Rechentest. Vorbild sind Fälle, in denen dieselbe Person ein paar Jahre später nur noch einen Bruchteil der Leute anzieht |

Beispiele (S) sind Kahlon bei den Traditionellen mit 1,5 und in der säkularen Peripherie mit 1,3, Lieberman bei den Russischsprachigen mit 1,5 und im säkularen Zentrum mit 1,0 und Odeh bei den arabischen Bürgern mit 1,5 und in jüdischen Milieus mit 0,7 bis 0,85. Wer den Chef nicht ausstehen kann, kommt im Modell nicht, weil die Veranstaltung nur bei Wählern wirkt, für die die Partei in Frage kommt. Ablehnung läuft also über den Abstand auf den Achsen und nicht über die Zugkraft.

Beim Internet hat jedes Milieu einen Multiplikator, der zeigt, wie gut es dort erreichbar ist. Der Preis richtet sich nach der Zahl der Wahlberechtigten im Milieu und nicht danach, wie gut man sie erreicht. Ultraorthodoxe übers Internet zu umwerben bleibt also teuer für das, was es bringt. Abgeleitet ist der Multiplikator aus der Reichweite von Fernsehen und Internet (Reichweite durch 75, gerundet). Ultraorthodoxe erreicht man online kaum, über Plakate in ihren Orten dafür gut, wie mit den Wandplakaten in Bnei Brak.

| Milieu | Multiplikator Internet (S) | erreichbar vor allem über |
| --- | --- | --- |
| Säkulares Zentrum | 1,2 | Zeitungen, soziale Netzwerke, Vereine |
| Säkulare Peripherie | 1,1 | lokale Medien, Vereine |
| Traditionelle | 1,1 | Synagogen, Radio |
| Nationalreligiöse | 0,9 | Gemeinden, religiöse Zeitungen und Radio, Jeschiwot |
| Ultraorthodoxe | 0,3 | Haredi-Zeitungen, Rabbiner, Synagogen, Wandplakate |
| Russischsprachige | 0,8 | russischsprachiges Fernsehen und Zeitungen |
| Arabische Bürger | 0,7 | arabischsprachige Medien, Familienverbände, Moscheen und Kirchen |
| Drusen | 0,9 | Familienverbände, geistliche Führung |

#### Kampagnenagentur

Die Kampagnenagentur verstärkt alle Werbung mit einem eigenen Multiplikator, ohne Agentur wirkt Werbung etwas schwächer. Sie ersetzt die Werbeagentur aus dem Original. Gebucht wird sie je Wahl einmal, ab dem Stichtag, und sie läuft dann durchgehend bis zur Wahl. Aufrüsten, Abstufen oder Kündigen gibt es nicht, wer mehr will, bucht bei der nächsten Wahl eine bessere. Bei der Buchung wird die ganze Summe bis zur Wahl auf die Ausgabengrenze dieser Wahl vorgemerkt. Bei der Knessetwahl gelten die Preise der Tabelle. Kommunal zahlt man anteilig wie bei den Werbearten, also Knessetpreis mal Anteil der Wahlberechtigten der Gemeinden, in denen die Partei in diesem Bezirk antritt, an allen Wahlberechtigten, und die Schwellen „lohnt sich ab“ sinken im selben Verhältnis. Bei mehreren Gemeinden wird die Summe nach ihren Wahlberechtigten auf ihre Grenzen geteilt. Jede Buchung zählt nur auf ihre eigene Wahl. In einem Feld, in dem zwei Wahlen zugleich laufen, wirkt die stärkere der beiden Agenturen, sie addieren sich nicht. Die Spalte „lohnt sich ab“ gilt für das durchschnittliche Werbegeld je Woche dieser Wahl. Mit dem Propaganda Center wirkt die Agentur zusammen (siehe Gebäude). Weil kommunale Grenzen je Wahlberechtigtem höher liegen als bei der Knesset, nimmt eine Partei, die vor Ort viel ausgibt, auch dort eine hohe Stufe, wer wenig ausgibt, eine kleine.

| Stufe | Multiplikator | Kosten je Woche bei der Knessetwahl (S) | lohnt sich ab Werbung je Woche |
| --- | --- | --- | --- |
| keine | 0,9 | 0 |  |
| klein | 1,0 | 15.000 Schekel | 150.000 Schekel |
| mittel | 1,1 | 45.000 Schekel | 300.000 Schekel |
| groß | 1,2 | 135.000 Schekel | 900.000 Schekel |
| gigantisch | 1,35 | 405.000 Schekel | 1,8 Millionen Schekel |

Jede Stufe kostet das Dreifache der vorigen und bringt nur wenig mehr. Gigantisch ist anderthalbmal so gut wie groß, gemessen am Aufschlag gegenüber keiner Agentur (0,45 statt 0,3), kostet aber das Dreifache. Lohnt sich ab heißt, dass der Gewinn gegenüber der Stufe darunter die Mehrkosten deckt.

#### Wahlkampf gemeinsamer Listen

Eine gemeinsame Liste wirbt mit einer einzigen Kampagne. In Israel zählt sie beim Geld wie eine Partei, mit einer Ausgabengrenze und einem Stimmzettel, gewählt wird die Liste.

| Teil | Regel |
| --- | --- |
| Wahlkampfwert | je Liste, Region und Milieu statt je Partei. Der Zuspruch geht als Bonus in den Nutzen aller Parteien der Liste, die Mobilisierung gilt für alle Anhänger der Liste |
| Planung | ist ein Spieler auf der Liste, plant er den Wahlkampf der ganzen Liste, auch als kleiner Partner, weil er spielt und nicht zuschaut. Sind es mehrere, plant der mit der größeren Partei. Sonst plant die Partei an der Spitze, mit den Zielmilieus aller Partner (siehe Wie der Computer plant) |
| Kosten | jede Buchung zahlen die Partner nach ihrem Anteil an den sicheren Plätzen der Liste (siehe Listenschlüssel). Reicht das Geld eines Partners nicht, nimmt er Kredit nach den normalen Regeln (siehe Finanzfenster), den Rest zahlt, wer plant (S) |
| Agentur | eine je Liste, gebucht von dem, der plant, nach der Schwelle „lohnt sich ab“ mit dem Werbegeld der ganzen Liste |
| Grenze, Center, Überlast, Zugkraft | wie schon geregelt, eine Ausgabengrenze aus den Sitzen aller Fraktionen, das beste Propaganda Center der Partner, die Überlast aus allen Partnern zusammen, bei der Zugkraft alle Politiker aller Partner in einer Reihe, der stärkste voll, jeder weitere halb so viel wie der vorige, nie mehr als das Doppelte des stärksten (siehe wer zieht). Dasselbe gilt für die Mobilisierung durch Politiker, alle Politiker der Liste wirken für alle Anhänger der Liste (Entscheidung vom 3. Dezember 2026) |
| Wahlkampfgeld | nach der Wahl nach den Sitzen, die jede Partei auf der Liste bekommt |
| Stimmteilungsabkommen | keine gemeinsame Kampagne, das sind zwei Listen mit zwei Wahlkämpfen |

## Parteienfinanzierung

Parteien finanzieren sich wie in Israel fast nur über Staatsgeld pro Sitz, Spenden sind winzig und streng geprüft. Die Einnahmegebäude des Originals (Kiosk, Karussell, Achterbahn, Schwimmbad, Miethäuser) fallen weg.

| Regel in Israel | Umsetzung im Mod |
| --- | --- |
| Wahlkampfgeld nach der Wahl, bei bestehenden Fraktionen die Sitze in alter und neuer Knesset geteilt durch zwei plus eine Einheit, bei neuen Parteien und Abspaltungen eine Einheit je Sitz plus eine. Laufend 6 % einer Einheit pro Sitz und Monat plus 6 % ([IDEA](https://idea.int/node/124334)) | genauso, Monatsgeld pro Sitz, auch für Stadträte. Mit dem Mittel aus alten und neuen Sitzen behält eine abgestürzte Partei etwa die Hälfte ihres alten Geldes |
| Vorschuss vor der Wahl von 70 % einer Einheit je bisherigem Abgeordneten ([IDI](https://en.idi.org.il/articles/45951)) | am Stichtag, nach der Wahl mit dem Wahlkampfgeld verrechnet. Lag der Vorschuss höher als der Anspruch, zahlt die Partei die Differenz zurück. Neue Parteien und Abspaltungen bekommen keinen Vorschuss und nehmen Kredit vom Staat (siehe Finanzfenster). Scheitern sie an der Hürde, bleiben Schulden, das macht gemeinsame Listen auch finanziell logisch |
| Mehr als 1 % ohne Sitz bringt eine Einheit ([Jewish Virtual Library](https://www.jewishvirtuallibrary.org/israel-party-financing-law-1973)) | Trostgeld für knapp Gescheiterte |
| Spenden höchstens 1.000 Schekel pro Haushalt und Jahr, im Wahljahr 2.300 ([Jerusalem Post](https://www.jpost.com/israel-elections/state-funding-of-israeli-elections-is-highest-in-western-world-662292)) | keine laufende Einnahme, weil Spenden 2002 nur 0 bis 2 % der Einnahmen brachten (Forschungsdienst der Knesset). Großspenden, heute die Spendenversprechen an Ministerien, kommen als Ereignis (siehe Skandale unter Originalspiel und Politiker), die Partei kann annehmen und riskiert einen Skandal. Einnahmen sind damit Staatsgeld, Beiträge und Zinsen auf die Rücklage |
| Wahlkampfausgaben gestaffelt nach Größe, bis 5 Sitze am Stichtag und neue Listen 10 Finanzierungseinheiten, 6 bis 10 Sitze 2 je Sitz, ab 11 Sitzen 20 plus 1,5 je weiteren Sitz, höchstens 70 ([IDEA](https://www.idea.int/node/124341)) | dieselbe Staffel als Ausgabengrenze, 2015 also etwa 33,5 Einheiten für Yesh Atid (19 Sitze), 12 für Meretz (6 Sitze) und 10 für Kulanu als neue Liste, nur im Wahlkampf. Wahlkampf gibt es nur in der Frist vom Stichtag 14 Wochen vor jeder Wahl bis zur Wahl, vor einer Stichwahl zusätzlich vom ersten Wahlgang bis zur Stichwahl (siehe Bürgermeisterwahl und Ablauf vor jeder Wahl). Außerhalb der Frist gibt es weder Werbung noch Agentur (siehe Wahlkampf nach Regionen). Bei einer gemeinsamen Liste zählen die Sitze aller beteiligten Fraktionen am Stichtag zusammen. Jede Wahl hat ihre eigene Grenze. Kommunal gilt dieselbe Staffel in kommunalen Einheiten, die Sitze im bisherigen Rat werden dazu in Knessetsitze umgerechnet (Sitze × 120 / Größe des Rats), neue Listen bekommen 10 Einheiten. Eine Liste mit 5 von 31 Sitzen in Jerusalem kommt mit den Zahlen von 2018 so auf 34 Einheiten, etwa 10 Millionen Schekel, bei etwa 5,9 Millionen Schekel Staatsgeld. Laufen zwei Wahlkämpfe gleichzeitig, zählen landesweite Aktionen, Internet und Aktionen in Regionen ohne Kommunalwahl auf die Knesset. In der Region mit beiden Wahlen zählt eine Aktion zu 2/3 auf die Kommunalgrenze und zu 1/3 auf die Knessetgrenze (S), wenn die Partei dort bei beiden antritt, sonst voll auf die Wahl, bei der sie antritt. Geteilt werden nur die Kosten, die Wirkung zählt für beide Wahlen voll, weil es dieselben Wähler sind. Israel braucht dafür keine Regel, weil es kommunal an einem Tag wählt. Im Mod überschneiden sich durch die Staffelung etwa zwei von drei Knessetwahlkämpfen mit einem Kommunalwahlkampf, immer in einem Bezirk |
| Laufende Ausgaben einer Fraktion dürfen die laufende Finanzierung im Jahr um höchstens drei Fünftel übersteigen (Gesetz über die Parteienfinanzierung §7(d)), der Staatskontrolleur prüft jedes Jahr | Grenze für laufende Ausgaben je Kalenderjahr, 1,6 mal das Monatsgeld des Jahres aus Knesset und Stadträten. Laufende Ausgaben sind Bau und Unterhalt der Gebäude, Zinsen und Raten zählen nicht (S). Vor jedem Bau und jedem Aufrüsten rechnet das Spiel die laufenden Ausgaben bisher im Jahr plus Baupreis plus Unterhalt nach dem Bau für die restlichen Wochen des Jahres und vergleicht mit 1,6 mal dem Monatsgeld bisher im Jahr plus dem jetzigen Monatsgeld mal den restlichen Monaten. Liegt das darüber, ist der Bau gesperrt. Parteien ohne Monatsgeld haben diese Grenze nicht, sie bremst nur ihr Konto. Liegt der Unterhalt nach einem Sitzverlust schon darüber, sind nur neue Bauten gesperrt, der Computer stuft dann ab (siehe Gebäude). Die Startausstattung 2015 nutzt 31 bis 61 % der Grenze, am meisten das Jüdische Heim. Sie greift also vor allem nach Sitzverlusten, das Jüdische Heim müsste mit 3 statt 6 Sitzen abstufen |
| Prüfung durch den Staatskontrolleur, der bis zu 15 % der Staatsfinanzierung streichen kann ([Staatskontrolle](https://www.mevaker.gov.il/En/mimun/Pages/default.aspx)) | Verstöße gegen die beiden Grenzen gibt es im Spiel nicht, weil es jede Buchung sperrt, die darüber ginge. Bei der Ausgabengrenze zählen gebuchte Werbung und die reservierte Agentur, in einer Region mit zwei Wahlen nach den Anteilen 2/3 und 1/3, gesperrt ist, sobald eine der beiden Grenzen überschritten würde. Der Staatskontrolleur mit der Kürzung bis 15 % kommt mit den Großspenden als Ereignis in Schritt 9 |
| Kommunalwahlen haben ein eigenes Finanzierungsgesetz ([IDI](https://en.idi.org.il/articles/3255)). Die Gemeinde bekommt eine Recheneinheit je Wahlberechtigtem (2018 57 Schekel), pro Sitz geteilt durch die Größe des Rats, Jerusalem also 2018 etwa 1,17 Millionen Schekel je Sitz ([IDI 2018](https://www.idi.org.il/articles/24638)) | genauso, etwa 56 Schekel je Wahlberechtigtem zum Start (S), steigt mit der Inflation. Die kommunale Einheit ist das Geld der ganzen Gemeinde geteilt durch 120, so gilt kommunal dieselbe Staffel wie für die Knesset |

- Gebäude mit Nutzen bleiben als laufende Kosten, also Parteizentrale, Anwerbebüro und Propaganda Center (siehe Gebäude). Parteizeitung, Spionagebüro und Spione fallen weg. Die Werbeagentur wird zur Kampagnenagentur (siehe Wahlkampf nach Regionen).
- Mitgliedsbeiträge bleiben (siehe Mitglieder), die Bank des Originals wird zum Finanzfenster (siehe Finanzfenster).
- Die Bedeutungsstufe des Originals fällt weg. Was sie dort regelte, steht im Mod an anderer Stelle. Kredit läuft über das Finanzfenster, einen Dispo gibt es nicht, der Beitrag ist ein fester Betrag ohne Regler (siehe Mitglieder), die Untergrenze der Mitglieder sind die Politiker der Partei, und die Sperre beim Anwerben ist gestrichen. Auch die Website des Originals mit ihrem Wählerverlust je fehlender Stufe fällt weg, den Auftritt im Netz deckt die Werbeart Internet ab.
- Die Regeln gelten für alle Parteien gleich, auch für die Computerparteien.
- Die Finanzierungseinheit ist im Spiel ein fester Wert, 1,37 Millionen Schekel beim Start 2015, und passt sich jedes Jahresende der Inflation aus den Zustandsdaten an. In echt legt sie ein öffentlicher Ausschuss fest und bindet sie an die Lebenshaltungskosten, 2013 lag sie bei etwa 1,34 und 2019 bei 1,39 Millionen Schekel (IDI, Times of Israel). Gerechnet wird in Schekel. Die Einheit ist nur das Maß für Staatsgeld und Ausgabengrenze, beim Start also 1,37 Millionen Schekel je Einheit, für die Ausgabengrenze je nach Größe 13,7 bis 96 Millionen Schekel. Preise für Werbung und Gebäude stehen in Schekel und steigen jedes Jahresende mit derselben Inflation.

### Mitglieder

Mitglieder zahlen Beiträge, mehr tun sie wie im Original nicht. In Israel kamen 2002 0 bis 2 % der Einnahmen der Parteien aus Spenden und 0 bis 18 % aus Mitgliedsbeiträgen (Forschungsdienst der Knesset), wichtig werden die Beiträge vor allem für Parteien mit wenigen Sitzen. Mitglieder im großen Stil haben in Israel die Parteien mit Vorwahlen, weil man eintritt, um mitzustimmen. Vorwahlen gibt es im Spiel nicht, sie stecken nur in den Startwerten.

| Teil | Regel |
| --- | --- |
| Zahl | nur zahlende Mitglieder, je Partei getrennt nach Milieu und Anteil (pragmatisch, prinzipientreu, kompromisslos, Boykotteure nie), also bis zu 24 Werte. Gerechnet wird mit Nachkommastellen, angezeigt die gerundete Summe. Die Zusammensetzung ändert sich nur über Eintritte und Austritte. Verschiebt sich ein Milieu zwischen den Anteilen, bleiben die Mitglieder, wo sie sind, weil eine Verschiebung in der Gruppe nichts über den Einzelnen sagt. Über das Programm stimmen Mitglieder nicht ab, weil es im Spiel keine Vorwahlen gibt. Aus den Mitgliedern kommen aber die Gruppen für Flügel, Liste und Herausforderung (siehe Flügel und Listenaufstellung), der Parteityp beim Neubestimmen und der Druck auf die Zielmilieus (siehe Parteitypen, Zeile Wachsen). Weil neue Mitglieder nach den aktuellen Anhängern eintreten, liegen beide normalerweise nahe beieinander. Nach einem Wechsel der Wählerschaft tickt die Partei aber noch eine Weile wie ihre alte Basis. Eine Gründung startet mit ihren Politikern als Mitgliedern, jeder in seinem Milieu und Anteil, bei einer Fusion werden die Teile addiert, bei einer Auflösung sind die Mitglieder weg |
| Zugang durch Werbung | je Woche, Feld (Region mal Milieu) und Anteil treten 0,000005 × Faktor × Zuwachs × Stimmung × Anhänger × Gewicht × Lücke ein (S). Zuwachs ist, was die Aktion in dieser Woche zum Wahlkampfwert des Felds beiträgt, also schon mit Halbierung, Agentur, Multiplikator des Internets und Zugkraft. Die Faktoren sind Plakate 0, Flyer 1, Internet 3 und Großveranstaltung 10. Stimmung ist 1 + Empörung des Milieus / 50, bei voller Empörung also das Dreifache. Anhänger sind die Wahlabsicht der Partei in diesem Anteil im Feld. Gewicht ist pragmatisch 0,7, prinzipientreu 1 und kompromisslos 1,5, weil Aktive ideologischer sind als Wähler (May 1973). Lücke ist 1 − Mitglieder / Obergrenze, nie unter 0 |
| Zugang sonst | das Anwerbebüro bringt je Woche klein 0,625, mittel 1,25 und groß 2,5 Mitglieder je 100.000 Anhänger der Partei (S), verteilt wie die Anhänger auf Milieus und Anteile, mal Gewicht und Lücke. Stufen und Kosten siehe Gebäude. Dazu kommen Eintritte nach Wahlen (Zeile Wahl) |
| Abgang und Grenzen | natürlicher Abgang durch Tod und nachlassendes Interesse von 0,1 % je Woche, 5 % im Jahr (S). Das ist die Mitte zwischen den Grünen 2019 im Aufschwung mit gut 3 % und der SPD 2019 in der Krise mit gut 7 %, was in einer Krise dazukommt, liefert die Enttäuschung. Dazu schwankt die Zahl wie im Original, jede Woche mal 1 + Zufall mit Streuung 0,5 %, und in je einem Viertel der Wochen +1 oder −1. Beides gilt für alle Teile gleich. Obergrenze sind 15 % der Wahlabsicht der Partei im ganzen Land (S), bei Überlast der Parteizentrale nur Faktor der Überlast mal 15 % (siehe Gebäude). Über der Obergrenze treten je Woche 2 % des Überhangs aus (S), für alle Teile gleich. Untergrenze ist die Zahl der Politiker der Partei, jeder in seinem Milieu und Anteil. Im Rechentest über 20 Jahre bleiben Parteien ohne Vorwahlen allein über die Knessetwahlkämpfe bei 1,4 bis 3,5 % ihrer Wähler, mit großem Anwerbebüro bei 2,4 bis 3,9 %, wie Ende 2021 in Deutschland die Grünen mit knapp 2 %, die SPD mit gut 3 % und die CDU mit gut 4 %. Parteien mit Vorwahlen sinken langsam, der Likud von gut 10 % auf etwa 6 % in 20 Jahren, weil es im Spiel keine Vorwahlen gibt. Zum Start liegt er so hoch wegen der Vorwahlen und der Machtmakler, die ganze Gruppen eintragen |
| Enttäuschung | Auslöser ist jede eigene Entscheidung, also Abstimmung, Zugeständnis in einer Verhandlung oder neue Haltung wie beim Groll. Das Spiel zählt die Anhänger der Partei je Milieu und Anteil vor und nach der Entscheidung, sonst bleibt alles gleich. Jeder Teil der Mitglieder verliert denselben Anteil wie seine Anhänger, steigen sie, passiert nichts. Pragmatische gehen so seltener, weil sie Haltung schwächer zählen, Kompromisslose am ehesten. Eine Klientelpartei, die ein Kerninteresse aufgibt, verliert fast alle, weil ein Kerninteresse auch für Pragmatische sehr hoch zählt. Schlechte Ergebnisse sind kein Auslöser, Erfolglosigkeit deckt die Zeile Wahl ab. Bei der SPD kostete die Agenda 2010 nur ein paar Prozent, 2002 verlor sie 3,3 % ihrer Mitglieder, 2003 dann 6,2 % (Niedermayer) |
| Abspaltung | die Gruppen des Flügels nehmen die Mitglieder ihrer Milieus und Anteile ganz mit (siehe Abspaltung), das ist die Startzahl der neuen Partei. Bei Fusion und Anschluss zählen die Mitglieder beider Parteien je Milieu und Anteil zusammen, eine aufgelöste Partei hat keine Mitglieder mehr. Neugründungen im laufenden Spiel starten mit 100 Gründern, so viele braucht die Eintragung, verteilt nach Milieu und Anteil des Chefs |
| Wahl | wer Sitze verliert, aber in der Knesset bleibt, bekommt Eintritte, und zwar verlorene Sitze × Stimmen je Sitz bei dieser Wahl × 0,002 (S), verteilt wie die Anhänger auf Milieus und Anteile, mal Gewicht. Vorbild ist die SPD, bei der nach der Wahl 2017 in wenigen Tagen 3.000 Menschen eintraten, bei rund 1,7 Millionen verlorenen Stimmen. Wer knapp scheitert, mit mindestens zwei Dritteln der Hürde, bekommt Eintritte, als hätte er die 4 Sitze verloren, die ihm bis zur Hürde fehlten. Zwischen einem und zwei Dritteln der Hürde passiert nichts, unter einem Drittel tritt aus jedem Teil ein Viertel aus (S). Eine Niederlage wirkt also eher als Weckruf |
| Beiträge | ein fester Beitrag für alle Parteien, 64 Schekel im Jahr wie beim Likud 2017 (S), die Awoda nahm 2013 75 Schekel. Eingezogen wird jede Woche Mitglieder × Beitrag / 52, der Beitrag steigt jedes Jahresende mit der Inflation. Einen Regler gibt es nicht, weil mit der Formel des Originals genau der ideale Beitrag am meisten bringt und der Regler damit nur eine richtige Stellung hätte. Weniger Mitglieder bei hohem Beitrag gibt es deshalb auch nicht. Mit den Startwerten bringen die Beiträge 2015 beim Likud gut 17 % der Einnahmen, bei der Awoda knapp 14 %, bei Meretz knapp 15 %, beim Jüdischen Heim knapp 19 % und bei allen anderen etwa 2 %, nah an den 0 bis 18 % von 2002. |
| Startwerte 2015 | Likud 100.000, so viele durften im Dezember 2014 bei der Vorwahl abstimmen (Arutz Sheva), eingetragen waren gut 120.000, von denen ein Teil nicht zahlte (Walla 2017). Awoda 49.000, so viele durften im Januar 2015 abstimmen (Times of Israel). Jüdisches Heim 25.000 (S), weil die 77.000 von Ende 2014 aus einer einmaligen Kampagne im Netz vor der Vorwahl kamen (Times of Israel) und die nächste Kampagne 2019 nur 28.000 brachte (Arutz Sheva). Meretz 16.000 (Jerusalem Post 2015). Alle anderen bekommen 1 % ihrer Stimmen 2015 (S), in gemeinsamen Listen nach Sitzen geteilt, also Yesh Atid 3.720, Kulanu 3.150, Shas 2.420, Yisrael Beiteinu 2.150, UTJ 2.100, Hadash 1.720, Hatnua 1.640, Otzma 1.250, Ra'am 1.030, Balad 1.030, Tkuma 710 und Ta'al 690. Zehut hat 2015 keine Stimmen und startet mit 500 Mitgliedern, so viele trugen sich 2015 als Gründer ein und gaben Geld für die Eintragung (Arutz Sheva). Bei seiner ersten Kandidatenwahl waren es 2.600 (Jerusalem Post). Verteilt sind die 500 nach Milieu und Anteil seines Chefs, also nationalreligiös und kompromisslos, weil Zehut beim Start keine Anhänger aus einer Wahl hat. Jeder Startwert wird auf Milieus und Anteile verteilt wie die Anhänger der Partei 2015, mal Gewicht |

Ein neuer Chef bringt keine eigene Welle. Ein beliebter Chef wirkt über die Zugkraft seiner Großveranstaltungen. Wer eintritt, bleibt meist eine Weile, nach dem Schulz-Effekt 2017 wuchs die SPD im ganzen Jahr unterm Strich und schrumpfte erst 2018 wieder langsam.

### Gebäude

Gebäude sind feste Strukturen der Partei. Ihre Kosten sind laufende Ausgaben und zählen nicht zur Ausgabengrenze. So ist es auch in Israel, wo nur die besonderen Ausgaben für die Wahl zur Grenze zählen und festes Personal und Büros laufende Ausgaben bleiben (Gesetz über die Parteienfinanzierung, Staatskontrolleur). Parteizeitung, Spionagebüro und Spione des Originals fallen weg, die Einnahmegebäude ebenso (siehe Parteienfinanzierung). Die Parteizentrale ist der Apparat der Partei mit Personal, Büros und Ortsgruppen und damit ihr größter laufender Posten. 2012 gaben die Fraktionen etwa 100 von 146 Millionen Schekel laufender Einnahmen aus (Staatskontrolleur).

Parteizentrale

| Stufe | reicht bis Größe | Unterhalt je Woche (S) | Bau (S) | Bauzeit (S) | typisch |
| --- | --- | --- | --- | --- | --- |
| 1 | 50.000 | 1.000 | hat jede Partei |  | ohne Sitze |
| 2 | 150.000 | 46.000 | 0,3 Millionen | 8 Wochen | 2 bis 3 Sitze |
| 3 | 275.000 | 76.000 | 0,6 Millionen | 13 Wochen | 4 bis 7 Sitze |
| 4 | 500.000 | 129.000 | 1,2 Millionen | 26 Wochen | 8 bis 11 Sitze |
| 5 | 1 Million | 247.000 | 2,5 Millionen | 39 Wochen | 12 bis 22 Sitze |
| 6 | unbegrenzt | 430.000 | 5 Millionen | 52 Wochen | ab etwa 23 Sitzen |

| Teil | Regel |
| --- | --- |
| Größe | Anhänger + 3 × Mitglieder (S), weil Mitglieder enger betreut werden wollen. Mehr Gewicht geht nicht, ab etwa 5 kostet ein Mitglied im Apparat mehr als seine 64 Schekel Beitrag |
| Kosten | an der Schwelle kostet jede Stufe etwa 60 % der laufenden Einnahmen einer Partei dieser Größe. 2015 liegen damit alle Parteien bei 49 bis 80 % |
| Überlast | ist die Partei größer, als ihre Stufe reicht, wirken Zuspruch und Mobilisierung nach der Sättigung nur mal Wurzel aus Kapazität durch Größe. Leichte Überlast kostet wenig, grobe viel, der Likud mit Stufe 1 käme auf 0,17. Im Rechentest Wahlkampf v1, noch ohne Sättigung beim Zuspruch, brachte seine volle Kampagne damit 0,4 statt 2,3 Sitze, mit Stufe 4 und 0,55 noch 1,3. Im Rechentest 8b mit Sättigung bleibt so ein Viertel der Wirkung (24,1 statt 29,4 Sitze, ohne Wahlkampf 22,2). Wirkte der Faktor schon auf den Wahlkampfwert, blieben 55 %, weil ein großer Wahlkampf ohnehin fast ausgereizt ist. Dazu sinkt die Obergrenze der Mitglieder auf Faktor mal 15 % der Wahlabsicht, darüber treten je Woche 2 % des Überhangs aus (siehe Mitglieder). Eine eigene Austrittsrate gibt es nicht, sonst bluteten arme Parteien wie Otzma aus, ohne je herauszukommen. So trifft es Parteien mit vielen Mitgliedern und zu kleinem Apparat. Mit Anwerbebüro und natürlichem Abgang hätte der Likud nach 4 Jahren mit Stufe 3 etwa 73.000 statt 84.000 Mitglieder, mit Stufe 1 etwa 34.000. Otzma liegt mit 1.250 Mitgliedern weit unter seiner Grenze von 13.800 und verliert nichts |
| Abstufen | jederzeit, der alte Unterhalt läuft wegen der Verträge noch 26 Wochen weiter. So entstehen nach einem Absturz Schulden wie bei Kadima. Stufe 1 bleibt immer |
| Computer | nimmt die kleinste Stufe, die reicht. Kostet sie mehr als 80 % seiner laufenden Einnahmen, nimmt er die höchste, die darunter bleibt, und lebt mit der Überlast |

Anwerbebüro

| Stufe | Bau (S) | Unterhalt je Woche (S) | Bauzeit (S) | bringt je 100.000 Anhänger und Woche | lohnt sich ab |
| --- | --- | --- | --- | --- | --- |
| klein | 20.000 | 120 | 4 Wochen | 0,625 Mitglieder (siehe Mitglieder) | 150.000 Anhängern |
| mittel | 60.000 | 360 | 8 Wochen | 1,25 Mitglieder | 300.000 Anhängern |
| groß | 180.000 | 1.080 | 12 Wochen | 2,5 Mitglieder | 450.000 Anhängern |

„Lohnt sich ab“ heißt, dass sich die Stufe über die Beiträge in etwa 8 Jahren bezahlt macht (S).

Propaganda Center

| Stufe | Werbung | Bekanntheit | Erholung der Beliebtheit unter dem Ruhewert | Bau (S) | Unterhalt je Woche (S) | Bauzeit (S) | Computer baut ab |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | +0,2 | jede Woche zählt wie 1,25 Wochen | 7,5 % statt 5 % je 4 Wochen | 3 Millionen | 25.000 | 26 Wochen | 50 Millionen Werbegeld in 4 Jahren |
| 2 | +0,3 | wie 1,5 Wochen | 10 % | 8 Millionen | 60.000 | 39 Wochen | 100 Millionen |

| Teil | Regel |
| --- | --- |
| Werbung | der Aufschlag gilt gegenüber keiner Agentur (0,9). Zusammen mit einer Agentur zählt der größere Aufschlag voll und der kleinere halb, mit gigantischer Agentur also 1,45 mit Stufe 1 und 1,5 mit Stufe 2 statt 1,35. Es wirkt in jedem Wahlkampf, Knesset und kommunal |
| Politiker | wirkt für alle Politiker der Partei. Die Bekanntheit wird nur schneller erreicht, nicht höher, weil die Grenzen der Posten bleiben (Chancen siehe Bekanntheit und Beliebtheit). Die Beliebtheit steht für das Ansehen und wird nie über den Ruhewert gehoben, ein Ausschlag nach unten halbiert sich in etwa 36 oder 26 statt 54 Wochen |
| Kosten | beim Likud kostet Stufe 2 etwa 8 % seiner Einnahmen, bei der Awoda Stufe 1 etwa 6 %. Kleine Parteien bauen es nicht, ihre Politiker werden über Ämter und Großveranstaltungen bekannt |

Für alle Gebäude

| Teil | Regel |
| --- | --- |
| Anzeige | das Gebäudefenster zeigt die Größe aus den Anhängern der letzten eigenen Umfrage, also Wahlabsicht mal Wahlberechtigte, mit Datum und Messfehler, und den genauen Mitgliedern. Der Computer rechnet genauso mit seiner letzten Umfrage |
| Aufrüsten | kostet den Unterschied im Baupreis und die Bauzeit der neuen Stufe, die alte arbeitet bis dahin weiter |
| Abriss | jederzeit ohne Erlös. Bei Anwerbebüro und Propaganda Center endet der Unterhalt sofort, bei der Parteizentrale nach 26 Wochen |
| Preise | steigen jedes Jahresende mit der Inflation |
| Fusion und Anschluss | je Gebäude bleibt die beste Stufe, die anderen fallen ohne Erlös weg. Abstufen geht danach wie immer |
| Abspaltung und Gründung | starten mit Parteizentrale Stufe 1 und ohne weitere Gebäude |
| gemeinsame Liste | jede Partei behält ihre Gebäude. Für die Werbung der Liste wirkt das beste Propaganda Center der Partner, die Überlast rechnet mit den Kapazitäten und Größen aller Partner zusammen |
| Computer | prüft nach jeder Knessetwahl, beim Anwerbebüro nach „lohnt sich ab“, beim Propaganda Center nach dem Werbegeld der letzten 4 Jahre über alle Wahlen, bei der Parteizentrale wie oben. Büro und Center reißt er erst unter zwei Dritteln der Schwelle ab, damit er bei schwankenden Werten nicht jedes Mal neu baut. Dazu prüft er jeden Monat sein Geld. Reichen Konto und erwartete Einnahmen der nächsten 6 Monate nicht für Unterhalt und Raten, stuft er ab, bis es passt, zuerst das Propaganda Center, dann das Anwerbebüro, dann die Parteizentrale. Die Grenze für laufende Ausgaben hält er ebenso ein (siehe Parteienfinanzierung). Liegt sein Unterhalt nach einem Sitzverlust darüber, stuft er in derselben Reihenfolge ab, bis der Unterhalt eines ganzen Jahres darunter liegt |

Startausstattung 2015 nach denselben Regeln

| Partei | Größe | Parteizentrale | Anteil an den laufenden Einnahmen | Faktor | Anwerbebüro | Propaganda Center |
| --- | --- | --- | --- | --- | --- | --- |
| Likud | 1,66 Millionen | 6 | 60 % | 1,00 | groß | Stufe 2 |
| Awoda | 1,01 Millionen | 5 | 56 % | 1,00 | groß | Stufe 1 |
| Yesh Atid | 525.000 | 4 | 56 % | 0,98 | groß | keins |
| Kulanu | 446.000 | 4 | 61 % | 1,00 | mittel | keins |
| Jüdisches Heim | 370.000 | 4 | 79 % | 1,00 | klein | keins |
| Shas | 341.000 | 3 | 49 % | 0,90 | mittel | keins |
| Yisrael Beiteinu | 304.000 | 3 | 56 % | 0,95 | klein | keins |
| UTJ | 297.000 | 3 | 56 % | 0,96 | klein | keins |
| Meretz | 277.000 | 3 | 57 % | 1,00 | klein | keins |
| Hadash | 243.000 | 3 | 66 % | 1,00 | klein | keins |
| Hatnua | 231.000 | 3 | 66 % | 1,00 | klein | keins |
| Ra'am, Balad | je 146.000 | 2 | 60 % | 1,00 | keins | keins |
| Ta'al, Tkuma | etwa 100.000 | 2 | 80 % | 1,00 | keins | keins |
| Otzma | 177.000 | 1 | 65 % der Beiträge | 0,53 | klein | keins |
| Zehut | Anhänger beim Start plus 1.500 | 1 | 163 % der Beiträge, den Rest deckt das Startkonto | mit 1 % Wahlabsicht 0,91 | keins | keins |

### Finanzfenster

Die Bank des Originals fällt weg, Konto, Kredit und Rücklage stehen im Finanzfenster. In Israel darf eine Fraktion Kredit nur beim Staat aufnehmen, bei einer Bank nur für Immobilien (Gesetz über die Parteienfinanzierung §7b), und das Parteiengesetz kennt als Einnahmen nur Beiträge, Staatsgeld, Spenden und Erträge daraus (§25). Partei und Fraktion haben im Spiel ein gemeinsames Konto, auf das alle Einnahmen und Ausgaben laufen, auch die der Stadträte. Die Regeln gelten für alle Parteien gleich.

| Punkt | Original | Mod |
| --- | --- | --- |
| Kredit | bei der Bank | vom Staat, nur für Parteien mit Sitzen in der Knesset und für neue Listen und Abspaltungen, die in der letzten Umfrage über der Hürde liegen. Der Spieler trägt den Betrag in ein Feld ein und bestätigt. Ein neuer Kredit wird mit der bisherigen Schuld zu einer Schuld zusammengelegt |
| Kreditrahmen | Startwert nach Schwierigkeit, wächst jedes Jahr um 20 % des Gewinns, Gebäude zählen als Sicherheit | höchste Schuld, jeden Monat neu gerechnet aus den erwarteten Einnahmen, also dem Monatsgeld bis zum regulären Wahltermin plus dem Wahlkampfgeld nach den jetzigen Sitzen, dazu die Hälfte der Mitgliedsbeiträge bis zum regulären Wahltermin, weil Mitglieder austreten können (S). Neue Listen und Abspaltungen rechnen mit ihren Sitzen in der letzten Umfrage. Das ersetzt die Bürgen, mit denen neue Parteien in echt ihre Kredite absichern. Ein neuer Kredit geht höchstens bis zum Rahmen minus Schuld. Sinkt der Rahmen unter die Schuld, gibt es keinen neuen Kredit, die Raten laufen weiter |
| Zins | 0,16 % je Woche mit Zinseszins, schwankt zufällig | Zins des Staates für neue Schulden ohne Aufschlag, beim Start also etwa 2,1 % im Jahr (siehe Zentralbank). Jeden Monat kommt ein Zwölftel des Jahreszinses auf die Schuld |
| Rückzahlung | alles am Ende der Laufzeit | gleiche Monatsraten bis zum regulären Wahltermin. Die Rate ist Schuld mal i / (1 − (1 + i) hoch −n), mit i als Jahreszins durch 12 und n als volle Monate bis zum regulären Wahltermin, mindestens 1. Sie wird jeden Monat neu gerechnet und ändert sich so nur, wenn sich Zins, Schuld oder Wahltermin ändern. Zurückzahlen geht jederzeit ganz oder teilweise ohne Gebühr |
| Rücklage | Festgeld mit fester Laufzeit | Geld vom Konto in die Rücklage und zurück, jederzeit, zur Hälfte des Kreditzinses, beim Start also etwa 1,05 % im Jahr, jeden Monat gutgeschrieben. Das ist der erlaubte Ertrag aus eigenem Geld (§25) |
| Dispo | Dispo zum Anderthalbfachen des Kreditzinses | fällt weg. Fehlt am Wochenende Geld auf dem Konto, nimmt das Spiel es zuerst aus der Rücklage, dann als Kredit bis zum Rahmen. Reicht beides nicht, ist das Konto gesperrt. Einnahmen, Unterhalt und Raten laufen weiter, alles andere, was Geld kostet, geht erst wieder, wenn das Konto im Plus ist. Auf das Minus kommt der Kreditzins |
| Startkonto 2015 |  | Jede Partei startet mit Geld in Höhe ihrer Ausgabengrenze für die Wahl 2015, nach ihren eigenen Sitzen am Stichtag, als liefe sie allein, ohne Sitze 10 Einheiten, dazu der Unterhalt ihrer Gebäude für 26 Wochen. So kann jeder den ersten Wahlkampf gleich planen und bezahlen. Den Vorschuss gibt es für diese erste Wahl nicht, das Startgeld ersetzt ihn. Schulden zum Start gibt es nicht. Dazu kommt das Guthaben aus dem Bericht des Staatskontrolleurs vom Oktober 2016 (Saldo am 31.3.2015, S), Hadash 2,8, Hatnua 0,8 und Ta'al 0,3 Millionen Schekel (siehe Startkonto 2015 v1). Zehut startet mit 80.000 Schekel (S), dem Geld seiner Gründer. Das deckt bei 500 Mitgliedern das Minus von 20.000 im Jahr bis zur nächsten regulären Wahl |
| Neugründung im Spiel |  | jede Partei, die im laufenden Spiel neu entsteht, durch Parteilose, aus einem Milieu oder als Abspaltung, startet mit so viel Geld, dass sie die Parteizentrale der Stufe 1 vier Jahre bezahlen kann. Startgeld = 4 × (52.000 minus Beiträge ihrer Mitglieder bei der Gründung im Jahr), nie unter 0 (S), mit 100 Gründern also rund 182.000 Schekel. In echt zahlen das die Gründer ein, bei Zehut gaben über 500 Leute Geld für die Eintragung. Der Betrag steigt mit der Inflation wie alle Preise |
| ohne Sitze und mit Schulden |  | keine neuen Kredite, die Raten laufen aus den Beiträgen weiter. Reicht das nicht, ist das Konto gesperrt, bis es ausgeglichen ist. So endete Kadima 2015 mit 18 Millionen Schekel Schulden |
| Computerparteien | nutzen keine Bank | dieselben Regeln, Kredit nach Plan (siehe Wie der Computer plant). Am Monatsende legt der Computer alles über den geplanten Ausgaben der nächsten 4 Wochen in die Rücklage (S) |

Der Rahmen großer Parteien ist damit sehr groß, beim Likud über 100 Millionen Schekel. Bremsen tun die beiden Ausgabengrenzen, nicht der Kredit (siehe Parteienfinanzierung). Schulden wie die 32,8 Millionen Schekel des Likud bis 2015 entstehen so von selbst.

## Dynamisches Parteiensystem

Parteien können während des Spiels entstehen, sich abspalten, fusionieren und verschwinden. Heute ist die Parteienliste für das ganze Spiel fest, Bausteine wie Politiker mit eigenen Achsenwerten, Ein- und Austritt und das Erzeugen neuer Politiker sind aber vorhanden.

| Ereignis | Auslöser | Ablauf |
| --- | --- | --- |
| Neugründung | eine Wählergruppe fühlt sich von keiner Partei vertreten, oder ein sehr bekannter Politiker ist unzufrieden (siehe Neugründung aus einem Milieu und Gründung durch Parteilose) | neue Partei, Typ nach der Reihenfolge unter Parteitypen, holt Wähler aus nahen Gruppen |
| Abspaltung | Gruppen der Partei bilden einen Flügel, ab Groll 80 droht die Abspaltung (siehe Abspaltung) | sie gehen gemeinsam, nehmen ihre Sitze, Wähler und Mitglieder mit |
| Fusion | beide Parteien haben an Bedeutung verloren (siehe Auslöser unter Verhandlungen zwischen Parteien) | eine Partei, Profil als Mittelwert, ein Teil der Wähler wandert ab. Der Typ wird neu bestimmt, Chef wird der Chef des größeren Partners |
| Trennung einer gemeinsamen Liste | ohne Fraktion gleich nach der Wahl, mit Fraktion ab Groll 60 der Chefs oder für eine Koalition, die der Partner blockiert (siehe Trennung unter Verhandlungen zwischen Parteien) | wieder getrennte Fraktionen |
| Auflösung | beim Ereignis Listen klar unter der Hürde (Chance zu scheitern ab 80 %, S) und ohne Liste, Anschluss, Fusion oder Verzicht gegen Zusage (siehe Antreten oder verzichten) | Politiker werden parteilos und kommen in die Verhandlungen über den Beitritt, Wähler verteilen sich nach Nähe |
| Personenpartei verliert ihren Chef | Spitzenkandidat tritt ab oder stürzt über einen Skandal | wechselt zum nächstliegenden Typ, ob sie überlebt, zeigt ihre Parteiidentifikation |

- Abspaltungen mitten in der Legislatur können die Mehrheit kosten. Dafür kommen Regierungskrisen und vorgezogene Neuwahlen ins Spiel.
- Der Spieler bekommt Angebote für gemeinsame Listen und Fusionen und kann ablehnen. Eigene Politiker können abspringen, wenn sie unzufrieden sind.
- Aufgelöste Parteien bleiben in der Wahlstatistik erhalten.
- Namen kommen aus Pools je Milieu und Parteityp (siehe Parteinamen und Listennamen), Logos aus einem Pool neutraler Logos. Farben dürfen sich nicht beißen, das Original hat nur 14, der Mod braucht mindestens 20.
- Höchstens 20 Parteien gleichzeitig und pro Legislatur höchstens 1 bis 2 Neugründungen.
- Reihenfolge erst Fusion und Auflösung, dann Abspaltung und Neugründung.

#### Parteinamen und Listennamen (Schritt 11)

Entwurf. Namen in Umschrift, die Bedeutung in Klammern steht als Hinweis in den Daten. Echte Namen israelischer Parteien und Listen sind ausgeschlossen (Likud, Kadima, Yesh Atid, Kulanu, Shas, Agudat Yisrael, Degel HaTorah, Meretz, Awoda, Hatnua, Yamina, Tikva Hadasha, Kachol Lavan, Telem, Gesher, Derech Eretz, Zehut, Otzma, Noam, Tkuma, Bayit Yehudi, Raam, Balad, Taal, Hadash, Yisrael Beiteinu, Yisrael BaAliyah, Shinui, Tzomet, Moledet, Gil, Yachad, Am Echad, Mafdal, Ichud Leumi und andere). Vor dem Abschluss läuft eine Prüfung gegen die Liste aller Parteien, die je angetreten sind.

##### Regel

| Punkt | Regel |
| --- | --- |
| neue Partei | Name aus dem Pool ihres ersten Zielmilieus und ihres Typs, ein schon vergebener Name wird übersprungen |
| Pool leer | dann aus dem Pool desselben Milieus mit einem anderen Typ, danach aus dem gemischten Pool |
| Spielerpartei | Name frei, wie schon im Doc |
| Typwechsel | der Name bleibt |
| Wiederverwendung | ein Parteiname gehört dem Gründer. Gründet er später wieder eine Partei, etwa nach einer Fusion oder einer Auflösung, nimmt er seinen alten Namen, sofern die Partei unter diesem Namen nicht mehr besteht. Für alle anderen bleibt der Name für immer vergeben, auch nach dem Tod oder Ruhestand des Gründers. Abspaltungen bekommen keinen Namen von der Mutterpartei, sondern einen aus dem Pool |
| Größe | 8 Namen in den Fächern, die oft gebraucht werden (Zentrum Programm und Personen, Peripherie, Traditionelle, Nationalreligiöse und Russischsprachige Personen, Nationalreligiöse und Arabische Bürger Programm, Protest bei Zentrum, Peripherie, Traditionellen und Nationalreligiösen), sonst 3. Zusammen 159 Namen. Dazu gilt die Grenze von höchstens 1 bis 2 Neugründungen je Legislatur |

##### Parteien je Milieu und Typ

| Milieu | Programm | Personen | Klientel | Protest |
| --- | --- | --- | --- | --- |
| Säkulares Zentrum | Ofek (Horizont), Kivun (Richtung), Hazon (Vision), Tnufa (Schwung), Haskala (Aufklärung), Chofesh (Freiheit), Mitkadmim (Die Fortschrittlichen), Ezrachim (Bürger) | Lev Echad (Ein Herz), Kol HaMerkaz (Stimme der Mitte), Derech Chadasha (Neuer Weg), Tikun (Reparatur), Bechira (Wahl), Ruach Chadasha (Neuer Geist), Mabat (Blick), Hatchala (Anfang) | Dor (Generation), Lev HaIr (Herz der Stadt), Kol HaTzair (Stimme der Jungen) | Dai (Genug), Ein Brera (Keine Wahl), Mishmeret (Wache), Meah Achuz (Hundert Prozent), Lo Bishmi (Nicht in meinem Namen), Maavak (Kampf), Tzevet (Team), Kfar HaOhalim (Zeltdorf) |
| Säkulare Peripherie | Tzedek Chevrati (Soziale Gerechtigkeit), Shivyon (Gleichheit), Am Oved (Arbeitendes Volk) | Bnei HaAretz (Söhne des Landes), Kol HaAm (Stimme des Volkes), Mishpacha (Familie), Shchenim (Nachbarn), Am Pashut (Einfaches Volk), Lev HaDarom (Herz des Südens), Gav LeGav (Rücken an Rücken), Bayit (Zuhause) | Ayarot (Kleinstädte), Pituach (Entwicklung), Darom Tzafon (Süden Norden) | Nimas (Es reicht), HaShulayim (Die Ränder), Kol HaShchuna (Stimme des Viertels), HaRechov (Die Straße), Lo Freierim (Keine Trottel), Shkufut (Transparenz), Am Lochem (Kämpfendes Volk), Shulei HaMapa (Rand der Landkarte) |
| Traditionelle | Masoret (Tradition), Shorashim (Wurzeln), Bayit Cham (Warmes Zuhause) | Achdut (Einheit), Ahavat Yisrael (Liebe zu Israel), Maalot (Stufen), Brit Avot (Bund der Väter), Yahalom (Diamant), Shalom Bayit (Hausfrieden), Mazal (Glück), Kesher (Verbindung) | Mizrach (Osten), Kehilot (Gemeinden), Edot (Herkunftsgemeinden) | Kavod (Ehre), HaKol HaMizrachi (Die orientalische Stimme), Lo Nishtok (Wir schweigen nicht), Gaava (Stolz), Hakara (Anerkennung), Mahapacha (Umsturz), Teshuva (Antwort), Kol HaShchunot (Stimme der Viertel) |
| Nationalreligiöse | Netiv Emuna (Weg des Glaubens), Torat Eretz (Lehre des Landes), Tzion VeEmuna (Zion und Glaube), Eretz Avot (Land der Väter), Shivat Tzion (Rückkehr nach Zion), Geula (Erlösung), Sela (Fels), Am HaSefer (Volk des Buches) | Hagshama (Verwirklichung), Shalhevet (Flamme), Or Yisrael (Licht Israels), Ometz (Mut), Tikvat Tzion (Hoffnung Zions), Gvura (Stärke), Nitzachon (Sieg), Shoresh (Wurzel) | Hityashvut (Besiedlung), Bnei Yeshivot (Jeschiwaschüler), HaGivot (Die Hügel) | Kumu (Steht auf), Lo Nesog (Wir weichen nicht), Ad Matai (Bis wann), Chomat Magen (Schutzwall), HaNoar HaLeumi (Nationale Jugend), Mered (Aufstand), Lo Nishkach (Wir vergessen nicht), Kumi Ori (Steh auf, leuchte) |
| Ultraorthodoxe | Netzach Yisrael (Ewigkeit Israels), Kahal (Gemeinde), Kedusha (Heiligkeit) | Ner Yisrael (Kerze Israels), Am Kadosh (Heiliges Volk), Keter Torah (Krone der Tora) | Shomrei Torah (Hüter der Tora), Ohel Torah (Zelt der Tora), Kehilat HaTorah (Gemeinschaft der Tora) | Kanaim (Eiferer), Chomat HaDat (Mauer der Religion), Mishmar HaKodesh (Wache des Heiligen) |
| Russischsprachige | Aliyah Chadasha (Neue Einwanderung), Sfat Em (Muttersprache), Nash Dom (Unser Haus) | Yisrael Chazaka (Starkes Israel), Achrayut (Verantwortung), Derech Yashara (Gerader Weg), Bayit Chadash (Neues Haus), Sila (Kraft), Nadezhda (Hoffnung), Dor Rishon (Erste Generation), Mosty (Brücken) | Olim (Einwanderer), Vatikim (Alteingesessene), Gimlaim (Rentner) | Kol HaOlim (Stimme der Einwanderer), Ezrachut Shava (Gleiche Bürgerschaft), Svoboda (Freiheit) |
| Arabische Bürger | Karama (Würde), Musawa (Gleichheit), Tajdid (Erneuerung), Adala (Gerechtigkeit), Hurriya (Freiheit), Muwatana (Staatsbürgerschaft), Nahda (Aufbruch), Ufuq (Horizont) | Amal (Hoffnung), Mustaqbal (Zukunft), Sawt al-Shaab (Stimme des Volkes) | Islah (Reform), Naqab (Negev), Qura (Die Dörfer) | Kafa (Genug), Hirak (Die Bewegung), Sumud (Standhaftigkeit) |
| Drusen | Brit Damim (Blutsbund), Jabal (Der Berg), Karmel | Achva (Brüderlichkeit), Tawhid (Einheit Gottes), Nur (Licht) | Bnei HaGalil (Söhne Galiläas), Kfarei HaKarmel (Dörfer des Karmel), Bayt (Das Haus) | Shivyon Ezrachi (Bürgerliche Gleichheit), Lo Od (Nicht mehr), Haqq (Das Recht) |
| gemischt | Shutafut (Partnerschaft), Gesharim (Brücken), Achshav (Jetzt) | | | |

##### Gemeinsame Listen

| Punkt | Regel |
| --- | --- |
| großer Partner | bringt eine Partei mindestens drei Viertel der erwarteten Sitze, trägt die Liste ihren Namen, wie das Jüdische Heim 2015 mit Tkuma |
| gebundener Name | ein Listenname gehört den Parteien, die ihn zuerst geführt haben. Tritt später eine Liste an, in der mindestens die Hälfte dieser Parteien steckt, darunter die größte von ihnen, trägt sie den alten Namen, auch nach Jahren Pause und auch mit neuen Parteien dazu. Gibt es schon eine Liste mit dem Namen, bekommt ihn keine zweite. Passen zwei Listen, bekommt ihn die mit dem größten alten Partner. Vorbild ist die Vereinte Liste, die 2021 ohne Raam weiter so hieß und 2026 wieder antrat. Ein gebundener Name wird nie an andere Listen vergeben |
| sonst | Name aus dem Pool des Milieus, das in der Liste die meisten Wähler stellt |
| Partner aus verschiedenen Lagern | gemischter Pool, etwa jüdisch und arabisch |

| Milieu | Listennamen |
| --- | --- |
| Säkulares Zentrum | HaMachane HaLiberali (Das liberale Lager), Gush HaMerkaz (Block der Mitte), Brit HaTikva (Bund der Hoffnung) |
| Säkulare Peripherie | HaMachane HaAmami (Das Volkslager), Brit HaPeripheria (Bund der Peripherie), Yachdav (Gemeinsam) |
| Traditionelle | Ichud HaMasoret (Vereinigung der Tradition), Brit HaShorashim (Bund der Wurzeln), Kol Yisrael Chaverim (Ganz Israel sind Freunde) |
| Nationalreligiöse | Brit Emunim (Bund der Treuen), HaGush HaDati (Der religiöse Block), Emunat Yisrael (Glaube Israels) |
| Ultraorthodoxe | Chazit HaTorah (Front der Tora), Ichud Bnei Torah (Vereinigung der Tora-Söhne), Kehilot Yisrael (Gemeinden Israels) |
| Russischsprachige | Brit HaOlim (Bund der Einwanderer), Bayit Meshutaf (Gemeinsames Haus), Kibbutz Galuyot (Sammlung der Verstreuten) |
| Arabische Bürger | Ittilaf (Zusammenschluss), Tahaluf (Bündnis), Wahda (Einheit) |
| Drusen | Brit HaKarmel (Bund des Karmel), Jabal Muwahhad (Vereinter Berg) |
| gemischt | Brit HaShivyon (Bund der Gleichheit), HaMachane HaMeshutaf (Das gemeinsame Lager), Shituf (Zusammenarbeit) |

### Flügel und Listenaufstellung (Ausbaustufe)

Abgeordnete werden nicht einzeln simuliert. Grundeinheit sind die Gruppen einer Partei, also jede Verbindung aus Milieu und Anteil unter ihren Mitgliedern (siehe Mitglieder). Ein Flügel ist kein fester Block, er entsteht erst, wenn sich verärgerte Gruppen zusammentun. Jeder Politiker gehört zur Gruppe seines Milieus und Anteils.

| Baustein | Inhalt |
| --- | --- |
| Gruppe | je Milieu und Anteil (pragmatisch, prinzipientreu, kompromisslos, der Boykott zählt nicht) eine Gruppe, wenn sie mindestens 5 % der Mitglieder ausmacht, sonst geht sie in der nächsten Gruppe ihres Milieus auf. Von einem Milieu kann so auch nur ein Anteil dabei sein. Dass Aktive ideologischer sind als Wähler, steckt schon in den Mitgliedern, die mit den Gewichten pragmatisch 0,7, prinzipientreu 1 und kompromisslos 1,5 eintreten, ein zweites Gewicht gibt es deshalb nicht. Nach dem Rechentest haben die Parteien 2015 zwischen 3 und 7 Gruppen, und weil die Startwerte der Mitglieder genauso verteilt sind, sind es zum Start dieselben |
| Groll | jede Gruppe hat einen Groll gegen jede Partei, nach denselben Regeln wie ein Politiker ihres Milieus und Anteils (siehe Austritt). Für dieselbe Gruppe ist er in allen Parteien gleich, es braucht also nur einen Wert je Milieu, Anteil und Partei. Gegen die eigene Partei kommen +15 dazu, wenn ein neuer Chef weder ihr Milieu noch ihren Anteil teilt |
| Flügel | bildet sich, wenn Gruppen einer Partei Groll ab 40 gegen sie haben und zueinander passen, ihre Milieus also nicht bei −1 oder −2 stehen und jede in den Schmerzgrenzen der anderen liegt. Gibt es mehrere solche Bündel, ist jedes ein eigener Flügel. Ab Groll 80 kann er sich abspalten (siehe Abspaltung). Feste Flügel, die von Hand festgelegt werden, gibt es nicht |
| Listenaufstellung | vor jeder Knesset-Wahl wird festgelegt, welche Gruppe wie viele aussichtsreiche Listenplätze bekommt. Das macht der Parteichef (siehe Listenschlüssel) |
| Sitze nach der Wahl | jede Gruppe bekommt die Sitze, die ihren Listenplätzen entsprechen |
| Zufriedenheit | Gruppen mit weniger Plätzen als ihrem Anteil bekommen Groll gegen die eigene Partei, Gruppen mit mehr verlieren Groll |
| Anzeige | in der Parteizentrale ein Raster aus Milieus und Anteilen mit Größe und Groll jeder Gruppe, bei anderen Parteien geschätzt |

Ein verärgerter Flügel mit genug Abgeordneten und einer bekannten Führungsfigur spaltet sich ab und nimmt den passenden Teil der Parteibindung mit. Abgestimmt wird wie im Original immer geschlossen als Partei, auch mit einem verärgerten Flügel.

---

<!-- Seite Zustandsdaten 2015 -->
# Zustandsdaten 2015

## Zustandsdaten 2015 (Entwurf)

Zustandsdaten beschreiben die Lage, auf die Gesetze wirken und auf die Wähler reagieren. Hier steht Teil 1 von Schritt 4, also welche Werte es gibt und womit sie 2015 starten. Wie Gesetze die Werte bewegen und wie die Werte auf Wähler und Ereignisse wirken, folgt in Teil 3.

| Regel | Inhalt |
| --- | --- |
| Ebenen | Land, Region (17) oder Milieu (8), jeder Wert steht auf genau einer Ebene |
| eingetragen oder ausgerechnet | eingetragen werden nur Startwerte, der Rest wird ausgerechnet, etwa die Sicherheitslage je Region aus den Bedrohungen oder die Ausgewanderten je Region aus der Neigung je Milieu |
| Weg zum Wähler | Zustandsdaten wirken nie direkt auf die Wahl, sondern über die Zufriedenheit der Lebenslagen, über Wichtigkeit und Stimmung der Achsen und über Ereignisse. Wähler urteilen dabei eher nach der Lage des Landes als nach dem eigenen Geldbeutel (Kinder und Kiewiet 1981) |
| Sicherheit | Zehn Einheiten mit je einem Wert wirken nur über die Wahrscheinlichkeit von Ereignissen, über die Sicherheitslage je Region und über Budget und Handel. Eine eigene Kompetenz für Sicherheit gibt es weiterhin nicht |
| Schätzungen | sind mit (S) markiert und werden im Verlaufstest geprüft |

### Wirtschaft und Staatshaushalt

Alle Werte gelten für das ganze Land.

| Wert | Start 2015 | Quelle | wofür |
| --- | --- | --- | --- |
| Wachstum | 2,5 % | [Bank of Israel](https://boi.org.il/en/communication-and-publications/press-releases/the-boi-2015-annual-report-published-today/) | Zufriedenheit aller Lebenslagen, Wirtschaftslage und damit Steuereinnahmen (siehe Wachstum und Wirtschaftslage) |
| Arbeitslosenquote | 5,3 % (2014 5,9 %) | [CBS über Business Recorder](https://www.brecorder.com/news/276295) | Anteil der Arbeitslosen in den Lebenslagen-Profilen, Zufriedenheit |
| Inflation | −1,0 % | [Bank of Israel](https://boi.org.il/media/qnsbstt3/nagida15.pdf) | Zufriedenheit aller Lebenslagen, vor allem von Rentnern und Arbeitslosen, Zinsen und Steuereinnahmen |
| Leitzins | 0,1 % | [Bank of Israel](https://www.boi.org.il/media/dzbji355/chap-3.pdf) | Zinsen für Staat und Parteien, Inflation und Wachstum (siehe Zentralbank) |
| Haushaltsdefizit | 2,15 % des BIP, 24,5 Mrd. Schekel | [Finanzministerium über Globes](https://en.globes.co.il/en/article-2015-fiscal-deficit-undershoots-1001094114) | Abzug zum Jahresende über 3 % des BIP, Bonus bei Überschuss, Spielraum für Gesetze |
| Staatsschuld | 64,8 % des BIP | [Bank of Israel](https://boi.org.il/media/4w3omkid/chap-6.pdf) | Zinsen im Haushalt, Spielraum |
| Haushalt | Ausgaben 325,7 Mrd., Einnahmen gut 300 Mrd. (Bank of Israel, Anteile am BIP), davon Steuern 268,5 Mrd. (23,5 %), Zuschüsse aus dem Ausland etwa 10 Mrd. (0,9 %, Militärhilfe der USA) und sonstige Einnahmen 1,9 % des BIP, Zinsen 30,6 Mrd. Schekel. Die 268,5 Mrd. im Finanzministerium sind die Steuern im Sinne der Bank of Israel, mit den 261,7 Mrd. als Steuern im engeren Sinn. Im Spiel entstehen alle Einnahmen aus dem Zustand, Steuern über Einwohner, Wirtschaftslage und Sätze, die Militärhilfe über die Beziehung zu den USA (unter 40 anteilig, S), die sonstigen Einnahmen mit dem BIP (Entscheidung vom 1. Dezember 2026) | [Globes](https://en.globes.co.il/en/article-2015-fiscal-deficit-undershoots-1001094114) | Maßstab für die Kosten der Gesetze in Teil 2 |
| BIP | etwa 1.140 Mrd. Schekel, gerechnet aus Defizit und Quote | eigene Rechnung | Umrechnung von Prozent in Schekel |

Einen eigenen Wert für Lebenshaltungskosten gibt es nicht. Wie im Original wirken hohe Preise über Gesetze direkt auf die Zufriedenheitsspanne, etwa Mehrwertsteuer, Zölle und Preisregeln, dazu kommen die Wohnpreise je Region. Die Inflation bleibt als Wert des Landes. Beträge in Gesetzen laufen in Schekel von 2015, Sozialleistungen werden in Israel ohnehin jährlich an die Preise angepasst. Eine hohe Inflation wie 2022 wirkt deshalb über die Zufriedenheit und kommt als historisches Ereignis. Proteste gegen Lebenshaltungskosten brechen aus, wenn Arbeitnehmer und Eltern unzufrieden sind und Wohnpreise oder Inflation steigen. Der Haushalt 2015 wurde erst im November beschlossen, bis dahin lief ein Übergangshaushalt, und im Oktober sank die Mehrwertsteuer um einen Punkt ([Bank of Israel](https://boi.org.il/en/communication-and-publications/press-releases/monetary-policy-report-july-december-2015/)). Für das Spiel hat das keine Folgen, an die Stelle der Haushaltsfrist tritt die jährliche Bestätigung der Regierung (siehe Wege zur vorgezogenen Neuwahl).

#### Wachstum und Wirtschaftslage

Beide sind real, also ohne Inflation, wie die Beträge in Schekel von 2015 (Codereife 8b Lage im Land v2).

| Regel | Inhalt (S) |
| --- | --- |
| Wachstum | läuft nach der Hebelregel auf sein Ziel zu (siehe Wirkungen je Gesetz), die Lücke halbiert sich in einem Jahr. Mit den Werten von 2015 liegt das Ziel bei 3,5 %, 2016 bis 2019 waren es 4,0, 3,6, 3,4 und 3,5 % |
| Abzüge | ein großer Militäreinsatz kostet 2 Punkte je Jahr Dauer, bei 7 Wochen wie 2014 also etwa 0,3. Ein begrenzter Einsatz kostet 0,2 und Kontrolle 1 Punkt je Jahr, Innere Spannung über 60 kostet 0,5 Punkte |
| Weltwirtschaft | Ereignisse wie Krise oder Boom verschieben das Wachstum, der Ausschlag halbiert sich in einem Jahr. Das gilt für zufällige und historische Ereignisse gleich. Größe und Häufigkeit siehe Strömungen und Ereignisse (Schritt 9c) |
| Wirtschaftslage | bleibt wie im Original, Start 66,3, und wirkt so in den Steuerformeln. Sie wächst jede Woche um (Wachstum minus Bevölkerungswachstum) durch 52 Prozent, weil die Bevölkerung in den Steuern schon über die Einwohner steckt. Sollwert, Zufallssprünge und Obergrenze 99,99 des Originals fallen weg. 2016 bis 2019 wuchs das BIP je Einwohner um 1,8, 1,6, 1,5 und 1,5 %, die alte Obergrenze wäre damit erst um 2042 erreicht |

#### Steuern, Schulden und Zinsen

Teil von Schritt 2 für Finanzen. Das Original rechnet die Einnahmen jede Woche aus, die Regeln bleiben, wo sie passen.

| Teil | Original | Mod |
| --- | --- | --- |
| Einkommensteuer | die Hälfte der Einwohner arbeitet in drei festen Gruppen, 22 % mit 1.000 €, 65 % mit 3.000 € und 13 % mit 7.500 € im Monat. Jede Gruppe zahlt ihren Satz auf das ganze Einkommen | die Formel bleibt. Die Gruppen kommen aus den Lebenslagen der Milieus, die Einkommen stehen in Schekel, und jede Gruppe bekommt einen Eichfaktor, weil viele Geringverdiener wegen der Steuerpunkte nichts zahlen |
| Mehrwertsteuer | Einwohner mal Wirtschaftslage mal Einkäufe im Jahr mal Satz. Die Woche rechnet mit 14.500 €, die Hochrechnung mit 13.500 € | übernommen. Die Einkäufe je Einwohner stehen bei 81.400 Schekel im Jahr, mal der Wirtschaftslage 66,3 durch 100 sind das beim Start rund 54.000 (S). 1 Punkt Mehrwertsteuer und 1,5 Punkte Unternehmenssteuer kosteten zusammen 5,7 Mrd. Schekel im Jahr, davon etwa 4,5 Mrd. die Mehrwertsteuer, geteilt durch 8,4 Mio. Einwohner. Geeicht wird an den Steuern 2015 |
| Unternehmenssteuer, Grunderwerbsteuer, Kaufsteuer auf Autos | gibt es nicht | neu nach demselben Muster, Grundlage mal Satz mal Wirtschaftslage. Die Kraftstoffsteuer nutzt die Zeile der Ökosteuer |
| Exportüberschuss | wird als Staatseinnahme gebucht | gestrichen, Exporte wirken schon über Wachstum und Einkommen |
| Schulden | Konto des Staates, jedes Defizit wird Schuld | übernommen, Start bei 64,8 % des BIP |
| Zinsen | fest 16 % im Jahr auf Schulden und 4 % auf Guthaben | über das Rating und den Leitzins (siehe Zentralbank). Mit 16 % hätte Israel 2015 etwa 118 Mrd. Schekel Zinsen gezahlt statt 30,6 Mrd., mehr als ein Drittel des Haushalts |

- Geeicht wird an den Steuern 2015, direkte 135,4 Mrd. und indirekte 126,6 Mrd. Schekel.

| Rating | Zins für neue Schulden |
| --- | --- |
| AA | 3 % |
| AA− | 3,5 % |
| **A+ (Start 2015)** | **4 %** |
| A | 4,5 % |
| A− | 5 % |
| BBB+ | 6 % |
| BBB und darunter | je Stufe 1,5 Punkte mehr (S) |

| Regel | Inhalt |
| --- | --- |
| Prüfung | einmal im Jahr, bei Beginn oder Ausweitung eines großen Krieges sofort noch einmal |
| Minuspunkte | Schuldenquote über 70 %, Defizit über 3 %, Wachstum unter 1 %, Krieg, Innere Spannung über 60 (S) |
| Pluspunkte | Schuldenquote sinkt, Defizit unter 3 %, Wachstum über 3 % |
| Folge | ab 2 Punkten Saldo eine Stufe, ab 4 zwei Stufen (S) |
| Zins | der Durchschnittszins der Schuld nähert sich dem Zins der Stufe, die Lücke halbiert sich in etwa 4 Jahren, weil alte Anleihen erst nach und nach auslaufen (S) |
| Guthaben | 2 % (S) |
| Kennzahl | das Rating ist eine Kennzahl des Landes mit Schwelle bei A (S), darunter wirkt Druck auf den Haushalt (siehe Druck durch schlechte Kennzahlen) |

#### Zentralbank

Die Bank of Israel ist unabhängig, ihr Ziel ist eine Inflation von 1 bis 3 % ([Bank of Israel](https://www.boi.org.il/media/dzbji355/chap-3.pdf)). Im Spiel steuert sie mit einem einzigen Wert, dem Leitzins.

| Regel | Inhalt |
| --- | --- |
| Leitzins | Start 0,1 %, so tief wie seit März 2015 |
| Reaktion | jedes Quartal 0,25 Punkte hoch, wenn die Inflation über 3 % liegt, und 0,25 Punkte runter, wenn sie unter 1 % liegt, nie unter 0,1 % (S) |
| Wirkung | jeder Punkt Leitzins unter 2 % hebt die Inflation um 0,25 Punkte im Jahr, jeder Punkt darüber senkt sie genauso, beim Wachstum jeweils 0,1 Punkte (S) |
| Zinsen | die Zinsen der Ratingtabelle gelten bei einem Leitzins von 2 % und verschieben sich mit ihm. Beim Start zahlt der Staat bei A+ also etwa 2,1 % auf neue Schulden, Parteien leihen zum Zins des Staates (siehe Finanzfenster) |

Gesetze, die Preise treiben, haben damit eine spürbare Folge. Die Bank hebt den Leitzins, Staat und Parteien zahlen mehr Zinsen, und das Wachstum lässt nach. Mit den Startwerten steigt die Inflation bis 2019 von −1 % auf etwa 1 %, und der Leitzins bleibt so lange unten, nahe am echten Verlauf.

- Start ist A+ nach S&P. 2015 gibt es einen Pluspunkt für das Defizit unter 3 %, das Rating bleibt. 2024 kommen Defizit, Krieg und schwaches Wachstum zusammen, mit der zweiten Prüfung nach der Ausweitung des Krieges ergibt das zwei Stufen bis A, wie bei S&P. Moody's senkte 2024 zum ersten Mal überhaupt.

| Defizit am Jahresende | Folge für die Regierungsparteien |
| --- | --- |
| über 3 % des BIP | minus 4 % und minus 20 Punkte wie im Original |
| 0 bis 3 % | nichts |
| Überschuss | plus 1 % und plus 20 Punkte (S) |

- Im Original zählt jedes Defizit, Israel hätte so fast jedes Jahr verloren. 3 % liegt nah an den Grenzen, die Israel sich selbst setzte, für 2015 und 2016 waren es 2,9 %. Ab 4 % greift die Pflicht (siehe Druck durch schlechte Kennzahlen).

### Soziales je Milieu

Eine eigene Arbeitslosigkeit je Milieu gibt es nicht, sie steckt schon im Lebenslagen-Profil (Arbeitslose, Arbeitnehmer, Selbstständige). Die Arbeitslosenquote des Landes verschiebt den Anteil der Arbeitslosen in allen Profilen (siehe Wie Gruppen wachsen und schrumpfen). Die Profile passen zu den Quoten 2015. Haredi-Männer arbeiteten zu 52 %, die Erwerbsbeteiligung arabischer Frauen lag bei 32,3 %, die arabischer Männer bei 76,1 %, die nichtharedischer Juden deutlich über 80 % ([Jerusalem Post](https://m.jpost.com/business-and-innovation/more-haredi-men-working-as-arab-women-drop-out-of-labor-force-444176)).

| Milieu | Armut (Familien) | Gewalt (Todesopfer je 100.000) |
| --- | --- | --- |
| Säkulares Zentrum | 5 % (S) | 0,7 |
| Säkulare Peripherie | 16 % (S) | 0,7 |
| Traditionelle | 10 % (S) | 0,7 |
| Nationalreligiöse | 10 % (S) | 0,7 |
| Ultraorthodoxe | 48,7 % | 0,7 |
| Russischsprachige | 17,7 % | 0,7 |
| Arabische Bürger | 53,3 % | 3,5 |
| Drusen | 30 % (S) | 1,5 (S) |

- Armut nach dem Armutsbericht 2015 der Nationalen Versicherung. Gemessen sind Ultraorthodoxe, arabische Familien, Einwanderer seit 1990 und Juden insgesamt mit 13,8 % ([Nationale Versicherung](https://www.btl.gov.il/English%20Homepage/Publications/AnnualSurvey/2016/Documents/appendices_poverty%20and%20inequality%20tables.pdf), [Forward](https://forward.com/fast-forward/357276/report-shows-israel-has-highest-poverty-rate-in-western-world)). Die übrigen jüdischen Milieus sind so geschätzt, dass der jüdische Schnitt stimmt. Landesweit lebten 21,7 % der Menschen und 19,1 % der Familien unter der Armutsgrenze von 3.158 Schekel im Monat für eine alleinstehende Person ([Ynet](https://www.ynetnews.com/articles/0,7340,L-4894318,00.html)).
- Gewalt nach den Todesopfern 2014 bis 2017. 2014 wurden 59 arabische Bürger getötet, 2017 waren es 71 und damit über 61 % aller Opfer, bei etwa einem Fünftel der Bevölkerung ([Ynet](https://www.ynetnews.com/articles/0,7340,L-4624185,00.html), [Abraham Initiatives](https://www.acitaskforce.org/wp-content/uploads/2024/02/resource-1742-4.pdf)). Schießereien kamen 2014 bis 2016 in arabischen Orten 17,5-mal so oft vor wie in jüdischen ([Jerusalem Post](https://jpost.com/Israel-News/Israels-Arab-Population-Plagued-By-Ongoing-High-Murder-Rates-578321)). Die jüdischen Milieus teilen sich einen Wert, nennenswerte Unterschiede gibt es dort nicht.
- Armut wirkt auf die Zufriedenheit von Arbeitslosen und Eltern und auf den Wechsel zwischen Milieus (Aufstieg). Gewalt wirkt auf die Zufriedenheit und auf die Wichtigkeit der Achse Freiheit und Ordnung im Milieu, bei arabischen Bürgern wird sie zum Thema für Polizeibudget und Förderprogramm.

- Armut je Milieu läuft auf ein Ziel zu, die Lücke halbiert sich in einem Jahr (S). Ziel = Start mal das Produkt über alle Hebel von (Betrag durch Start) hoch (0,25 mal a), a ist der Anteil der Lebenslage im Milieu, die der Hebel trifft. Leistungen senken die Armut, Mehrwertsteuer und Zuzahlungen heben sie. Kindergeld trifft die Eltern, Altersrente und Rentenzuschlag die Rentner, Arbeitslosengeld die Arbeitslosen, Mindestlohn die Arbeitnehmer. Mehrwertsteuer und Zuzahlungen treffen das ganze Milieu, Förderprogramm, Zuweisungen und Eingliederungshilfe ihre Zielgruppe, dort gilt a = 1. Gesetze mit Stufen wie die Preisaufsicht wirken nach der Hebelregel. Dazu mal (Anteil der Arbeitslosen und nicht Erwerbstätigen durch Start) hoch 0,5, so senken Kernfächer und Kinderbetreuung die Armut über die Lebenslagen (Codereife 8b Lage im Land v2).

- Gewalt je Milieu läuft auf ein Ziel zu, Start mal (Polizeibudget durch Start) hoch −0,5 mal (Armut durch Start) hoch 0,5 mal den Stufen, die Lücke halbiert sich in einem Jahr (S). −0,5 ist der Beleg aus den US-Städten 1960 bis 2010 (Chalfin und McCrary), doppeltes Budget senkt die Gewalt um 29 %. Stufen nach der Hebelregel, Mindeststrafen −5 %, mildere Strafen +5 %, Befugnisse ohne Erlaubnis −2,5 %, Haft ab jüngerem Alter −2,5 %, Cannabis legal −5 %. Über die Armut wirkt das Förderprogramm auf Dauer. Die allgemeine Zufriedenheit des Originals fällt als Treiber weg (Codereife 8b Sicherheit v2).

### Gesundheit

| Wert | Start 2015 | Quelle | wofür |
| --- | --- | --- | --- |
| Lebenserwartung je Milieu | jüdische Milieus 82,9 Jahre, arabische Bürger 79,1, Drusen 79,1 (S), im ganzen Land 82,1 | [Jerusalem Post](https://jpost.com/health-science/israelis-live-10-years-longer-than-in-1970-514052), [Hayadan nach CBS](https://hayadan.com/life-expectancy-in-israel-in-2016-1212173), [Jerusalem Post](https://www.jpost.com/israel-news/israel-11th-among-oecd-in-life-expectancy-517736) | Sterbefälle je Milieu zusammen mit dem Rentneranteil |
| Versorgungsqualität | 60 von 100 (S), Israel hatte etwa 94 % Bettenauslastung, die höchste der OECD | [OECD](https://www.oecd-ilibrary.org/hospital-beds_5jfksz1wfwzn.pdf) | siehe Anbindung |

- Die Werte je Milieu sind Mittel aus Männern und Frauen für 2014 bis 2016. Jüdische Männer lebten 81,2 Jahre und jüdische Frauen 84,6, arabische Männer 4,3 und arabische Frauen 3,3 Jahre weniger.

| Anbindung | Regel |
| --- | --- |
| Eingang Budget | Ziel = 60 mal (Gesundheitsbudget je Bedarf durch Start) hoch 0,25, höchstens 100, die Lücke halbiert sich in einem Jahr (S). Der Bedarf ist Einwohner plus 2 mal Rentner, ein Rentner braucht etwa dreimal so viel. Bleibt das Budget gleich, sinkt die Versorgung mit Bevölkerung und Alterung langsam (Codereife 8b Bevölkerung und Spannung v2) |
| Eingang sonst | Zuzahlungen senken das Ziel leicht, mal (Zuzahlungen durch Start) hoch −0,1. Ein großer Militäreinsatz senkt die Versorgung um 10 Punkte, solange er läuft (S) |
| Zufriedenheit | wirkt auf alle Lebenslagen, bei Rentnern und Eltern doppelt (S) |
| Lebenserwartung | Ziel je Milieu = Start plus Trend, plus 0,2 Jahre je Punkt Versorgung über 60, minus 0,05 Jahre je Punkt Armut über dem Start des Milieus, die Lücke halbiert sich in vier Jahren (S). Der Trend gilt für alle Milieus gleich, beginnt bei 0 und wächst jedes Jahr um 0,2 mal (9,9 minus Trend) durch 9,9, so nähert sich das Land der Grenze 92 Jahre. Das ergibt 2023 83,6, 2066 88,5 und nach 100 Jahren 90,7, für 2065 erwartet die Vorausschau bei jüdischen Männern 88,8 und Frauen 91,2. 10 % mehr Gesundheitsausgaben bringen 3,5 Monate wie im Schnitt der OECD, die halbe Lücke zwischen arabischen und jüdischen Bürgern geht auf die Armut (Codereife 8b Bevölkerung und Spannung v2) |
| Druck | unter 50 (siehe Druck durch schlechte Kennzahlen) |

### Regionen

| Region | Wohnpreis 2015 (Tsd. Schekel, 4 Zimmer) | Ausgewanderte im Verzeichnis |
| --- | --- | --- |
| Jerusalem | 1.902 | 7 % |
| Tel Aviv-Jaffa | 2.737 | 13 % |
| Bnei Brak | 1.600 (S) | 3 % |
| Rischon LeZion | 1.567 | 12 % |
| Petach Tikwa | 1.470 | 11 % |
| Netanja | 1.457 | 11 % |
| Haifa | 1.337 | 12 % |
| Nazareth | 900 (S) | 4 % |
| Aschdod | 1.345 | 11 % |
| Be'er Scheva | 932 | 11 % |
| Jerusalemer Berge | 1.400 (S) | 8 % |
| Gusch Dan | 1.900 (S) | 12 % |
| Scharon und Schefela | 1.500 (S) | 10 % |
| Karmel | 1.100 (S) | 10 % |
| Galiläa und Golan | 850 (S) | 8 % |
| Negev | 950 (S) | 9 % |
| Judäa und Samaria | 1.000 (S) | 8 % |
| Israel gesamt |  | 9,8 % (575.000) |

- Wohnpreise der Großstädte nach dem staatlichen Bewerter für das erste Quartal 2015 ([Globes](https://en.globes.co.il/en/article-govt-assessor-home-prices-up-4-in-past-year-1001036881)), Aschdod aus dem ersten Quartal 2016 zurückgerechnet ([Globes](https://en.globes.co.il/en/article-israeli-home-prices-up-further-16-in-q1-1001126117)). Die Restregionen sind nach ihren Städten geschätzt (Herzlia 2.053, Modiin 1.670, Rechovot 1.396, Aschkelon 963). 2015 stiegen die Preise um 8 % ([Bank of Israel](https://boi.org.il/media/3fhbygy1/chap-9.pdf)), in Be'er Scheva und Aschkelon um 15 % ([Globes](https://en.globes.co.il/en/article-govt-appraiser-israeli-4-room-home-prices-up-8-in-2015-1001105098)).
- Der Anstieg wirkt auf die Zufriedenheit von Eltern, Arbeitnehmern und Studierenden, das Niveau auf Umzüge zwischen Regionen und auf die Abwanderung.
- Ausgewanderte werden aus einer Neigung je Milieu ausgerechnet (S), Säkulares Zentrum 1,5, Säkulare Peripherie 0,8, Traditionelle 0,8, Nationalreligiöse 0,6, Ultraorthodoxe 0,2, Russischsprachige 2,0, arabische Bürger 0,4, Drusen 0,3. Die Summe trifft die 557.000 bis 593.000 Israelis im Ausland. Zur Kontrolle sind 27 % der Ausgewanderten Russischsprachige und 6 % arabische Bürger und Drusen, 2015 waren 54 % der Gehenden im Ausland geboren und 5 % der Rückkehrer Araber ([Jerusalem Post](https://jpost.com/israel-news/cbs-more-israelis-moving-abroad-than-are-returning-502778)).

- Wohnpreise laufen in Schekel von 2015, also ohne Inflation, sonst füllt die Inflation allein nach zehn Jahren den Druck. Ziel je Region = Start mal (Einwohner durch Wohnungsbestand, beides im Verhältnis zu 2015) hoch 2, weil man beim Wohnen kurzfristig kaum ausweichen kann (S). Die Lücke halbiert sich in einem Jahr.
- Der Bestand beim Start ist Einwohner durch 3,3 (S). Neue Wohnungen kommen drei Jahre nach dem Beschluss dazu (S), der Wohnungsbau auf Staatsland (Start 45.000 im Jahr) verteilt nach Einwohnern, dazu der private Bau. Dessen Startwert wird im Verlaufstest so geeicht, dass die Preise 2016 bis 2019 wie echt laufen. Bebauungspläne senken das Ziel nach der Hebelregel um 5 % mal dem Anteil arabischer und drusischer Einwohner der Region.
- Die Mietpreisbremse senkt den Wohnpreis sofort um 5 %, weil er im Spiel auch für die Mieten steht, und den privaten Bau auf Dauer um 10 % (S). Investoren machen beim Start ein Viertel der Käufe aus (S), jeder Punkt Grunderwerbsteuer senkt ihre Käufe um 10 % und den Preis um die Hälfte davon mal ihrem Anteil, also um gut 1 % (Codereife 8b Lage im Land v2).

Die Sicherheitslage je Region (0 ruhig bis 100 Krieg) wird aus der Bedrohung der Einheiten und ihren Zwischenfällen ausgerechnet. Jede Einheit erreicht bestimmte Regionen.

| Einheit | trifft voll | trifft teilweise |
| --- | --- | --- |
| Hamas (Gaza) | Negev, Aschdod, Be'er Scheva | Tel Aviv, Zentrum und Jerusalem, einige Raketen reichen bis 160 km |
| Hisbollah | Haifa, Nazareth, Karmel, Galiläa und Golan | Zentrum und Tel Aviv, der Süden nur mit wenigen Raketen |
| Judäa und Samaria | Jerusalem, Jerusalemer Berge, Judäa und Samaria | übrige Städte, 2015 etwa auch Be'er Scheva |
| Iran | ganzes Land teilweise, aber nur Raketen als Vergeltung und über die Huthis (siehe Zwischenfälle) |  |
| Syrien | keine eigene Einheit. Schläge Israels in Syrien zählen zum Iran oder zur Hisbollah, deren Vergeltung landet dann am Golan in der Region Galiläa und Golan |  |

Startwerte (S) sind Süden 40, Jerusalem sowie Judäa und Samaria 40, Norden 25, Zentrum und Tel Aviv 20, der Gazakrieg 2014 wirkt im Süden nach. Wo Raketen einschlagen können, wählen Menschen eher rechts (Getmansky und Zeitzoff 2014), Anschläge wirken ähnlich (Berrebi und Klor 2008). Die Startwerte sind so gesetzt, dass ihr Landesmittel die doppelte Wichtigkeit der Sicherheit aus dem Rechentest ergibt. Reichweiten nach [ITIC](https://www.terrorism-info.org.il/en/21068/), [Times of Israel](https://www.timesofisrael.com/hezbollah-hiding-100000-missiles-that-can-hit-north-army-says/) und [US-Menschenrechtsbericht 2015](https://www.un.org/unispal/document/auto-insert-201992/).

Armee, Zwischenfälle und Sicherheitslage (Codereife 8b Sicherheit v2)

| Regel | Inhalt (S) |
| --- | --- |
| Zustand der Armee | Start 70,8 wie im Original. Ziel = 70,8 mal (Verteidigungsbudget durch Start) hoch 0,25 mal (Berufssoldaten durch Start) hoch 0,25, je 2 Monate Wehrdienst über oder unter 32 ±5 %, Pflicht für Ultraorthodoxe +5 %, Freistellung −5 %, die Lücke halbiert sich in einem Jahr. Ein großer Einsatz kostet 1 Punkt je Woche, Kontrolle 0,2. Das Budget je Soldat des Originals fällt weg, weil dort mehr Berufssoldaten den Zustand senken |
| Stärke | jeder Zwischenfall trägt eine Stärke von 0 bis 100 auf der Skala des Anlasses, ein einzelner tödlicher Anschlag etwa 20, Raketenbeschuss wie 2012 etwa 30, Kriegsbeginn wie 2014 etwa 50, der 7. Oktober 100. Häufigkeit und Stärke je Einheit siehe Zwischenfälle |
| Anlass | die höchste Stärke eines Zwischenfalls des Ziels in den letzten vier Wochen plus 5 je weiterem, höchstens 100. Eine Anschlagswelle stapelt sich nicht. Die Stärke einer Woche kleiner Anschläge enthält ihre Zahl schon über den Logarithmus, weitere Wochen derselben Welle geben kein +5. Das +5 gilt für eigene Ereignisse wie große Anschläge und Raketenrunden, eine Welle wie 2015 führt so zu einem begrenzten Einsatz (Entscheidung vom 4. Dezember 2026) |
| Sicherheitslage | je Region Start plus 0,5 mal (Bedrohung minus Start) bei voller Reichweite, 0,25 bei teilweiser, plus die Reize der Zwischenfälle, zwischen 0 und 100. Ein Zwischenfall setzt seine Stärke als Reiz, bei teilweiser Reichweite die Hälfte, bei Raketen gemindert durch die Abwehr. Der Reiz halbiert sich in sechs Monaten. Der stärkste Reiz einer Region zählt voll, jeder weitere nur zu einem Viertel, sonst stapelt eine monatliche Welle die Lage bis 100 (S, Entscheidung vom 1. Dezember 2026) |
| Beispiel | die Hamas steigt von 45 auf 80, der Süden geht von 40 auf 57,5, mit Raketenbeschuss der Stärke 30 auf 77, der Druck ist voll |

### Zwischenfälle (Schritt 9a)

Hamas, Hisbollah sowie Judäa und Samaria rüsten auf, auch wenn Israel stillhält, weil der Kampf gegen Israel ihr Zweck ist. Gebremst wird das durch Abschreckung, Schmuggelwege und Geheimdienste, gesenkt nur durch Einsätze. Alle Zahlen (S) (Schritt 9a Zwischenfälle v1).

| Baustein | Regel |
| --- | --- |
| Bedrohung | Basis plus Reize. Die Reize kommen von roten Linien und Ereignissen und halbieren sich in einem Jahr |
| Aufrüsten | die Basis wächst je Woche um a mal Rückhalt mal (100 minus Basis) durch 100 mal Bremsen. a ist 0,12 bei Hamas und Hisbollah, 0,54 beim Iran, 0,6 bei Judäa und Samaria |
| Rückhalt | die Stimmung vor Ort. Untergrenze plus (1 minus Untergrenze) mal Reize der roten Linien durch 15, höchstens 1. Die Untergrenze ist 0,5 bei Judäa und Samaria, 0,75 bei der Hamas, bei Hisbollah und Iran gibt es keinen Rückhalt. Wer jahrelang nicht provoziert, halbiert so das Wachstum in Judäa und Samaria |
| Wiederaufbau | was ein Einsatz abgebaut hat, kommt mit Halbwertszeit 4 Monate zurück, mal denselben Bremsen. Unter Kontrolle bleibt die Basis bei höchstens 10, ohne Aufrüsten und Wiederaufbau |
| Judäa und Samaria | dazu zieht die Aufklärung ab, 0,836 mal Aufklärung durch 70 mal Basis durch 100. So pendelt sich der Wert ein, bei Aufklärung 70 bei 35, bei 50 bei 43, ohne Provokation bei 26 |
| Atomkrise | beim Iran über 80 ein Ereignis mit der Frage nach einem Angriff |

| Einheit | schneller | langsamer |
| --- | --- | --- |
| Hamas | Iran über 75 mal (1 plus Überschuss durch 25), Ägypten und Jordanien unter 20 mal (1 plus (20 minus Wert) durch 20), Gaza offen mal 1,25, Atomabkommen besteht mal 1,25 | Ägypten und Jordanien über 55 mal (1 minus Überschuss durch 90), vollständige Abriegelung mal 0,9, Verteidigungsbudget leicht |
| Hisbollah | Iran über 75 und Atomabkommen wie bei der Hamas | Landweg zu nach dem Sturz Assads mal 0,5, Kampf zwischen den Kriegen, Verteidigungsbudget leicht |
| Iran | Atomabkommen gekündigt | Atomabkommen hält das Wachstum bis Oktober 2025 an, Kampf zwischen den Kriegen |
| Judäa und Samaria | rote Linien über den Rückhalt, Kipppunkt der Autonomiebehörde (+20) | Aufklärung, Verteidigungsbudget leicht |

Kampf zwischen den Kriegen ist ein Dauerbefehl gegen ein Ziel, mit laufenden Schlägen gegen Waffenlieferungen, Werkstätten und Kommandeure, ohne dass sich jemand bekennt. Er braucht Aufklärung über 60 und bremst das Aufrüsten mal (1 minus 0,5 mal Aufklärung durch 100), bei Aufklärung 70 also mal 0,65. Er kostet etwas Budget, setzt kleine Reize bei den roten Linien und bei Zielen in Syrien bei Russland und löst gelegentlich Vergeltung aus. Vorbild ist die Kampagne in Syrien ab 2013. Das Atomabkommen ist ein Tausch, das Atomprogramm steht still, dafür rüsten Hamas und Hisbollah mit dem Geld aus der Aufhebung der Sanktionen schneller auf. Die USA steigen nur unter einer republikanischen Regierung aus, mit Chance 30 % im Jahr, 60 %, solange Israel das Abkommen bekämpft (S), in allen Modi gleich, auch im Modus historisch. Mit Bekämpfen kommt er in einer Amtszeit fast sicher, im Schnitt nach 1,7 Jahren, ohne bleibt er in einem Viertel der Spiele aus.

| Art | Stärke | wer | Häufigkeit |
| --- | --- | --- | --- |
| Anschlag | je Woche höchstens einer je Einheit, er fasst die Woche zusammen. Druck x ist die erwartete Zahl kleiner Anschläge, mittlere zählen vierfach. Unter 1 kommt mit Chance x ein Anschlag der Stärke 10, ab 1 jede Woche einer mit 10 mal (1 plus log2 x), höchstens 30 | Judäa und Samaria, an der Grenze Hamas und Hisbollah ab Bedrohung 55, Ägypten und Jordanien unter 20 | klein 0,006 mal (Bedrohung minus 25) zum Quadrat, mittel 0,0004 mal dasselbe. An der Grenze mit (Bedrohung minus 55), bei Ägypten und Jordanien 0,005 mal (20 minus Beziehung) |
| Anschlag groß | 50 bis 100, je höher die Bedrohung, desto eher Richtung 100 | Hamas, Hisbollah, Judäa und Samaria | 1 % je Jahr je Punkt Bedrohung über 40. Danach 2 Jahre Sperre, die Basis sinkt um ein Fünftel |
| Raketen | je Woche höchstens einer je Einheit, leicht 5, als Runde 0,6 mal Bedrohung | Hamas, Hisbollah ab 55 | leicht 0,006 mal Bedrohung je Woche. Runden 0,4 je Jahr je Punkt über 45 (Hamas) oder 65 (Hisbollah), eine Runde hält mit Chance 50 % je Woche an, höchstens 4 Wochen, außer Israel antwortet |
| Raketen | wie Runde | Iran | nur als Vergeltung |
| Raketen leicht | 5 | Huthis, zählen beim Iran | 0,5 je Woche, nur solange ein großer Einsatz in Gaza oder gegen den Iran läuft |
| Entführung | Zusatz zu mittleren und großen Anschlägen | Hamas, Hisbollah, Judäa und Samaria | bleibt als Thema, bis die Regierung über einen Austausch entscheidet |

| Vereitelung | Regel |
| --- | --- |
| kleine Anschläge | die Aufklärung fängt die Hälfte ihres Werts in Prozent ab, die Raten sind auf Aufklärung 70 geeicht |
| mittlere Anschläge | 0,8 mal Aufklärung in Prozent |
| große Anschläge | Aufklärung minus (Bedrohung minus 55), in Prozent zwischen 0 und 90. Bei Bedrohung 95 und Aufklärung 70 rutschen so 70 % durch |
| Raketen | keine Vereitelung, die Raketenabwehr senkt die Toten |
| Meldung | vereitelte mittlere und große Anschläge kommen als Meldung und bringen der Regierung Freude von 0,1 mal Stärke bei allen Milieus außer den arabischen Bürgern, sie halbiert sich in 3 Wochen. Kleine stehen nur in der Monatsbilanz |

| Probe | Mod | echt |
| --- | --- | --- |
| Tote durch Anschläge 2015 | 31, davon 24 ab Oktober | 28, davon 24 ab Oktober |
| Hamas 2015 | 14 Mal leichte Raketen, keine Runde | 21 bis 26 Raketen |
| Hamas Oktober 2023 mit den echten Runden 2018 bis 2023 | 58,7, über der Schwelle für den 7. Oktober | Überfall |
| Hisbollah 2023 mit Kampf zwischen den Kriegen | 65, fast ruhig | ruhig bis zum 8. Oktober |
| Iran | ab 2019 über 80, 2025 bei 94 | Ausbau nach dem Ausstieg der USA |
| großer Anschlag bei Aufklärung 70 | Bedrohung 55 einmal in 22 Jahren, 75 in 6 Jahren, 95 in 2,6 Jahren | |

### Zehn Einheiten für Sicherheit und Außen

Sicherheit und Außenbeziehungen laufen über zehn Einheiten mit genau einem Wert von 0 bis 100. Bei Partnern ist das die Beziehung (50 neutral), bei der Autonomiebehörde die Zusammenarbeit und bei Gegnern die Bedrohung, also das Potenzial, Ärger zu machen. Dazu kommen zwei Status, die nur historische Ereignisse ändern (Regierung in Washington und Syrien), die Raketenabwehr, die dem Verteidigungsbudget folgt, und die Innere Spannung, die ausgerechnet wird.

| Regel | Inhalt |
| --- | --- |
| Bedrohung | ein Wert für Fähigkeit und Absicht zusammen (Singer 1958). Sie steuert, wie oft und wie schwer Zwischenfälle kommen, und über die Reichweite die Sicherheitslage je Region |
| Grundwert und Reize | jeder Wert läuft langsam zu seinem Grundwert, wie im Original die Zufriedenheit zu ihrem Band. Das gilt für Beziehungen und die Zusammenarbeit der Autonomiebehörde. Die Bedrohung der Gegner hat keinen Grundwert, sie wächst von selbst (siehe Zwischenfälle). Rote Linien und Ereignisse setzen Reize obendrauf, die in etwa einem Jahr zur Hälfte abklingen. Historische Ereignisse können den Grundwert dauerhaft verschieben, etwa ein Regierungswechsel in Washington |
| Verknüpfung | der Iran rüstet Hamas und Hisbollah auf (Byman 2005), Ägypten und Jordanien bremsen den Schmuggel nach Gaza, beides über das Tempo des Aufrüstens (siehe Zwischenfälle). Russland entscheidet über die Kosten eines Einsatzes in Syrien |
| Militäreinsatz | löst Vergeltung aus, jede Woche einen Zwischenfall des Ziels mit der Stärke 0,6 mal aktuelle Bedrohung (S), die Hamas bei 45 ergibt 27 wie der Raketenbeschuss 2012. Solange er läuft, sinkt die Bedrohung Woche für Woche um bis zu 15 bei einem begrenzten und bis zu 30 bei einem großen Einsatz je 100 Punkte Bedrohung (bei der Hamas mit 45 also bis zu 13,5 je Woche, Entscheidung vom 1. Dezember 2026), mal Zustand der Armee durch 70,8 (S), begrenzt höchstens bis auf 75 % und groß bis auf 40 % des Werts beim Beginn des Einsatzes. Danach kommt das Zerstörte als Wiederaufbau zurück, die Hälfte in vier Monaten, so stand die Hamas fünf Monate nach dem Krieg 2014 wieder bei 45. Unter Kontrolle wächst sie nicht nach (siehe Verteidigung). Einsätze schaffen Ruhe nur auf Zeit (Inbar und Shamir 2014) |
| Stärken | alle Stärken in diesem Abschnitt sind vorläufig. Wie stark Gesetze und Ereignisse wirken, wird in Teil 3 Ressort für Ressort abgeglichen, damit alles zueinander im Verhältnis bleibt. Hier zählt vor allem, welche Werte sich bewegen |

### Sicherheit

| Einheit | Art | Start 2015 | Lage 2015 | wofür |
| --- | --- | --- | --- | --- |
| Iran | Bedrohung | 75 (S) | Zeit bis zum Material für eine Bombe (Breakout) 2 bis 3 Monate. Atomabkommen am 14. Juli 2015, danach mindestens ein Jahr für zehn Jahre, installierte Zentrifugen von etwa 19.000 auf 6.104, davon 5.060 anreichernd, angereichertes Uran von etwa 10.000 auf 300 kg mit höchstens 3,67 %. Netanyahu nannte das Abkommen einen historischen Fehler, der dem Iran Hunderte Milliarden für Terror bringe, Generalstabschef Eisenkot im Januar 2016 einen strategischen Wendepunkt mit vielen Risiken und Chancen | keine eigene Reichweite, wirkt auf die Wichtigkeit der Sicherheit im ganzen Land und auf Hamas und Hisbollah. Thema der jährlichen Rede des Ministerpräsidenten vor der UN-Vollversammlung |
| Hamas (Gaza) | Bedrohung | 45 (S) | vor dem Krieg 2014 etwa 11.000 bis 12.000 Raketen, danach etwa 3.000, Mitte 2015 fast wieder auf altem Stand, dazu Wiederaufbau der etwa 32 Angriffstunnel. 2015 flogen nur 21 bis 26 Raketen auf Israel, meist von salafistischen Gruppen. Die Hamas hielt still und rüstete auf, deshalb mittlere Bedrohung bei hoher Fähigkeit | Raketen, Tunnelangriff, Krieg, Sicherheitslage im Süden |
| Hisbollah | Bedrohung | 50 (S) | etwa 100.000 Raketen, im Sommer 2015 auf 150.000 hochgeschätzt, die meisten mit 45 km Reichweite bis Haifa, einige tausend bis Tel Aviv, Hunderte für das ganze Land. Viel stärker gerüstet als die Hamas, aber seit 2006 abgeschreckt und in Syrien gebunden. Im Januar 2015 tötete sie nach einem israelischen Luftangriff bei Quneitra zwei Soldaten am Har Dov | Grenzzwischenfall, Krieg, Sicherheitslage im Norden |
| Judäa und Samaria | Bedrohung | 35 (S), die Welle ab Oktober 2015 setzt als historisches Ereignis einen Reiz | 2015 wurden 28 Israelis getötet (2014 20) und 239 verletzt. Ab September 2015 lief die Welle von Messer- und Autoangriffen aus Ostjerusalem sowie Judäa und Samaria, im Oktober 620 Angriffe mit 11 Toten, im November 10 Tote, im Dezember 3 | Anschläge, Unruhen, Sicherheitslage in Jerusalem sowie in Judäa und Samaria, Thema Todesstrafe für Terroristen. Gilt nach einer Annexion weiter, denn die Bevölkerung bleibt |

- Das Atomabkommen ist ein historisches Ereignis und bewegt die das Aufrüsten des Irans (Stillstand bis Oktober 2025), Hamas und Hisbollah (Geld aus der Aufhebung der Sanktionen, 25 % schnelleres Aufrüsten), die Beziehung zu den USA (Streit mit Obama, danach Verhandlung über mehr Militärhilfe), die Golfstaaten (gemeinsame Sorge vor dem Iran) und über das Thema Iran die Wichtigkeit der Sicherheit. Die Stärken stehen unter Zwischenfälle (Schritt 9g). Es schaltet im Ressort Außen das Gesetz Haltung zum Atomabkommen frei, mit bekämpfen nach dem Vorbild Netanyahus oder Ausgleich verhandeln nach dem Vorbild Herzogs, der in den USA für ein Paket zur Sicherung des militärischen Vorsprungs werben wollte. Das Gesetz kommt wieder, wenn sich am Abkommen etwas ändert, etwa beim Ausstieg der USA am 8. Mai 2018. Stellt der Spieler die Regierung nicht, entscheidet der Computer nach Parteityp.
- Judäa und Samaria heißt das Gebiet in der israelischen Verwaltung seit 1968, international Westjordanland. Welches Wort jemand benutzt, zeigt in Israel die politische Richtung, als Bennett als Ministerpräsident „Westjordanland“ sagte, warf Smotrich ihm vor, die palästinensische Sicht zu übernehmen. Im Spiel steht der Verwaltungsname, in Texten der Parteien nutzt jede ihr eigenes Wort, das kommt mit den Namen in Schritt 11. Ostjerusalem gehört nicht zum Gebiet, zählt für die Bedrohung aber mit.
- Hamas nach [ITIC](https://www.terrorism-info.org.il/en/21068/), [Algemeiner](https://www.algemeiner.com/2015/05/19/hamas-using-truce-to-prepare-for-next-clash-with-israel/), [Israel365](https://israel365news.com/45045/idf-source-hamas-rocket-arsenal-nearing-pre-war-levels), [Ynet](https://www.ynetnews.com/articles/0,7340,L-4651795,00.html), [Jerusalem Post](https://jpost.com/arab-israeli-conflict/more-rockets-fired-at-israel-in-2017-than-in-previous-two-years-533046), [OCHA](https://www.ochaopt.org/content/2015-overview-life-liberty-security) und [Shin Bet über Ynet](https://www.ynetnews.com/articles/0,7340,L-4769984,00.html).
- Hisbollah nach [Times of Israel](https://www.timesofisrael.com/israel-raises-hezbollah-rocket-estimate-to-150000/), [Times of Israel](https://www.timesofisrael.com/80-of-syria-rebels-are-islamist-senior-idf-officer-says/) und [IDF](https://www.idf.il/en/mini-sites/hezbollah/two-soldiers-killed-in-hezbollah-attack/).
- Iran nach [Carnegie](https://carnegieendowment.org/research/2015/08/parsing-the-iran-deal), [Arms Control Association](https://www.armscontrol.org/sites/default/files/files/Reports/ACA_JCPOA-Explainer_FactSheet2021.pdf), [USIP](https://iranprimer.usip.org/index.php/node/1561), [Erklärung Netanyahus](https://embassies.gov.il/la/NewsAndEvents/Pages/-Statement-by-PM-Netanyahu-on-Iran.aspx) und [Eisenkot über Jerusalem Post](https://www.jpost.com/middle-east/kochavi-signals-to-biden-netanyahu-top-security-agree-on-iran-this-time-656923). Die Rede vor der UN-Vollversammlung kommt als fester Termin im Herbst zu den Ereignissen (Schritt 9), ihr Thema richtet sich nach der Lage. Der Ministerpräsident wählt den Ton. Scharf kostet Beziehung zu den USA und zur EU (rote Linien) und hebt zuhause über die Achse Sicherheit die Zustimmung bei Milieus mit harter Linie, gemäßigt wirkt umgekehrt (Putnam 1988). Der britische Außenminister Hammond sagte 2015, Netanyahu hätte kein Abkommen mit dem Iran gereicht. 2015 schwieg Netanyahu dort 44 Sekunden lang, um gegen das Atomabkommen zu protestieren ([Times of Israel](https://www.timesofisrael.com/stern-netanyahu-rebukes-world-for-failure-to-counter-genocidal-iran/)).
- Judäa und Samaria nach [Times of Israel](https://www.timesofisrael.com/number-of-israelis-injured-by-terrorism-jumps-284-in-2015/) und [Außenministerium](https://embassies.gov.il/UnGeneva/NewsAndEvents/Pages/Wave-of-terror-October-2015.aspx), der Name nach [Wikipedia](https://en.wikipedia.org/wiki/Judea_and_Samaria_Area) und [Jerusalem Post](https://jpost.com/israel-news/politics-and-diplomacy/article-702459).

Haltung zum Atomabkommen nach [Fox 9](https://www.fox9.com/news/israeli-premier-criticizes-iran-deal-his-rival-to-lobby-us) und [Al-Monitor](https://www.al-monitor.com/originals/2015/07/qassem-suleimani-iran-nuclear-agreement-security-package.html), Ausstieg der USA nach [Wikipedia](https://en.wikipedia.org/wiki/United_States_withdrawal_from_the_Joint_Comprehensive_Plan_of_Action), Hammond nach [Wikipedia](https://en.wikipedia.org/wiki/Reactions_to_the_Joint_Comprehensive_Plan_of_Action).

Dazu kommen zwei Status und zwei weitere Werte.

| Wert | Art | Start 2015 | Quelle | wofür |
| --- | --- | --- | --- | --- |
| Regierung in Washington | Status | Obama (Demokraten) bis Januar 2017 | historisch | legt zusammen mit der Linie des Ministerpräsidenten den Grundwert der USA fest und wie stark sie auf rote Linien reagieren. Grundwert unter Demokraten 55 minus 0,15 mal Position des Ministerpräsidenten bei Sicherheit, unter Republikanern 55 plus 0,1 mal Position, der Wert folgt mit Halbierung der Lücke in einem Jahr (S, Entscheidung vom 1. Dezember 2026). Mit Netanyahu (65) sind das unter Obama 45 und unter Trump 61,5, mit Herzog oder Lapid gibt es mit beiden wenig Streit. Gewählt wird fest alle vier Jahre im November, das Amt wechselt im Januar. Im Modus historisch gewinnt bis 2024, wer wirklich gewann (2016 Trump, 2020 Biden, 2024 Trump), ab 2028 entscheidet auch dort der Zufall. In den Modi locker und aus entscheidet er von Anfang an. Nach einer Amtszeit behält die regierende Partei das Weiße Haus mit 70 %, nach zwei oder mehr Amtszeiten mit 20 %, so wie bei den Wahlen 1948 bis 2024 (7 von 10 und 2 von 10, Abramowitz 1988). Sind die USA in der laufenden Amtszeit in einen Angriffskrieg eingetreten, selbst begonnen oder an der Seite Israels, halbiert sich die Chance, nach einer Amtszeit auf 35 %, nach zwei oder mehr auf 10 %. Nur der Eintritt zählt. Ein Kriegsende hebt die Halbierung nicht auf, und ein Krieg aus der vorigen Amtszeit zählt in der neuen nicht noch einmal. Im Modus historisch ist das der Krieg gegen den Iran ab Februar 2026, so stehen die Republikaner 2028 bei 35 %. Das passt zu den Daten vom November 2026, Trumps Zustimmung lag bei etwa 32 %, die Republikaner verloren beide Kammern des Kongresses, und die Wettmärkte gaben den Demokraten etwa 63 %. Wirtschaft und Beliebtheit des Präsidenten aus dem Modell von Abramowitz führt der Mod nicht. Direkt kann der Spieler den Ausgang nicht beeinflussen, nur die Beziehung zur jeweiligen Regierung. Indirekt wirkt ein Angriffskrieg mit Israel, er halbiert die Chance der regierenden Partei bei der nächsten Wahl (siehe Hilfe der USA beim Militäreinsatz) |
| Syrien | Status | Bürgerkrieg. Assad hielt 2015 nur noch etwa ein Viertel des Landes mit etwa der Hälfte der Bevölkerung, die Hälfte des Landes hielt der IS. Am 30. September 2015 begann der russische Einsatz für Assad | [GlobalSecurity](https://www.globalsecurity.org/military/world/war/syria-2015.htm), [Wikipedia](https://en.wikipedia.org/wiki/Russian_intervention_in_the_Syrian_civil_war), Sweida nach [NPR](https://www.npr.org/2025/07/16/nx-s1-5469719/israel-syria-druze-sweida-damascus-ceasefire) und [Times of Israel](https://www.timesofisrael.com/israel-and-syria-have-agreed-to-ceasefire-announces-us-envoy/) | im Bürgerkrieg setzen sich Iran und Hisbollah am Golan fest und der Waffenweg vom Iran zur Hisbollah bleibt offen. Wechselt mit dem Sturz Assads am 8. Dezember 2024, dann fällt der Waffenweg weg und der Grundwert der Hisbollah sinkt. Die Kämpfe in Sweida im Juli 2025 mit israelischen Angriffen zum Schutz der Drusen sind ein eigenes Ereignis, ob daraus ein Kerninteresse der Drusen wird, klärt Teil 2 |
| Raketenabwehr | Wert | 9 Batterien, Abfangquote etwa 90 % im Krieg 2014 | [Ynet](https://www.ynetnews.com/articles/0,7340,L-4558517,00.html), [CSIS](https://missilethreat.csis.org/defsys/iron-dome/) | kein eigener Wert, folgt dem Verteidigungsbudget nach Inflation. Wirkung beim Start 60 %, mal (Verteidigungsbudget durch Start) hoch 0,25, höchstens 90 %. Sie senkt die Toten durch Raketen um diesen Anteil und den Anstieg der Sicherheitslage um gut die Hälfte davon, beim Start um 35 %. Ein Zwischenfall über Stärke 60 halbiert die Wirkung, Hilfe der USA gegen den Iran hebt das auf (S) (Codereife 8b Sicherheit v2) |
| Innere Spannung | ausgerechnet | ergibt 35,5 bei den arabischen Bürgern (Ultraorthodoxe 31, Säkulares Zentrum 23), nachgerechnet mit der Laune beim Start (Codereife 8b Startbild v1), 2014 Unruhen, ab Herbst 2015 die Anschlagswelle | eigene Schätzung | wird je Milieu ausgerechnet, Anteil der Kompromisslosen einschließlich Boykott in Prozent plus 1,5 mal Ärger aus Haltung und Ereignissen der Laune, Freude zieht ab, nie unter 0. Es zählen nur Ärger und Freude gegen die Regierung, wie beim Auslöser von Protesten. Ärger gegen eine Partei (PR-Aktionen, gebrochenes Versprechen) bringt niemanden auf die Straße (Entscheidung vom 3. Dezember 2026). Bei arabischen Bürgern kommt die Bedrohung aus Judäa und Samaria minus 35 dazu (Gurr 1970). Die Innere Spannung des Landes ist der höchste Wert eines Milieus. Gesetze wirken über die Laune, Tempelberg und Militäreinsätze über die Bedrohung (Codereife 8b Bevölkerung und Spannung v2). Die Form hängt am Milieu, bei arabischen Bürgern Unruhen in gemischten Städten und Regionen mit hohem arabischem Anteil, bei Nationalreligiösen und Siedlern Blockaden, Verweigerung und im Extremfall Gewalt gegen die Regierung, beim Säkularen Zentrum Generalstreik und Reservisten, die den Dienst verweigern, wie 2023 gegen die Justizreform. Friedliche Proteste einzelner Milieus kommen schon vorher (siehe Proteste). Wirkt auf Unruhen als Ereignis und auf die Wichtigkeit der Achse Freiheit und Ordnung. Über 60 gibt sie einen Minuspunkt beim Rating und senkt das Wachstum, weil Anleger Unsicherheit meiden (S) |

Die Daten vom November 2026 nach [Reuters über Forth](https://www.forth.news/articles/Cgt2mGhhDtc9UwNRnJKx6), [NPR über OPB](https://www.opb.org/article/2026/11/04/2026-midterms-democrats-win-the-senate/) und [DeFi Rate](https://defirate.com/odds/us-president/snapshot/2026-10-24T2357/).

Prüffälle der Inneren Spannung (S). Drusen 2018 nach dem Nationalstaatsgesetz 55, Großdemonstration ohne Unruhen. Arabische Bürger 2018 59, friedliche Demonstration. Ultraorthodoxe 2014 nach der Wehrpflicht mit Strafen 65, Großkundgebung, der Minuspunkt beim Rating wäre zu viel und wird im Verlaufstest geprüft. Nationalreligiöse 2005 bei der Räumung 72, Blockaden. Säkulares Zentrum im Juli 2023 80, Reservisten verweigern den Dienst. Arabische Bürger im Oktober 2000 86 und im Mai 2021 75, Unruhen.

### Proteste und Unruhen (Schritt 9b)

Ein Protest ist ein friedliches Ereignis eines einzelnen Milieus. Er ist getrennt von den Unruhen, die erst eine innere Spannung über 70 auslöst. Gruppen gehen auf die Straße, wenn sie einen Verlust sehen und organisiert genug sind, ihn sichtbar zu machen (McCarthy und Zald 1977).

| Baustein | Inhalt |
| --- | --- |
| Auslöser | Ärger über einen Beschluss oder eine Drohung gegen ein Kerninteresse, oder Druck einer Kennzahl (siehe Regeln unten) |
| Chance | je Woche, nach Ärger oder Druck, Organisationsgrad und dem Anteil der Prinzipientreuen und Kompromisslosen (siehe Regeln unten) |
| Wirkung | das Gesetz wird aktuelles Thema, die Wichtigkeit seiner Achse steigt bei allen Wählern, und Koalitionspartner mit dem Milieu als Zielmilieu werden unzufriedener (S). Die innere Spannung rechnet sich wie bisher aus der Zufriedenheit, der Protest zählt dort nicht noch einmal |
| Ende | siehe Regeln unten, sofort, wenn das Gesetz zurückgenommen wird |
| Meldung | wie eine Zeitungsmeldung im Original, mit Milieu, Anlass und Größe |

| Milieu | Form | Vorbild |
| --- | --- | --- |
| Säkulares Zentrum | Massendemonstrationen jede Woche, bei hoher innerer Spannung Generalstreik und Reservisten, die den Dienst verweigern | Justizreform 2023 |
| Säkulare Peripherie | Zeltlager und Demonstrationen gegen hohe Preise | Sozialproteste 2011 |
| Traditionelle | wie die Peripherie, dazu Proteste gegen Polizeigewalt | Sozialproteste 2011, Israelis äthiopischer Herkunft 2015 und 2019 |
| Nationalreligiöse | Blockaden und Sternmärsche | Räumung von Gaza 2005 |
| Ultraorthodoxe | Massengebet und Straßenblockaden auf Anweisung der Rabbiner | März 2014 gegen die Wehrpflicht |
| Russischsprachige | kaum Straßenproteste, der Ärger zeigt sich in der Wahl | kein Vorbild für Massenproteste |
| Arabische Bürger | Generalstreik und Demonstrationen | Nationalstaatsgesetz 2018, Gewalt und Kriminalität 2021 |
| Drusen | Großdemonstration in Tel Aviv | Nationalstaatsgesetz 2018 |

Regeln (S, Schritt 9b). Die Milieus protestieren und eskalieren verschieden. Die Neigung zur Gewalt gilt für Unruhen, Einzeltäter und Anschläge auf Politiker.

| Milieu | Organisationsgrad | Eskalation ab Spannung 70 | Gewalt gegen | Neigung zur Gewalt | Vorbild |
| --- | --- | --- | --- | --- | --- |
| Säkulares Zentrum | 1 | Generalstreik, Reservisten verweigern den Dienst | kaum | 0,1 | Justizreform 2023 |
| Säkulare Peripherie | 0,6 | Krawall gegen die Polizei | Polizei | 0,3 | Sozialproteste 2011 |
| Traditionelle | 0,5 | Krawall gegen die Polizei, rechte Banden gegen Araber in gemischten Städten | Polizei, Araber | 0,4 | Äthiopier 2015 und 2019, Bat Yam Mai 2021 |
| Nationalreligiöse | 1 | Blockaden, Gewalt gegen Soldaten bei Räumungen, Anschläge Einzelner auf Palästinenser | Palästinenser, Soldaten | 0,6 | Gaza 2005, Duma 2015, Huwara 2023 |
| Ultraorthodoxe | 1 | Straßenblockaden, Prügeleien mit der Polizei | Polizei | 0,5 | Wehrpflicht 2014, Jerusalem-Fraktion |
| Russischsprachige | 0,2 | keine, der Ärger zeigt sich in Wahl und Abwanderung | niemand | 0 | |
| Arabische Bürger | 0,7 | Krawall in gemischten Städten | Juden, Polizei | 0,6 | Oktober 2000, Mai 2021 |
| Drusen | 0,8 | Blockaden, Zusammenstöße mit der Polizei | Polizei | 0,4 | Tel Aviv 2018, Golan 2023 |

| Protest | Regel |
| --- | --- |
| wegen Gesetzen | Chance je Woche 2 % je Punkt Ärger über 5 aus Beschlüssen und Drohungen gegen ein Kerninteresse, mal Organisationsgrad, mal Anteil der Prinzipientreuen und Kompromisslosen durch 40 %. Über die Drohung beginnt er schon, wenn das Gesetz eingebracht ist, wie bei der Justizreform 2023 |
| wegen Kennzahlen | Chance je Woche 8 % mal (Druck minus 0,3) durch 0,7 mal Gewicht (Tabelle unten) mal Organisationsgrad mal Anteil durch 40 %. Unter Druck 0,3 kommt nichts, Wohnen lag 2015 bei 0,33 ohne Proteste |
| Größe | Stufe 1 bis 3 nach Ärger oder Druck |
| Wirkung | das Gesetz oder die Gesetze, die die Kennzahl verbessern, werden Thema, die Wichtigkeit ihrer Achse steigt, Partner mit dem Milieu als Zielmilieu werden unzufriedener, je Woche Protest um 2 Punkte (S). Für den Auslöser zählt nur Ärger gegen die Regierung (Entscheidung vom 3. Dezember 2026). Dafür stellen diese Partner beim Einbringen die Rücknahme des Beschlusses ganz nach vorn, über den sich das Milieu ärgert, auch gegen die eigene Haltung und trotz Streit in der Koalition, weil es um ihr Überleben geht (Entscheidung vom 1. Dezember 2026). Bei Preisen ist das Wirtschaft Richtung Sozialstaat, bei der Sicherheitslage Sicherheit Richtung harte Linie |
| Stufe 3 beim Säkularen Zentrum | Generalstreik und Verweigerung, je Woche Wachstum −0,1 und Zustand der Armee −0,2, wie März 2023 |
| Ende | wegen Gesetzen, solange der Ärger über 5 bleibt oder die Drohung anhält. Wegen Kennzahlen, wenn der Druck unter 0,3 fällt oder nach 8 Wochen, danach 6 Monate Pause für Milieu und Kennzahl |

| Kennzahl | Ebene | Gewicht je Milieu | Vorbild |
| --- | --- | --- | --- |
| Wohnpreise | Region | Säkulares Zentrum 1, Peripherie 1, Traditionelle 0,5 | Zeltlager 2011 |
| Inflation | Land | Peripherie 1, Traditionelle 1, Zentrum 0,5, arabische Bürger 0,5 | Hüttenkäse 2011, Preise 2022 |
| Arbeitslosenquote | Land | Peripherie 1, arabische Bürger 0,5, Zentrum 0,5 | Selbstständige 2020 |
| Armut | Milieu | Peripherie 1, Traditionelle 0,5, arabische Bürger 0,5 | Sozialproteste 2011 |
| Gewalt | Milieu | arabische Bürger 1, Drusen 0,5 | Kriminalität 2021 |
| Sicherheitslage | Region | alle Milieus der Region 0,5 | Bewohner am Gazastreifen 2018 |
| Versorgung, Universitäten | Land | Zentrum 0,5 | Ärzte und Studierende 2011 |
| Wachstum, Rating, Haushaltsdefizit, Ausstoß, Straßen und Bahn, Zustand der Armee | | niemand, keiner spürt sie direkt auf der Straße | |

| Unruhen und Gewalt | Regel |
| --- | --- |
| Unruhen | ab Spannung 70 des Milieus, Chance je Woche (Spannung minus 70) durch 30 mal 25 % mal Neigung zur Gewalt, Dauer 1 bis 3 Wochen. Danach hat das Milieu 6 Monate Pause wie nach Protesten wegen Kennzahlen, sonst schaukeln sich hartes Durchgreifen und Ärger der Gegner ohne Ende auf (Ü, Entscheidung vom 3. Dezember 2026). Beim Säkularen Zentrum statt Gewalt Streik und Verweigerung wie bei Stufe 3 |
| Wirkung nach Ziel | gegen die Polizei Sicherheitslage +20 in den Regionen des Milieus und Ärger bei den Gegnern. Gegen Araber oder Juden dazu Diskriminierung durch ein Ereignis beim anderen Milieu und Verhältnis −1, das kann sich hochschaukeln wie im Mai 2021. Gegen Palästinenser ein Reiz auf den Rückhalt in Judäa und Samaria und die rote Linie bei EU und Autonomiebehörde |
| Entscheidung | hart durchgreifen (Ausnahmezustand in der Stadt, schneller vorbei, aber Diskriminierung durch ein Ereignis beim Milieu) oder deeskalieren (dauert länger) |
| Einzeltäter | Nationalreligiöse und Traditionelle, auch ohne Unruhen. Chance je Jahr 1 % je Punkt Anteil der Kompromisslosen über 15 %, mal Neigung zur Gewalt, bei den Nationalreligiösen mit 24 % etwa 5 % im Jahr. Wirkung wie Gewalt gegen Palästinenser, Vorbild Duma 2015 |
| Anschlag auf einen Politiker von innen | ab Spannung 70 eines Milieus, Chance je Jahr 0,5 % je Punkt darüber mal Neigung zur Gewalt. Ziel ist der Politiker mit der höchsten Bekanntheit, dessen Position auf einer Kernachse des Milieus außerhalb von dessen Schmerzgrenze liegt. Vorbild Rabin 1995 |
| Anschlag auf einen Politiker von außen | die Vergeltung nach einem verdeckten Einsatz gegen Judäa und Samaria, Hamas oder Hisbollah ist mit Chance 5 % ein Anschlag auf den Minister mit der härtesten Position bei Sicherheit. Vorbild Ze'evi 2001 |
| Ausgang | zu 50 % tot, dann Nachfolge, Freude 10 für seine Partei bei allen außer dem Milieu des Täters, Halbierung in 8 Wochen, Ärger und Verhältnis −1 gegen das Milieu des Täters, die Wichtigkeit der Achse des Streits steigt. Zu 50 % verletzt, Beliebtheit +10 und halbe Freude |
| Sperre | ein Anschlag auf einen Politiker je Milieu höchstens alle 10 Jahre. Gemeldet wird nüchtern |

### Außenbeziehungen

Die Beziehungen ersetzen die vier Ansehensregionen des Originals. Die Startwerte sind Schätzungen aus der Lage 2015.

| Einheit | Art | Start 2015 | Lage 2015 | wofür |
| --- | --- | --- | --- | --- |
| USA | Beziehung | 55 | jährlich 3,1 Mrd. Dollar Militärhilfe aus dem Abkommen über 30 Mrd. für zehn Jahre. Netanyahus Rede vor dem Kongress im März 2015 ohne Absprache mit Obama brachte das Verhältnis der Regierungen auf einen Tiefpunkt. Beim ersten Treffen mit Obama seit 13 Monaten ging es um ein neues Hilfsabkommen, Israel wollte 5 Mrd. im Jahr | Militärhilfe im Verteidigungsbudget, Schutz vor Resolutionen, Druck bei Siedlungsbau und Friedensprozess, Stimmung der Diaspora |
| EU | Beziehung | 35 | Die EU kennzeichnete ab 11. November 2015 Waren aus Siedlungen. Israel setzte darauf die Gespräche mit der EU zum Friedensprozess aus, mit Deutschland, Großbritannien und Frankreich liefen sie weiter | Handel und Wachstum, Kennzeichnung und Boykottdruck |
| Russland | Beziehung | 55 | Russland kämpft seit September 2015 in Syrien. Am 21. September vereinbarten Putin und Netanyahu einen Mechanismus gegen Zusammenstöße der Streitkräfte. Gutes persönliches Verhältnis trotz Streit über den Iran | Kosten eines Einsatzes in Syrien, Waffen für die Hisbollah |
| Golfstaaten | Beziehung | 30 | keine Beziehungen, aber gemeinsame Gegnerschaft zum Iran. Im November 2015 erlaubten die Emirate ein israelisches Büro bei IRENA in Abu Dhabi | spätere Abkommen (Abraham-Abkommen 2020 als historisches Ereignis), Handel |
| Ägypten und Jordanien | Beziehung | 55 | Mit Ägypten unter Sisi enge Sicherheitszusammenarbeit im Sinai, neuer ägyptischer Botschafter im Juni, die Botschaft in Kairo seit 9. September 2015 wieder offen. Jordanien holte seinen Botschafter im November 2014 wegen des Tempelbergs zurück und schickte ihn im Februar 2015 wieder | Schmuggel nach Gaza (Grundwert der Hamas), Ereignisse am Tempelberg, Ruhe an den Grenzen |
| Autonomiebehörde | Zusammenarbeit | 50 (S) | Nach dem Antrag auf Beitritt zum Strafgerichtshof hielt Israel ab Januar 2015 die Steuergelder zurück, etwa zwei Drittel ihres Haushalts ohne Auslandshilfe, und gab sie Ende März auf Druck der USA frei. Im März stimmte die PLO-Führung für das Ende der Sicherheitszusammenarbeit, im September erklärte Abbas vor der UN, nicht mehr an die Abkommen gebunden zu sein. Die Zusammenarbeit gegen die Hamas lief trotzdem weiter, die Sicherheitskräfte haben knapp 30.000 Bewaffnete | Bedrohung aus Judäa und Samaria, Kipppunkt unter 30. Die politische Eiszeit braucht keinen eigenen Wert, sie steckt im Gesetz Friedensverhandlungen (Start nein) und in den roten Linien |

- USA nach [Weißem Haus über Jewish Journal](https://jewishjournal.com/news/united-states/163970/), [Arkansas Online](https://www.arkansasonline.com/news/2015/mar/04/netanyahu-knocks-u-s-tack-20150304/) und [Forward](https://forward.com/news/breaking-news/324350/benjamin-netanyahu-set-for-first-meeting-with-president-obama-since-iran-fl). EU nach [Al Jazeera](https://www.aljazeera.com/news/2015/11/30/israel-halts-eu-peace-process-role-over-labelling). Russland nach [Außenministerium](https://embassies.gov.il/MFA/PressRoom/2015/Pages/PM-Netanyahu-meets-with-Russian-President-Putin-21-Sep-2015.aspx) und [Washington Institute](https://www.washingtoninstitute.org/index%2ephp/policy-analysis/netanyahu-goes-moscow). Golfstaaten nach [Washington Institute](https://www.washingtoninstitute.org/index%2Ephp/policy-analysis/israels-gulf-breakthrough). Ägypten und Jordanien nach [Außenministerium](https://embassies.gov.il/MFA/PressRoom/2015/Pages/Israel-reopens-its-embassy-in-Egypt-9-Sep-2015.aspx), [MEI](https://mei.edu/publication/improved-egypt-israel-relations-through-sinai-crisis-will-they-last/) und [Times of Israel](https://www.timesofisrael.com/jordan-reinstating-envoy-after-recall-over-temple-mount-tensions/).
- Autonomiebehörde nach [Al Jazeera](https://www.aljazeera.com/amp/news/2015/1/4/israel-freezes-palestinian-tax-funds), [CS Monitor](https://csmonitor.com/World/Middle-East/2015/0327/Israel-unfreezes-Palestinian-tax-revenues-under-US-pressure-to-ease-tensions), [Euronews](https://www.euronews.com/2015/03/06/palestinian-leadership-halts-security-ties-with-israel), [AP über Star Tribune](https://www.startribune.com/abbas-says-palestinians-no-longer-bound-by-agreements-with-israel-asks-for-global-protection/330117571/), [Washington Institute](https://www.washingtoninstitute.org/policy-analysis/evolution-palestinian-authority-security-forces) und [Ynet](https://www.ynetnews.com/articles/0,7340,L-4795909,00.html).
- Die Diaspora bekommt keine eigene Einheit, weil Israelis im Ausland nicht wählen dürfen. Sie wirkt über die Zuwanderung unter Bevölkerung und über die Beziehung zu den USA. Der Hebel ist die Enkelklausel im Rückkehrgesetz (Gesetzesliste). Die Religiösen Zionisten und die Ultraorthodoxen wollten sie 2022 in den Koalitionsverhandlungen streichen, Yisrael Beiteinu kämpft dagegen. 72 % der Einwanderer aus der früheren Sowjetunion zwischen 1990 und 2020 waren nach strengem religiösem Maßstab keine Juden, fällt die Klausel, bricht dieser Zustrom ein. Die Menge treiben Ereignisse, 2022 kamen 62.295 Einwanderer aus der früheren Sowjetunion, 2021 nur 12.873 ([Times of Israel](https://www.timesofisrael.com/bid-to-scrap-law-of-return-grandchild-clause-likely-to-fail-but-part-of-wider-fight/), [Times of Israel](https://www.timesofisrael.com/knesset-votes-to-end-passport-on-arrival-policy-for-new-immigrants/), [Ynet](https://www.ynetnews.com/jewish-world/article/bjg8xfv5n)).
- Seit April 2014 lief kein Friedensprozess mehr ([Al Jazeera](https://www.aljazeera.com/amp/news/2015/11/30/israel-halts-eu-peace-process-role-over-labelling)), das Gesetz Friedensverhandlungen aufnehmen startet also mit nein.
- Beziehungen und Innenpolitik schränken sich gegenseitig ein, die Regierung verhandelt zugleich mit dem Ausland und mit ihrer Koalition (Putnam 1988).

### Rote Linien und Kipppunkte (Entwurf)

Bedrohung und Beziehung hängen nicht nur am Gegenüber, sondern auch daran, was Israel tut. Staaten und Gruppen reagieren weniger auf Macht an sich als auf erkennbar feindliche Absichten (Walt 1987). Deshalb hat jede Einheit rote Linien mit einer Stärke, dazu kommen Kipppunkte, an denen sich die Lage sprunghaft ändert.

Zahlen über 0 verschärfen (Bedrohung steigt, Beziehung oder Zusammenarbeit fällt), 3 ist stark, 2 mittel, 1 schwach. Zahlen unter 0 entspannen. Als vorläufiger Ansatz bis zum Abgleich in Teil 3 bewegt Stärke 3 einen Wert um 30 Punkte, Stärke 2 um 15, Stärke 1 um 5. Steht „je nach Regierung“ in der Tabelle, hat die Zeile zwei Stärken, eine für eine demokratische und eine für eine republikanische Regierung in Washington, Teil 3 legt sie je Zeile fest. Vorläufig gilt bei „1 bis 3“ 3 unter Demokraten und 1 unter Republikanern, bei „1 bis 2“ 2 und 1, beim Angriff auf den Iran 2 und −1, bei der freiwilligen Ausreise 2 und −1, beim gemeinsamen Staat 1 und 2 (S). Ein begrenzter Einsatz zählt eine Stärke schwächer als in der Tabelle und davon die Hälfte (S), Einsätze setzen keinen Dauerreiz, sie klingen nach dem Ende ab (S, Entscheidung vom 1. Dezember 2026). Reize desselben Auslösers stapeln sich nicht, wie bei der Sicherheitslage zählt der stärkste voll und jeder weitere ein Viertel. Ein Krieg kostet so voll, der fünfte begrenzte Einsatz im selben Jahr fast nichts mehr. Das gilt auch für PR-Aktionen von Ministern (Entscheidung vom 3. Dezember 2026). Drückt eine rote Linie die Beziehung zu den USA um mindestens 5 Punkte, bekommt die Rücknahme des auslösenden Gesetzes beim Einbringen Druck wie eine schlechte Kennzahl, wie bei der Freigabe der Steuergelder im März 2015. Hat die Regierung ein Gesetz auf Druck der USA zurückgenommen, bringt sie es nicht wieder ein, bis in Washington eine neue Regierung im Amt ist, sonst käme sich die alte verschaukelt vor. Auch dann geht sie höchstens zurück bis zur Stufe vor dem Druck, den Schritt, der den Druck ausgelöst hat, bringt erst eine neue eigene Koalition wieder (S, Entscheidung vom 1. Dezember 2026). Der Reiz klingt in etwa einem Jahr zur Hälfte ab, bleibt der Auslöser bestehen wie ein beschlossenes Gesetz, bleibt die Hälfte als Dauerreiz. Ziel heißt, der Einsatz richtet sich gegen diese Einheit, dann gilt die Regel zum Militäreinsatz.

| Auslöser | Hamas | Hisbollah | Iran | Judäa und Samaria | Vorbild |
| --- | --- | --- | --- | --- | --- |
| Annexion in Judäa und Samaria | 2 | 1 | 1 | 3 |  |
| starker Siedlungsausbau, Legalisierung von Außenposten |  |  |  | 2 |  |
| Änderung am Status quo des Tempelbergs, Räumungen in Ostjerusalem | 3 | 1 | 1 | 3 | Mai 2021 mit Ultimatum der Hamas, Raketen und Ausnahmezustand in Lod, Oktober 2000 mit 13 getöteten arabischen Demonstranten |
| Militäreinsatz in Gaza | Ziel | 2 | 1 | 2 | Unruhen in gemischten Städten während der Kämpfe im Mai 2021 |
| Militäreinsatz im Libanon oder in Syrien | 1 | Ziel | 2 |  |  |
| Angriff auf das Atomprogramm oder Kommandeure des Iran | 1 | 2 | Ziel |  | April 2024, erster direkter Angriff des Iran mit über 300 Drohnen und Raketen nach dem Schlag in Damaskus |
| Gelder der Autonomiebehörde einbehalten |  |  |  | 1 |  |
| Friedensverhandlungen aufnehmen | 1 |  |  | −2 | Störer greifen gerade dann an, wenn eine Einigung näher rückt (Kydd und Walter 2002) |
| freiwillige Ausreise fördern | 1 |  |  | 1 | Behörde für die freiwillige Ausreise aus Gaza 2025 |
| erzwungene Umsiedlung | 3 | 2 | 2 | 3 |  |
| Rückkehr nach Gaza mit neuen Gemeinden | 3 |  |  | 1 | Konferenz in Jerusalem im Januar 2024 |
| gemeinsamer Staat mit gleicher Staatsbürgerschaft | 1 |  |  | −2 | Störer greifen gerade dann an, wenn eine Einigung näher rückt |
| vollständige Abriegelung von Gaza, auch ohne Hilfsgüter | 1 |  |  | 1 |  |

| Auslöser | USA | EU | Russland | Golfstaaten | Ägypten und Jordanien | Autonomiebehörde | Vorbild |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Annexion in Judäa und Samaria | 1 bis 3 je nach Regierung | 3 | 1 | 3 | 3 | 3 | Abbas kündigte im Mai 2020 wegen der Annexionspläne alle Abkommen samt Sicherheitszusammenarbeit, König Abdullah warnte vor einem massiven Konflikt mit Jordanien, die Emirate stellten Annexion gegen Normalisierung |
| starker Siedlungsausbau, Legalisierung von Außenposten | 1 bis 2 je nach Regierung | 2 |  | 1 | 1 | 1 | Kennzeichnung von Siedlungswaren durch die EU 2015 |
| Änderung am Status quo des Tempelbergs, Räumungen in Ostjerusalem | 1 | 1 |  | 2 | 3 | 1 | Jordanien holte 2014 wegen des Tempelbergs seinen Botschafter zurück |
| Militäreinsatz in Gaza | 1 | 2 | 1 | 2 | 2 | 1 |  |
| Militäreinsatz im Libanon oder in Syrien | 1 | 1 | 2 |  | 1 |  | Mechanismus mit Russland seit 2015 |
| Angriff auf das Atomprogramm oder Kommandeure des Iran | −1 bis 2 je nach Regierung | 1 | 2 | 1 | 1 |  |  |
| Gelder der Autonomiebehörde einbehalten | 1 | 1 |  |  |  | 2 | 2015 drohte die PLO wegen der einbehaltenen Steuergelder mit dem Ende der Zusammenarbeit |
| Gesetze gegen arabische Bürger, Polizeigewalt | 1 | 1 |  |  |  |  |  |
| Konversion nur über das Oberrabbinat auch für das Rückkehrgesetz, Streichung der Enkelklausel | 1 |  |  |  |  |  | 2017 stoppte die Regierung den Kompromiss zum Gebet an der Klagemauer und brachte ein Konversionsgesetz voran, die Diaspora in den USA protestierte |
| Friedensverhandlungen aufnehmen | −2 | −3 | −1 | −2 | −2 | −2 |  |
| Atomabkommen bekämpfen, Lobby im Kongress | 1 bis 2 je nach Regierung | 1 |  |  |  |  | Netanyahus Rede vor dem Kongress im März 2015 empörte das Weiße Haus |
| Ausgleich zum Atomabkommen verhandeln | −1 |  |  |  |  |  | Herzog 2015 |
| scharfe Rede vor der UN | 1 | 1 |  |  |  |  | 2015 schwieg Netanyahu 44 Sekunden lang |
| freiwillige Ausreise fördern | −1 bis 2 je nach Regierung | 2 | 1 | 2 | 3 | 2 | Trump wollte Gaza 2025 dauerhaft leeren, Ägypten und Jordanien lehnten ab |
| erzwungene Umsiedlung | 1 bis 3 je nach Regierung | 3 | 2 | 3 | 3 | 3 |  |
| Rückkehr nach Gaza mit neuen Gemeinden | 1 bis 2 je nach Regierung | 2 | 1 | 2 | 2 | 1 |  |
| gemeinsamer Staat mit gleicher Staatsbürgerschaft | 1 bis 2 je nach Regierung |  |  |  |  |  |  |
| vollständige Abriegelung von Gaza, auch ohne Hilfsgüter | 2 bei Demokraten, 1 bei Republikanern | 2 | 1 | 2 | 3 | 1 | Oktober 2023, auf Druck der Regierung Biden kamen nach knapp zwei Wochen wieder Hilfsgüter, Jordanien zog am 1. November seinen Botschafter ab, auch wegen der Sperre von Nahrung, Wasser und Medikamenten. Den Stopp ab März 2025 trug die Regierung Trump mit, Ägypten warf Israel vor, Hunger als Waffe einzusetzen. Die EU einigte sich 2025 und 2026 auf keine Maßnahme |
| Todesstrafe für Terroristen | 1 bei Demokraten, 0 bei Republikanern | 2 |  |  |  |  | März 2026, europäische Staaten reagierten verärgert |

| Kipppunkt | Folge | Vorbild |
| --- | --- | --- |
| Zusammenarbeit der Autonomiebehörde unter 30 | die Zusammenarbeit endet, die Bedrohung aus Judäa und Samaria steigt um 20. Erst über 40 läuft sie wieder an (S) | Zusammenbruch in der zweiten Intifada |
| Ägypten und Jordanien unter 20 | Friedensvertrag eingefroren, Botschafter abgezogen, die Zusammenarbeit gegen den Schmuggel nach Gaza lässt nach und der Grundwert der Hamas steigt. An den Grenzen werden Anschläge einzelner Täter möglich, je tiefer die Beziehung, desto häufiger, im Negev, in Galiläa und Golan sowie in Judäa und Samaria am Übergang nach Jordanien. Einen Krieg der beiden Staaten gibt es nicht, seit den Verträgen von 1979 und 1994 hat keiner von ihnen Israel angegriffen, auch nicht im Gaza-Krieg ab 2023 | Jordanien 2014, 2020 und 2023, ein jordanischer Soldat in Naharayim 1997, ein Lastwagenfahrer an der Allenbybrücke 2024 |
| Ägypten und Jordanien unter 10 | Truppen an den Grenzen, die Sicherheitslage im Negev, in Galiläa und Golan sowie in Judäa und Samaria steigt. Neue Abkommen etwa zu Gas, Wasser und Strom liegen auf Eis, die Regierungen drohen offen mit der Kündigung des Friedensvertrags. Laufende Lieferungen bleiben, weil beide Länder darauf angewiesen sind | Jordanien stoppte im November 2023 das Abkommen Wasser gegen Strom. Sisi nannte Israel im September 2025 einen Feind und drohte mit dem Ende des Vertrags, im Nordsinai standen etwa 40.000 Soldaten, fast doppelt so viele wie erlaubt |
| Ägypten und Jordanien bei 0, dazu erzwungene Umsiedlung oder Annexion von ganz Judäa und Samaria ohne Staatsbürgerschaft beschlossen | Friedensvertrag gekündigt, die Gaslieferungen enden, soweit es sie schon gibt. Ein Krieg wird als Ereignis möglich, aber selten, etwa 10 % im Jahr (S), solange Wert und Auslöser bestehen. Dann kommen Ägypten und Jordanien als Ziel ins Einsatzfenster, begrenzt oder groß. Die Verluste legt Teil 3 fest, die Größenordnung ist eher 1973 als 2006. Der Vertrag lebt erst über 30 wieder auf (S) | kein Krieg seit 1973. Jordanien nennt die Vertreibung auf sein Gebiet eine Kriegserklärung, Ägypten kündigte 2012 schon einmal ein Gasabkommen mit Israel |
| Golfstaaten über 60 ohne Annexion | ein Normalisierungsabkommen wird möglich | Abraham-Abkommen 2020 |
| EU unter 10 | die EU setzt die Handelsvorteile aus dem Assoziierungsabkommen aus, das Wachstum sinkt um 0,1 Punkte (S). Dafür reicht eine qualifizierte Mehrheit im Rat. Sanktionen gegen Minister brauchen Einstimmigkeit und kommen nicht als Kipppunkt. Einen eigenen Boykottdruck gibt es nicht | Vorschlag der Kommission im September 2025, etwa 227 Mio. Euro Zoll im Jahr |
| Syrien im Bürgerkrieg | Ziele in Syrien sind angreifbar, die Hisbollah hat ihren Landweg. Eigene Zwischenfälle am Golan gibt es nicht, nur Vergeltung nach Schlägen Israels in Syrien wie im Mai 2018 und Januar 2019 | Januar 2015 bei Quneitra |
| Innere Spannung über 70 | Unruhen als Ereignis, je nach Milieu in gemischten Städten oder als Blockaden, Verweigerung und Gewalt gegen die Regierung (siehe Proteste und Unruhen) | Oktober 2000, Mai 2021, Räumung von Gaza 2005, Mord an Rabin 1995 |
| Bedrohung über 80 | beim Iran eine Atomkrise als Ereignis mit der Frage nach einem Angriff. Bei Hamas, Hisbollah sowie Judäa und Samaria gibt es kein eigenes Ereignis, Krieg und Aufstand entstehen über Häufigkeit und Größe der Zwischenfälle und die Antwort Israels | Gaza 2014, Libanon 2006, zweite Intifada 2000 |
| erzwungene Umsiedlung beschlossen | Ägypten und Jordanien fallen sofort unter 20 | Sisi 2025, Jordaniens Außenminister 2024 |

Ein Beispiel mit den vorläufigen Stärken. Beschließt eine Regierung mit Ben-Gvir die Annexion, steigt die Bedrohung aus Judäa und Samaria von 35 auf 65 und die Zusammenarbeit der Autonomiebehörde fällt von 50 auf 20. Damit endet die Zusammenarbeit sofort, wie Abbas es 2020 schon bei den bloßen Plänen ankündigte, und die Bedrohung steigt auf 85, ein Aufstand wird möglich. Die Hamas steigt von 45 auf 60, mit der Bedrohung steigt auch die innere Spannung. Ägypten und Jordanien fallen von 55 auf 25 und stehen kurz davor, den Vertrag einzufrieren, die Golfstaaten fallen auf 0, die EU auf 5, die USA je nach Regierung. Anschläge, Unruhen und Raketen werden wahrscheinlicher und wirken über Ereignisse auf die Wähler zurück.

Vorbilder nach [Al Jazeera](https://www.aljazeera.com/amp/news/2020/5/20/palestinian-president-abbas-says-accords-with-israel-us-are-void), [AP über Ahram](https://english.ahram.org.eg/WorldCup/News/369708.aspx), [Times of Israel](https://www.timesofisrael.com/jordans-king-warns-of-major-clash-if-israel-annexes-land-in-west-bank), [UAE-Botschaft](https://www.uae-embassy.org/news/ambassador-al-otaiba-op-ed-annexation-will-be-serious-setback-better-relations-arab-world-0), [HRW](https://www.hrw.org/news/2021/12/14/israel-abusive-policing-lod-during-may-hostilities), [Adalah](https://www.adalah.org/en/content/view/10127) und [USIP](https://iranprimer.usip.org/node/12621).

Die Abriegelung nach [Al Jazeera](https://www.aljazeera.com/news/2023/11/1/jordan-recalls-ambassador-to-israel-to-protest-gaza-catastrophe), [ABC News](https://www.goodmorningamerica.com/news/story/israel-blocks-aid-gaza-hamas-ceasefire-phase-1-119338884), [VOA](https://www.globalsecurity.org/military/library/news/2025/03/mil-250303-voa03.htm), [The Journal](https://www.thejournal.ie/eu-israel-trade-deal-6763140-Jul2025) und [Euronews](https://www.euronews.com/2026/04/21/eu-ministers-reject-calls-to-suspend-israeli-trade-agreement-over-war-crimes).

Ägypten und Jordanien unter 20 nach [NPR](https://www.npr.org/2024/09/08/g-s1-21433/3-israelis-killed-shooting-west-bank-jordan-border-crossing), [FDD](https://www.fdd.org/analysis/egypt-inks-multi-billion-dollar-energy-deal-with-israel-despite-gaza-tensions/) und [TBS News](https://www.tbsnews.net/hamas-israel-war/jordan-fears-worst-coming-gaza-war-722726). Selbst nach Monaten mit Drohungen gegen den Friedensvertrag schloss Ägypten im August 2025 das größte Gasabkommen mit Israel, Jordanien nennt nur die Vertreibung von Palästinensern auf sein Gebiet eine Kriegserklärung, und die steckt schon im Kipppunkt der erzwungenen Umsiedlung.

Die Stufen unter 10 und bei 0 nach [Al Jazeera](https://www.aljazeera.com/news/2023/11/16/jordan-says-it-will-not-sign-energy-and-water-exchange-deal-with-israel), [The National](https://www.thenationalnews.com/news/mena/2025/09/18/egypt-strengthens-sinai-security-and-mobilises-forces-amid-rising-tension-with-israel), [Middle East Eye](https://www.middleeasteye.net/news/israel-concerned-about-egypts-military-buildup-sinai-report-says) und [CBS News](https://www.cbsnews.com/news/egypt-terminates-natural-gas-deal-with-israel). Herrscher wie in Ägypten und Jordanien wiegen Gefahren für ihre Macht im Inneren schwerer als äußere (David 1991). Deshalb halten sie den Frieden, solange ein Krieg für sie das größere Risiko ist. Erst eine Vertreibung auf ihr Gebiet oder das Ende jeder Aussicht auf einen palästinensischen Staat dreht das um, weil dann die Unruhe im eigenen Land gefährlicher wird als Israel.

### Bevölkerung

| Wert | Start 2015 | Quelle | wofür |
| --- | --- | --- | --- |
| Geburtenrate | Juden 3,13, Muslime 3,32, Christen 2,04, Drusen 2,19 Kinder je Frau, darin Ultraorthodoxe 6,9 (2012 bis 2014), Säkulare und Traditionelle 2,2 | [Jewish Virtual Library nach CBS](https://www.jewishvirtuallibrary.org/statistics-on-fertility-rates-in-israel), [IDI](https://www.idi.org.il/media/12433/), [Globes nach Taub](https://en.globes.co.il/en/article-israeli-fertility-rate-highest-in-oecd-1001288665) | Erstwähler erst ab 2033, alle Jahrgänge bis dahin sind schon geboren |
| Herkunft der Erstwähler bis 2033 | Ende 2015 waren 71,3 % der unter 18-Jährigen jüdisch und 25,7 % arabisch (mit Ostjerusalem, dort meist ohne Wahlrecht), 18 % der 0- bis 19-Jährigen sind ultraorthodox | [Naharnet nach CBS](https://naharnet.com/stories/en/220541-israel-says-jewish-birthrate-same-as-arabs-for-first-time), [IDI](https://www.idi.org.il/media/12433/) | Herkunftstabelle, der ultraorthodoxe Anteil der Erstwähler wächst |
| Zuwanderung | 27.908 Einwanderer, 53 % aus der früheren Sowjetunion, 24 % aus Frankreich, 9 % aus den USA. Die Jewish Agency zählt gut 30.000 | [Jerusalem Post nach CBS](https://jpost.com/diaspora/cbs-report-increase-in-aliya-among-youth-and-academic-professionals-454991), [Times of Israel](https://www.timesofisrael.com/minister-eyes-50000-immigrants-per-year-as-2015-numbers-soar/) | nur so wachsen die Russischsprachigen. Vorschlag, Einwanderer aus Frankreich zu Traditionellen und Nationalreligiösen, aus den USA zu Nationalreligiösen und Säkularem Zentrum |
| Abwanderung | 16.700 gingen für mindestens ein Jahr, 8.500 kamen zurück | [Jerusalem Post nach CBS](https://jpost.com/israel-news/cbs-more-israelis-moving-abroad-than-are-returning-502778) | Neigung je Milieu (siehe Regionen) |
| Ausgewanderte | 557.000 bis 593.000 im Ausland, dort Verstorbene eingeschlossen, Ansatz 575.000 | [Jerusalem Post nach CBS](https://m.jpost.com/israel-news/cbs-more-israelis-moving-abroad-than-are-returning-502778) | bleiben im Wählerverzeichnis und wählen nicht |
| Austritt Ultraorthodoxe | ältere Schätzung etwa 1.000 im Jahr, knapp 10 % eines Jahrgangs. Neuere Zählungen kommen auf etwa 3.000 im Jahr, bis zum Alter von 30 gehen 15,3 % der Männer und 11,9 % der Frauen (Yotzim L'Shinui), von den 1997 bis 2001 Geborenen 12,5 % (Out for Change). Die meisten ultraorthodoxen Rekruten hatten das Milieu schon vor dem Dienst verlassen. Von den 20- bis 64-Jährigen aus ultraorthodoxen Familien sind 13,3 % keine Haredim mehr, 64 % von ihnen bleiben religiös | [Tablet](https://www.tabletmag.com/jewish-life-and-religion/274033/finding-a-new-path), [IDI](https://en.idi.org.il/articles/32775) | Wechsel vor allem zu Nationalreligiösen und Traditionellen |
| Austritt Nationalreligiöse | 9 % aller Juden sind religiös aufgewachsen und haben die Gruppe verlassen, 3 % kamen dazu. Bei den Traditionellen halten sich Gehen (10 %) und Kommen (9 %) die Waage | [Pew 2025](https://www.pewresearch.org/short-reads/2025/03/26/4-facts-about-religious-switching-within-judaism-in-israel/) | Wechsel zu Traditionellen und Säkularen |

Sterbefälle je Milieu und Jahr sind Rentner mal Grundrate mal 1,1 hoch (Lebenserwartung beim Start minus jetzt), dieselben 10 % je Jahr wie beim Tod der Politiker. Die Grundrate ist so gesetzt, dass 2015 etwa 44.500 Menschen sterben, es waren 44.469 (S).

Geburtenrate. Jedes Milieu läuft auf ein Ziel zu, Start mal (Kindergeld durch Start) hoch 0,15, Cohen, Dehejia und Romanov fanden 0,12 bis 0,18. Mutterschaftsurlaub und Kinderbetreuung wirken leicht nach der Hebelregel. Die Lücke halbiert sich in einem Jahr (S).

Wanderung (Codereife 8b Bevölkerung und Spannung v2)

| Weg | Regel (S) |
| --- | --- |
| Zuwanderung | 28.000 Einwanderer im Jahr, davon 73 % Wahlberechtigte. Feste Anteile ohne Herkunftsländer, Russischsprachige 53 %, Traditionelle 19 %, Nationalreligiöse 16,5 %, Säkulares Zentrum 11,5 % (S). 2015 kamen 27.908, davon 53 % aus der früheren Sowjetunion, 24 % aus Frankreich und 9 % aus den USA (Statistikamt nach Jerusalem Post). Länder gibt es nur bei Einwanderungswellen (siehe Strömungen und Ereignisse). Verteilt wie das Zielmilieu in den Regionen. Menge und Mischung ändern sich nur über Gesetze und Ereignisse wie die Welle nach 2022 |
| Gesetze dafür | Eingliederungshilfe nach der Hebelregel. Enkelklausel streichen senkt die Zuwanderung aus der früheren Sowjetunion um 50 %, das Rückkehrgesetz abschaffen beendet die jüdische Zuwanderung, Konversion nur über das Oberrabbinat −5 %. Eine offene Familienzusammenführung bringt 5.000 Wahlberechtigte im Jahr zu den arabischen Bürgern |
| Abwanderung | je Milieu und Region Grundrate mal Neigung des Milieus (siehe Regionen) mal Wahlberechtigte mal (1 minus Laune durch 40), der Faktor liegt zwischen 0,75 und 3. Die Grundrate ist so gesetzt, dass 2015 etwa 12.200 Wahlberechtigte gehen. Wohnpreise, Sicherheitslage, Steuern, Richterwahl und Zivilehe wirken über die Laune. Wer geht, bleibt als Ausgewanderter im Wählerverzeichnis seiner Region |
| Rückkehr | jedes Jahr 1,1 % der Ausgewanderten |
| Umzug | jede Region behält ihre Wanderungsbilanz von 2015, aufgeteilt nach den Anteilen der Milieus, die Summe ist null. Jerusalem −7.800, Tel Aviv −1.000, Haifa −1.100, Bnei Brak −2.500, Be'er Scheva −1.500, Nazareth −300, Rischon LeZion +500, Aschdod +600, Netanja +900, Petach Tikwa +3.000, Jerusalemer Berge +4.000, Judäa und Samaria +3.500, Scharon und Schefela +4.500, Karmel +1.200, Gusch Dan −2.000, Galiläa und Golan −600, Negev −1.400. Belegt sind nur Jerusalem, Tel Aviv und Haifa, die übrigen sind frei gesetzt nach den Trends der Jahre davor (Petach Tikwa und Netanja wachsen, Haredim ziehen aus Jerusalem und Bnei Brak nach Beit Schemesch und in die Siedlungen, der Süden verliert leicht) |
| Judäa und Samaria | das Baubudget kauft Wohnungen, doppeltes Budget gleich doppelter Bau, beim Start etwa 1.900 im Jahr. Die Wohnungen kommen drei Jahre nach dem Beschluss dazu, je Wohnung über dem Stand von 2015 ziehen 3,1 Menschen aus den übrigen Regionen zu, gemischt wie Nationalreligiöse und Ultraorthodoxe dort. Beim doppelten Budget sind das nach vier Jahren etwa 6.000, nach acht etwa 30.000 |
| Gaza | neue Gemeinden nach der Rückkehr zählen zur Region Judäa und Samaria, wie bei der Zählung des Statistikamts ab 1972, und wachsen über dasselbe Baubudget. Endet die Kontrolle, werden sie geräumt wie 2005 |
| Räumung | die Bewohner ziehen in den Negev und nach Scharon und Schefela |

Größe des ultraorthodoxen Milieus. Ende 2015 lebten etwa 950.000 Haredim in Israel, 11 % der Bevölkerung ([IDI](https://www.idi.org.il/media/12433/)). Mit dem Erwachsenenanteil von etwa 45 % aus der Verteilung sind das rund 430.000 Wahlberechtigte, im Rechentest standen 9 % der Liste, also etwa 530.000. Der Unterschied kommt fast ganz daher, dass die Verteilung auf alle 5,88 Mio. Eingetragenen hochgerechnet wurde, auch auf die Ausgewanderten, und die sind fast nie ultraorthodox. Werden die Ausgewanderten nach ihrer Neigung getrennt geführt, fällt das Milieu auf etwa 8,1 % der Liste und 465.000 im Land, nur noch wenig über der Rechnung aus den Zahlen des IDI. Im neu gerechneten Rechentest bleibt UTJ trotzdem bei 52 % des Milieus. Die Ausgewanderten werden je Region von allen Milieus gleich abgezogen, das Gewicht der Ultraorthodoxen unter den Wählenden ändert sich deshalb kaum. Der Abstand zu den 58 % der ultraorthodoxen Städte liegt also nicht an der Größe des Milieus, sondern an der Verteilung zwischen UTJ und Shas im Lager. Die Wahlbeteiligung der Milieus bezieht sich jetzt auf die Wahlberechtigten im Land (siehe Wahlbeteiligung und Mobilisierung).

Boykott. 2015 rief die Jerusalemer Fraktion von Rabbi Auerbach dazu auf, nicht zu wählen, ihr werden 25.000 bis 35.000 Wähler zugerechnet ([Ynet](https://www.ynetnews.com/articles/0,7340,L-4637945,00.html)). Dazu kommen Gruppen, die nie wählen, etwa die Edah Haredit und Neturei Karta. Vorschlag für den Boykottanteil der Ultraorthodoxen ist Jerusalem 18 %, Bnei Brak, Jerusalemer Berge sowie Judäa und Samaria 8 %, übrige Regionen 3 % (S). Das ergibt etwa 42.000 und rund 8 % des Milieus. Die Jerusalemer Fraktion ist dabei eine Lage von 2015, wählt sie wieder, sinkt der Anteil.

### Parteienfinanzierung und Umfragen

| Wert | Start 2015 | Quelle |
| --- | --- | --- |
| Finanzierungseinheit | etwa 1,37 Mio. Schekel (2013 1,336 Mio., vor der Erhöhung 2020 1,389 Mio.) | [IDI](https://en.idi.org.il/articles/3255), [Times of Israel](https://www.timesofisrael.com/campaigns-using-increased-state-funding-for-final-all-out-push-before-election/) |
| Monatsgeld | 6 % einer Einheit je Sitz plus 6 %, im Schnitt etwa 83.000 Schekel je Abgeordnetem | [Jerusalem Post](https://www.jpost.com/israel-elections/state-funding-of-israeli-elections-is-highest-in-western-world-662292) |
| Ausgabengrenze | gestaffelt, bis 5 Sitze am Stichtag und neue Listen 10 Finanzierungseinheiten, 6 bis 10 Sitze 2 je Sitz, ab 11 Sitzen 20 plus 1,5 je weiteren Sitz, höchstens 70, also 13,7 bis 96 Mio. Schekel | [IDEA](https://www.idea.int/answer/ans92261165829337) |
| Staatsgeld zur Wahl 2015 | 183 Mio. Schekel, 97 % der Einnahmen der Parteien. Sie gaben 246 Mio. aus, 58 Mio. mehr als ihre Einnahmen | [IDI](https://en.idi.org.il/articles/28197) |
| Umfrage | Spielwert nach Befragten, 500 Befragte 25.000 Schekel, 1.000 Befragte 40.000, 2.000 Befragte 70.000, danach mit der Inflation (S, siehe Umfragen) | Schätzung |

Dass die Parteien 2015 weit über ihre Einnahmen hinaus ausgaben, bestätigt die Kredite und Schulden aus dem Abschnitt Parteienfinanzierung.

---

<!-- Seite Gesetze und Ressorts -->
# Gesetze und Ressorts

## Gesetze und Ressorts

Gesetze werden Datensätze, die ihre Wirkung selbst beschreiben, und die Ressorts werden auf Israel umgewidmet, mit Religionsangelegenheiten als elftem Ressort.

### Gesetz als Datensatz

Heute ist jedes Gesetz mit seinem Namen fest im Code verdrahtet. Neu legt man Gesetze im Editor an, der Code wendet nur die Wirkung an.

| Feld | Beispiel |
| --- | --- |
| Name, Bild, zuständiges Ressort | wie heute |
| Art | ja/nein, Betrag, Prozent oder Auswahl (mit Reihenfolge heißt sie Stufen). Eine Auswahl läuft intern wie die Art Anzahl im Original, die Oberfläche zeigt ein Auswahlfeld mit den Namen |
| Kosten pro Woche | Belastung für den Staatshaushalt |
| Achsenprofil | steuert das Abstimmungsverhalten, bei einer Auswahl ein Wert je Möglichkeit, bei zwei Achsen je Achse, beide gleichwertig (siehe Achsenwerte je Option) |
| Eigennutz | ja oder nein. Bei ja weicht die Wunschstufe einer Partei um ganze Stufen von der Achse ab, je nachdem, ob sie selbst rausfliegen würde, erst reinkäme oder Konkurrenz los würde. Bisher nur bei der Sperrklausel (siehe Gesetzesliste) |
| Zufriedenheit je Gruppe | z. B. plus 3 für eine Gruppe, minus 5 für eine andere |
| Wirkung auf Gruppengröße | z. B. Wechsel zwischen zwei Gruppen schneller oder langsamer |
| Wirkung auf Wirtschaft und Sicherheit | z. B. Arbeitslosigkeit, Sicherheitslage |

Inkrafttreten. Regeln gelten ab der nächsten Woche, Beträge (Budgets, Steuern, Zuschüsse) ab dem nächsten Monatsersten, Gesetze mit eigenem Datum im Datensatz ab diesem Datum, etwa Cannabis 9 Monate nach dem Beschluss wie 2018 und 2019. Die Wähler reagieren schon beim Beschluss, die Wirkung aufs Land beginnt mit dem Inkrafttreten und folgt dann dem Tempo (siehe Wirkungen je Gesetz). Der Monatserste statt dem 1. Januar, weil ein Spieler sonst fast ein Jahr auf die Wirkung eines Budgets warten müsste. Bei Beträgen ist eine Stufe ein Zehntel des Betrags, auf der Achse zählt sie wie bei den Wirkungen je Gesetz.

### Was der Spieler sieht

Im Original hat jede Partei ab Spielbeginn eine Haltung zu jedem Gesetz, abgeleitet aus ihrer Ideologie. Zu sehen und zu ändern ist sie aber nur bei den 3 aktuellen Themen im Spielmenü. Im Mod verteilt sich alles auf drei Bildschirme.

| Bildschirm | Inhalt |
| --- | --- |
| Politik | ein Reiter je Ressort, je Gesetz eine Zeile mit aktuellem Stand, Haltung und Markierungen (Kerninteresse mit Milieu und Wunsch, aktuelles Thema, Priorität, rote Linie eines Koalitionspartners). Oben wählt man die Partei, die eigene lässt sich ändern, die anderen kann man nur ansehen. Im Kopf stehen ihre Kernachsen, Prioritäten und roten Linien. Ohne eigene Festlegung steht grau die Haltung da, die sich aus der Position ergibt. Was eine Änderung bewirkt, steht unter Aktuelle Themen |
| Milieus | bündelt Wählerkarte, Anteile und Wahlbeteiligung. Frei sichtbar sind Größe, Kernachsen, Kerninteressen mit Wunsch und Stand, Verhältnisse zu anderen Milieus und Kennzahlen wie Gewalt, Armut und Wohnpreise. Zufriedenheit je Lebenslage, Wichtigkeit und Stimmung der Achsen, Laune, Empörung, Verdruss, Anteile von pragmatisch bis Boykott und die Parteien im Milieu kommen aus der letzten Umfrage, mit Alter und Messfehler |
| Gesetzesfenster | wer besonders stark reagiert. Das sind Kerninteressen (etwa „Ultraorthodoxe wollen Freistellung, sehr stark dagegen“), Milieus, für die das Gesetz auf einer Kernachse liegt (ist eines gespalten, steht „geteilt“ da), Lebenslagen, die es direkt spüren, Parteien, für die es Priorität, rote Linie in Koalitionen oder Kerninteresse der Zielmilieus ist, und die Einheiten aus Sicherheit und Außen, bei denen es eine rote Linie auslöst. Dazu kommen die erwartete Wirkung auf die Koalitionszufriedenheit jedes Partners und die Haltung jeder Fraktion mit ihren Sitzen. Die Stärke steht in Worten und kommt aus dem Bauchgefühl, bei den eigenen Zielmilieus genauer als bei den übrigen (siehe Umfragen). Wie groß der Ärger wirklich ist, zeigen erst Umfragen und Zeitungsmeldungen. Braucht ein Gesetz die Zustimmung eines zweiten Ressorts, steht dort, welches, wer es hält und ob er blockiert |

Für das Personal gibt es einen eigenen Bildschirm Politiker. Je Partei steht dort jeder Politiker mit Typ, Amt, Anspruch (siehe Übergangen), Bekanntheit und Beliebtheit. Sein Groll gegen die eigene Partei und gegen den eigenen Chef erscheint als Farbe wie bei den Abstimmungen, von grün bis schwarz. Wie nachtragend einer ist, bleibt verborgen, das merkt man erst im Spiel.

### Spielraum bis zum Extrem

Jede Richtung geht bis zum Extrem, in allen Bereichen und für alle Parteien. Schwer machen es die Folgen, Verbote gibt es nicht.

| Regel | Inhalt |
| --- | --- |
| Spiegelpaare | jede Achse bekommt Gesetze bis zu beiden Polen ihrer Stufentabelle. Teil 2 prüft das Achse für Achse |
| Folgen | über dieselbe Mechanik wie überall, also Kerninteressen und Schmerzgrenzen der Milieus, rote Linien, Kipppunkte, innere Spannung und Abwanderung. Eigene Ereignisketten für einzelne Gesetze gibt es nicht. Auch die Seite, die man selbst für die gute hält, hat Kosten |
| Hürden | nur solche, die es auch in Wirklichkeit gibt. Grundgesetze brauchen im Spiel 61 Stimmen. Wer Land abgibt, auf dem israelisches Recht gilt (Golan, Ostjerusalem), braucht eine Volksabstimmung, außer 80 Abgeordnete stimmen zu, für Judäa und Samaria gilt das nicht. Die Knesset darf ihre Amtszeit nur mit 80 Stimmen verlängern |

| Achse | Richtung −100 | Richtung +100 | Hürde |
| --- | --- | --- | --- |
| Sicherheit | Rückzug aus Judäa und Samaria mit Räumung der Gemeinden, Ostjerusalem als Hauptstadt Palästinas, Rückkehrrecht für Flüchtlinge | Annexion von Judäa und Samaria in Stufen (Jordantal oder ganz) ohne Staatsbürgerschaft, freiwillige Ausreise fördern bis zur erzwungenen Umsiedlung, Rückkehr nach Gaza mit neuen Gemeinden | Ostjerusalem braucht Volksabstimmung oder 80 Stimmen. Umsiedlung und Rückkehr nach Gaza gehen nur, solange Israel Gaza nach einem Militäreinsatz kontrolliert |
| Sicherheit beim Atom | Beitritt zum Atomwaffensperrvertrag, also der eigene Atomverzicht | Angriff auf das Atomprogramm des Iran | keine |
| Nation | Staat aller Bürger, Rückkehrgesetz streichen, bis zum gemeinsamen Staat mit gleicher Staatsbürgerschaft zwischen Jordan und Meer, neuem Namen und neuer Flagge | Nationalstaatsgesetz, Entzug der Staatsbürgerschaft wegen Illoyalität | 61 Stimmen bei Grundgesetzen |
| Religion und Staat | Trennung von Religion und Staat, Oberrabbinat abschaffen | religiöses Recht über staatlichem Recht | 61 Stimmen bei Grundgesetzen |
| Wirtschaft | Verstaatlichung, Planwirtschaft | Minimalstaat | keine |
| Freiheit und Ordnung | Notstandsrecht abschaffen, Militärzensur beenden | Herrschaft per Notstand, Wahlen verschieben | Wahlen verschieben braucht 80 Stimmen |

- Die Annexion von rechts gibt es nur ohne Staatsbürgerschaft, wie in Smotrichs Plan von 2017, die gemeinsame Staatsbürgerschaft ist das linke Extrem. Beschließt eine spätere Regierung beides nacheinander, entsteht der gemeinsame Staat trotzdem. Die neuen Bürger zählen zum Milieu der arabischen Bürger, Gaza wird dafür eine neue Region.
- Vorbilder für die linke Seite liefert Balad, das einen Staat aller Bürger, den Rückzug aus allen umstrittenen Gebieten, ein Rückkehrrecht und einen palästinensischen Staat mit Jerusalem will ([IDI](https://en.idi.org.il/israeli-elections-and-parties/parties/balad/)). Parteichef Abu Shehadeh will auch Flagge, Hymne und Rückkehrgesetz abschaffen ([Jewish Press](https://jewishpress.com/news/israel/israeli-arabs/arab-israeli-mk-calls-to-eliminate-israeli-flag-jewish-statehood-national-anthem-and-law-of-return/2022/08/21)).
- Die Volksabstimmung folgt dem Grundgesetz von 2014 ([Jerusalem Post](https://www.jpost.com/national-news/knesset-passes-first-basic-law-in-22-years-referendum-on-land-concessions-345169)).

Vorbilder für die rechte Seite sind Smotrichs Plan von 2017 ([Times of Israel](https://www.timesofisrael.com/pm-welcomes-attendees-at-confab-promoting-arab-emigration-from-israel/)), die Konferenz zur Besiedlung Gazas im Januar 2024 mit 11 Ministern und 15 Abgeordneten ([Yahoo](https://uk.news.yahoo.com/israeli-ministers-attend-conference-calling-150537116.html)), die Behörde für die freiwillige Ausreise aus Gaza vom März 2025 ([Ynet](https://ynetnews.com/article/bkbnvha3jl)) und die Aufhebung des Abkopplungsgesetzes 2023, die nur für den Norden Samarias gilt ([Arutz Sheva](https://www.israelnationalnews.com/news/368693)). In Daten und Oberfläche steht der offizielle Begriff freiwillige Ausreise, in den Texten der Parteien kann die Linke von Vertreibung sprechen, denn der Begriff gilt allgemein als beschönigend ([CBC](https://www.cbc.ca/1.7099090)).

Die Folgen laufen über die bestehenden Werte. Bei der erzwungenen Umsiedlung kippen Ägypten und Jordanien sofort, Golfstaaten und EU fallen stark, die USA je nach Regierung, alle Bedrohungen und die innere Spannung steigen, und im säkularen Zentrum wandern mehr Menschen ab. Härter als beim Räumen eigener Gemeinden ist das, weil die erzwungene Umsiedlung einer besetzten Bevölkerung nach der Vierten Genfer Konvention ein Kriegsverbrechen ist und Ägypten und Jordanien sie zur roten Linie erklärt haben ([Al Jazeera](https://www.aljazeera.com/news/2025/1/29/egypts-el-sisi-rejects-trumps-suggestion-to-take-in-palestinians), [Carnegie](https://carnegieendowment.org/emissary/2025/02/trump-gaza-plan-displacement-egypt-jordan-saudi-response?lang=en)).

### Ressorts

| Platz im Spiel | Im Mod | Gesetze und Themen (Beispiele) |
| --- | --- | --- |
| Kanzleramt | Amt des Ministerpräsidenten | übergreifende Themen, Koordination |
| Finanzen | Finanzen | Steuern, Subventionen, Staatsunternehmen, Gelder der Autonomiebehörde |
| Verteidigung | Verteidigung | Wehrdienstdauer, Berufsarmee, Wehrdienst für Ultraorthodoxe, Zivildienst, Reservisten, Budget, Berufssoldaten, Militäreinsatz, Ausreise, Militärzensur |
| Außen | Außen | Friedensverhandlungen, Atomabkommen, Atomwaffensperrvertrag, Öffentliche Diplomatie und Diaspora |
| Bildung | Bildung | Schulbudget, Kernfächer an ultraorthodoxen Schulen, Hochschulbudget, Studiengebühren, Kinderbetreuung |
| Gesundheit | Gesundheit | Gesundheitsbudget, Gesundheitssteuer, Zuzahlungen, Cannabis |
| Arbeit | Wirtschaft und Soziales | Nationalversicherung, Grundsicherung, Rente, Kindergeld, Mutterschaftsurlaub, Mindestlohn, Forschung, Preisaufsicht |
| Familie | Inneres | Zuweisungen an die Städte, Förderprogramm für arabische und drusische Gemeinden, Polizei, Tempelberg, Rückkehrgesetz, Familienzusammenführung, Eingliederung |
| Umwelt | Justiz | Richterwahl und Gerichte, Todesstrafe, Strafmaß, Mindestalter für Haft |
| Verkehr | Bau, Verkehr und Infrastruktur | Wohnungsbau, Mietrecht, Straßen und Bahn, Erneuerbare, Gasrahmen, Siedlungsbau, Außenposten, Abzugsgesetz, Bauen in arabischen und drusischen Orten |
| neu | Religionsangelegenheiten | Zivilehe, Konversion, Schabbatregeln (Läden, öffentlicher Verkehr), Förderung religiöser Einrichtungen, religiöse Gerichte, Gebetsbereich an der Klagemauer |

- Intern behalten die alten Ressorts ihre Namen, umgestellt werden angezeigte Namen, Knöpfe und Menübilder.
- Minister bringen Gesetze aus ihrem Ressort ein. Wer welches Ressort hält, entscheidet also, welche Gesetze auf den Tisch kommen.
- Das Außenministerium zeigt Beziehungen statt der Ansehensregionen westliche Welt, Ostblock, Ostasien und Dritte Welt, nämlich USA, EU, Russland, Golfstaaten, Ägypten und Jordanien sowie die Zusammenarbeit der Autonomiebehörde. Bei den USA steht die Regierung in Washington dabei, mit Partei, Ende der Amtszeit und Termin der nächsten Wahl. Die Bedrohungen und die Lage in Syrien zeigt das Verteidigungsressort (Startwerte unter Zustandsdaten 2015).
- Familienleistungen wandern zu Wirtschaft und Soziales.

### Bestandsaufnahme im Original

Das Original hat 46 Gesetze in zehn Ministerien. Jedes steht mit Name, Bild, Ministerium, Art, Startwert, Spanne und der Haltung der vier Strömungen fest im Code, die Wirkung rechnet das Wirtschaftssystem jede Woche aus. Die Arten sind ja/nein, Betrag in Euro, Prozent, Jahre, Monate, Betrag mit Cent und Anzahl. Die Tabelle ist der Ausgang für Teil 2, das passende Ressort im Mod steht in der Ressorttabelle.

| Ministerium im Original | Gesetz | Art, Start | wirkt im Original auf |
| --- | --- | --- | --- |
| Kanzleramt | Strafmündigkeit | Jahre, 14 | Kriminalität |
| Kanzleramt | Maximale Haftstrafe | Jahre, 20 | Kriminalität |
| Kanzleramt | Einbürgerungstest | ja/nein, ja | Zuwanderung, ohne Test kommt etwa ein Fünftel mehr |
| Kanzleramt | Volljährigkeit | Jahre, 18 | Anteil der Wahlberechtigten je Region |
| Kanzleramt | Cannabis legal | ja/nein, nein | Kriminalität |
| Arbeit | Beitragssatz Arbeitslosenversicherung | Prozent, 1,5 | Beitragseinnahmen, Zufriedenheit der Arbeitnehmer |
| Arbeit | Beitragssatz Rentenversicherung | Prozent, 9,95 | Beitragseinnahmen, Zufriedenheit der Arbeitnehmer |
| Arbeit | Sozialhilfesatz | Euro, 364 | Ausgaben, Zufriedenheit der Arbeitslosen, Arbeitslosigkeit |
| Arbeit | 1-Euro-Jobs für Arbeitslose | ja/nein, ja | Arbeitslosigkeit, Zufriedenheit von Arbeitslosen und Arbeitnehmern |
| Arbeit | Renteneintrittsalter | Jahre, 67 | Arbeitslosigkeit, Zahl der Rentner |
| Außen | Entwicklungshilfe | Euro, aus dem Haushalt | Ansehen in den vier Regionen, allgemeine Zufriedenheit, Ausgaben. Unter 10 Euro je Einwohner sinkt das Ansehen |
| Bildung | Studiengebühren | Euro, 500 | Einnahmen je Student |
| Bildung | Bafög | Euro, 648 | Kosten |
| Bildung | Ausgaben Forschung | Euro, aus dem Haushalt | Ausgaben, Wirtschaft |
| Bildung | Ausgaben Schulen | Euro, aus dem Haushalt | Budget je Schüler |
| Bildung | Ausgaben Universitäten | Euro, aus dem Haushalt | Budget je Student |
| Familie | Kindergeld | Euro, 184 | Zufriedenheit, Geburten, Kosten |
| Familie | Elterngeld | Euro, 647 | Zufriedenheit, Geburten, Kosten |
| Familie | Dauer Elterngeldbezug | Monate, 12 | wie Elterngeld |
| Familie | Automatisches Sorgerecht für Väter | ja/nein, nein | Justizkosten |
| Familie | Ausgaben Kinderbetreuung | Euro, aus dem Haushalt | Betreuungsquote, Ausgaben |
| Finanzen | Mehrwertsteuersatz | Prozent, 19 | Obergrenze der allgemeinen Zufriedenheit, Wirtschaftslage |
| Finanzen | Einkommensteuersatz bis 1.500 Euro | Prozent, 15 | Einnahmen, Zu- und Abwanderung von Arbeitskräften, Zufriedenheit der Arbeitnehmer |
| Finanzen | Einkommensteuersatz bis 5.000 Euro | Prozent, 29 | wie oben |
| Finanzen | Einkommensteuersatz über 5.000 Euro | Prozent, 42 | wie oben |
| Finanzen | Subventionen | Euro, aus dem Haushalt | Arbeitslosigkeit, Ausgaben |
| Gesundheit | Beitragssatz Pflegeversicherung | Prozent, 0,98 | Beitragseinnahmen |
| Gesundheit | Beitragssatz Krankenversicherung | Prozent, 7,3 | Beitragseinnahmen |
| Gesundheit | Zusätzliche Beitragspauschale | Euro, 0 | Einnahmen, Obergrenze der Zufriedenheit der Arbeitnehmer |
| Gesundheit | Praxisgebühr | Euro, 10 | Arztbesuche, Einnahmen |
| Gesundheit | Nichtraucherschutzgesetz | ja/nein, ja | Lebenserwartung, Arztbesuche, Gesundheitskosten |
| Umwelt | Förderung erneuerbarer Energien | Euro, aus dem Haushalt | Ausgaben, Anteil der Erneuerbaren, darüber Ausstoß und Obergrenze der allgemeinen Zufriedenheit |
| Umwelt | Atomkraft | ja/nein, ja | Anteil des Atomstroms |
| Umwelt | Umweltzonen | ja/nein, ja | Umweltbelastung, allgemeine Zufriedenheit |
| Umwelt | Mülltrennung | ja/nein, ja | Umweltbelastung, allgemeine Zufriedenheit |
| Umwelt | Ökosteuer je Treibstoffliter | Betrag mit Cent, 0,07 | Einnahmen, allgemeine Zufriedenheit |
| Verkehr | LKW-Maut | Euro je 100 km, 13 | Wirtschaftslage |
| Verkehr | PKW-Maut | Euro je 100 km, 0 | allgemeine Zufriedenheit |
| Verkehr | Budget Straßen | Euro, aus dem Haushalt | Zustand der Straßen |
| Verkehr | Budget Eisenbahn | Euro, aus dem Haushalt | Budget je Einwohner |
| Verkehr | Budget Flughäfen | Euro, aus dem Haushalt | Budget je Einwohner |
| Verteidigung | Wehrpflicht | Monate, 0 | Zahl der Wehrpflichtigen, Arbeitslosigkeit |
| Verteidigung | Anzahl Berufssoldaten | Anzahl, aus dem Haushalt | Sold, Truppenstärke |
| Verteidigung | Budget Verteidigung | Euro, aus dem Haushalt | Zustand der Armee |
| Verteidigung | Kriegseinsatz | ja/nein, ja | Zufriedenheit, Verluste |
| Verteidigung | Eingesetzte Soldaten | Anzahl | Verluste |

Nützlich für den Mod sind vor allem drei Haken, die es schon gibt. Der Einbürgerungstest wirkt über einen Faktor auf die Zuwanderung, daran können Enkelklausel und Einbürgerungsregeln hängen. Die Volljährigkeit setzt den Anteil der Wahlberechtigten, sie bleibt ein fester Wert von 18 Jahren in den Daten, ein Gesetz dazu gibt es nicht. Entwicklungshilfe wirkt schon auf das Ansehen, das wird die Beziehung.

### Gesetze je Ressort

Fertige Ressorts stehen hier und fallen aus der Entwurfsliste heraus. Wie im Original bringt ein Gesetz nur ein, wer das Ressort hält, Gesetze einzelner Abgeordneter gibt es nicht. Ausnahme für Koalitionspartner (Entscheidung vom 4. Dezember 2026). Jeder Partner darf ein Gesetz aus einem fremden Ressort einbringen, wenn er nach der Reihenfolge dran ist und eigene Gesetze vorgehen, mit Zustimmung der Partei, die es hält, des Ministerpräsidenten und, wo nötig, des zweiten Ressorts, nach derselben Farblogik wie beim Eingriff des Ministerpräsidenten. Stimmt der Inhaber nur widerwillig zu, kostet das seine Zufriedenheit doppelt so viel wie beim Ministerpräsidenten (S), weil der Partner sich etwas herausnimmt, was dem Ministerpräsidenten das Amt erlaubt. Der Ministerpräsident bleibt so Türsteher aller fremden Gesetze. Vorbild ist der Ministerausschuss für Gesetzgebung, über den die Koalition Gesetzentwürfe einzelner Abgeordneter steuert. So ist auch ein Partner ohne eigenes Ressort nicht nutzlos, das Ressort selbst bleibt aber klar besser. Ausnahme ist der Ministerpräsident. Seine Partei bringt die Gesetze seines Amtes ein und darf zusätzlich Gesetze aus jedem anderen Ressort einbringen, so ist das Amt nicht nur auf die großen Grundsatzgesetze beschränkt. Hält ein Koalitionspartner das Ressort, braucht der Eingriff dessen Zustimmung, und stimmt er nur widerwillig zu, kostet das seine Koalitionszufriedenheit (siehe Zustimmung eines zweiten Ressorts). So behalten Ressorts in den Verhandlungen ihren Wert (Laver und Shepsle 1996).

Wie teuer so ein Eingriff ist, zeigte 2015 das Gasabkommen. Netanyahu konnte es erst durchsetzen, als Deri ihm das Wirtschaftsministerium überließ und dafür entschädigt wurde ([Times of Israel](https://www.timesofisrael.com/pm-deri-quits-economy-ministry-paving-way-for-gas-deal/), [Jerusalem Post](https://jpost.com/israel-news/politics-and-diplomacy/pm-expected-to-authorize-gas-deal-after-deri-quits-economy-ministry-431686)).

Zustimmung eines zweiten Ressorts

Ein paar Gesetze greifen so stark in ein zweites Ressort ein, dass dessen Minister vor dem Einbringen zustimmen muss. Eingebracht wird weiter nur aus dem eigenen Ressort. Vorbild ist das Gasabkommen oben, das ohne den Wirtschaftsminister nicht ging.

| Punkt | Regel |
| --- | --- |
| wer entscheidet | die Partei, die das Ressort hält, mit denselben Farben wie bei der Abstimmung (Schritt 7). Grün stimmt zu ohne Abzug, orange stimmt zu mit Abzug bei ihrer Koalitionszufriedenheit für den Eingriff, rot und schwarz blockieren. Der Abzug für den Eingriff kommt zum Abzug für den Inhalt bei der Abstimmung dazu, weil es zwei Gründe sind, beide zunächst gleich groß (S, geeicht mit den Schwellen aus Schritt 7). Der Knopf zeigt vorher, wer nur widerwillig zustimmt. Beim Spieler kommt eine Meldung, und er stimmt zu oder blockiert, egal ob ein Spieler oder der Computer es versucht. Der Computer fragt nur, wenn die Haltung des Spielers im Bildschirm Politik nicht dagegen ist, ein Nein kostet nichts. Hält dieselbe Partei das Ressort, braucht es keine Zustimmung |
| Ministerpräsident | bringt er ein Gesetz aus einem fremden Ressort ein, braucht er die Zustimmung der Partei, die es hält, bei Gesetzen dieser Liste dazu die des zweiten Ressorts. Der Wechsel-Ministerpräsident braucht dieselben und dazu die des Ministerpräsidenten |
| Koalitionsgesetz | gilt als zugestimmt, weil alle Partner es im Koalitionsvertrag mittragen |
| ohne Zustimmung | steht bei Computerparteien vorher fest. Das Gesetz lässt sich gar nicht einbringen, der Knopf bleibt grau mit dem Hinweis, welcher Minister es blockiert, und der Computer versucht es nicht. Es zählt nicht als blockiertes Gesetz und kostet keine Zufriedenheit. Wer es trotzdem will, holt es sich in den Verhandlungen als Koalitionsgesetz oder holt sich das zweite Ressort |
| Wunschressorts | das Gesetz zählt auch beim zweiten Ressort, weil man es dort verhindern kann |

| Gesetz | Ressort | stimmt zu | Grund |
| --- | --- | --- | --- |
| Baubudget für Gemeinden in Judäa und Samaria | Bau, Verkehr und Infrastruktur | Verteidigung | geplant und genehmigt wird über die Zivilverwaltung, die dem Verteidigungsminister untersteht |
| Außenposten | Bau, Verkehr und Infrastruktur | Verteidigung | wie oben, geräumt wird von der Armee |
| Abzugsgesetz von 2005 | Bau, Verkehr und Infrastruktur | Verteidigung | wer ins Gebiet darf, regelt ein Befehl des Militärs |
| Gelder der Autonomiebehörde | Finanzen | Verteidigung | den Abzug für Zahlungen an Häftlinge legt nach dem Gesetz von 2018 ein Bericht des Verteidigungsministers fest |
| Konversion | Religionsangelegenheiten | Inneres | wer als jüdisch eingebürgert wird, entscheidet die Bevölkerungsbehörde im Innenministerium |
| Wehrdienst für Ultraorthodoxe | Verteidigung | Religionsangelegenheiten | vereinfacht, die Freistellung hängt an der Einschreibung in Jeschiwot, und deren Förderung läuft im Mod über Religionsangelegenheiten |

Damit müssen Klientelparteien kein fremdes Ressort sperren. Shas hält 2015 Religionsangelegenheiten und schützt damit den Wehrdienst, auch als Lieberman 2016 Verteidigung bekommt. Mehr Gesetze sollten es nicht werden, sonst bräuchte jedes Gesetz mit Geld die Finanzen, und die Ressorts verlören ihren Wert.

#### Amt des Ministerpräsidenten

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Ausnahmezustand | aufgehoben, jährlich verlängert oder ausgeweitet, Start jährlich verlängert | keine | Freiheit und Ordnung, Richtung Ordnung | alle | ersetzt die Notstandsbefugnisse, der Ausnahmezustand gilt seit 1948 und wird jedes Jahr verlängert |
| Wahlen verschieben | ja/nein, nein | 80 Stimmen | Freiheit und Ordnung, Richtung Ordnung | alle | Spiegelpaar |
| Staatliche Aufsicht über öffentliche Medien | ja/nein, nein | keine | Freiheit und Ordnung, Richtung Ordnung | alle | Entwurfsliste, Kerninteresse des Säkularen Zentrums (dagegen) |
| Nationalstaatsgesetz | ja/nein, nein, beschlossen 2018 | 61 Stimmen | Nation, Richtung jüdischer Nationalstaat | keine | Entwurfsliste |
| Staat aller Bürger | ja/nein, nein | 61 Stimmen | Nation, Richtung antizionistisch | keine | Spiegelpaar |
| gemeinsamer Staat mit gleicher Staatsbürgerschaft | ja/nein, nein, mit neuem Namen und neuer Flagge | 61 Stimmen | Nation, Richtung antizionistisch, und Sicherheit, Richtung Verhandlungslösung | alle | Spiegelpaar |
| Zukunft von Judäa und Samaria | Rückzug auf die Grenzen von 1967 mit Räumung aller Gemeinden und Rückkehrrecht, palästinensischer Staat in den Grenzen von 1967 mit Gebietstausch und Ostjerusalem als Hauptstadt, palästinensischer Staat mit den Siedlungsblöcken bei Israel, Status quo, Annexion des Jordantals oder Annexion von ganz Judäa und Samaria ohne Staatsbürgerschaft, Start Status quo | ein Staat nur mit laufenden Friedensverhandlungen und einer Autonomiebehörde über ihrem Kipppunkt, die Abgabe von Ostjerusalem nur mit Volksabstimmung oder 80 Stimmen | Sicherheit, Richtung harte Linie, und Nation, Richtung jüdischer Nationalstaat | keine | Spiegelpaar in sechs Stufen nach den Ankerpunkten der Achse Sicherheit, als Entscheidung der ganzen Regierung hier und nicht bei Verteidigung. Ersetzt eigene Gesetze für Rückzug, Ostjerusalem, Rückkehrrecht und zwei Staaten. Den Rückzug ohne Abkommen kann Israel wie 2005 in Gaza allein beschließen |
| Budget der Nachrichtendienste | Betrag, etwa 7 Mrd. Schekel für Mossad und Schin Bet | keine | Sicherheit, Richtung harte Linie | keine | neu. Beide Dienste hängen direkt am Amt des Ministerpräsidenten, der militärische Nachrichtendienst steckt im Verteidigungsbudget. Das Budget hebt langsam die Aufklärung |
| Sperrklausel | Stufen 1, 1,5, 2, 3,25 und 4 %, Start 3,25 | 61 Stimmen | Freiheit und Ordnung, höher Richtung Ordnung, dazu Eigennutz | keine | Entwurfsliste, aus Inneres, damit das Wahlrecht beisammen ist (siehe Knesset-Wahlsystem). 2014 von 2 auf 3,25 % erhöht |

- Aus dem Kanzleramt des Originals wandern Strafmündigkeit und Maximale Haftstrafe zur Justiz, der Einbürgerungstest zu Inneres (sein Faktor auf die Zuwanderung trägt Enkelklausel und Einbürgerungsregeln) und Cannabis zur Gesundheit.
- Der Ausnahmezustand nach [Wikipedia](https://en.wikipedia.org/wiki/Israeli_state_of_emergency) und [Jerusalem Post](https://jpost.com/national-news/high-court-upholds-state-of-emergency).
- Aufklärung ist ein Wert von 0 bis 100, Start 70 (S). Er folgt dem Budget der Nachrichtendienste langsam, die Lücke halbiert sich in etwa zwei Jahren, weil Quellen und Netze Zeit brauchen. Hohe Aufklärung vereitelt mehr Anschläge und macht verdeckte Einsätze möglich (siehe Militäreinsatz). Eine Garantie ist sie nicht, ein Rest an Überraschung bleibt immer, wie am 7. Oktober 2023.
- 2016 bekamen Mossad und Schin Bet zusammen 7,5 Mrd. Schekel, für 2018 waren 8,6 Mrd. geplant, ohne Renten (Asharq al-Awsat nach dem Finanzministerium).

#### Finanzen

Steuern liegen bei Finanzen, zweckgebundene Beiträge und Gebühren bei dem Ressort, das das Geld ausgibt, wie im Original die Beitragssätze bei Arbeit und Gesundheit. Bau, Verkehr und Infrastruktur steuert das Angebot, also Wohnungsbau, Mieten, Siedlungsbau, Straßen, Bahn und Energie.

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Mehrwertsteuer | Prozent, 18 | keine | Wirtschaft, Richtung Sozialstaat | alle | Original, die Wirkung auf die Obergrenze der Zufriedenheit bleibt |
| Einkommensteuer niedrig, mittel, hoch | Prozent in drei Stufen, Start 14, 31 und 48 | keine | Wirtschaft, Richtung Sozialstaat | Arbeitnehmer, Selbstständige | Original. Niedrig sind Einkommen bis 9.010 Schekel im Monat (dort 10 und 14 %), mittel bis 20.000 (21 und 31 %), hoch alles darüber (34, 48 und 50 %). Start ist der höchste Satz jeder Stufe, geeicht wird über die Steuereinnahmen von 261,7 Mrd. |
| Unternehmenssteuer | Prozent, 26,5 | keine | Wirtschaft, Richtung Sozialstaat | Selbstständige | Entwurfsliste |
| Grunderwerbsteuer für Investoren | Prozent, 5 | keine | Wirtschaft, Richtung Sozialstaat | keine | neu. Jeder Prozentpunkt mehr senkt die Käufe von Investoren um 10 % und wirkt so auf die Wohnpreise je Region |
| Subventionen | Betrag, aus dem Haushalt | keine | Wirtschaft, Richtung Sozialstaat | Arbeitnehmer | Original |
| Staatsunternehmen | verstaatlichen, halten oder privatisieren, Start halten | keine | Wirtschaft, verstaatlichen Richtung Sozialstaat, privatisieren Richtung Markt | Arbeitnehmer | Entwurfsliste, als Spiegelpaar dreistufig |
| Gelder der Autonomiebehörde | überweisen, Abzug der Zahlungen an Häftlinge oder ganz einbehalten, Start überweisen | keine | Sicherheit, Richtung harte Linie | keine | nachgetragen aus Außen, weil das Finanzministerium die Gelder überweist. Abzug und Einbehalten lösen rote Linien aus, mittel bei der Autonomiebehörde, schwach bei USA, EU und Judäa und Samaria (siehe Rote Linien und Kipppunkte). Vorbilder sind das Einbehalten von Januar bis März 2015 und das Gesetz von 2018, beschlossen mit 87 zu 15 Stimmen |
| Kaufsteuer auf Autos | Prozent, 83, für Elektroautos weniger | keine | Wirtschaft, Richtung Sozialstaat | Arbeitnehmer | Nachtrag mit Bau. Steuern machen Autos in Israel besonders teuer |
| Kraftstoffsteuer | Schekel je Liter, etwa 3,06 | keine | Wirtschaft, Richtung Sozialstaat | Arbeitnehmer | Nachtrag mit Bau. Die Ökosteuer aus Umwelt geht darin auf und bringt ihren Haken auf die Obergrenze der allgemeinen Zufriedenheit mit, die Schwellen setzt Teil 3 neu. 2015 brachte sie 17,2 Mrd. Schekel |

- Die echten Senkungen kommen nicht als historisches Ereignis. Sie passieren, wenn der Computer das Ressort hält, und dienen im Verlaufstest als Vergleich. Die Mehrwertsteuer sank am 1. Oktober 2015 auf 17 %, die Unternehmenssteuer 2016 auf 25 %, 2017 auf 24 % und 2018 auf 23 %, die Grunderwerbsteuer für Investoren stieg im Juni 2015 auf 8 % bis 4,8 Mio. Schekel und 10 % darüber.
- Mehrwertsteuer und Unternehmenssteuer nach [Jewish Press](https://jewishpress.com/news/breaking-news/netanyahu-kahlon-cut-taxes-to-spur-sluggish-economy/2015/09/03) und [Wikipedia](https://en.wikipedia.org/wiki/Taxation_in_Israel), Stufen der Einkommensteuer nach [Times of Israel](https://blogs.timesofisrael.com/2014-payroll-changes-for-salaried-employees-in-israel/) und [Globes](https://en.globes.co.il/en/article-employee-tax-burden-rising-in-israel-1001117484), Grunderwerbsteuer nach [Globes](https://en.globes.co.il/en/article-mortgage-taking-reached-record-nis-7b-in-june-1001052372) und [Globes](https://en.globes.co.il/en/article-treasury-seeks-instant-investment-property-tax-hike-1001046833).
- Gelder der Autonomiebehörde nach [Times of Israel](https://www.timesofisrael.com/knesset-passes-law-freezing-pa-funding-over-terror-payouts/) und [Jewish Chronicle](https://thejc.com/news/israel/israel-freezes-palestinian-authority-funds-over-terror-payouts-spemxl3s).
- Kaufsteuer und Kraftstoffsteuer nach [Globes](https://en.globes.co.il/en/article-1000674116), [Ynet](https://www.ynetnews.com/business/article/r1fcg5z00me) und [Globes](https://en.globes.co.il/en/article-gasoline-to-fall-below-nis-6-per-liter-saturday-night-1001077272), Einnahmen 2015 nach [Globes](https://en.globes.co.il/en/article-fuel-in-israel-more-expensive-than-most-of-eu-1001098240).

#### Verteidigung

Im Original hat das Ressort fünf Gesetze, Wehrpflicht, Zahl der Berufssoldaten, Budget, Kriegseinsatz und eingesetzte Soldaten. Kriegseinsatz und eingesetzte Soldaten gehen im Militäreinsatz auf (siehe unten), die drei anderen bleiben.

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Wehrdienstdauer | Monate für Männer von 24 bis 36, Start 32, Frauen fest 24 | keine | Sicherheit, länger Richtung harte Linie, und Freiheit und Ordnung, kürzer Richtung liberal | Soldaten und Reservisten, Eltern | Wehrpflicht aus dem Original, das selbst mit 0 startet. Die Kürzung von 36 auf 32 Monate wurde 2014 beschlossen und gilt für alle, die ab Juli 2015 eingezogen werden, im Spiel ohne Frist. Der Computer ändert in Schritten von 2 Monaten, höchstens 4 auf einmal |
| Berufsarmee | ja/nein, nein | keine | keine starke Achse | Soldaten und Reservisten, Eltern | neu, statt der 0 bei der Wehrpflicht im Original. Bei ja fallen Wehrdienst und Dienst der Frauen, der Wehrdienst für Ultraorthodoxe und der Zivildienst weg, und die Reserve bekommt keinen Nachschub mehr. Feste Haltung 2015, nur Zehut ist dafür. Neue Parteien sind dagegen, der Spieler wählt frei |
| Wehrdienst für Ultraorthodoxe | Freistellung, Quoten ohne Strafen oder Pflicht mit Strafen, Start Quoten ohne Strafen | keine | Religion und Staat, Richtung säkular, und Nation, Richtung jüdischer Nationalstaat | Soldaten und Reservisten | Entwurfsliste, Kerninteresse der Ultraorthodoxen. Das Gesetz von 2014 setzte bis 2017 Quoten ohne Strafen, die Quoten wurden verfehlt, ohne dass etwas geschah. Fristen gibt es im Spiel nicht, die Ultraorthodoxen drängen von sich aus Richtung Freistellung |
| Zivildienst für arabische Bürger | ja/nein, nein (bisher freiwillig) | keine | Nation, Richtung jüdischer Nationalstaat | Studierende | Entwurfsliste, Kerninteresse der arabischen Bürger |
| Ausgleich für Reservisten | Betrag, aus dem Haushalt | keine | Wirtschaft, Richtung Sozialstaat | Soldaten und Reservisten | Entwurfsliste, zählt vor allem bei großen Einsätzen, wenn die Reservisten der Wirtschaft fehlen |
| Verteidigungsbudget | Betrag, 56,1 Mrd. Schekel | keine | Sicherheit, Richtung harte Linie | Soldaten und Reservisten | Original, wirkt auf den Zustand der Armee und hier auch auf die Raketenabwehr. Mit Nachträgen kamen 2015 fast 70 Mrd. zusammen |
| Zahl der Berufssoldaten | Anzahl, aus dem Haushalt | keine | Sicherheit, Richtung harte Linie | Soldaten und Reservisten | Original, bei einer Berufsarmee die ganze Truppe |
| Militäreinsatz | Entscheidung der Regierung mit Ziel und Umfang, Start kein Einsatz | keine, ohne Abstimmung | Sicherheit, Richtung harte Linie | Soldaten und Reservisten, Eltern | ersetzt Kriegseinsatz und eingesetzte Soldaten aus dem Original (siehe unten) |
| Ausreise der Palästinenser | nein, freiwillige Ausreise fördern oder erzwungene Umsiedlung, Start nein | für Gaza nur unter Kontrolle nach einem Militäreinsatz | Sicherheit, Richtung harte Linie, und Nation, Richtung jüdischer Nationalstaat | keine | Spiegelpaar, die echte Stelle dafür sitzt im Verteidigungsministerium |
| Militärzensur | ja/nein, ja | keine | Freiheit und Ordnung, Richtung Ordnung | keine | Spiegelpaar |
| Abriegelung von Gaza | öffnen, Abriegelung mit Hilfsgütern (seit 2007) oder vollständig auch ohne Hilfsgüter, Start Abriegelung mit Hilfsgütern | keine | Sicherheit, Richtung harte Linie | keine | Spiegelpaar, nachgetragen aus Außen, die Stelle für die Grenzübergänge sitzt im Verteidigungsministerium. Die vollständige Abriegelung löst rote Linien aus, stark bei Ägypten und Jordanien, mittel bei EU und Golfstaaten, bei den USA mittel unter Demokraten und schwach unter Republikanern (siehe Rote Linien und Kipppunkte). Öffnen hebt über den Schmuggel den Grundwert der Hamas |

- Die weitere Kürzung auf 30 Monate, beschlossen 2016 für alle ab Juli 2020, kommt nicht als historisches Ereignis. Sie passiert, wenn der Computer das Ressort hält, und dient im Verlaufstest als Vergleich.
- Wehrdienst nach [Jerusalem Post](https://www.jpost.com/israel-news/idf-cuts-male-soldiers-service-from-36-to-32-months-408154) und [INSS](https://www.inss.org.il/publication/short-service/), Wehrdienst für Ultraorthodoxe nach [Israel Policy Forum](https://www.israelpolicyforum.org/wp-content/uploads/2024/04/The-Haredi-Exemption.pdf), [KAS](https://www.kas.de/de/web/israel/laenderberichte/detail/-/content/wehrpflicht-fuer-ultrareligioese) und [Jerusalem Post](https://www.jpost.com/Israel-News/Defense-Ministry-Haredi-enlistment-targets-of-current-conscription-law-not-being-met-432510), Verteidigungsbudget nach [Jerusalem Post](https://www.jpost.com/Israel-News/Politics-And-Diplomacy/Knesset-kicks-off-budget-debates-434288) und [Globes](https://en.globes.co.il/en/article-nis-25b-israel-defense-budget-supplement-approved-1001091536).

Der Militäreinsatz ist eine Entscheidung der Regierung und kein Gesetz. Nach dem Grundgesetz Die Regierung beschließt die Regierung über Krieg und größere Einsätze, seit 2018 dauerhaft das Sicherheitskabinett, die Knesset stimmt nicht ab ([IDI](https://en.idi.org.il/articles/51077)). Im Original ist der Kriegseinsatz dagegen ein Dauereinsatz in einem fiktiven Aufbauland nach dem Vorbild Afghanistan, der wie jedes Gesetz durch das Parlament muss und bis zur Abstimmung alle anderen Gesetze sperrt.

| Punkt | Regel |
| --- | --- |
| Wer entscheidet | die Partei, die Verteidigung hält, dazu der Ministerpräsident über seine Regel für alle Ressorts. Will er eine andere Option, braucht er die Zustimmung des Verteidigungsministers, der ein Veto hat. Zugestimmt wird nach der Toleranz des Anteils seines Chefs (pragmatisch 20, prinzipientreu 10, kompromisslos 0 Punkte auf der Achse Sicherheit), widerwillig kostet es ihn 5 Punkte Koalitionszufriedenheit (S, Entscheidung vom 1. Dezember 2026). Partner reagieren über die Koalitionszufriedenheit und ihre Position bei Sicherheit |
| Freischaltung | immer offen, der Anlass ändert nur die Folgen. Je stärker der Anlass (siehe Werte des Einsatzes unten), desto mehr sammelt sich das Land hinter der Regierung und desto schwächer wirken die roten Linien der Partner. Bei einem großen Einsatz oder Kontrolle gibt es Freude für die Regierung von 0,15 mal Anlass bei allen Milieus außer den arabischen Bürgern, sie halbiert sich in drei Wochen. Die Reize der roten Linien der Partner zählen mal (1 minus Anlass durch 150). Weil der Anlass aus den letzten vier Wochen kommt, lässt beides ohne neue Zwischenfälle von selbst nach. Beim 7. Oktober steht der Sammlung der Ärger über den Anschlag gegen die Regierung gegenüber, der sich erst in einem Jahr halbiert (S) (Codereife 8b Sicherheit v2). Ohne Anlass ist es ein Präventivschlag, ohne Sammlung und mit voller Härte der roten Linien. Kam vorher ein großer Anschlag durch (Versagen, im Jahr danach), gibt es für die Regierung keine Sammlung. Ab Anlass 50 treten Oppositionsparteien, die bei Sicherheit höchstens 40 Punkte vom Ministerpräsidenten entfernt stehen, ohne Forderungen als Einheitsregierung ein, mit einem Sitz im Kriegskabinett, Volkstribune nicht. Endet die Einheitsregierung und hat die Koalition ohne diese Parteien keine 61 Sitze, bleiben sie als normale Partner, wenn sie nicht unzufrieden sind. Beim Rauswurf eines Partners zählen sie nicht mit, außer der Regierungschef will die Neuwahl (Entscheidung vom 2. Dezember 2026). Die Sammlung geht dann an sie, Freude 0,15 mal Anlass bei allen Milieus außer den arabischen Bürgern, die sich in einem Jahr halbiert. Nach 26 Wochen ohne Anlass ab 50 treten sie wieder aus (alles S). Vorbild ist Gantz im Oktober 2023, der Likud brach in den Umfragen ein, Gantz stieg (Entscheidung vom 1. Dezember 2026) |
| Ziel | Hamas, Hisbollah, Iran oder Judäa und Samaria, dazu Ägypten und Jordanien nur nach ihrem Kriegseintritt (siehe Rote Linien und Kipppunkte). Angriffe in Syrien zählen je nach Ziel zum Iran oder zur Hisbollah |
| Umfang | begrenzt (Luftangriffe, Razzien), groß (Bodenoffensive mit Reservisten, beim Iran eine lange Luftkampagne) Kontrolle (die Truppen bleiben) oder verdeckt (gezielte Tötung, Sabotage, Cyber). Dazu kommt der Kampf zwischen den Kriegen als Dauerbefehl (siehe Zwischenfälle unter Zustandsdaten 2015). Kontrolle gibt es nur für Gaza und den Libanon |
| Dauer | läuft, bis die Regierung den Einsatz beendet, wie der Kriegseinsatz im Original. Kleinster Schritt ist eine Woche. Der Computer beendet ihn, wenn sein Kriegsziel erreicht ist. Das Ziel hängt an der Linie der Partei mit dem Ressort bei Sicherheit, je härter, desto weiter will sie die Bedrohung senken, Zielwert 60 minus 0,5 mal Position (S). Dazu endet er an der Grenze des Umfangs, und Parteien links der Mitte beenden ihn, sobald 2 Wochen Ruhe ist (Entscheidung vom 1. Dezember 2026) |
| Wirkung je Woche | Verluste (siehe unten). Die Bedrohung sinkt bis zur Grenze des Umfangs, die Vergeltung richtet sich nach der aktuellen Bedrohung und wird so schwächer. Bei einem großen Einsatz fehlen die Reservisten der Wirtschaft, und die Partner setzen über ihre roten Linien Woche für Woche Reize |
| Kontrolle | keine Raketen mehr, und die Bedrohung wächst nicht nach. Dafür kosten Verluste und Ausgaben ohne Ende, wie der Dauereinsatz im Original. Erst unter Kontrolle gehen die Ausreise aus Gaza und die Rückkehr nach Gaza |
| Verdeckt | nur mit Aufklärung über 60 (S), die Erfolgschance steigt mit der Aufklärung. Ein Erfolg senkt die Bedrohung des Ziels gezielt, etwa die Führung oder das Atomprogramm, kostet kaum Soldaten und löst kaum rote Linien aus, weil sich niemand bekennt. Vergeltung gibt es wie bei begrenzten Einsätzen. Misslingt er, wird er bekannt und setzt Reize bei den Partnern, wie 1997 der gescheiterte Anschlag auf Maschal in Amman bei Jordanien. Vorbilder sind Stuxnet um 2010 und die Pager der Hisbollah im September 2024 |
| Hilfe der USA | Greift der Iran an, helfen die USA unter beiden Parteien bei der Abwehr, wenn die Beziehung über 40 liegt (S), so wird die Raketenabwehr weniger schnell überlastet. Mitmachen gibt es nur gegen den Iran und nur unter einer republikanischen Regierung mit einer Beziehung über 70 (S), dann steht im Einsatzfenster der Knopf mit den USA. Gegen Hamas und Hisbollah haben die USA nie selbst gekämpft. Mit den USA sinkt die Bedrohung durch den Iran stärker, weil nur sie die tiefsten Anlagen wie Fordow zerstören können, Verluste und Kosten für Israel fallen geringer aus. Dafür halbiert sich die Chance der regierenden Partei bei der nächsten Wahl in den USA, nach einer Amtszeit von 70 auf 35 %, nach zwei oder mehr von 20 auf 10 % (siehe Regierung in Washington). Die Hilfe bei der Abwehr zählt nicht als Angriffskrieg |
| Zurückhaltung | die andere Wahl nach einem Angriff. Die Bedrohung bleibt stehen, und Milieus mit harter Linie sind unzufrieden, wie 2018 beim Rücktritt Liebermans nach der Waffenruhe mit der Hamas |
| Computer | entscheidet nach den Werten des Einsatzes und seiner Position bei Sicherheit, dazu nach dem Typ des Chefs. Weil verdeckte Schläge keinen Wert haben, gelten feste Regeln. Den Kampf zwischen den Kriegen führt er gegen Hisbollah und Iran ab Bedrohung 50, außer seine Partei steht bei Sicherheit klar Richtung Verhandlungslösung, gegen die Hamas nicht, wie die echten Regierungen bis 2023. Gegen den Iran führt er ab Bedrohung 80 einmal im Jahr einen verdeckten Einsatz (Schritt 9a Zwischenfälle v1) |

Werte des Einsatzes auf Sicherheit je Stärke des Anlasses (S), dazwischen gerade Linie. Werte über +100 sind gewollt, ohne Anlass will so niemand einen großen Einsatz.

| Option | Stärke 0 | 30 | 50 | 100 |
| --- | --- | --- | --- | --- |
| Zurückhaltung | +60 | −10 | −60 | −85 |
| begrenzt | +100 | +40 | −15 | −60 |
| groß | +140 | +100 | +60 | −10 |
| Kontrolle | +180 | +150 | +110 | +80 |

- Die Stärke des Anlasses reicht von 0 bis 100 und ergibt sich aus den Toten der letzten vier Wochen und der Bedrohung des Ziels (S). Ein einzelner tödlicher Anschlag liegt etwa bei 20, Raketenbeschuss wie 2012 bei 30, ein Krieg wie 2014 bei 50, der 7. Oktober bei 100.
- Jede Partei und jedes Milieu will wie bei Gesetzen die nächstgelegene Option, und danach bewerten die Milieus die Entscheidung der Regierung. Zurückhaltung ärgert die harte Linie also von selbst.
- Je schlimmer der Anlass, desto enger rücken die Werte zusammen und desto breiter wird der Konsens für einen großen Einsatz. Geeicht ist das an drei Regierungen des Likud, 2012 begrenzt, 2014 groß und nach dem 7. Oktober Kontrolle. Mit den ersten Werten wählte der Likud schon ab Anlass 37 groß, 2018 fast in jedem Lauf zweimal. Deshalb gelten jetzt begrenzt +100, +60, +40, −60 und groß +140, +140, +65, −10 (S), so kippt der Likud erst ab etwa 45 (Entscheidung vom 1. Dezember 2026). Nach dem 7. Oktober wollen Awoda und Yesh Atid einen großen Einsatz, Meretz einen begrenzten und die arabischen Parteien Zurückhaltung.
- Ein verdeckter Einsatz hat keinen Wert. Niemand bekennt sich, also können die Wähler ihn nicht bewerten. Fliegt er auf, zählt er wie ein begrenzter.
- Das Ziel hat keine eigenen Werte. Ob Iran oder Hamas, das ändert Kosten, Vergeltung und rote Linien.

Hilfe der USA nach [AP über PBS](https://www.pbs.org/newshour/world/trump-says-u-s-has-struck-3-iranian-nuclear-sites-joining-israeli-military-campaign), [Yahoo](https://www.yahoo.com/news/articles/trump-says-us-started-major-072612802.html), [Spokesman-Review](https://www.spokesman.com/stories/2024/oct/02/biden-says-he-wont-support-an-israeli-strike-on-ir) und [Arms Control Association](https://www.armscontrol.org/act/2024-11/news/under-us-pressure-israel-avoids-iran-nuclear-targets). Im Juni 2025 griffen die USA in den Krieg Israels gegen den Iran ein, im Februar 2026 begannen beide gemeinsam einen Krieg gegen den Iran. Biden half 2024 zweimal bei der Abwehr iranischer Raketen, lehnte aber Angriffe auf die Atomanlagen ab. Der Preis zu Hause folgt Karol und Miguel (2007), in Staaten mit vielen Toten im Irak verlor Bush 2004 deutlich Stimmen.

Im Original sterben je Woche 0 bis 7 Soldaten. Mit den Startwerten (Zustand der Armee 70,8, Sicherheit im Einsatzland 12,4) liegt die Chance auf mindestens einen Toten bei 12 % je Woche, das sind etwa 12 Tote im Jahr, und die Zahl der eingesetzten Soldaten ändert daran nichts. Für einen Dauereinsatz passt das, für Kriege ist es viel zu wenig.

| Einsatz | Verluste | je Woche |
| --- | --- | --- |
| Gegossenes Blei 2008/09, etwa 3 Wochen | 10 Soldaten | etwa 3 |
| Fels in der Brandung 2014, 7 Wochen | 66 Soldaten, davon 9 an einem Tag | etwa 10 |
| Libanonkrieg 2006, 34 Tage | 121 Soldaten | etwa 25 |
| Sicherheitszone im Libanon 1985 bis 2000 | 256 im Kampf | etwa 0,3 |

- Statt der festen Tabelle gibt es einen Erwartungswert je Woche, um den herum gewürfelt wird. Schwarze Tage wie im Juli 2014 bleiben möglich, eine Grenze bei 7 gibt es nicht.
- Den Erwartungswert bestimmen Ziel und Umfang als Datenwert, geeicht an der Tabelle (S). Er wird wie im Original mit dem Zustand der Armee verrechnet und dazu mit der aktuellen Bedrohung des Ziels, so werden die Verluste im Lauf eines Einsatzes kleiner.
- Bei Kontrolle bleibt die Rechnung des Originals fast, wie sie ist.
- Begrenzte Einsätze und Angriffe auf den Iran kosten kaum Soldaten, ihr Preis läuft über die Vergeltung.
- Die Zustimmung sinkt mit der Summe der Toten, bei den ersten am stärksten (Mueller 1973). Das ist die Bewertung nach Verlauf aus Strömungen und Ereignissen. Sie wirkt wie im Original über die Lebenslage Soldaten und Reservisten und dazu über die Eltern. Verluste kommen wie im Original als Zeitungsmeldung, aber nüchtern formuliert.
- Verluste nach [Wikipedia](https://en.wikipedia.org/wiki/Israel_casualties_of_war), [Times of Israel](https://www.timesofisrael.com/fallen-idf-soldiers-in-operation-protective-edge), [Außenministerium](https://embassies.gov.il/MFA/FOREIGNPOLICY/Terrorism/Pages/IDF-soldiers-killed-in-Operation-Protective-Edge.aspx) und [Israel Hayom](https://www.israelhayom.com/2020/05/24/israel-marks-20-years-from-historic-lebanon-withdrawal/).

#### Außen

Im Original hat das Ressort ein Gesetz, die Entwicklungshilfe. Sie wirkt auf das Ansehen in vier Regionen (westliche Welt, Ostblock, Ostasien, Dritte Welt), unter 10 Euro je Einwohner sinkt es. Im Mod bleibt der Haken und trägt die Öffentliche Diplomatie.

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Friedensverhandlungen mit der Autonomiebehörde | ja/nein, nein | keine | Sicherheit, Richtung Verhandlungslösung | keine | Entwurfsliste. Ohne laufende Verhandlungen gibt es keinen palästinensischen Staat (siehe Zukunft von Judäa und Samaria beim Ministerpräsidenten) |
| Haltung zum Atomabkommen | bekämpfen oder Ausgleich verhandeln, erst nach dem Ereignis | keine | Sicherheit, bekämpfen Richtung harte Linie | keine | Entwurfsliste, siehe Iran unter Zustandsdaten. Das Werben im Kongress steckt in bekämpfen |
| Beitritt zum Atomwaffensperrvertrag | ja/nein, nein | keine | Sicherheit, Richtung Verhandlungslösung | keine | Spiegelpaar zum Angriff auf das Atomprogramm des Iran, beendet die atomare Zweideutigkeit |
| Öffentliche Diplomatie und Diaspora | Betrag, etwa 130 Mio. Schekel (S) | keine | Nation, mehr Geld Richtung jüdischer Nationalstaat | keine | ersetzt die Entwicklungshilfe und nutzt ihren Haken. Wirkt klein und abflachend auf den Grundwert der Beziehung zu USA und EU. Die Reize der roten Linien gleicht sie nicht aus, die eigene Politik zählt mehr als die Werbung dafür (Nye 2004). Die Programme für die Diaspora gehen darin auf |

- Die Entwicklungshilfe fällt weg. Israel gibt etwa 0,07 % des Bruttonationaleinkommens, und die Regionen, auf die sie im Original wirkt, gibt es im Mod nicht ([OECD](https://www.oecd.org/en/publications/development-co-operation-profiles_2dcf1367-en/full-report/israel_fdb72fa3.html)).
- Öffentliche Diplomatie heißt in Israel Hasbara. 2016 gab die Regierung gegen die Delegitimierung Israels 128 Mio. Schekel aus, 44 Mio. davon im Ministerium für strategische Angelegenheiten ([Times of Israel](https://www.timesofisrael.com/israel-seen-as-a-pariah-state-says-top-strategy-official/)). Lobbys wie AIPAC sind unabhängig und werden vom Staat nicht bezahlt.
- Die Normalisierung mit den Golfstaaten ist kein Gesetz. Sie kommt als Ereignis mit Entscheidung, sobald der Kipppunkt erreicht ist.
- Aus Außen nachgetragen sind die Gelder der Autonomiebehörde bei Finanzen und die Abriegelung von Gaza bei Verteidigung. Rückzug, Ostjerusalem, Rückkehrrecht und zwei Staaten stecken in der Zukunft von Judäa und Samaria. Das Gebet auf dem Tempelberg kommt zu Inneres, die Legalisierung von Außenposten zu Bau, die Förderung der Einwanderung zur Eingliederungshilfe bei Inneres.

#### Bildung

Im Original hat das Ressort fünf Gesetze, Studiengebühren (500 Euro), Bafög (648 Euro) und die Ausgaben für Forschung, Schulen und Universitäten. Dazu kommt aus Familie die Kinderbetreuung.

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Schulbudget | Betrag, etwa 50 Mrd. Schekel | keine | Wirtschaft, Richtung Sozialstaat | Eltern | Original. Mit den Nachträgen kam das Bildungsministerium 2015 zum ersten Mal über 50 Mrd. |
| Kernfächer an ultraorthodoxen Schulen | Pflicht für alle Schulen, Förderung nach Kernfächern, Teilförderung ohne Kernfächer oder volle Förderung ohne Kernfächer, Start Teilförderung | keine | Religion und Staat, Pflicht Richtung säkular, volle Förderung Richtung religiös | Eltern | Entwurfsliste, als Spiegelpaar vierstufig. 2015 bekamen ultraorthodoxe Schulen ohne Kernfächer 55 % der Förderung regulärer Schulen. Das Gesetz von Yesh Atid von 2013 hätte das ab 2018 auf 35 % gesenkt, die neue Koalition kippte es im November 2015 mit 41 zu 28 Stimmen. Volle Förderung forderte die UTJ später |
| Hochschulbudget | Betrag, etwa 9,2 Mrd. Schekel (S) | keine | Wirtschaft, Richtung Sozialstaat | Studierende | Universitäten aus dem Original, 9,2 Mrd. waren es 2014. Gezielte Stipendien und die Grundlagenforschung stecken darin |
| Studiengebühren | Betrag, etwa 10.000 Schekel im Jahr (S) | keine | Wirtschaft, Richtung Markt | Studierende | Original, der Grundbetrag für den Bachelor lag 2020/21 bei 10.198 Schekel |
| Kinderbetreuung | Betrag, aus dem Haushalt | keine | Wirtschaft, Richtung Sozialstaat | Eltern | aus Familie im Original |

- Bafög fällt weg, eine allgemeine Studienförderung dieser Art gibt es in Israel nicht.
- Die Forschung wandert zu Wirtschaft und Soziales, weil die Innovationsbehörde in Israel zum Wirtschaftsministerium gehört. Ihr Haken auf die Wirtschaft geht mit.
- Schulbudget nach [Ynet](https://www.ynetnews.com/article/4698277), Hochschulbudget nach [Jerusalem Post](https://www.jpost.com/Israel-News/Universities-Colleges-and-students-band-together-to-fight-budget-cuts-409859), Studiengebühren nach [Bar-Ilan-Universität](https://www.biu.ac.il/sites/default/files/inline-files/Tuition_2_Asubmitted.pdf), Kernfächer nach [Times of Israel](https://www.timesofisrael.com/knesset-rolls-back-haredi-secular-studies-requirement/) und [Ynet](https://www.ynetnews.com/article/4836192).

#### Gesundheit

Im Original hat das Ressort fünf Gesetze, die Beiträge zur Kranken- und Pflegeversicherung (7,3 und 0,98 %), den Zusatzbeitrag, die Praxisgebühr und den Nichtraucherschutz. Dazu kommt Cannabis aus dem Kanzleramt.

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Gesundheitsbudget | Betrag, etwa 29 Mrd. Schekel, darin die jährliche Erweiterung des Gesundheitskorbs (2015 300 Mio.) | keine | Wirtschaft, Richtung Sozialstaat | alle | neu |
| Gesundheitssteuer | Prozent in zwei Stufen, 3,1 bis 60 % des Durchschnittslohns und 5 darüber | keine | Wirtschaft, Richtung Sozialstaat | Arbeitnehmer, Selbstständige | Beitrag zur Krankenversicherung aus dem Original. Zweckgebunden, die Nationalversicherung zieht sie ein, das Geld geht an die Krankenkassen |
| Zuzahlungen | Betrag, Höhe von 2015 (S) | keine | Wirtschaft, Richtung Markt | Rentner, Arbeitslose | Praxisgebühr und Zusatzbeitrag aus dem Original |
| Cannabis | verboten, Bußgeld statt Strafe oder legaler Verkauf, Start verboten | keine | Religion und Staat, legal Richtung säkular, und Freiheit und Ordnung, legal Richtung liberal | Studierende | aus dem Kanzleramt. Auf zwei Achsen, weil jede allein die Lager falsch trennt. Zehut ist rechtslibertär und bei Religion und Staat neutral, Yisrael Beiteinu ist säkular und steht bei Ordnung |

- Der Beitrag zur Pflegeversicherung gehört zu den Beiträgen zur Nationalversicherung bei Wirtschaft und Soziales. Der Nichtraucherschutz fällt weg, er liegt auf keiner Achse, und kein Milieu reagiert darauf.
- Medizinisches Cannabis ist erlaubt, 2017 hatten etwa 25.000 Menschen eine Lizenz. Das Bußgeld statt Strafe beschloss die Knesset im Juli 2018, in Kraft ist es seit April 2019. Dagegen waren 2020 Litzman von der UTJ und Rafi Peretz von den Nationalreligiösen, Ra'am blieb gegen eine weitere Legalisierung. Dafür waren Abgeordnete quer durch die Parteien.
- Budget nach [Times of Israel](https://www.timesofisrael.com/knesset-narrowly-passes-first-reading-of-massive-2-year-budget/), Gesundheitskorb nach [Jerusalem Post](https://www.jpost.com/israel-news/health/treasury-allocation-for-expanding-health-basket-remains-nis-300-376043), Gesundheitssteuer nach [Nationalversicherung](https://www.btl.gov.il/English%20Homepage/Insurance/Ratesandamount/Pages/forSalaried.aspx), Cannabis nach [Wikipedia](https://en.wikipedia.org/wiki/Cannabis_in_Israel), [Jewish Chronicle](https://www.thejc.com/news/israel/israeli-cabinet-approves-decriminalising-use-of-marijuana-1.433874), [Times of Israel](https://www.timesofisrael.com/cannabis-legalization-bill-clears-first-hurdle) und [Times of Israel](https://www.timesofisrael.com/marijuana-decriminalization-bill-penalizes-users-under-21/).

#### Wirtschaft und Soziales

Hier kommen im Original drei Ministerien zusammen. Arbeit hat die Beiträge zur Arbeitslosen- und Rentenversicherung (1,5 und 9,95 %), den Sozialhilfesatz (364 Euro), die 1-Euro-Jobs und das Renteneintrittsalter (67). Familie hat Kindergeld (184 Euro), Elterngeld (647 Euro), die Dauer des Elterngeldbezugs (12 Monate) und das Sorgerecht für Väter. Aus Bildung kommt die Forschung. Was dieselbe Wirkung hat, ist zusammengefasst.

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Beiträge zur Nationalversicherung | Prozent in zwei Stufen, 0,4 bis 60 % des Durchschnittslohns und 7 darüber | keine | Wirtschaft, Richtung Sozialstaat | Arbeitnehmer, Selbstständige | die Beiträge zur Arbeitslosen-, Renten- und Pflegeversicherung aus dem Original in einem Gesetz |
| Arbeitslosengeld und Grundsicherung | Betrag (S) | keine | Wirtschaft, Richtung Sozialstaat | Arbeitslose | Sozialhilfesatz aus dem Original |
| Arbeitspflicht in der Grundsicherung | ja/nein, nein | keine | Wirtschaft, Richtung Markt | Arbeitslose | 1-Euro-Jobs aus dem Original, Vorbild ist der Wisconsin-Plan von 2005 bis 2010 |
| Renteneintrittsalter | Jahre, Männer und Frauen getrennt, Start 67 und 62, Schritt 1 Jahr | keine | Wirtschaft, höher Richtung Markt | Rentner, Arbeitnehmer | Original. Frauen bleiben bei 62, bis eine Partei es ändert. In echt scheiterte die geplante Anhebung auf 64, Kahlon verschob sie 2015 und der Finanzausschuss strich sie 2017 (Times of Israel, Haaretz) |
| Altersrente | Betrag, etwa 1.500 Schekel (S) | keine | Wirtschaft, Richtung Sozialstaat | Rentner | Entwurfsliste |
| Rentenzuschlag für Einwanderer | Betrag (S) | keine | keine starke Achse | Rentner | Kerninteresse der Russischsprachigen. Keine starke Achse, die Haltung folgt der Vertretung der Einwanderer |
| Kindergeld | Betrag je Kind, 140 Schekel | keine | Wirtschaft, Richtung Sozialstaat, und Religion und Staat, mehr Richtung religiös | Eltern | Original, Kerninteresse der Ultraorthodoxen. Liegt auch auf Religion und Staat, weil vor allem kinderreiche ultraorthodoxe Familien davon leben |
| Mutterschaftsurlaub | Wochen, 14, voll bezahlt | keine | Wirtschaft, Richtung Sozialstaat | Eltern | Elterngeld und Dauer aus dem Original in einem Gesetz |
| Mindestlohn | Betrag, 4.650 Schekel | keine | Wirtschaft, Richtung Sozialstaat | Arbeitnehmer, Selbstständige | Entwurfsliste |
| Forschung und Innovation | Betrag (S) | keine | keine starke Achse | keine | aus Bildung, für die Innovationsbehörde |
| Preisaufsicht für Grundprodukte | keine Höchstpreise, Höchstpreise für Grundnahrungsmittel wie Brot und Milch oder Höchstpreise für viele Waren, Start Höchstpreise für Grundnahrungsmittel | keine | Wirtschaft, ausweiten Richtung Sozialstaat | alle | neu, für die Preisregeln aus den Zustandsdaten |

- Der Mindestlohn stieg im April 2015 auf 4.650 Schekel, die nächsten Stufen waren 4.825 im Juli 2016 und 5.000 im Januar 2017. Sie kommen ohne Frist und passieren, wenn der Computer das Ressort hält.
- Bis Mai 2015 gab es 140 Schekel Kindergeld für jedes Kind, ab Mai 150 für das erste und 188 ab dem zweiten. Beschlossen wurde das erst mit dem Haushalt im November, deshalb startet das Spiel bei 140 und die Forderung der UTJ entsteht von selbst.
- Beim Rentenzuschlag ist der Streit von 2016 das Vorbild. Liberman forderte mehr Rente für Einwanderer, am Ende galt der Zuschlag von 1,4 Mrd. Schekel für alle Älteren, weil Kulanu und das Finanzministerium Leistungen nach Herkunft ablehnten. Das ergibt sich im Spiel aus ihren Positionen.
- Das Sorgerecht für Väter fällt weg (siehe Justiz).
- Nationalversicherung nach [Nationalversicherung](https://www.btl.gov.il/English%20Homepage/Publications/AnnualSurvey/2015/Documents/Chapter%204_Collection.pdf), Renteneintrittsalter nach [Nationalversicherung](https://www.btl.gov.il/English%20Homepage/Publications/AnnualSurvey/2015/Documents/Chapter%203_Old%20Age.pdf), Mindestlohn nach [Bank of Israel](https://boi.org.il/media/jd0bwyd4/chap-5.pdf), Kindergeld nach [Nationalversicherung](https://www.btl.gov.il/English%20Homepage/Publications/AnnualSurvey/2016/Documents/Chapter%203_Children.pdf), Rentenzuschlag nach [Arutz Sheva](https://www.israelnationalnews.com/news/212785) und [Times of Israel](https://www.timesofisrael.com/coalition-talks-snag-over-immigrant-pensions/).

#### Inneres

Inneres sitzt auf dem Platz von Familie im Original, deren Leistungen gehen an Wirtschaft und Soziales. Aus dem Kanzleramt kommt der Einbürgerungstest, der über einen Faktor auf die Zuwanderung wirkt.

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Zuweisungen an die Städte | Betrag (S) | keine | keine starke Achse | keine | Entwurfsliste, Kerninteresse von Peripherie und Traditionellen. Ein Betrag für das ganze Land, verteilt nach festem Schlüssel auf die Regionen, schwache Gemeinden bekommen mehr |
| Förderprogramm für arabische und drusische Gemeinden | Betrag (S), noch ohne den Plan 922 vom Dezember 2015 | keine | keine starke Achse | keine | Kerninteresse von arabischen Bürgern und Drusen. Ein Betrag, der dort wirkt, wo arabische und drusische Orte liegen. Plan 922 und weitere Erhöhungen passieren, wenn der Computer das Ressort hält |
| Polizeibudget | Betrag, etwa 10 Mrd. Schekel | keine | keine starke Achse | alle | Entwurfsliste. In Israel hat die Polizei ein eigenes Ministerium, im Spiel liegt sie bei Inneres. Keine starke Achse, weil auch Liberale mehr Polizei wollen, sobald die Gewalt im eigenen Ort steigt. Wirkt über die Kriminalität und als aktuelles Thema |
| Befugnisse von Polizei und Sicherheitsdienst | Überwachung nur mit Gerichtsbeschluss, Überwachung mit Erlaubnis von Gericht oder Regierung oder Überwachung ohne Erlaubnis und Demonstrationsverbote, Start Überwachung mit Erlaubnis von Gericht oder Regierung | keine | Freiheit und Ordnung, ausweiten Richtung Ordnung | Studierende | Überwachung und Demonstrationsrecht aus der Entwurfsliste in einem Gesetz |
| Jüdisches Gebet auf dem Tempelberg | ja/nein, nein | keine | Nation, Richtung jüdischer Nationalstaat | keine | aus Außen. Nur auf Nation, weil das Oberrabbinat und die ultraorthodoxen Rabbiner Juden das Betreten verbieten. Erlauben ändert den Status quo und löst rote Linien aus, stark bei Hamas, Judäa und Samaria sowie Ägypten und Jordanien, mittel bei den Golfstaaten, schwach bei Hisbollah, Iran, USA, EU und Autonomiebehörde (siehe Rote Linien und Kipppunkte) |
| Rückkehrgesetz | abschaffen, ohne Enkelklausel oder mit Enkelklausel, Start mit Enkelklausel | keine | abschaffen Nation, Richtung antizionistisch, ohne Enkelklausel Religion und Staat, Richtung religiös | keine | Spiegelpaar, Enkelklausel aus der Entwurfsliste. Die Streichung der Enkelklausel löst bei den USA eine schwache rote Linie aus (Diaspora). Trägt mit dem Faktor des Einbürgerungstests die jüdische Zuwanderung |
| Familienzusammenführung und Staatsbürgerschaft | offen wie bei allen Ehepartnern, Sperre für Palästinenser oder dazu Entzug mit Ausweisung bei Illoyalität, Start Sperre | keine | Nation, Sperre und Entzug Richtung jüdischer Nationalstaat | keine | Spiegelpaar, Einbürgerung durch Heirat aus der Entwurfsliste. Trägt mit dem Faktor des Einbürgerungstests die arabische Zuwanderung |
| Eingliederungshilfe für Einwanderer | Betrag (S), mit der Förderung der Einwanderung | keine | Wirtschaft, Richtung Sozialstaat | keine | Entwurfsliste |

- Den Einbürgerungstest gibt es in Israel so nicht, sein Faktor auf die Zuwanderung trägt Rückkehrgesetz und Familienzusammenführung.
- Vom Ministerium für innere Sicherheit mit 15 Mrd. Schekel gingen 2015 etwa 10 Mrd. an die Polizei.
- Das Gesetz zur Familienzusammenführung von 2003 wurde jedes Jahr verlängert und traf 25.000 bis 30.000 palästinensische Familien. Offen war es nur von Juli 2021 bis März 2022, als es ausgelaufen und noch nicht neu beschlossen war. Die äußerste Stufe folgt dem Gesetz von 2023, das nach dem Entzug der Staatsbürgerschaft die Ausweisung nach Judäa und Samaria oder Gaza erlaubt. Den Entzug durch ein Gericht wegen Illoyalität gibt es seit 2008, er steckt in der Stufe Sperre.
- Die Bebauungspläne für arabische und drusische Orte kommen zu Bau, weil die Planungsbehörde seit 2013 nicht mehr bei Inneres liegt. Die Sperrklausel kommt zum Ministerpräsidenten.
- Polizeibudget nach [Times of Israel](https://www.timesofisrael.com/knesset-narrowly-passes-first-reading-of-massive-2-year-budget/), Familienzusammenführung nach [Al Jazeera](https://www.aljazeera.com/features/2022/3/15/devastating-how-israel-is-pulling-palestinian-families-apart) und [Wikipedia](https://en.wikipedia.org/wiki/Citizenship_and_Entry_into_Israel_Law), Entzug der Staatsbürgerschaft nach [Adalah](https://www.adalah.org/en/law/view/608) und [Adalah](https://www.adalah.org/en/content/view/10693).

#### Justiz

Justiz sitzt auf dem Platz von Umwelt im Original. Aus dem Kanzleramt kommen Strafmündigkeit und Maximale Haftstrafe, beide in israelischer Form. Atomkraft, Umweltzonen und Mülltrennung fallen weg, weil sie in der israelischen Politik keine Rolle spielen und Israel kein Atomkraftwerk hat. Die Ökosteuer geht in der Kraftstoffsteuer auf, die mit Bau zu Finanzen kommt, die Förderung der Erneuerbaren kommt zu Bau. Auch das Sorgerecht für Väter aus Familie fällt weg. Den Streit um das Sorgerecht für kleine Kinder gibt es in Israel, aber keine Partei und kein Milieu macht ihn zum Thema. Die großen Fragen des Familienrechts laufen über die religiösen Gerichte und gehören zu Religionsangelegenheiten.

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Richterwahl und Gerichte | Verfassung mit Grundrechten, die nur mit 80 Stimmen geändert werden kann, Fachleute in der Mehrheit im Wahlausschuss (Richter und Anwaltskammer), Politiker in der Mehrheit im Wahlausschuss oder Regierungsmehrheit wählt die Richter und die Knesset überstimmt Urteile mit 61 Stimmen, Start Fachleute in der Mehrheit | 61 Stimmen | Freiheit und Ordnung, Richtung Ordnung | keine | Richterwahl und Überstimmung aus der Entwurfsliste in einem Gesetz, weil alle Parteien zu beiden gleich stehen und beide 2023 als ein Paket kamen. Kerninteresse des Säkularen Zentrums (dagegen) und des Jüdischen Heims (dafür). Die dritte Stufe folgt dem Gesetz vom März 2025 und passiert, wenn der Computer das Ressort hält |
| Todesstrafe | abgeschafft, nur für NS-Verbrechen, Völkermord und Verrat (an Militärgerichten auch für Terror, aber nur einstimmig) oder für Terroristen, in Judäa und Samaria als Regelstrafe, Start nur für NS-Verbrechen, Völkermord und Verrat | keine | Freiheit und Ordnung, Richtung Ordnung, und Sicherheit, Richtung harte Linie | keine | Entwurfsliste. Die dritte Stufe folgt dem Gesetz vom März 2026 und passiert, wenn der Computer das Ressort hält. Sie löst rote Linien aus, mittel bei der EU, schwach bei den USA unter Demokraten (siehe Rote Linien und Kipppunkte). Auf die Bedrohung wirkt sie nicht, weil eine Abschreckung nicht belegt ist (National Research Council 2012) |
| Strafmaß | milder (Haft als letztes Mittel, mehr Bewährung), Ermessen der Richter oder Mindeststrafen für Gewalt, Waffen und Steinewürfe, Start Ermessen der Richter | keine | Freiheit und Ordnung, Richtung Ordnung | keine | Maximale Haftstrafe aus dem Kanzleramt, wirkt über deren Haken auf die Kriminalität und damit auch auf die Gewalt in arabischen Orten. Die Mindeststrafen für Steinewürfe 2015 und für illegale Waffen 2021 passieren, wenn der Computer das Ressort hält |
| Mindestalter für Haft | Betrag in Jahren, 14, strafmündig ist man ab 12 | keine | Freiheit und Ordnung, niedriger Richtung Ordnung | keine | Strafmündigkeit aus dem Kanzleramt, in Israel ging der Streit um das Alter für Haft. Das Jugendgesetz von 2016 erlaubt Haft ab 12 bei Mord, versuchtem Mord und Totschlag und passiert, wenn der Computer das Ressort hält |

- Im Wahlausschuss saßen bisher drei Richter des Höchstgerichts, zwei Minister, zwei Abgeordnete und zwei Vertreter der Anwaltskammer, für das Höchstgericht braucht es 7 von 9 Stimmen. Das Gesetz vom März 2025 ersetzt die Anwaltskammer durch politisch bestimmte Anwälte, so haben Politiker 6 statt 4 Sitze. Gelten soll es ab der nächsten Knesset. Die Streichung der Angemessenheit vom Juli 2023 hob das Höchstgericht im Januar 2024 auf.
- Die Todesstrafe wurde seit der Staatsgründung zweimal vollstreckt, zuletzt 1962 an Eichmann. Das Gesetz von 2026 ging mit 62 zu 48 Stimmen durch. Im Inland wählt der Richter zwischen Tod und lebenslang, in Judäa und Samaria ist der Tod die Regelstrafe, Bürgerrechtler klagten sofort vor dem Höchstgericht.
- Das Höchstgericht wurde in den 1990ern zum Schutz einer Elite, die ihre Mehrheit schwinden sah (Hirschl 2004). Deshalb verteidigt das Säkulare Zentrum das Gericht als Kerninteresse, und Peripherie und Religiöse greifen es an. Trifft eine Stufe mit mehr Macht für die Politik dieses Kerninteresse, geht das Säkulare Zentrum auf die Straße (siehe Proteste), bei hoher innerer Spannung bis zum Generalstreik.
- Richterwahl nach [Jerusalem Post](https://www.jpost.com/israel-news/article-846691), [AP über ClickOrlando](https://www.clickorlando.com/news/world/2025/03/27/israels-parliament-approves-a-key-part-of-netanyahus-divisive-judicial-overhaul/) und [Times of Israel](https://www.timesofisrael.com/liveblog_entry/knesset-passes-contentious-law-to-increase-political-control-over-judicial-appointments/), Todesstrafe nach [Jerusalem Post](https://www.jpost.com/israel-news/politics-and-diplomacy/article-891688), [The JC](https://www.thejc.com/news/israel/knesset-passes-death-penalty-bill-e4tetyee) und [AP über ADN](https://www.adn.com/nation-world/2026/03/30/israels-parliament-approves-death-penalty-by-hanging-for-palestinians-convicted-of-deadly-attacks/), Strafmaß nach [JTA](https://www.jta.org/?p=1088764) und [Times of Israel](https://www.timesofisrael.com/knesset-okays-minimum-sentences-for-possession-trafficking-illegal-weapons/), Mindestalter für Haft nach [Times of Israel](https://www.timesofisrael.com/ministers-approve-lowering-minimum-incarceration-age-to-12/) und [Al Jazeera](https://www.aljazeera.com/news/2016/8/3/israel-imprisonment-of-palestinian-children-decried), Sorgerecht nach [Jerusalem Post](https://www.jpost.com/Israel/Ctee-End-gender-discrimination-in-custody-cases).

#### Bau, Verkehr und Infrastruktur

Bau, Verkehr und Infrastruktur sitzt auf dem Platz von Verkehr im Original und fasst die israelischen Ministerien für Bau und Wohnen, Verkehr und Energie zusammen. Aus Umwelt kommt die Förderung der Erneuerbaren. Die Flughäfen gehen in Straßen und Bahn auf. LKW- und PKW-Maut fallen weg, weil Israel keine allgemeine Maut kennt und die Staugebühr für Tel Aviv für ein eigenes Gesetz zu klein ist.

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Wohnungsbau | Betrag, Wohnungen auf Staatsland je Jahr, 45.000 (Ziel 2015) | keine | Wirtschaft, Richtung Sozialstaat | Eltern, Arbeitnehmer | Entwurfsliste, Kerninteresse von Peripherie und Traditionellen. Wirkt mit Verzögerung auf die Wohnpreise je Region. Kahlons Programm mit verbilligten Wohnungen für Erstkäufer vom Juni 2015 passiert, wenn der Computer das Ressort hält |
| Mietrecht | freie Mieten, faire Mietverträge (bewohnbare Wohnung, Kaution höchstens drei Monatsmieten) oder Mietpreisbremse (drei Jahre keine Erhöhung, danach höchstens 2 % im Jahr), Start freie Mieten | keine | Wirtschaft, Richtung Sozialstaat | Studierende, Arbeitnehmer | Mietpreisbremse aus der Entwurfsliste. Die fairen Mietverträge von 2017 passieren, wenn der Computer das Ressort hält |
| Straßen und Bahn | Betrag (S) | keine | keine starke Achse | Arbeitnehmer | Straßen, Bahn und Flughäfen aus dem Original in einem Budget. Es hält alle drei Zustände, deren Schnitt im Original unter 80 die Obergrenze der allgemeinen Zufriedenheit senkt |
| Förderung erneuerbarer Energien | Betrag (S) | keine | keine starke Achse | keine | Original, Haken auf den Anteil der Erneuerbaren und über den Ausstoß auf die Obergrenze der allgemeinen Zufriedenheit. Start mit gut 2 % Anteil statt 11,2 % im Original |
| Gasrahmen | ja/nein, nein | keine | Wirtschaft, Richtung Markt | keine | neu. Ohne Rahmen bleibt Leviathan liegen. Mit Rahmen beginnt die Förderung nach einigen Jahren (historisch 2020), Gas ersetzt Kohle und senkt den Ausstoß je Einheit Verbrennung, Gaslieferungen an Ägypten und Jordanien werden möglich. Der Beschluss vom Dezember 2015 passiert, wenn der Computer das Ressort hält |
| Baubudget für Gemeinden in Judäa und Samaria | Betrag (S) | keine | Sicherheit, Richtung harte Linie | keine | Entwurfsliste, Kerninteresse der Nationalreligiösen. Ein starker Anstieg löst die rote Linie Siedlungsausbau aus (siehe Rote Linien und Kipppunkte) |
| Außenposten | räumen, dulden oder legalisieren, Start dulden | keine | Sicherheit, Richtung harte Linie | keine | aus Außen. Legalisieren löst die rote Linie Legalisierung von Außenposten aus |
| Abzugsgesetz von 2005 | gilt ganz, aufgehoben für Nord-Samaria oder ganz aufgehoben mit Rückkehr nach Gaza, Start gilt ganz | keine | Sicherheit, Richtung harte Linie | keine | Rückkehr nach Gaza aus den roten Linien. Nord-Samaria zählt dort wie starker Siedlungsausbau, Gaza geht nur bei einem Militäreinsatz mit Kontrolle |
| Bebauungspläne für arabische und drusische Orte | Betrag (S) | keine | keine starke Achse | keine | Entwurfsliste, Kerninteresse von arabischen Bürgern und Drusen |
| Durchsetzung gegen illegales Bauen | Anerkennung und Legalisierung bestehender Bauten, wenige Abrisse oder Kaminitz-Gesetz (höhere Strafen, Abriss durch die Verwaltung), Start wenige Abrisse | keine | Freiheit und Ordnung, Richtung Ordnung | keine | neu, Gegenstück zu den Bebauungsplänen. Das Kaminitz-Gesetz von 2017 passiert, wenn der Computer das Ressort hält. Arabische Bürger und Drusen reagieren über ihre liberale Position auf der Achse |

- Im Original senkt eine Förderung unter 80 Euro je Einwohner den Anteil der Erneuerbaren, ab 100 Euro steigt er. Was nicht erneuerbar oder Atom ist, gilt als Verbrennung. Ihr Ausstoß je Einwohner senkt über vier Schwellen die Obergrenze der allgemeinen Zufriedenheit, zusammen um bis zu 4,6 Punkte. Die Schwellen werden in Teil 3 auf Schekel umgerechnet. Die Atomkraft steht fest auf aus, Mülltrennung und Umweltzonen stehen als feste Werte in den Daten. 2015 kamen etwa 52 % des Stroms aus Gas, 45 % aus Kohle und gut 2 % aus Sonne.
- Beim Gasrahmen übernahm Netanyahu 2015 selbst das Wirtschaftsministerium, nachdem Deri zurückgetreten war, und setzte das Kartellrecht mit Artikel 52 aus. Im März 2016 kippte das Höchstgericht die Klausel, die den Rahmen für zehn Jahre festschrieb, im Mai 2016 kam eine abgeschwächte Fassung.
- Außenposten legalisierte das Regulierungsgesetz von 2017, das Höchstgericht hob es 2020 mit acht zu eins Stimmen auf. 2023 legalisierte das Sicherheitskabinett neun Außenposten. Geräumt wurde etwa Amona 2017 auf Anordnung des Gerichts.
- Die Aufhebung des Abzugsgesetzes von 2023 gilt nur für das nördliche Westjordanland und ausdrücklich nicht für den Gazastreifen.
- Die Aussetzung des Kaminitz-Gesetzes war 2021 eine der wichtigsten Bedingungen von Ra'am für den Eintritt in die Regierung.
- Wohnungsbau nach [Globes](https://en.globes.co.il/en/article-housing-cabinet-approves-subsidized-housing-program-1001046916) und [Staatskontrolleur](https://library.mevaker.gov.il/sites/DigitalLibrary/Documents/2020/70a/EN/204-mehir-lamishtaken-Taktzir-EN.pdf), Mietrecht nach [Globes](https://en.globes.co.il/en/article-knesset-enacts-fair-rents-law-1001197670) und [Jerusalem Post](https://www.pressreader.com/israel/jerusalem-post/20150729/281732678188885), Strommix nach [I-REC](https://www.trackingstandard.org/wp-content/uploads/I-REC-Country-Assessment-Israel_v1.pdf), Gasrahmen nach [Times of Israel](https://www.timesofisrael.com/high-court-challenges-stability-clause-in-controversial-gas-deal/), [Reuters über York](https://mideastenvironment.apps01.yorku.ca/2016/03/israeli-court-blocks-governments-natural-gas-plan-in-blow-to-energy-firms-reuters-ynet/) und [Engineer Live](https://www.engineerlive.com/node/12890), Außenposten nach [Al-Monitor](https://al-monitor.com/originals/2020/06/israel-west-bank-benjamin-netanyahu-high-court-settlement.html) und [Axios](https://www.axios.com/2023/02/12/israel-legalizes-west-bank-outposts-settlements-biden-objection), Abzugsgesetz nach [Peace Now](https://peacenow.org.il/en?p=38616), Kaminitz-Gesetz nach [Jewish Press](https://jewishpress.com/news/israel/israeli-arabs/lapid-may-repeal-the-kaminitz-law/2022/10/19), Staugebühr nach [Globes](https://en.globes.co.il/en/article-transport-ministry-freezes-tel-aviv-congestion-charge-plan-1001441496).

#### Religionsangelegenheiten

Religionsangelegenheiten ist das elfte Ressort und neu im Mod. Es entspricht dem israelischen Ministerium für Religionsdienste und übernimmt aus Justiz Ehe, Scheidung und die religiösen Gerichte. Alle Gesetze liegen auf Religion und Staat und reichen zusammen von der Trennung von Religion und Staat bis zum religiösen Recht über dem staatlichen.

| Gesetz | Art, Start 2015 | Hürde | Achse und Richtung | Lebenslagen | Herkunft |
| --- | --- | --- | --- | --- | --- |
| Zivilehe | Zivilehe für alle mit Ehe für alle, Zivilehe für alle oder nur Partnerschaft für Konfessionslose (Gesetz von 2010), Start nur für Konfessionslose | keine | Religion und Staat, Richtung säkular | keine | Entwurfsliste, Kerninteresse der Russischsprachigen. Die Scheidung folgt der Ehe. In jeder Stufe werden Ehen aus dem Ausland eingetragen, auch gleichgeschlechtliche |
| Konversion | alle Strömungen auch im Inland (Urteil 2021), Ortsrabbiner dürfen konvertieren (Reform 2014), nur staatliche Konversionsgerichte oder nur über das Oberrabbinat auch für das Rückkehrgesetz (Entwurf 2017), Start nur staatliche Konversionsgerichte | keine | Religion und Staat, strenger Richtung religiös | keine | Entwurfsliste, vorher „Konversion nur über das Oberrabbinat“, Kerninteresse der Russischsprachigen. Etwa 400.000 Israelis gelten dem Oberrabbinat nicht als jüdisch |
| Öffentlicher Verkehr am Schabbat | landesweit, Gemeinden dürfen eigene Linien betreiben (Tel Aviv seit 2019) oder nur alte Ausnahmen wie Haifa, Start nur alte Ausnahmen | keine | Religion und Staat, Richtung säkular | Studierende, Arbeitnehmer | Entwurfsliste, Kerninteresse des Säkularen Zentrums |
| Läden am Schabbat | frei, Gemeinden entscheiden oder Zustimmung des Innenministers nötig (Minimarkt-Gesetz 2018), Start Gemeinden entscheiden | keine | Religion und Staat, Richtung säkular | Arbeitnehmer, Selbstständige | Entwurfsliste. Trifft die Regionen nach dem Anteil der säkularen Milieus |
| Förderung religiöser Einrichtungen | Betrag, etwa 1 Mrd. Schekel für Jeschiwot und Kollelim | keine | Religion und Staat, Richtung religiös | Studierende (an Religionsschulen) | Entwurfsliste, Kerninteresse von Ultraorthodoxen und Nationalreligiösen. 2014 lag der Betrag nach Lapids Kürzung bei 454 Mio. Schekel, Anfang 2016 bei 984 Mio. |
| Religiöse Gerichte | Trennung von Religion und Staat, Wahlfreiheit zwischen religiösem und staatlichem Gericht, nur Ehe und Scheidung, dazu Schiedsgerichte in Zivilsachen (Gesetz 2026) oder religiöses Recht über staatlichem Recht, Start nur Ehe und Scheidung | 61 Stimmen für die Trennung und für religiöses Recht | Religion und Staat, Richtung religiös | keine | neu, Spiegelpaar bis zu beiden Polen. Gilt für Rabbinats-, Scharia- und drusische Gerichte. Die Trennung geht nur, wenn die Zivilehe für alle gilt |
| Gebetsbereich für alle Strömungen an der Klagemauer | ja/nein, nein | keine | Religion und Staat, Richtung säkular | keine | neu. Kompromiss von 2016, 2017 eingefroren. Wirkt auf die Beziehung zu den USA |

- Kaschrut, Begräbnis und die Wahl der Oberrabbiner fallen weg. Sie entscheiden selten eine Wahl, und das Monopol des Oberrabbinats steckt schon in Zivilehe, Konversion und den religiösen Gerichten.
- Die Konversionsreform vom November 2014 nahm die neue Regierung im Juli 2015 zurück, deshalb startet die Konversion bei den staatlichen Gerichten.
- Beim Kerninteresse der Russischsprachigen ändert sich nur der Name. Sie sind für offenere Stufen der Konversion statt wie bisher gegen das Monopol.
- Wehrdienst für Ultraorthodoxe bleibt bei Verteidigung, Kernfächer bei Bildung, Kindergeld bei Wirtschaft und Soziales, Rückkehrgesetz und Gebet auf dem Tempelberg bei Inneres.
- Jeschiwot nach [Jerusalem Post](https://jpost.com/israel-news/yeshiva-budget-hits-all-time-high-after-israel-approves-new-increase-483284), Konversion nach [JTA](https://www.jta.org/2015/07/07/politics/5-things-to-know-about-israels-failed-conversion-reform), Läden nach [Times of Israel](https://www.timesofisrael.com/minister-says-he-wont-enforce-law-to-shut-mini-markets-on-shabbat/), Schiedsgerichte nach [Jerusalem Post](https://jpost.com/israel-news/article-891046).

### Gesetzesliste

Die Lebenslagen in den Tabellen der Ressorts spüren ein Gesetz zusätzlich direkt im Geldbeutel oder Alltag, unabhängig von ihrer Haltung. Ein Gesetz kann außerdem Kerninteresse eines Milieus sein (siehe Kerninteressen). Selbstständige spüren Einkommensteuer, Unternehmenssteuer, Gesundheitssteuer, Mindestlohn und Ladenöffnung am Schabbat zusätzlich direkt, das wird mit der fertigen Gesetzesliste in der Spalte nachgetragen.

Die Direktwahl des Ministerpräsidenten ist zurückgestellt (siehe Zurückgestellte Ideen).

Die Sperrklausel ist in jedem Szenario ein Gesetz mit festen Stufen und Startwert. Sie liegt auf Freiheit und Ordnung, eine hohe Hürde steht für Regierbarkeit, eine niedrige für den Schutz kleiner Gruppen (siehe Achsenwerte je Option). Große Parteien können sie anheben, um kleine aus der Knesset zu drängen, kleine Parteien reagieren mit gemeinsamen Listen. Dazu kommt Eigennutz, die Wunschstufe einer Partei weicht dann um ganze Stufen von der Achse ab. Gefährdet heißt wie beim Auslöser Hürde über 20 % Chance zu scheitern, sicher heißt wie beim Stimmteilungsabkommen unter 5 %. Wäre eine Partei bei einer Stufe gefährdet, heute aber nicht, will sie diese Stufe nie. Ein Gesetz dafür zählt für sie wie ein verletztes Kerninteresse, also rote Linie in Koalitionen und starker Abzug bei der Zufriedenheit. Ist sie heute gefährdet und mit einer niedrigeren Stufe nicht mehr, will sie bis zu 2 Stufen niedriger als nach der Achse, und zwar die höchste Stufe, bei der sie nicht mehr gefährdet ist. Zählen ihrem Chef Inhalte weniger als Ämter und Sitze (Karrierist und Egoist), ist er auch bei der nächsthöheren Stufe sicher und würde dort eine andere Partei gefährdet, will er 1 Stufe höher als nach der Achse. 2015 wollen so Meretz, Hadash, Balad, Ta'al und Ra'am 1 %, Awoda und Hatnua 1,5 %, Tkuma und Otzma 2 %, Shas, UTJ, Yesh Atid und Kulanu 3,25 %, Likud, Jüdisches Heim und Yisrael Beiteinu 4 %. Für mehr als 3,25 % gibt es keine Mehrheit.

### Achsenwerte je Option (Teil 3, Schritt 1)

Jede Option eines Gesetzes bekommt auf jeder Achse, die es betrifft, einen Wert von −100 bis +100. Daraus ergibt sich, welche Option jede Partei und jede Teilgruppe will. Der Durchgang läuft Achse für Achse über alle Ressorts.

| Regel | Inhalt |
| --- | --- |
| Wo ein Wert sitzt | dort, wo eine Partei steht, die genau diese Option will. Anker sind die Stufen der Achse und die Positionen der Parteien 2015 |
| Status quo | meist bei +20 (Status quo erhalten), außer der Stand ist selbst schon deutlich religiös oder säkular |
| ja/nein | je ein Wert für ja und für nein |
| Betrag | zwei Ankerpunkte, dazwischen eine gerade Linie, gedeckelt bei −100 und +100. Für die Haltung zählt nur die Richtung, erhöhen, egal oder senken, je nachdem, ob die Position über oder unter dem Wert des aktuellen Betrags liegt, egal ist sie innerhalb von 10 Punkten (S). Wie viel, entscheiden Typ des Chefs und Haushalt. Liegt ein Betrag auf zwei Achsen, zählen beide gewichtet wie bei der Wunschstufe, die 10 Punkte gelten auf der Achse mit der größeren Spanne |
| Wirkung statt Achse | Beträge ohne starke Achse und ohne Kerninteresse bekommen ihre Haltung aus der Wirkung. Mehr will eine Partei, je stärker ihre Milieus spüren, was das Gesetz bewegt. Beim Polizeibudget ist das die Gewalt in ihren Milieus, bei Straßen und Bahn der Anteil an Arbeitnehmern und Peripherie, bei Forschung und Innovation ein schwaches Wachstum, gewichtet nach der Stufe der Achse Wirtschaft, bei der Förderung erneuerbarer Energien ein hoher Ausstoß. Wie viel, entscheidet wie bei allen Beträgen der Haushalt. Wie dringend sie sind, kommt aus dem Druck durch schlechte Kennzahlen (siehe Prioritäten der Parteien) |
| Wunschstufe | jede Partei und jede Teilgruppe will die nächstgelegene Option, bei Gleichstand die Option näher am aktuellen Stand |
| zwei Achsen | im Datensatz gleichwertig. Wie stark ein Gesetz eine Achse trifft, zeigt die Spanne seiner Werte darauf, eine kleine Spanne wirkt wegen der quadratischen Abstände kaum. Das Gewicht kommt vom Betrachter, bei Milieus über die Prioritäten, bei Parteien über die Stufe der Achse |
| Prüfung | die Wunschstufe jeder Partei muss zu ihrer Haltung 2015 passen (siehe Haltung der Parteien zu den Kerninteressen). Bei zwei Achsen bekommt zuerst jede Achse für sich den besten Wert nach ihrem Inhalt, dann wird die Kombination geprüft. Passt sie nicht, werden beide Werte gemeinsam angepasst. Hilft das nicht, wird die Position der Partei geprüft, die das Problem macht. Mischt sie auf einer Achse wirklich zwei Haltungen, bekommt sie eine feste Haltung im Editor. Erst als letzte Lösung werden die Milieus angefasst. Jede Änderung an Positionen oder Milieus braucht einen neuen Rechentest, weil beide an 2015 geeicht sind |

#### Religion und Staat

−100 ist säkular, +100 religiös. Der Start ist fett.

| Gesetz | Werte je Option |
| --- | --- |
| Zivilehe | für alle mit Ehe für alle −60, für alle −40, **nur für Konfessionslose +20** |
| Konversion | alle Strömungen −60, Ortsrabbiner −20, **staatliche Konversionsgerichte +30**, Oberrabbinat auch fürs Rückkehrgesetz +70 |
| Öffentlicher Verkehr am Schabbat | landesweit −60, Gemeinden mit eigenen Linien −20, **alte Ausnahmen +20** |
| Läden am Schabbat | frei −60, **Gemeinden entscheiden 0**, Zustimmung des Innenministers +50 |
| Förderung religiöser Einrichtungen | 0 Schekel −100, **1 Mrd. +20**, gerade Linie, +100 ab etwa 1,67 Mrd. |
| Religiöse Gerichte | Trennung von Religion und Staat −100, Wahlfreiheit zwischen religiösem und staatlichem Gericht −50, **nur Ehe und Scheidung +20**, Schiedsgerichte +60, religiöses Recht über staatlichem +100 |
| Gebetsbereich an der Klagemauer | ja −20, **nein +20** |
| Kernfächer an ultraorthodoxen Schulen | Pflicht −60, Förderung nach Kernfächern −20, **Teilförderung +40**, volle Förderung +90 |
| Wehrdienst für Ultraorthodoxe | Pflicht mit Strafen −60, **Quoten ohne Strafen +20**, Freistellung +60 |
| Cannabis | legal −40, Bußgeld −10, **verboten +20** |
| Rückkehrgesetz | abschaffen −20, **mit Enkelklausel −20**, ohne Enkelklausel +60 |

- Geprüft mit den Positionen 2015. Bei öffentlichem Verkehr, Zivilehe, Konversion und Förderung landet jede Partei auf ihrer Haltung. Zehut stand zuerst bei 0, weil dort die jüdische Identität mitgezählt war. Die gehört zu Nation, wo Zehut schon bei +85 steht. Mit −40 passt Zehut ohne Ausnahme.
- Bei den religiösen Gerichten ist die Stufe Wahlfreiheit neu. Ohne sie läge die Mitte zwischen −100 und +20 bei −40, und Awoda, Yesh Atid, Hatnua und Yisrael Beiteinu wollten das Oberrabbinat abschaffen. So will das nur Meretz.
- Die Teilförderung ohne Kernfächer steht bei +40, weil schon sie ein Zugeständnis ist (Lapids Gesetz wurde 2015 gekippt). Bei +20 und +70 wollten das Jüdische Heim und Otzma die volle Förderung.
- Wehrdienst, Cannabis und Rückkehrgesetz liegen auch auf Nation oder Freiheit und Ordnung. Ihre zweite Achse folgt im Durchgang dieser Achse, erst dann wird ihre Wunschstufe geprüft. Mit Religion allein wollte das Jüdische Heim (+55) beim Wehrdienst die Freistellung.
- Das Gebet auf dem Tempelberg liegt nur noch auf Nation. Das Oberrabbinat und die ultraorthodoxen Rabbiner verbieten Juden das Betreten, auf Religion und Staat würde es die Ultraorthodoxen auf die falsche Seite stellen.

#### Nation

−100 ist antizionistisch, +100 jüdischer Nationalstaat. Der Start ist fett.

| Gesetz | Werte je Option |
| --- | --- |
| Nationalstaatsgesetz | ja +70, **nein +20** |
| Staat aller Bürger | ja −60, **nein +20** |
| gemeinsamer Staat mit gleicher Staatsbürgerschaft | ja −100, **nein +20** |
| Zukunft von Judäa und Samaria | Rückzug mit Rückkehrrecht −70, Staat in den Grenzen von 1967 +10, Staat mit den Siedlungsblöcken +25, **Status quo +40**, Annexion des Jordantals +50, Annexion von ganz Judäa und Samaria ohne Staatsbürgerschaft +100 |
| Ausreise der Palästinenser | **nein +40**, freiwillige Ausreise fördern +90, erzwungene Umsiedlung +100 |
| Zivildienst für arabische Bürger | ja +55, **nein +10** |
| Jüdisches Gebet auf dem Tempelberg | ja +90, **nein +40** |
| Familienzusammenführung und Staatsbürgerschaft | offen wie bei allen Ehepartnern 0, **Sperre für Palästinenser +40**, Entzug mit Ausweisung bei Illoyalität +95 |
| Öffentliche Diplomatie und Diaspora | 0 Schekel −60, **etwa 130 Mio. +20**, gerade Linie, +100 ab etwa 260 Mio. (S). Mehr wollen alle ab Yesh Atid nach rechts, weniger die arabischen Parteien, egal ist es Meretz, Awoda und Hatnua |
| Rückkehrgesetz | abschaffen −70, **mit Enkelklausel +40**, ohne Enkelklausel +40 |
| Wehrdienst für Ultraorthodoxe | Pflicht mit Strafen +60, **Quoten ohne Strafen +40**, Freistellung +20 |

- Hier zählt nur die Frage nach dem jüdischen Nationalstaat. Bei Gesetzen, die vor allem auf einer anderen Achse liegen, ist die Spanne klein, etwa beim Wehrdienst. Liegen Stufen auf einer Achse nah beieinander, ist ihr die Wahl zwischen ihnen fast egal, und die andere Achse entscheidet. Zwei Staaten liegen bei +10 und +25, weil die zionistische Linke sie gerade wegen des jüdischen und demokratischen Staates will. Der Staat in den Grenzen von 1967 liegt tiefer, weil er Ostjerusalem mit Altstadt und Tempelberg abgibt.
- Geprüft mit den Positionen 2015 und den Stufen der Achsen, bei zwei Achsen gewichtet mit Kern 3, Neben 2 und Rand 1. Beim Nationalstaatsgesetz passen alle Parteien, beim Zivildienst alle außer Zehut, das dort schon eine feste Haltung hat.
- Beim Wehrdienst landet das Jüdische Heim bei den Quoten. Das stimmt für 2015, die Haltungstabelle ist korrigiert. Otzma bekommt die Freistellung als feste Haltung, weil 2015 Yishais ultraorthodoxe Wähler auf der Liste Yachad mitwählten.
- Beim Rückkehrgesetz liegen beide Fassungen gleich, der Unterschied läuft über Religion und Staat. So bleibt Yisrael Beiteinu bei der Enkelklausel, Shas, UTJ, Tkuma und Otzma wollen sie streichen. Hadash, Balad und Ta'al wollen das Gesetz abschaffen, Ra'am landet über Religion bei der Streichung der Enkelklausel.
- Beim Tempelberg liegt die Mitte bei +65. Der Likud bleibt beim Status quo, die Ultraorthodoxen auch, passend zum Verbot ihrer Rabbiner. Jüdisches Heim, Tkuma, Otzma und Zehut wollen das Gebet, Yisrael Beiteinu knapp auch.
- Ausreise, Zukunft von Judäa und Samaria und gemeinsamer Staat liegen auch auf Sicherheit und sind dort gemeinsam mit Nation angepasst (siehe Sicherheit).

#### Sicherheit

−100 ist Verhandlungslösung, +100 harte Linie. Der Start ist fett.

| Gesetz | Werte je Option |
| --- | --- |
| Zukunft von Judäa und Samaria | Rückzug mit Rückkehrrecht −100, Staat in den Grenzen von 1967 −60, Staat mit den Siedlungsblöcken −20, **Status quo +20**, Annexion des Jordantals +70, Annexion von ganz Judäa und Samaria ohne Staatsbürgerschaft +100 |
| Ausreise der Palästinenser | **nein +40**, freiwillige Ausreise fördern +90, erzwungene Umsiedlung +100 |
| gemeinsamer Staat mit gleicher Staatsbürgerschaft | ja −40, **nein +20** |
| Gelder der Autonomiebehörde | **überweisen −60**, Abzug der Zahlungen an Häftlinge −10, ganz einbehalten +70 |
| Abriegelung von Gaza | öffnen −100, **Abriegelung mit Hilfsgütern +30**, vollständig +100 |
| Friedensverhandlungen mit der Autonomiebehörde | ja −20, **nein +40** |
| Haltung zum Atomabkommen | bekämpfen +50, Ausgleich verhandeln 0 |
| Beitritt zum Atomwaffensperrvertrag | ja −100, **nein +20** |
| Außenposten | räumen −40, **dulden +20**, legalisieren +70 |
| Abzugsgesetz von 2005 | **gilt ganz +20**, aufgehoben für Nord-Samaria +60, ganz aufgehoben mit Rückkehr nach Gaza +100 |
| Baubudget für Gemeinden in Judäa und Samaria | 0 Schekel −60, **Start +20**, doppelt +80, gerade Linie |
| Verteidigungsbudget | 45 Mrd. −60, **56 Mrd. +20**, gerade Linie, +100 ab etwa 67 Mrd. |
| Zahl der Berufssoldaten | halbe Zahl 0, **Start +20**, doppelte Zahl +40 |
| Budget der Nachrichtendienste | 3,5 Mrd. 0, **7 Mrd. +20**, 14 Mrd. +40 |
| Wehrdienstdauer | 24 Monate +20, 36 Monate +30, gerade Linie, **32 Monate +27** |
| Todesstrafe | abgeschafft −30, **nur NS-Verbrechen, Völkermord und Verrat +10**, für Terroristen +80 |

- Die Werte des Militäreinsatzes wandern mit der Stärke des Anlasses (siehe Militäreinsatz).
- Bei Berufssoldaten, Nachrichtendiensten und Wehrdienstdauer ist die Spanne klein, weil fast alle Parteien dafür sind. Wehrdienstdauer und Todesstrafe sind mit Freiheit und Ordnung abgestimmt. Die Wehrdienstdauer reicht von 24 bis 36 Monaten, die Berufsarmee ist ein eigenes Gesetz ohne starke Achse.
- Gemeinsam mit Nation angepasst wurden Zukunft von Judäa und Samaria und Ausreise. Beim Jordantal steht Sicherheit jetzt bei +70 und beim Status quo Nation bei +40, sonst wollte Shas das Jordantal. Die Annexion ganz ohne Staatsbürgerschaft steht auf Nation bei +100, weil sie die Palästinenser ausschließt, sonst wollte das Jüdische Heim alles annektieren. Bei der Ausreise stehen nein und freiwillige Ausreise auf beiden Achsen bei +40 und +90, damit der Likud 2015 bei nein bleibt.
- Der Likud will damit das Jordantal. Das passt zur Partei, deren Zentralkomitee 2017 die Souveränität über die Siedlungen forderte. Als Ministerpräsident hielt Netanyahu den Status quo, das regelt im Spiel der Typ des Chefs.
- Jüdisches Heim und Yisrael Beiteinu wollen die freiwillige Ausreise und die vollständige Abriegelung. Für 2015 ist das eher hart, zur Rechten nach 2023 passt es. Eine Korrektur müsste ihre Positionen verschieben, das lohnt nicht.
- Die arabischen Parteien wollen den gemeinsamen Staat mit gleicher Staatsbürgerschaft, weil er ihnen auf Nation näher liegt als der Status quo. Kommt er zur Abstimmung, ist das realistisch.
- Feste Haltungen gibt es zwei. Yisrael Beiteinu bekommt bei der Zukunft von Judäa und Samaria den Staat mit den Siedlungsblöcken, weil Liebermans Plan harte Linie mit Gebietstausch samt Bevölkerung verbindet. Hatnua bekommt die Abriegelung mit Hilfsgütern, weil Livni verhandelte und als Außenministerin den Gaza-Krieg 2008 und 2009 mittrug. Die Abriegelung reicht als Konsens von Hatnua bis Likud, das kann eine Achse allein nicht abbilden.
- Die Positionen der Parteien und die Milieus bleiben unverändert, der Rechentest bleibt gültig.

#### Freiheit und Ordnung

−100 ist liberal, +100 Ordnung. Der Start ist fett.

| Gesetz | Werte je Option |
| --- | --- |
| Ausnahmezustand | aufgehoben −100, **jährlich verlängert −10**, ausgeweitet +100 |
| Wahlen verschieben | ja +100, **nein +30** |
| Staatliche Aufsicht über öffentliche Medien | ja +60, **nein −20** |
| Sperrklausel | 1 % −80, 1,5 % −50, 2 % −20, **3,25 % +40**, 4 % +70 (S). Nach der Achse allein wollen Meretz, Hadash, Balad und Ta'al 1 %, Awoda, Hatnua und Ra'am 1,5 %, Kulanu und Yesh Atid 2 %, Likud, Shas, UTJ und Jüdisches Heim 3,25 %, Yisrael Beiteinu, Tkuma und Otzma 4 %. Mit Eigennutz ändert sich das (siehe Sperrklausel unter Gesetzesliste) |
| Militärzensur | **ja −30**, nein −100 |
| Befugnisse von Polizei und Sicherheitsdienst | nur mit Gerichtsbeschluss −70, **mit Erlaubnis von Gericht oder Regierung +10**, ohne Erlaubnis und Demonstrationsverbote +100 |
| Richterwahl und Gerichte | Verfassung mit Grundrechten −80, **Fachleute in der Mehrheit −20**, Politiker in der Mehrheit +40, Regierungsmehrheit wählt und Knesset überstimmt +80 |
| Todesstrafe | abgeschafft −60, **nur NS-Verbrechen, Völkermord und Verrat 0**, für Terroristen +70 |
| Strafmaß | milder −70, **Ermessen der Richter −10**, Mindeststrafen +50 |
| Mindestalter für Haft | 16 Jahre −40, **14 Jahre 0**, 12 Jahre +40, gerade Linie |
| Durchsetzung gegen illegales Bauen | Anerkennung und Legalisierung −60, **wenige Abrisse 0**, Kaminitz-Gesetz +50 |
| Cannabis | legal −70, Bußgeld −20, **verboten +30** |
| Wehrdienstdauer | 24 Monate −7, 36 Monate +20, gerade Linie, **32 Monate +11** |

- Geprüft mit den Positionen 2015. Bei der Richterwahl passen alle Parteien zur Haltungstabelle außer Zehut. Zehut bekommt dort als feste Haltung Politiker in der Mehrheit, weil es liberal gegenüber dem Bürger ist und zugleich das Höchstgericht schwächen will. So bleibt seine Position bei Cannabis, Überwachung und Zensur richtig.
- Bei Beträgen zählt nur die Richtung (siehe Regeln oben). Sonst wollten Meretz und die arabischen Parteien bei der Wehrdienstdauer die kürzeste Dauer.
- Das Polizeibudget hat keine starke Achse mehr. Mehr Polizei will auch, wer liberal ist, sobald die Gewalt im eigenen Ort steigt, wie die arabischen Parteien seit 2019. Es wirkt über die Kriminalität und als aktuelles Thema.
- Die Todesstrafe ist gemeinsam mit Sicherheit angepasst, für Terroristen steht sie dort jetzt bei +80. Sonst landete Shas knapp bei der Todesstrafe für Terroristen. Likud und Jüdisches Heim wollen sie, 2015 stimmten sie noch gegen den Entwurf von Yisrael Beiteinu, das Gesetz von 2026 trug die Koalition mit.
- Bei den Befugnissen steht die Erlaubnis von Gericht oder Regierung bei +10, damit das Jüdische Heim beim Start bleibt und nur Yisrael Beiteinu, Tkuma und Otzma Überwachung ohne Erlaubnis wollen. Die Militärzensur steht bei −30, damit Hatnua sie behält und nur Meretz und die arabischen Parteien sie abschaffen wollen.
- Wahlen verschieben will nur Otzma. Weil das Gesetz 80 Stimmen braucht, bleibt das ohne Folgen.

#### Wirtschaft

−100 ist Sozialstaat, +100 freier Markt. Fast alle Gesetze sind Beträge, für sie zählt der Wert des aktuellen Betrags (siehe Regeln oben). 10 % mehr oder weniger ändern den Wert um 10 Punkte, beim Renteneintrittsalter jedes Jahr. Der Start ist fett.

| Gruppe | aktueller Betrag | Gesetze | Ergebnis |
| --- | --- | --- | --- |
| alle wollen senken | −100 | Mehrwertsteuer, Einkommensteuer niedrig und mittel, untere Stufe von Gesundheitssteuer und Nationalversicherung, Kaufsteuer auf Autos, Kraftstoffsteuer | alle wollen senken, nur der Haushalt bremst |
| links gegen rechts | 0 | Einkommensteuer hoch, obere Stufe von Gesundheitssteuer und Nationalversicherung, Grunderwerbsteuer für Investoren, Subventionen, Arbeitslosengeld und Grundsicherung, Altersrente, Renteneintrittsalter | Likud, Yesh Atid, Jüdisches Heim, Yisrael Beiteinu und Zehut wollen weniger Sozialstaat, Tkuma ist es egal, alle anderen wollen mehr |
| fast alle wollen mehr | +35 | Schulbudget, Hochschulbudget, Kinderbetreuung, Gesundheitsbudget, Mutterschaftsurlaub, Ausgleich für Reservisten, Eingliederungshilfe, dazu Studiengebühren und Zuzahlungen, bei denen mehr Sozialstaat weniger heißt | nur Zehut will weniger, Likud, Jüdisches Heim und Yisrael Beiteinu ist es egal |

| Gesetz | Werte je Option |
| --- | --- |
| Unternehmenssteuer | **26,5 % −30** |
| Wohnungsbau | **45.000 Wohnungen +60** |
| Mindestlohn | **4.650 Schekel +20** |
| Kindergeld | **140 Schekel +25**, dazu auf Religion und Staat **+20**, je 10 % mehr 2,5 Punkte Richtung religiös |
| Staatsunternehmen | verstaatlichen −100, **halten −20**, privatisieren +50 |
| Preisaufsicht für Grundprodukte | keine Höchstpreise +60, **Grundnahrungsmittel 0**, viele Waren −80 |
| Mietrecht | **freie Mieten +80**, faire Mietverträge +10, Mietpreisbremse −35 |
| Arbeitspflicht in der Grundsicherung | ja +70, **nein 0** |
| Renteneintrittsalter | Männer **67 +30**, Frauen **62 +30**, je Jahr 10 Punkte, das Gesetz zählt mit dem Mittel beider Werte |
| Gasrahmen | ja +45, **nein 0** |

- Geprüft mit den Positionen 2015. Bei Steuern, die alle zahlen, steht der aktuelle Satz ganz auf der Seite Sozialstaat. Senken wollen dann alle, und nur der Haushalt bremst. Das passt zur Geschichte, Lapid hob die Mehrwertsteuer 2013 an und trug 2015 die Senkung von Kahlon mit. Kulanu bekommt das Senken der Mehrwertsteuer so über seine Kernachse als Priorität.
- Die Unternehmenssteuer steht bei −30, weil Kahlon sie ab 2016 senkte. So wollen Kulanu und Hatnua senken, Awoda, UTJ und Otzma ist es egal, Shas, Meretz und die arabischen Parteien wollen erhöhen.
- Der Mindestlohn steht bei +20. Der Erhöhung auf 5.000 Schekel stimmten Anfang 2015 alle Fraktionen zu, aber mitten im Wahlkampf, und Zustimmen heißt nicht Wollen. Erhöhen wollen ihn Awoda, Hatnua, Kulanu, Shas, UTJ, Otzma, Meretz und die arabischen Parteien, Likud, Yesh Atid, Tkuma und Yisrael Beiteinu ist es egal, Jüdisches Heim und Zehut wollen senken.
- Das Kindergeld liegt jetzt auch auf Religion und Staat, weil vor allem kinderreiche ultraorthodoxe Familien davon leben. Mit Wirtschaft allein passten Hatnua, Yesh Atid, Jüdisches Heim und Yisrael Beiteinu nicht zur Haltungstabelle, mit beiden Achsen passen alle.
- Der Rentenzuschlag für Einwanderer hat keine starke Achse mehr. Wer 2015 dafür war, folgt der Vertretung der Einwanderer, auf Wirtschaft passten 12 von 17 Parteien nicht. Er wirkt jetzt wie Zuweisungen und Förderprogramm über das Kerninteresse.
- Wohnungsbau steht bei +60, damit wie in der Haltungstabelle alle außer Zehut mehr wollen.
- Beim Renteneintrittsalter liegen beide Startwerte bei +30. Erhöhen will nur Zehut, Jüdischem Heim, Likud, Yisrael Beiteinu und Yesh Atid ist es egal, alle anderen wollen senken. Das passt dazu, dass fast niemand das Rentenalter der Frauen anheben wollte (siehe Gesetzesliste).
- Beim Mietrecht wollen Awoda, Hatnua, Kulanu, Shas, UTJ, Otzma, Meretz und die arabischen Parteien die Mietpreisbremse, Likud, Yesh Atid, Jüdisches Heim, Tkuma und Yisrael Beiteinu faire Verträge, nur Zehut freie Mieten. Das passt zum Entwurf von Shaffir und Folkman von 2015 mit Mietstopp, beschlossen wurden 2017 nur faire Verträge.
- Den Gasrahmen wollen Likud, Jüdisches Heim, Yisrael Beiteinu und Zehut. Kulanu, Shas und UTJ stimmten 2015 in der Koalition dafür, Deri weigerte sich aber als Wirtschaftsminister zu unterschreiben. Yesh Atid, Zionistisches Lager, Gemeinsame Liste und Meretz waren dagegen.
- Privatisieren wollen Likud, Yesh Atid, Jüdisches Heim, Yisrael Beiteinu und Zehut, verstaatlichen nur Hadash. Höchstpreise für viele Waren wollen Hadash, Meretz, Shas und die arabischen Parteien, keine Höchstpreise das Jüdische Heim und Zehut. Die Arbeitspflicht wollen nur Jüdisches Heim und Zehut.
- Positionen und Milieus bleiben unverändert, der Rechentest bleibt gültig.

### Wirkungen je Gesetz (Teil 3, Schritt 2)

Jedes Gesetz wirkt über seine Achse auf alle Milieus und über die Lebenslagen aus der Gesetzesliste. Hier steht, was es darüber hinaus bewegt, also Kennzahlen, Lagen, Beziehungen und Kerninteressen. Bei Beträgen gilt die Richtung für mehr, gekürzt wirkt es umgekehrt, bei Stufen steht die Stufe dabei. Wie stark ein Pfeil wirkt, folgt der Hebelregel unten, Belege mit eigenen Zahlen gehen vor (siehe Zustandsdaten 2015). (Original) heißt, der Haken steckt schon im Spiel.

Hebelregel. Die Wörter bei den Pfeilen geben die Stärke (Codereife 8b Lage im Land v2).

| Wort | bei Beträgen (Budget, Leistung, Satz) | bei Stufen oder ja und nein |
| --- | --- | --- |
| „leicht“ | Elastizität 0,1, ein doppelter Betrag bewegt das Ziel um etwa 7 % | Ziel ±2,5 % je Stufe |
| ohne Zusatz | Elastizität 0,25, etwa 19 % | Ziel ±5 % je Stufe |
| „stark“ oder „deutlich“ | Elastizität 0,5, etwa 41 % | Ziel ±10 % je Stufe |

| Regel | Inhalt (S) |
| --- | --- |
| Ziel | Start mal (Betrag durch Start) hoch Elastizität, die Richtung nach dem Pfeil. Beträge zählen in Schekel von 2015 je Einwohner, das Verteidigungsbudget ganz, weil die Bedrohung nicht mit der Bevölkerung wächst. Beträge unter 10 % des Starts zählen als 10 %. Mehrere Hebel werden multipliziert |
| Tempo | die Lücke zum Ziel halbiert sich in einem Jahr, bei „mit Verzögerung“, „auf Dauer“ oder „langsam“ in vier Jahren |
| Wachstum | zählt in Prozentpunkten, leicht 0,1, ohne Zusatz 0,25 und stark 0,5 Punkte je Verdopplung eines Betrags oder je Stufe |
| Arbeitslosigkeit | läuft auf ein Ziel zu, 5,3 minus 0,4 mal (Wachstum minus 3,5) nach Okun, die Lücke halbiert sich in einem Jahr (S, Entscheidung vom 1. Dezember 2026). Die Gesetze verschieben das Ziel über wöchentliche Zu- und Abgänge wie im Original. Neue Hebel bekommen je Stufe leicht 1, ohne Zusatz 1,5 und stark 3 von 100.000 Arbeitslosen je Woche, 1,5 ist der häufigste Wert im Original. Bei Beträgen zählt jedes Zehntel über oder unter dem Start als Stufe |

| Regel | Inhalt |
| --- | --- |
| Dauerwirkung | Manche Gesetze spürt man, solange sie gelten. Die geltende Option ärgert Milieus, die weit von ihr weg stehen oder direkt getroffen sind, und freut Milieus, die nah bei ihr stehen. Ärger höchstens 3 Punkte, Freude höchstens 1,5, weil Verluste etwa doppelt so stark zählen (Kahneman und Tversky 1979). Die Stärke folgt der Stufe der Achse beim Milieu, wer direkt getroffen ist, zählt voll (S). Dazu kommt die Mischung der Anteile (siehe Freude und Ärger nach Anteilen). Das gilt auch für den Start 2015 und wird im Verlaufstest mitgeeicht |

| Gesetz und Option | freut | ärgert |
| --- | --- | --- |
| Ausnahmezustand, **jährlich verlängert** | keine | Säkulares Zentrum, arabische Bürger (direkt, Verwaltungshaft) |
| Ausnahmezustand, ausgeweitet | Nationalreligiöse, Russischsprachige, Traditionelle | Säkulares Zentrum, arabische Bürger (direkt), Drusen |
| Ausnahmezustand, aufgehoben | Säkulares Zentrum, arabische Bürger | Nationalreligiöse, Russischsprachige |
| Aufsicht über öffentliche Medien, ja | Nationalreligiöse, Traditionelle, Säkulare Peripherie | Säkulares Zentrum, arabische Bürger |
| Militärzensur, **ja** | Säkulare Peripherie, Traditionelle, Nationalreligiöse, Russischsprachige | Säkulares Zentrum |
| Militärzensur, nein | Säkulares Zentrum | Säkulare Peripherie, Traditionelle, Nationalreligiöse, Russischsprachige |
| Befugnisse, ohne Erlaubnis und Demonstrationsverbote | Russischsprachige, Traditionelle, Säkulare Peripherie | Säkulares Zentrum, arabische Bürger (direkt), Ultraorthodoxe (direkt, Proteste gegen den Wehrdienst) |
| Befugnisse, nur mit Gerichtsbeschluss | Säkulares Zentrum, arabische Bürger | Russischsprachige, Traditionelle |
| Atomwaffensperrvertrag, ja | arabische Bürger | Nationalreligiöse, Russischsprachige, Traditionelle, Säkulare Peripherie |
| Religiöse Gerichte, **nur Ehe und Scheidung** | Ultraorthodoxe, Nationalreligiöse | Säkulares Zentrum (die Russischsprachigen ärgern sich schon über die Zivilehe) |
| Religiöse Gerichte, Wahlfreiheit oder Trennung | Säkulares Zentrum, Russischsprachige | Ultraorthodoxe, Nationalreligiöse, bei der Trennung auch Drusen (eigene Gerichte) |
| Religiöse Gerichte, Schiedsgerichte oder religiöses Recht | Ultraorthodoxe, Nationalreligiöse | Säkulares Zentrum, Russischsprachige, Säkulare Peripherie |

**Amt des Ministerpräsidenten**

| Gesetz | Wirkung |
| --- | --- |
| Ausnahmezustand | Dauerwirkung, solange er gilt, aufgehoben senkt die Aufklärung leicht, weil Notverordnungen wie die Verwaltungshaft wegfallen (S) |
| Wahlen verschieben | Wahlsystem, die nächste Wahl rückt nach hinten, Innere Spannung ↑ |
| Staatliche Aufsicht über öffentliche Medien | Kerninteresse des Säkularen Zentrums wie die Richterwahl, weil die öffentlichen Medien wie das Höchstgericht zu den Einrichtungen seiner Elite zählen (Hirschl 2004). Dauerwirkung, ja dämpft, wie stark Skandale der Regierungsparteien kosten (S), rote Linie bei der EU schwach |
| Nationalstaatsgesetz | verletzt das Kerninteresse der Drusen, Innere Spannung ↑, rote Linie Gesetze gegen arabische Bürger bei USA und EU |
| Staat aller Bürger | Innere Spannung bei arabischen Bürgern ↓ |
| gemeinsamer Staat mit gleicher Staatsbürgerschaft | rote Linien (entspannt Judäa und Samaria, verschärft Hamas und USA), die Folgen für Bevölkerung und Wahlrecht kommen mit den Ereignissen in Schritt 9 |
| Zukunft von Judäa und Samaria | rote Linien je Stufe, Annexion verschärft fast alle, ein Staat entspannt über die Verhandlungen. Räumung oder Annexion bewegen Bevölkerung und Umzug in Judäa und Samaria |
| Budget der Nachrichtendienste | Aufklärung ↑ langsam, Ausgaben ↑ |
| Sperrklausel | Wahlsystem, höher fallen kleine Listen heraus und gemeinsame Listen lohnen sich |

**Finanzen**

| Gesetz | Wirkung |
| --- | --- |
| Mehrwertsteuer | Einnahmen ↑, Preise ↑, Obergrenze der Zufriedenheit ↓, Armut ↑, Wachstum ↓ leicht (im Original über die Wirtschaftslage) |
| Einkommensteuer niedrig, mittel, hoch | Einnahmen ↑, Abwanderung von Arbeitskräften ↑ (Original), Wachstum ↓ leicht |
| Unternehmenssteuer | Einnahmen ↑, Wachstum ↓ |
| Grunderwerbsteuer für Investoren | Einnahmen ↑, Käufe von Investoren ↓, Wohnpreise ↓ |
| Subventionen | Ausgaben ↑, Arbeitslosigkeit ↓ (Original) |
| Staatsunternehmen | privatisieren einmalig Einnahmen ↑ und Wachstum ↑ (S), Arbeitnehmer unzufriedener, verstaatlichen umgekehrt |
| Gelder der Autonomiebehörde | einbehalten senkt die Zusammenarbeit der Autonomiebehörde, rote Linie bei USA, EU und Judäa und Samaria |
| Kaufsteuer auf Autos | Einnahmen ↑, Preise ↑, Ausstoß ↓ |
| Kraftstoffsteuer | Einnahmen ↑, Preise ↑, Ausstoß ↓, Obergrenze der Zufriedenheit ↓ |

**Verteidigung**

| Gesetz | Wirkung |
| --- | --- |
| Wehrdienstdauer | länger Zustand der Armee ↑ und weniger Reservetage, Arbeitslosigkeit ↓ (Original), Wachstum ↓ leicht |
| Berufsarmee | Wehrdienst, Dienst der Ultraorthodoxen und Zivildienst fallen weg, Ausgaben ↑ über den Sold, die Reserve schrumpft, Wachstum ↑ über mehr Arbeitskräfte, Wechsel aus den Milieus ↓ |
| Wehrdienst für Ultraorthodoxe | Pflicht hebt den Zustand der Armee und leicht den Wechsel aus dem ultraorthodoxen Milieu, später Arbeitslosigkeit ↓, verletzt das Kerninteresse, Innere Spannung ↑ |
| Zivildienst für arabische Bürger | verletzt das Kerninteresse der arabischen Bürger, Innere Spannung ↑ |
| Ausgleich für Reservisten | Ausgaben ↑, Reservisten zufriedener, hält bei großen Einsätzen das Wachstum stabiler |
| Verteidigungsbudget | Zustand der Armee ↑, Raketenabwehr ↑, Ausgaben ↑ |
| Zahl der Berufssoldaten | Zustand der Armee ↑, Ausgaben ↑ |
| Militäreinsatz | Bedrohung des Ziels ↓, Vergeltung, rote Linien je Ziel, Verluste, Ausgaben ↑, Wachstum ↓, Zustand der Armee ↓, ein großer Krieg gibt einen Minuspunkt beim Rating und senkt die Versorgungsqualität |
| Ausreise der Palästinenser | rote Linien stark bei allen Nachbarn, bei erzwungener Umsiedlung kippen Ägypten und Jordanien |
| Militärzensur | Dauerwirkung, ja dämpft, wie stark Verluste und Pannen bei Einsätzen auf die Zufriedenheit wirken (S) |
| Abriegelung von Gaza | öffnen hebt über den Schmuggel die Bedrohung durch die Hamas, vollständig rote Linien bei Ägypten und Jordanien, EU, Golfstaaten und USA |

**Außen**

| Gesetz | Wirkung |
| --- | --- |
| Friedensverhandlungen mit der Autonomiebehörde | entspannt USA, EU, Russland, Golfstaaten, Ägypten und Jordanien, Autonomiebehörde sowie Judäa und Samaria, Störer bei der Hamas, Voraussetzung für einen palästinensischen Staat |
| Haltung zum Atomabkommen | bekämpfen verschärft USA und EU, verhandeln entspannt die USA |
| Beitritt zum Atomwaffensperrvertrag | Dauerwirkung, ja entspannt EU sowie Ägypten und Jordanien (je −1), Ägypten fordert das seit Jahrzehnten |
| Öffentliche Diplomatie und Diaspora | Grundwert von USA und EU plus 2 mal log2 (Betrag durch Start), zwischen −4 und +4 (Codereife 8b Sicherheit v2) |

**Bildung**

| Gesetz | Wirkung |
| --- | --- |
| Schulbudget | Bildungsstand ↑, auf Dauer Wachstum ↑ und Aufstieg aus der Peripherie, Ausgaben ↑ |
| Kernfächer an ultraorthodoxen Schulen | Pflicht hebt den Bildungsstand der Ultraorthodoxen und den Wechsel aus dem Milieu, auf Dauer Armut ↓ und Arbeitslosigkeit ↓, volle Förderung kostet Ausgaben |
| Hochschulbudget | Zustand der Universitäten ↑, Bildungsstand ↑, auf Dauer Wachstum ↑, Ausgaben ↑ |
| Studiengebühren | Einnahmen der Universitäten ↑, Bildungsstand ↓ leicht |
| Kinderbetreuung | mehr Mütter arbeiten, Arbeitslosigkeit ↓, Geburtenrate ↑ leicht, Bildungsstand ↑ früh, Ausgaben ↑ |

**Gesundheit**

| Gesetz | Wirkung |
| --- | --- |
| Gesundheitsbudget | Versorgungsqualität ↑, darüber auf Dauer Lebenserwartung ↑, Ausgaben ↑ |
| Gesundheitssteuer | Einnahmen ↑, zweckgebunden für die Krankenkassen |
| Zuzahlungen | Einnahmen ↑, Arztbesuche ↓ (Original), Versorgungsqualität ↓ leicht, Armut ↑ bei Rentnern und Arbeitslosen |
| Cannabis | legal Kriminalität ↓ (Original), Einnahmen ↑ über die Steuer |

**Wirtschaft und Soziales**

| Gesetz | Wirkung |
| --- | --- |
| Beiträge zur Nationalversicherung | Einnahmen ↑ |
| Arbeitslosengeld und Grundsicherung | Armut ↓, Arbeitslosigkeit ↑ leicht (Original), Ausgaben ↑ |
| Arbeitspflicht in der Grundsicherung | ja senkt die Arbeitslosigkeit, Arbeitslose unzufriedener (Original) |
| Renteneintrittsalter | höher Ausgaben ↓, Arbeitslosigkeit ↑ (Original) |
| Altersrente | Armut der Rentner ↓, vor allem bei den Russischsprachigen, Ausgaben ↑ |
| Rentenzuschlag für Einwanderer | Armut der Russischsprachigen ↓, Kerninteresse, Ausgaben ↑ |
| Kindergeld | Armut ↓ bei Ultraorthodoxen und arabischen Bürgern, Geburtenrate ↑, Kerninteresse, Ausgaben ↑ |
| Mutterschaftsurlaub | Geburtenrate ↑ leicht, Ausgaben ↑ |
| Mindestlohn | Armut ↓, Arbeitslosigkeit ↑ leicht, Preise ↑ leicht |
| Forschung und Innovation | Wachstum ↑ mit Verzögerung, Ausgaben ↑ |
| Preisaufsicht für Grundprodukte | ausweiten senkt Preise und Armut, Wachstum ↓ leicht |

**Inneres**

| Gesetz | Wirkung |
| --- | --- |
| Zuweisungen an die Städte | Armut in der Peripherie ↓, Kerninteresse, Ausgaben ↑ |
| Förderprogramm für arabische und drusische Gemeinden | Armut der arabischen Bürger und Drusen ↓, auf Dauer Gewalt ↓, Innere Spannung ↓, Kerninteresse, Ausgaben ↑ |
| Polizeibudget | Gewalt ↓ in allen Milieus, Ausgaben ↑ |
| Befugnisse von Polizei und Sicherheitsdienst | Dauerwirkung, ohne Erlaubnis Aufklärung ↑ und Gewalt ↓ leicht, Innere Spannung ↑, rote Linie Polizeigewalt bei USA und EU |
| Jüdisches Gebet auf dem Tempelberg | rote Linien stark bei Hamas, Judäa und Samaria sowie Ägypten und Jordanien, Innere Spannung ↑ |
| Rückkehrgesetz | Enkelklausel streichen senkt die Zuwanderung, rote Linie bei den USA, abschaffen beendet die jüdische Zuwanderung |
| Familienzusammenführung und Staatsbürgerschaft | offen hebt die arabische Zuwanderung, Entzug hebt die Innere Spannung und löst die rote Linie Gesetze gegen arabische Bürger aus |
| Eingliederungshilfe für Einwanderer | Zuwanderung ↑, Armut der Einwanderer ↓, Ausgaben ↑ |

**Justiz**

| Gesetz | Wirkung |
| --- | --- |
| Richterwahl und Gerichte | Kerninteresse des Säkularen Zentrums und des Jüdischen Heims. Regierungsmehrheit hebt Innere Spannung und Abwanderung der Säkularen |
| Todesstrafe | für Terroristen rote Linie bei EU und USA unter Demokraten, keine Wirkung auf die Bedrohung |
| Strafmaß | Mindeststrafen senken die Kriminalität (Original), Ausgaben ↑ über die Gefängnisse |
| Mindestalter für Haft | niedriger Kriminalität ↓ leicht (Original) |

**Bau, Verkehr und Infrastruktur**

| Gesetz | Wirkung |
| --- | --- |
| Wohnungsbau | Wohnpreise ↓ mit Verzögerung, Wachstum ↑, Kerninteresse, Ausgaben ↑ |
| Mietrecht | Mietpreisbremse senkt die Mieten, auf Dauer weniger private Neubauten und Wohnpreise ↑ (S) |
| Straßen und Bahn | Zustand der Infrastruktur ↑, Wachstum ↑, Ausgaben ↑ |
| Förderung erneuerbarer Energien | Anteil der Erneuerbaren ↑, Ausstoß ↓, Ausgaben ↑ |
| Gasrahmen | ja bringt nach einigen Jahren Förderung, Einnahmen ↑, Wachstum ↑, Ausstoß ↓, Gas für Ägypten und Jordanien hebt die Beziehung |
| Baubudget für Gemeinden in Judäa und Samaria | Umzug nach Judäa und Samaria, Kerninteresse, ein starker Anstieg löst die rote Linie Siedlungsausbau aus, Ausgaben ↑ |
| Außenposten | legalisieren löst die rote Linie aus, räumen hebt die Innere Spannung bei den Nationalreligiösen |
| Abzugsgesetz von 2005 | aufheben löst rote Linien aus (Nord-Samaria wie Siedlungsausbau, Gaza wie Rückkehr), Umzug |
| Bebauungspläne für arabische und drusische Orte | Wohnpreise in arabischen und drusischen Orten ↓, Innere Spannung ↓, Kerninteresse, Ausgaben ↑ |
| Durchsetzung gegen illegales Bauen | Kaminitz-Gesetz hebt die Innere Spannung bei arabischen Bürgern und Beduinen, Anerkennung senkt sie |

**Religionsangelegenheiten**

| Gesetz | Wirkung |
| --- | --- |
| Zivilehe | Kerninteresse der Russischsprachigen, Abwanderung der Säkularen ↓ leicht (S) |
| Konversion | Kerninteresse der Russischsprachigen, Oberrabbinat auch fürs Rückkehrgesetz löst die rote Linie bei den USA aus und senkt die Zuwanderung |
| Öffentlicher Verkehr am Schabbat | Kerninteresse des Säkularen Zentrums, Ausgaben ↑ leicht |
| Läden am Schabbat | frei hebt das Wachstum leicht, wirkt je Region nach dem Anteil der Säkularen |
| Förderung religiöser Einrichtungen | Kerninteresse, mehr Männer bleiben im Kollel statt zu arbeiten, Wechsel aus dem Milieu ↓ (S), Ausgaben ↑ |
| Religiöse Gerichte | Dauerwirkung je nach Stufe bei Säkularen und Russischsprachigen oder bei Religiösen |
| Gebetsbereich für alle Strömungen an der Klagemauer | ja hebt die Beziehung zu den USA über die Diaspora |

#### Gegenprobe

Für jeden Punkt die Gesetze, die ihn heben oder senken. Jeder Punkt hat einen Hebel in jede Richtung. Jede Lebenslage hat mehrere Gesetze (siehe Gesetzesliste), jedes Kerninteresse sein eigenes. Syrien und die Regierung in Washington sind Status und bewegen sich nur über Ereignisse, das ist gewollt.

| Punkt | hebt | senkt |
| --- | --- | --- |
| Haushalt | Steuern und Beiträge, Kürzungen, Gasrahmen, Privatisierung, Cannabis legal | alle Budgets und Leistungen, Militäreinsatz, Berufsarmee |
| Rating | alles, was den Haushalt verbessert | Defizit über 3 %, großer Krieg, Innere Spannung über 60 |
| Wachstum | Forschung, Straßen und Bahn, Wohnungsbau, Gasrahmen, Bildung auf Dauer, Privatisierung, Kinderbetreuung, Läden am Schabbat frei, Berufsarmee | Unternehmenssteuer, Einkommensteuer, Mehrwertsteuer, Militäreinsatz, längerer Wehrdienst, Preisaufsicht, Innere Spannung über 60 |
| Arbeitslosigkeit | Arbeitslosengeld, Mindestlohn, höheres Renteneintrittsalter | Subventionen, Arbeitspflicht, Kinderbetreuung, längerer Wehrdienst, Kernfächer und Wehrdienst der Ultraorthodoxen auf Dauer |
| Preise und Inflation | Mehrwertsteuer, Kraftstoffsteuer, Kaufsteuer auf Autos, Mindestlohn | Preisaufsicht |
| Obergrenze der Zufriedenheit | Straßen und Bahn über 80, Erneuerbare | Mehrwertsteuer, Kraftstoffsteuer |
| Armut | Mehrwertsteuer, Zuzahlungen | Kindergeld, Arbeitslosengeld, Altersrente, Rentenzuschlag, Mindestlohn, Preisaufsicht, Förderprogramm, Zuweisungen, Eingliederungshilfe, Kernfächer auf Dauer |
| Gewalt und Kriminalität | mildere Strafen | Polizeibudget, Mindeststrafen, Haft ab jüngerem Alter, Befugnisse, Förderprogramm auf Dauer, Cannabis legal |
| Bildungsstand | Schulbudget, Hochschulbudget, Kernfächer, Kinderbetreuung | Studiengebühren |
| Geburtenrate | Kindergeld, Mutterschaftsurlaub, Kinderbetreuung | Kürzung des Kindergelds |
| Wechsel aus den Milieus | Kernfächer, Bildungsstand, Arbeit, weniger Armut, schwach der Wehrdienst der Ultraorthodoxen | Förderung religiöser Einrichtungen, Berufsarmee, schlechte Sicherheitslage |
| Zuwanderung | Eingliederungshilfe, offene Familienzusammenführung | Enkelklausel streichen, Rückkehrgesetz abschaffen, Konversion nur über das Oberrabbinat |
| Abwanderung | Einkommensteuer, Wohnpreise, Sicherheitslage, Richterwahl mit Regierungsmehrheit | Zivilehe |
| Wohnpreise | Mietpreisbremse auf Dauer | Wohnungsbau, Grunderwerbsteuer für Investoren, Bebauungspläne |
| Umzug zwischen Regionen | Baubudget in Judäa und Samaria, Abzugsgesetz aufheben | Räumung in Judäa und Samaria |
| Bedrohung durch Hamas, Hisbollah, Iran und aus Judäa und Samaria | rote Linien, Abriegelung öffnen | Militäreinsatz gegen das Ziel, Friedensverhandlungen und gemeinsamer Staat (nur Judäa und Samaria) |
| Sicherheitslage je Region | über die Bedrohungen | über die Bedrohungen, Raketenabwehr |
| Beziehungen zu USA, EU, Russland, Golfstaaten, Ägypten und Jordanien | Friedensverhandlungen, Diplomatie (USA, EU), Gebetsbereich an der Klagemauer (USA), Gasrahmen (Ägypten und Jordanien), Ausgleich zum Atomabkommen (USA) | rote Linien |
| Zusammenarbeit der Autonomiebehörde | Friedensverhandlungen, Gelder überweisen | Gelder einbehalten, Annexion, Siedlungsausbau |
| Zustand der Armee | Verteidigungsbudget, Berufssoldaten, Wehrdienstdauer, Wehrdienst der Ultraorthodoxen | Militäreinsatz |
| Raketenabwehr | Verteidigungsbudget | Kürzung, Kriege |
| Aufklärung | Nachrichtendienste, Befugnisse | Kürzung |
| Innere Spannung | verletzte Kerninteressen, Dauerwirkungen, Nationalstaatsgesetz, Tempelberg, Kaminitz-Gesetz, Befugnisse ohne Erlaubnis, Wahlen verschieben, Richterwahl, Räumungen | Förderprogramm, Bebauungspläne, Staat aller Bürger |
| Zustand von Straßen und Bahn | Straßen und Bahn | Kürzung |
| Zustand der Universitäten | Hochschulbudget, Studiengebühren | Kürzung |
| Ausstoß | Kürzung der Kraftstoffsteuer | Erneuerbare, Gasrahmen, Kraftstoffsteuer, Kaufsteuer auf Autos |
| Wahlsystem | Sperrklausel und Wahlen verschieben ändern die Regeln | dieselben |
| Versorgungsqualität | Gesundheitsbudget | Zuzahlungen, Alterung ohne mehr Budget, großer Krieg |
| Lebenserwartung | Gesundheitsbudget über die Versorgung, alles gegen Armut | Zuzahlungen und Mehrwertsteuer über die Armut |

### Indirekte Verschiebungen und Synergien (Teil 3, Schritt 2)

Milieus verschieben sich nur über Umwege, über Wechsel, Erstwähler, Zu- und Abwanderung, Umzug, Sterbefälle und die Anteile von pragmatisch bis kompromisslos. Die Tabelle sammelt alle Wege aus den Wirkungen je Gesetz, Grundraten, Faktoren, Spanne und Bildungsstand stehen bei Wechsel über die Lage im Land im Tab Wählermodell.

| Weg | verschiebt | Gesetze dahinter |
| --- | --- | --- |
| Bildungsstand | Wechsel aus ultraorthodox und religiös zu traditionell und säkular, Aufstieg aus der Peripherie ins Zentrum, über die Schulen auch die Herkunft der Erstwähler | Schulbudget, Hochschulbudget, Kernfächer, Kinderbetreuung, Studiengebühren |
| Arbeit und Einkommen | Aufstieg aus der Peripherie, mit dem Wohlstand mehr Wechsel zu säkular | Steuern, Mindestlohn, Forschung, Subventionen, Arbeitspflicht, Gasrahmen, Straßen und Bahn |
| Kontakt im Dienst | Wechsel aus dem ultraorthodoxen Milieu | Wehrdienst für Ultraorthodoxe (schwach, Pflicht ×1,1), die Berufsarmee zählt wie die Freistellung |
| Sicherheitslage | bremst den Wechsel zu säkular, stärkt traditionell und religiös, prägt die Erstwähler härter | Militäreinsatz, Friedensverhandlungen, Abriegelung, alle roten Linien |
| Geburtenrate | Erstwähler 18 Jahre später | Kindergeld, Mutterschaftsurlaub, Kinderbetreuung |
| Zuwanderung | füllt die Russischsprachigen auf, Einwanderer aus Frankreich und den USA gehen eher zu Traditionellen und Nationalreligiösen (S), die Familienzusammenführung zu den arabischen Bürgern | Rückkehrgesetz, Eingliederungshilfe, Konversion, Zivilehe, Familienzusammenführung |
| Abwanderung | trifft vor allem das Säkulare Zentrum | über die Laune, darin Wohnpreise, Sicherheitslage, Einkommensteuer hoch und Richterwahl |
| Umzug | Stärke der Milieus je Region, Nationalreligiöse nach Judäa und Samaria, Ultraorthodoxe in eigene Städte | Baubudget in Judäa und Samaria, Abzugsgesetz, Räumungen |
| Lebenserwartung | Sterbefälle, am stärksten bei den Russischsprachigen mit vielen Rentnern | Gesundheitsbudget, Altersrente, Rentenzuschlag, alles gegen Armut |
| Kerninteressen und Dauerwirkung | Anteile, erfüllt Richtung pragmatisch, verletzt Richtung kompromisslos, dazu Empörung und Wahlbeteiligung | alle Kerninteressen, die Gesetze mit Dauerwirkung |

| Regel | Inhalt |
| --- | --- |
| Fähigkeit mal Gelegenheit | zwei Raten wachsen nur, wenn beides zusammenkommt, ihre Faktoren werden deshalb multipliziert statt addiert (S). Der Austritt aus dem ultraorthodoxen Milieu braucht Fähigkeit (Bildungsstand, Kernfächer) und Gelegenheit (Arbeit, Kinderbetreuung und Arbeitspflicht über die Arbeit, schwach der Kontakt im Dienst). Der Aufstieg aus der Peripherie braucht Bildung und erreichbare Arbeit (Einkommen, Straßen und Bahn) |
| alles andere | Wirkungen auf denselben Weg addieren sich, Gegenwirkungen heben sich auf |

| Paket | verstärkt | Gegenkraft |
| --- | --- | --- |
| Integration der Ultraorthodoxen, Kernfächer, Wehrdienst, Kinderbetreuung und Arbeitspflicht zusammen | Austritt und Arbeit wachsen deutlich stärker als bei jedem Gesetz allein, auf Dauer weniger Armut und mehr Wachstum | jedes Gesetz verletzt Kerninteressen, die Kompromisslosen wachsen, Proteste und Innere Spannung steigen. Hohes Kindergeld und viel Förderung religiöser Einrichtungen bremsen |
| Aufstieg der Peripherie, Schulbudget, Hochschulbudget, Straßen und Bahn, Forschung | mehr Wechsel ins Säkulare Zentrum, die Peripherie wird kleiner und liberaler | Zuweisungen halten die Menschen vor Ort, eine schlechte Sicherheitslage bremst |
| Ruhige Lage und Wohlstand | verstärken jede Wirkung der Bildung auf den Wechsel zu säkular | Kriege bremsen den Wechsel und prägen die Erstwähler härter, das wirkt über Jahrzehnte |
| Russischsprachige halten, Enkelklausel, Eingliederungshilfe, Zivilehe und offene Konversion | Einwanderer kommen und bleiben, das Milieu schrumpft langsamer | Konversion nur über das Oberrabbinat und keine Zivilehe treiben Einwanderer wieder ins Ausland |
| Vertrauen bei arabischen Bürgern, Förderprogramm, Bebauungspläne, Polizeibudget | weniger Armut und Gewalt, mehr Pragmatische, wie bei Ra'am ab 2021 | Kaminitz-Gesetz, Nationalstaatsgesetz und Befugnisse ohne Erlaubnis heben Empörung und Kompromisslose |
| Siedlungen, Baubudget, Außenposten legalisieren, Abzugsgesetz aufheben | Nationalreligiöse ziehen nach Judäa und Samaria und sind zufrieden | rote Linien heben die Bedrohung, die Sicherheitslage prägt Erstwähler härter. Räumungen machen Nationalreligiöse kompromissloser, wie nach 2005 |
| Wohnen, Wohnungsbau, Grunderwerbsteuer für Investoren, Straßen und Bahn | Wohnpreise sinken, weniger Abwanderung aus dem Säkularen Zentrum | die Mietpreisbremse bremst auf Dauer den Neubau |
| Rentner, Versorgung, Altersrente, Rentenzuschlag | höhere Lebenserwartung, die Russischsprachigen schrumpfen langsamer | ein Defizit über 3 % zwingt zu Kürzungen |
| Geld für die Klientel, Kindergeld, Förderung religiöser Einrichtungen, Zuweisungen | Klientelparteien bleiben in der Koalition, ihre Milieus pragmatisch | Defizit, Rating und Zinsen, am Ende die Mehrwertsteuer, die die Armut wieder hebt |

- Einzelne Hebel wirken bei den Ultraorthodoxen kaum. Die Bank of Israel fand nach der Kürzung des Kindergelds 2003 keine Wirkung auf die Erwerbsbeteiligung von Ultraorthodoxen und arabischen Frauen, daher die Regel Fähigkeit mal Gelegenheit.
- Die Stärken werden im Verlaufstest geeicht, die Anteile 2015 bis 2023 müssen zu den Zahlen des Statistikamts passen.

### Gründung und Position einer Partei

Eine Partei hat eine Position je Achse und eine Haltung zu jedem Gesetz. Beides hängt zusammen, für den Spieler wie für den Computer.

| Regel | Inhalt |
| --- | --- |
| Haltung aus der Position | ohne eigene Festlegung will eine Partei die Option, die ihrer Position am nächsten liegt. Im Politikbildschirm steht sie grau da |
| Position aus den Haltungen | legt eine Partei eine abweichende Haltung fest, verschiebt sich ihre Position um so viel, wie sich das gewichtete Mittel ihrer Haltungen auf dieser Achse ändert. Gewichtet wird nach der Spanne des Gesetzes auf der Achse. Gesetze auf zwei Achsen zählen auf beiden, egal zählt nicht, Beträge über ihre gerade Linie |
| Gründung | der Spieler setzt je Achse einen Startpunkt nach den Stufenbeschreibungen, alle Haltungen ergeben sich daraus |
| Stufen der Achsen | vorgeschlagen werden als Kernachsen die ein bis zwei Achsen, auf denen der Startpunkt am weitesten von der Mitte liegt, als Randachse die Achse am nächsten an der Mitte, der Rest wird Nebenachse. Der Spieler kann sie bei der Gründung ändern, danach bleiben sie fest. Sie wirken nur auf Verhandlungen und den Beziehungswert der Computerparteien zur neuen Partei, nicht auf Wähler |

- Eine einzelne abweichende Haltung unter vielen bewegt die Position wenig, denn Wähler bewerten das Gesamtbild. Bei Kerninteressen und aktuellen Themen wirkt die Haltung zusätzlich direkt.
- Wähler sehen die Position der Partei, und eine Änderung zählt erst, wenn sie einen Wochenwechsel übersteht.
- Neue Computerparteien bekommen ihre Stufen weiter nach der Regel unter Stufen der Achsen je Partei.

#### Eigene Partei des Spielers

Beim Spielstart übernimmt jeder Spieler eine der 17 Parteien oder gründet eine eigene, später im Spiel gründet er nicht neu. Für die Gründung gibt es ein eigenes Fenster.

| Teil | Regel |
| --- | --- |
| Partei | Name, Logo und Farbe frei, Position je Achse und Stufen der Achsen wie oben |
| Typ | frei wählbar mit denselben Bedingungen wie beim Computer. Programm und Klientel haben 1 bis 2 Zielmilieus nach Wahl, Brücke bis 4, die bei 0 zueinander stehen, bei Personen folgen sie aus dem Chef (siehe Parteitypen). Protest gibt es zur Wahl nicht, weil dafür schon eine unzufriedene Gruppe da sein müsste |
| Chef | ein neuer Politiker mit Name, Milieu, Anteil, Heimatregion und Typ. Der Typ wirkt nur, wo er eine feste Zahl hat, etwa beim Volkstribun über die Zugkraft, entscheiden tut der Spieler. Das Alter wählt der Spieler zwischen 30 und 70 (S). Die Bekanntheit wählt er als Schwierigkeit, niedrig 30, mittel 50 oder hoch 70 (S). Die Beliebtheit wird wie bei Quereinsteigern zwischen 45 und 65 gewürfelt |
| Mitglieder | 100 Gründer, so viele braucht die Eintragung einer Partei, verteilt nach Milieu und Anteil des Chefs |
| Geld | wie jede Partei ohne Sitze zum Start 10 Einheiten als Startgeld (siehe Finanzfenster) |
| Gebäude | Parteizentrale Stufe 1 |
| Politiker | nur der Chef, weitere über Anwerben. Die Listenplätze bleiben namenlos |
| Wähler | keine Bindung zum Start, die Wahlabsicht ergibt sich aus Position und Chef. Wie weit die Wähler sie kennen, regelt die Sichtbarkeit (siehe Neue und ähnliche Parteien) |

#### Mehrere Spieler

Im Basegame spielen bis zu 4 Spieler an einem Rechner, nacheinander vor dem Wochenablauf (Spielanleitung 1.2 und 2.12). Alle Regeln für den Spieler gelten für jeden Spieler, dazu kommt Folgendes.

| Bereich | Regel |
| --- | --- |
| Spieler und Partei | ein Spieler ist eine Partei, jede Partei hat höchstens einen Spieler. Zehut tritt 2015 an, wenn ein Spieler sie spielt |
| gemeinsame Liste | den Wahlkampf der Liste plant der Spieler mit der größeren Partei (siehe Wahlkampf gemeinsamer Listen) |
| Fusion zweier Spielerparteien | wie bei Computerparteien, einer der beiden Spieler fällt weg. Wer, entscheiden sie selbst |
| Fusion oder Anschluss mit einer Computerpartei | der Spieler übernimmt die neue Partei, bei jeder weiteren Fusion wieder die neue |
| Verhandlungen zwischen Spielern | Koalition, Liste, Fusion und Abkommen ohne Rechnung und ohne verdeckten Wert. Der Partner sieht das Angebot in seinem Zug und sagt ja, nein oder macht ein Gegenangebot |
| Spieler als Koalitionspartner | keine Koalitionszufriedenheit und kein automatisches Ultimatum, dafür ein Knopf zum Austritt. Der Ärger seiner Wähler wirkt wie bei jedem Partner |
| Entscheidungen im Wochenablauf | Herausforderung des Chefs, Angebote, Nominierungen und Zustimmungen gehen an den Spieler der betroffenen Partei und werden in seinem nächsten Zug abgefragt |
| Vetos | braucht etwas die Zustimmung eines Spielers, etwa für ein zweites Ressort, für sein Ressort beim Ministerpräsidenten oder als Ministerpräsident beim Wechsel-Ministerpräsidenten, bekommt er eine Meldung und sagt ja oder nein, egal ob ein Spieler oder der Computer es versucht (siehe Zustimmung eines zweiten Ressorts) |
| Schwierigkeit | die Bekanntheit des Chefs bei der Gründung, je Spieler. Einen Schwierigkeitsgrad für den Computer gibt es nicht |

---

<!-- Seite Koalitionen -->
# Koalitionen

## Koalitionsverhandlungen und Beziehungen

Parteien haben Wunschressorts unterschiedlicher Stärke, gehören zu Lagern und merken sich, wie man mit ihnen umgegangen ist. Ressortangebote sind damit die wichtigste Verhandlungsmasse.

### Ein System für alle Ebenen

Knesset, Stadträte und Regionalräte nutzen dasselbe Verhandlungssystem. Wo der Spieler nicht beteiligt ist, spielt der Computer es allein durch. Je Ebene unterscheiden sich nur wenige Stellschrauben.

| Baustein | Knesset | kommunal |
| --- | --- | --- |
| wer führt | wen der Präsident beauftragt | der Bürgermeister, in Restregionen die stärkste Partei |
| Lager, Beziehungswert, Gedächtnis | ja | gleich |
| Ärger der Wähler über Partner | ja | gleich |
| Versuche | Kandidat 1 drei, Kandidat 2 zwei, Knesset-Mehrheit einer, dann Neuwahl | Bürgermeister drei, danach regiert er ohne Mehrheit und ohne Vize-Posten bis zur nächsten Wahl. In Restregionen die stärkste Partei drei, die zweitstärkste zwei, danach ohne Mehrheit, und den Vorsitz bekommt die stärkste Partei |
| Verhandlungsmasse | Ressorts mit Wunschstärke | Vize-Bürgermeister, in Restregionen nur der Vorsitz des Regionalrats |
| Rotation | ja | nein, der Bürgermeister ist direkt gewählt |

### Ablauf der Regierungsbildung

Das Grundprinzip des Originals bleibt, also Ereignisse mit eigenem Bildschirm statt wochenlanger freier Verhandlung. Statt der Lotterie nach Reihenfolge gibt es aber Versuche nacheinander, alle 2 Wochen einer. Die Zahl der Versuche bildet die echten Fristen fast genau ab.

| Phase | wer verhandelt | Versuche | Dauer im Spiel | Israel |
| --- | --- | --- | --- | --- |
| 1 | der Kandidat, den der Präsident beauftragt | 3 | 6 Wochen | 28 Tage plus bis zu 14 Tage Verlängerung |
| 2 | ein zweiter Kandidat | 2 | 4 Wochen | 28 Tage |
| 3 | wen eine Knesset-Mehrheit vorschlägt | 1 | 2 Wochen | 21 Tage für den Vorschlag, dann 14 Tage |
| danach | Neuwahl |  |  |  |

Sondierung

Bevor der Präsident jemanden beauftragt, legt jede Partei fest, bei welchen Koalitionen sie mitmachen würde. Das ist der Bildschirm aus dem Original, in dem der Spieler jede mögliche Koalition mit ja oder nein markiert, nur machen es jetzt alle Parteien. Die Liste dient zweimal, erst für die Empfehlungen an den Präsidenten, dann als Auswahl für die Versuche.

| Punkt | Regel |
| --- | --- |
| Liste | alle Kombinationen aus Fraktionen mit 61 Sitzen, höchstens ein Partner überzählig. Jede hat einen Kopf, den Kandidaten, dessen Partei dabei ist. Sind beide dabei, ist es der Chef der größeren Partei |
| Markierung | jede Partei markiert jede Kombination, in der sie vorkommt, mit ja oder nein |
| Computer | rechnet die Summe aus Angebote und Antworten mit einem Standardangebot des Kopfs (Gewicht nach Sitzanteil und Bedingungen, wobei Bedingungen, die schon eine größere Schwesterpartei hält, bei der kleineren nicht mitzählen (S), noch ohne Koalitionsgesetz und ohne Abzug für Wunschressorts) und ohne verdeckten Wert. Ja ab einer Grenze, die vom Anteil des Chefs abhängt, pragmatisch −25, prinzipientreu −15, kompromisslos −5 (S). Ein Pragmatiker hält sich Türen offen und rechnet mit Nachbesserung, ein Kompromissloser legt sich früh fest. In einer gemeinsamen Fraktion rechnet jedes Mitglied mit seinen eigenen Daten und seiner eigenen Grenze, ja heißt es nur, wenn alle ja sagen. Sonst nein, bei roter Linie immer nein |
| Minderheit | hat ein Kandidat keine Kombination, bei der alle ja sagen, kommen für ihn Minderheitsregierungen dazu, also Partner unter 61 Sitzen mit Tolerierern, die zusammen 61 haben, höchstens einer überzählig. Die Tolerierer markieren tolerieren oder nein, gerechnet wie beim Tolerierer |
| sichtbar | alle Markierungen sind öffentlich, wie die Ansagen nach der Wahl. Der verdeckte Wert bleibt verdeckt (siehe Wissen und Zufall) |
| ändern | vor jedem Versuch neu. Der Computer rechnet neu, der Spieler darf umstellen |
| übrige Optionen | Kombinationen, bei denen alle Partner ja und alle Tolerierer tolerieren markiert haben. Nur aus ihnen wählt der Verhandler, in seiner Reihenfolge erst die beste, im nächsten Versuch die nächste |
| kommunal | gleich, Kopf ist der Bürgermeister, in Restregionen die stärkste Partei. Einen Präsidenten gibt es dort nicht |

Bildschirme für den Spieler

| Rolle | Bildschirm |
| --- | --- |
| nicht beteiligt | die Liste mit allen Markierungen, wer verhandelt, welche Kombination er versucht und was herauskommt. Läuft mit der Geschwindigkeit aus den Optionen des Originals |
| Partner | die Liste zum Markieren, danach je Versuch das Angebot an die eigene Partei mit annehmen, Gegenangebot oder ablehnen. Beim Gegenangebot wählt er, was er verlangt, also Wunschressort, Koalitionsgesetz oder mehr Gewicht |
| Verhandler | die übrigen Optionen mit Farben und Erfolgschance. Er wählt eine, baut je Partner das Angebot und sieht die Antworten, höchstens 2 Runden Gegenangebote je Versuch |

Wen der Präsident beauftragt

| Schritt | Regel |
| --- | --- |
| Kandidaten | die Chefs der beiden größten Parteien. Kommt keiner der beiden auf 61 Empfehlungen, empfiehlt ein Egoist sich selbst und wird dritter Kandidat, wie Bennett 2021. 2015 greift das nicht, Netanyahu hatte 67 |
| Empfehlung | jede Partei schaut, welche Option jeder Kandidat zuerst versuchen würde, also seine beste nach Wert und Erfolgschance unter den übrigen Optionen (siehe Wissen und Zufall). Weil die Markierungen öffentlich sind, sieht das jeder. Steht sie in dieser ersten Wahl als Partner oder Tolerierer, empfiehlt sie diesen Kandidaten, steht sie bei beiden, den mit ihrer höheren Summe. Wer nicht in der ersten Wahl steht, rechnet nicht damit, gefragt zu werden. So empfiehlt Yesh Atid 2015 Netanyahu nicht, obwohl es mit ihr eine Mehrheit ohne Ultraorthodoxe gäbe, denn Netanyahu nimmt zuerst Shas. Ein Kandidat ohne übrige Option hat keine erste Wahl, 2015 sah Herzog selbst die Opposition als einzige realistische Option. Den eigenen Kandidaten empfiehlt sie immer. Gegen wen ihr Chef eine Koalitionssperre hat, den empfiehlt sie nie. Parteien einer gemeinsamen Liste empfehlen jede für sich. Empfehlen sie verschieden, bekommt jede +15 Groll gegen den Partner, +30, wenn der Partner einen Kandidaten empfiehlt, zu dem sie selbst einen Beziehungswert unter 0 hat. Das zählt für die Trennung gemeinsamer Listen (Schritt 6) |
| kleineres Übel | steht sie in keiner ersten Wahl, empfiehlt sie trotzdem einen Kandidaten, wenn nur seine Partei in ihrem Lager liegt und ihr Beziehungswert zu ihr deutlich höher ist als zur Partei des anderen. Bei einem pragmatischen Chef reichen 20 Punkte Abstand, bei einem prinzipientreuen braucht es 40, ein kompromissloser empfiehlt dann nie. Liegen beide oder keiner in ihrem Lager, enthält sie sich, wer zwischen den Lagern steht, legt sich nicht fest, wenn er ohnehin nicht gebraucht wird. 2015 empfehlen so UTJ Netanyahu und Meretz Herzog, Yesh Atid und die Gemeinsame Liste niemanden |
| Auftrag | wer 61 Empfehlungen hat oder mehr als 3 Sitze Vorsprung, bekommt den ersten Auftrag automatisch. Sonst entscheidet der Präsident, zuerst nach seinem Lager (gemessen an seinem Milieu), dann nach seinem Groll. Den zweiten Auftrag bekommt der andere |

Vorbilder sind 2009, als Peres Netanyahu beauftragte, obwohl Kadima einen Sitz mehr hatte als der Likud, und 2019, als Netanyahu 55 Empfehlungen hatte und Gantz 54. Die Gemeinsame Liste 2019, die Gantz empfahl, während sich Balad enthielt, und Raam 2026, die Eisenkot empfahl, laufen jetzt über die erste Wahl, wenn sie dort als Tolerierer stehen. Das kleinere Übel bleibt für Parteien eines Lagers, wie Meretz 2015. Ob 2019 so herauskommt, prüft erst ein eigener Test.

| Bei jedem Versuch | Ablauf |
| --- | --- |
| Auswahl | wer verhandelt, wählt eine der übrigen Optionen aus der Sondierung und macht Angebote (Ressorts, Zusagen). Der Computer nimmt die beste nach Wert und Erfolgschance (siehe Wissen und Zufall), der Spieler wählt selbst |
| Antwort | die Partner nehmen an oder lehnen ab, nach Angebot, Lager, roten Linien und erwartetem Ärger ihrer Wähler. Unsicher bleibt ein verdeckter Wert je Partner (siehe Wissen und Zufall) |
| Scheitern | 2 Wochen später der nächste Versuch, mit einer anderen Koalition oder einem besseren Angebot. Gesperrt wird nichts, dieselbe Anfrage gibt aber dieselbe Antwort (siehe Wissen und Zufall) |
| Obergrenze | keine feste Höchstzahl von 4 Parteien mehr, gerechnet wird mit Fraktionen |

Kommunal läuft es gleich, nur ohne Neuwahl am Ende (siehe Ein System für alle Ebenen).

### Angebote und Antworten (Entwurf für Schritt 6, Block 1)

Bei jedem Versuch macht der Verhandler jedem Partner ein Angebot. Der Partner rechnet daraus eine Summe und sagt ja, verlangt mehr oder lehnt ab. Alle Zahlen sind Startwerte für den Verhandlungstest 2015 (S). Dasselbe System gilt für Nachverhandlung, Alternativregierung und kommunale Koalitionen. Wer die Ressorts bekommt, die nicht schon im Angebot stehen, regelt Block 2.

| Teil des Angebots | Regel |
| --- | --- |
| Ressorts | wie viele, dazu bis zu 2 namentlich |
| Koalitionsgesetz | eins bei der Regierungsbildung und ein neues bei jeder Nachverhandlung, für einen Partner, einen Tolerierer oder die eigene Priorität des Verhandlers |
| Rotation | ja oder nein und wer zuerst (siehe Rotation). Ganz abgegeben wird das Amt des Ministerpräsidenten nie, auch 1984, 2020 und 2021 lief es über die Rotation |
| Tolerierung | statt Beitritt, keine Ressorts, nur das Koalitionsgesetz |

Koalitionsgesetz

| Punkt | Regel |
| --- | --- |
| Anzahl | eins bei der Regierungsbildung, in einer Nachverhandlung kann der Neue ein weiteres bekommen. Minister bringen Gesetze aus ihrem Ressort ohnehin selbst ein, das Koalitionsgesetz ist das eine Gesetz außerhalb der eigenen Ressorts, das die ganze Koalition sicher mitträgt |
| Form | nur einbringen. Eine Sperre gibt es nicht, weil ein Partner gegen ein Gesetz, das er nicht will, ohnehin stimmt oder geht |
| Frist | innerhalb eines Jahres zur Abstimmung stellen. Eine Computerregierung bringt es als Erstes ein |
| Abstimmung | alle Partner stimmen zu. Ein neuer Chef eines Partners stimmt nur dagegen, wenn das Gesetz jenseits seiner Schmerzgrenze liegt, auf einer Kernachse seiner Partei 80, 60 oder 40 je nach seinem Anteil (pragmatisch, prinzipientreu, kompromisslos), auf einer Nebenachse 90, 70 oder 50, auf einer Randachse nie |
| Bruch | Frist verpasst oder ein Partner lässt es scheitern. Das zählt als gebrochene Zusage, die Zufriedenheit sinkt um eine Stufe, und das Gedächtnis merkt es sich |

Gewicht der Ressorts

| Ressort | Gewicht |
| --- | --- |
| Verteidigung, Finanzen, Außen | 3 |
| Justiz, Bildung, Inneres, Bau, Verkehr und Infrastruktur | 2 |
| Gesundheit, Wirtschaft und Soziales, Religionsangelegenheiten | 1 |
| Wechsel-Ministerpräsident | 4 (S), nur in einer Rotation. Er zählt dann zum Gesamtgewicht dazu und gegen den Ressortanteil seiner Partei |
| Amt des Ministerpräsidenten | wird nicht verteilt, eine andere Partei bekommt es nur über die Rotation |

Jeder Partner erwartet seinen Sitzanteil an der Koalition mal das Gesamtgewicht von 20. Kulanu hatte 2015 einen Anteil von 10 aus 61 und erwartete damit 3,3, bekam mit Finanzen und Bau aber 5. Was ein Partner über seiner Erwartung bekommt, fehlt einem anderen.

Bewertung durch den Partner

| Regierungswille | Punkte |
| --- | --- |
| Parteityp | Klientel und Brücke +20, Programm und Personen 0, Protest −20, ab 15 Sitzen 0 |
| Typ des Chefs | Karrierist +10, Strippenzieher +5, Loyalist und Egoist 0, Überzeugter −5, Volkstribun −10, weil er in der Opposition mehr Bühne hat |
| Lager | Verhandler im eigenen Lager +10, sonst −10 |
| Umfrage | je Sitz, den die Partei laut Umfrage mehr hätte als jetzt, −2, je Sitz weniger +2. Im letzten Versuch vor der Neuwahl zählt das doppelt |
| Unmut über die alte Regierung | nur für Partner und Tolerierer einer Regierung, deren Kopf nicht aus der Partei des bisherigen Ministerpräsidenten kommt. Ist die Empörung der eigenen Wähler hoch (siehe Gegenreaktion), steigt die Bereitschaft, eine sonst ungeliebte Regierung zu stützen. Ihre Auslöser kommen fast alle von der Regierung, Gesetze beschließt ihre Mehrheit, die Polizei untersteht ihr, verhasste Parteien sitzen in ihr. Gezählt wird die Empörung der Milieus nach ihrem Anteil an den Wählern der Partei, ab 50 je Punkt darüber +1, höchstens +30 (S). Das gilt für jede Partei, auch bei der Alternativregierung. Vorbild ist die Gemeinsame Liste, die 2015 niemanden empfahl und 2026 Eisenkot. Prüfen lässt es sich erst im Verlaufstest, weil der Verhandlungstest keine Empörung kennt |

Ist der Regierungswille hoch, wird verhandelt. Ist er niedrig oder negativ, muss der Verhandler den Partner mit Ressorts oder dem Koalitionsgesetz halb kaufen.

| Plus | Punkte |
| --- | --- |
| Wunschressort | kein Bonus, weil das Wunschressort zur Erwartung gehört. Abzug, wenn es weder bei der Partei noch bei ihrer Schwesterpartei landet, beim wichtigsten −20, beim zweiten −10, beim dritten −5. Es zählen nur so viele Wunschressorts, wie die Partei Ressorts erwarten kann, also ihre Erwartung durch 2, gerundet, 1 bis 3 (S). Bisher zählten immer drei, das passte zu gut 20 echten Ministerien, nicht zu 10 Ressorts im Spiel (Verhandlungstest Pokern v5). Karrieristen und Egoisten verlieren 20, wenn sie keins von Verteidigung, Finanzen und Außen bekommen, aber nur, wenn so ein Ressort in Reichweite ist, also ihre Erwartung mindestens 3 beträgt. Sonst zählt ihre normale Rangfolge ohne die großen drei. In der Sondierung zählt der Abzug nicht, er gehört erst zur Verhandlung. Fehlt eine Bedingung (Stärke 3), heißt es nein |
| Gewicht über der Erwartung | +5 je Punkt darüber, −5 je Punkt darunter |
| Koalitionsgesetz | +30, bei einem Kerninteresse +50, beim Volkstribun doppelt |
| Rotation | zuerst Ministerpräsident +30, als Zweiter +20, zusammen so viel wie das ganze Amt. Wer die zweite Hälfte abgibt, verliert also, was der Partner bekommt |
| Amt des Ministerpräsidenten | nur für den Verhandler, +50 für die ganze Zeit, mit Rotation zuerst +30, beim Egoisten dreifach (siehe Was die Typen tun) |
| Beziehungswert zum Verhandler | im Plus geteilt durch 10, im Minus geteilt durch 5, also −20 bis +10 |

| Minus | Punkte |
| --- | --- |
| Koalitionsgesetz gegen die eigene Position | auf einer eigenen Kernachse −20, Nebenachse −10, Randachse 0. Überzeugter auf Kernachsen dreifach, Loyalist doppelt, wenn eine eigene Gruppe Groll bekommt. Karrierist, Egoist und Strippenzieher halb |
| anderer Partner mit Beziehungswert unter 0 | der Wert geteilt durch 5 |
| Groll des eigenen Chefs gegen den Verhandler | geteilt durch 4, ab 60 rote Linie |
| Kerninteresse verletzt (nur Klientelparteien) | je Priorität eines Partners, die ein Kerninteresse der eigenen Milieus verletzt, bei der wichtigsten −30, bei den anderen −10 (S) |
| erwarteter Ärger der Wähler | −5 je Sitz in der Vorschau. Für den Verhandler zählt dazu der erwartete Groll seiner übergangenen Parteifreunde durch 4, beim Loyalisten doppelt (siehe Übergangen), weil es ihm nichts bringt, wenn der Partner zufrieden ist und in der eigenen Partei der Laden brennt |

Gewichte nach Typ des Chefs. Fast alle Teile der Summe zählen mit den Gewichten aus Was die Typen tun, Wunschressort, Gewicht und Amt des Ministerpräsidenten mit dem Ämtergewicht, Programm je Ressort und Kerninteresse mit dem Inhaltegewicht, der Ärger der Wähler mit dem Stimmengewicht. Regierungswille, Beziehungswert und Groll zählen ungewichtet, für das Koalitionsgesetz gelten die eigenen Regeln oben. Erst mit den Gewichten besteht Netanyahu auf dem Amt und geht nicht als Juniorpartner unter Herzog (Verhandlungstest v4).

Programm je Ressort

Wer ein Ressort hält, macht dort die Politik (Laver und Shepsle 1996). Weil Block 2 ohne Zufall auskommt, weiß jeder Partner vorher, wer welches Ressort bekommt, und rechnet mit, was dort herauskommt. So suchen sich Koalitionen auch nach Inhalt, soweit Groll und Lager es zulassen.

| Punkt | Regel |
| --- | --- |
| Rechnung | für jedes Ressort, das ein anderer Partner hält, der Abstand zu ihm auf der Hauptachse des Ressorts. Abstand 0 gibt ein volles Plus, 50 nichts, ab 100 ein volles Minus, mal der eigenen Stufe der Achse (Kern 3, Neben 2, Rand 1). Zusammen −20 bis +20 (S). Gesetze einzeln zu zählen wie im Original geht nicht, weil Gesetze, die fast alle wollen, jedem Paar ein Plus geben (Verhandlungstest v1) |
| Hauptachse | die Achse, auf der die meisten Gesetze des Ressorts liegen. Verteidigung, Außen und Bau Sicherheit, Finanzen, Bildung, Gesundheit sowie Wirtschaft und Soziales Wirtschaft, Religionsangelegenheiten Religion, Justiz Freiheit, Inneres und Amt des Ministerpräsidenten Nation |
| Typen | Programmparteien und Überzeugte zählen das Minus doppelt, wie bei Zugeständnissen auf Kernachsen, Klientelparteien alles halb, weil bei ihnen die Achsen nur halb zählen |
| Verhandler | rechnet für sich genauso, so bevorzugt er inhaltlich passende Partner |
| neue Daten | keine, Positionen und Stufen gibt es schon |

Für 2015 hält Shas Religionsangelegenheiten. Das kostet Yesh Atid und Yisrael Beiteinu viel, weil Religion bei beiden Kernachse ist, Kulanu mit Religion als Randachse kaum. Ob Yisrael Beiteinu Netanyahu dann noch empfiehlt wie 2015, zeigt der Verhandlungstest. Dass inhaltliche Nähe an einer Person scheitern kann, regelt schon der Groll gegen Personen. Ab 60 koaliert ein Chef nicht mit der Partei, solange dort der andere Chef ist, so wie bei Lieberman und Netanyahu.

| Summe | Antwort |
| --- | --- |
| ab 0 | ja, beim Strippenzieher erst ab +5 |
| −15 bis 0 | Gegenangebot. Er verlangt, was ihm am meisten fehlt, zuerst ein Wunschressort, dann das Koalitionsgesetz, dann mehr Gewicht |
| unter −15 oder rote Linie | nein |

Gibt der Verhandler ein Wunschressort zu, ist das ein Kompromiss, also das leichteste, das die Lücke schließt, sonst das, das am meisten bringt (S). Die Spanne von −15 bis 0 sorgt dafür, dass ein knapp zu schwaches Angebot nicht einfach scheitert, sondern der Partner sagt, was fehlt. 15 Punkte sind weniger als das wichtigste Wunschressort, ein Zugeständnis schließt die Lücke also. Der Spieler sieht keine Zahl, sondern je Partner eine Farbe wie bei Abstimmungen.

Pokern

Ein Partner mit gutem Hebel verlangt mehr, als ihm zusteht, auch wenn er eigentlich ja sagen würde. Das gilt in jeder Verhandlung gleich, in Block 1 national und kommunal, in Block 3 bei gemeinsamen Listen, für den Computer und für den Spieler. Es ersetzt die Sonderregel, dass eine kleine Partei das Amt des Ministerpräsidenten verlangt.

| Punkt | Regel |
| --- | --- |
| wer | der Computer pokert, wenn es ohne seine Partei keine Mehrheit gibt (in Block 3 ohne ihn die Hürde nicht sicher ist) und sein Chef machtbewusst ist, also Karrierist, Egoist oder Strippenzieher (Ämtergewicht ab 1,5). Der Spieler darf immer |
| worum | was beim normalen Gegenangebot, also Wunschressort, Koalitionsgesetz, mehr Gewicht oder Rotation, kommunal der Vize-Posten, in Block 3 Listenschlüssel oder Spitze |
| was der Verhandler weiß | den echten Wert des Pokernden nicht, der verdeckte Wert bleibt verdeckt. Wie ernst die Drohung ist, schätzt er aus der öffentlichen Summe des Pokernden ohne das Verlangte. Wer ohnehin gut wegkommt, droht wenig glaubhaft |
| Entscheidung des Computers | Erwartungswert (S). Nachgeben zählt mit den bekannten Antworten der übrigen Partner, also auch damit, ob der bisherige Anwärter ohne den Posten noch mitmacht. Ablehnen zählt mit der Wahrscheinlichkeit einer echten Drohung seine beste Option ohne den Pokernden |
| abgelehnt | der Verhandler sagt, Juniorpartner ohne das Verlangte oder nach Hause. Der Pokernde gibt nach oder geht, der Computer gibt nach, wenn seine echte Summe mindestens seine Ja-Grenze erreicht. Geht er, ist der Versuch vorbei |
| Runden | Pokern verbraucht eine der höchstens 2 Runden Gegenangebote je Versuch |
| Groll | gibt der Verhandler nach, +15 von ihm gegen den Pokernden. Dazu +15 vom Verlierer gegen den Verhandler, das ist, wer das Verlangte sonst bekommen hätte, kommunal der Politiker der Partei mit Anspruch. Beides mit den Faktoren von Typ und Anteil wie beim Übergangen (S). Nicht beim Spieler gegen Spieler |
| Spieler | als Pokernder wählt er beim Gegenangebot frei, was er verlangt, und nach einem Nein, ob er nachgibt. Als Verhandler sieht er das Gegenangebot mit dem Hinweis pokert und der Farbe ohne verdeckten Wert und wählt nachgeben, ablehnen oder eine andere Option |

Getestet am Verhandlungstest 2015 (Verhandlungstest Pokern v3). Die Regierung bleibt gleich, Bennett holt in gut der Hälfte der Läufe ein Ressort mehr, wie 2015 die Justiz in letzter Minute. Der Groll der eigenen Leute ändert an der Bildung nichts, weil das Amt des Ministerpräsidenten jede Ressortfrage überwiegt, er kommt danach. Hält der Likud nur ein Ressort, hätten Regev 60, Sa'ar und Erdan je 45 Groll gegen Netanyahu. Kommunal ist das Ergebnis offen und hängt am Gegenüber, in Haifa bekommt der Likud den Vize in 44 % der Läufe, in Petach Tikwa nie (Schritt 10 Startkoalitionen v3).

Wissen und Zufall

Wüssten alle alles, stünde vor jeder Verhandlung fest, welche Koalition zustande kommt. Deshalb hat jeder Partner einen verdeckten Wert, den weder der Spieler noch der Computer kennt. Er steht für alles, was nicht in den Daten steht, etwa die Stimmung in der Fraktion, Absprachen im Hintergrund oder den Preis, den sich ein Chef im Stillen gesetzt hat. Vorbild ist 2015, als Lieberman zwei Tage vor Ablauf der Frist absagte und Netanyahu nur noch 61 Sitze blieben.

| Punkt | Regel |
| --- | --- |
| verdeckter Wert | zwei Würfe von −5 bis +5, zusammen −10 bis +10, Werte nahe 0 kommen am häufigsten (S). Im Robustheitstest passten fast alle Prüffälle mit ±10 besser als mit ±20 (Bericht v19), gegengeprüft wird im Verlaufstest. Er kommt zur Summe dazu und ersetzt den alten Zufall von ±5 |
| gilt für | einen Partner gegenüber einem Verhandler, für die ganze Regierungsbildung. Ein anderer Verhandler oder ein neuer Chef des Partners würfelt neu. In der Nachverhandlung bleibt er und wird nach 6 Monaten neu gewürfelt (S) |
| was man vorher sieht | die Farbe aus der Summe ohne verdeckten Wert. Grün ab +10 (sicher ja), hellgrün von 0 bis +10, gelb von −15 bis 0, rot darunter oder bei roter Linie. Dazu die Erfolgschance der ganzen Koalition in Worten |
| nach der ersten Antwort | der verdeckte Wert ist aufgedeckt, die Farbe dieses Partners zeigt ab jetzt die echte Summe. Beim Pokern bleibt er verdeckt, bis der Verhandler nachgegeben oder abgelehnt hat |
| Computer | weiß genauso viel wie der Spieler, nicht mehr |

| Summe ohne verdeckten Wert | ja | Gegenangebot | nein |
| --- | --- | --- | --- |
| +10 | 100 % | 0 % | 0 % |
| +5 | 87 % | 13 % | 0 % |
| 0 | 50 % | 50 % | 0 % |
| −10 | 0 % | 87 % | 13 % |
| −20 | 0 % | 13 % | 87 % |

Ein Gegenangebot ist noch kein Scheitern. Gescheitert ist eine Koalition erst, wenn ein Partner nein sagt oder der Verhandler ein Gegenangebot nicht bezahlen kann, ohne selbst unter 0 zu fallen. Je schwerer die Verhandlung, desto größer also die Chance, dass es nichts wird.

| Wahl und neuer Versuch | Regel |
| --- | --- |
| welche Koalition der Verhandler versucht | unter den übrigen Optionen aus der Sondierung die mit dem höchsten Wert für ihn mal der Erfolgschance, also der Chance, dass keiner nein sagt. Der Spieler wählt selbst und sieht dieselbe Chance |
| neuer Versuch | gesperrt wird weder eine Kombination noch eine Partei. Weil der verdeckte Wert bleibt und schon aufgedeckt ist, gibt dieselbe Anfrage aber dieselbe Antwort. Wiederholen lohnt nur mit einem besseren Angebot oder wenn sich etwas geändert hat, etwa die Umfrage, ein Ereignis oder der letzte Versuch vor der Neuwahl |
| Computer | eine Kombination, die schon gescheitert ist, versucht er erst wieder, wenn sich die Summen ihrer Partner seither verbessert haben. So verhandelt er nicht dreimal mit denselben Parteien, sondern weicht aus oder kommt zurück, wenn sich die Lage gedreht hat |

Minderheitsregierung

| Punkt | Regel |
| --- | --- |
| Tolerierer | rechnet mit derselben Summe, aber mit halbem Regierungswillen, halbem Ärger der Wähler und halben Kosten für das Koalitionsgesetz. Wunschressorts, Gewicht und Bedingungen zählen nicht, er bekommt ja kein Ressort. Programm je Ressort, Beziehungswert, Groll und Kerninteresse zählen voll. Ab 0 stimmt er bei der Vertrauensabstimmung mit Ja, von −15 bis 0 enthält er sich, darunter stimmt er mit Nein. Der Spieler entscheidet als Tolerierer selbst |
| Regierung steht | wenn sie mehr Ja- als Nein-Stimmen hat (Bennett 2021 mit 60 zu 59). Mit Nein stimmen alle Parteien außerhalb, die nicht tolerieren |
| Computer | bildet sie nur, wenn er keine übrige Mehrheitsoption hat, bei der Regierungsbildung wie in der Nachverhandlung. Vorbild ist Rabin ab 1993, nachdem Shas gegangen war, gestützt von Hadash und Mada |
| danach | der Tolerierer stimmt frei ab, bindend bleibt nur ein Koalitionsgesetz, das er bekommen hat. Weil es bei der Regierungsbildung nur eins gibt, bekommt bei mehreren Tolerierern höchstens einer eins. Kommunal gibt es keine Tolerierung (siehe Kommunale Koalitionen) |
| Partner und Tolerierer | ein Partner rechnet Tolerierer beim Ärger der Wähler und beim Beziehungswert halb mit (S). Daraus ergeben sich je Paar drei Stufen, mit einer Partei koalieren, sich von ihr tolerieren lassen oder nichts mit ihr zu tun haben. Koalieren heißt, die Partei markiert mit ihr als Partner ja, tolerieren lassen heißt, nur mit ihr als Tolerierer. Ob eine Partei selbst toleriert, entscheidet ihre Summe als Tolerierer. Die Stufen zeigt die Sondierung je Paar an. Vorbild ist Lieberman, der 2021 mit Ra'am koalierte und 2026 schon die Stützung von außen durch Ra'am oder die Gemeinsame Liste ablehnte |

Dasselbe System an anderer Stelle

| Fall | Was anders ist |
| --- | --- |
| Nachverhandlung | der Ministerpräsident verhandelt für die ganze Koalition, wenn sie ihre Mehrheit verloren hat (siehe Nachverhandlung) |
| Alternativregierung | Kandidat ist der Oppositionsführer. Möglich, sobald die Regierung keine Mehrheit mehr hat oder ein Partner im Ultimatum steht, der Spieler bekommt dafür einen Knopf. Gebraucht werden 61 Ja für eine neue Regierung. Scheitert der Versuch, ist der nächste erst nach 6 Monaten möglich |
| kommunal | der Bürgermeister verhandelt, angeboten werden nur Vize-Posten, in Restregionen der Vorsitz des Regionalrats. Kein Koalitionsgesetz, keine Rotation (siehe Kommunale Koalitionen) |

Ablauf eines Versuchs beim Computer

1. Die übrigen Optionen aus der Sondierung nehmen, bei denen der Verhandler Kopf ist. Kombinationen mit einer roten Linie fallen weg, ebenso eine schon gescheiterte, solange sich die Summen ihrer Partner nicht verbessert haben. Höchstens ein Partner darf überzählig sein.
2. Je Partner ein Standardangebot bauen. Gewicht nach Sitzanteil und seine Bedingungen namentlich. Wunschressorts kommen erst über Gegenangebote oder die Wahl in Block 2, und sein eigenes wichtigstes Ressort gibt der Verhandler nie ab, auch nicht im Gegenangebot. Das Koalitionsgesetz bekommt der Partner, bei dem es die Summe am meisten hebt, wenn es den Verhandler weniger als 20 kostet.
3. Für jeden Partner die Summe ausrechnen.
4. Dieselbe Rechnung aus Sicht des Verhandlers. Seine Kosten sind das Gewicht, das er abgibt, und ein Koalitionsgesetz gegen seine Position, dazu kommt Programm je Ressort.
5. Die beste Kombination wählen. Jeder Partner liegt dort mindestens bei −15, mit dem aufgedeckten Wert, wo es ihn schon gibt. Gewählt wird nach dem Wert für den Verhandler mal der Erfolgschance (siehe Wissen und Zufall).
6. Gegenangebote einarbeiten, höchstens 2 Runden, solange der Verhandler nicht unter 0 fällt.
7. Sagen alle ja, folgt die Vertrauensabstimmung, und der Koalitionsvertrag wird gespeichert. Sonst kommt in 2 Wochen der nächste Versuch.

Der Koalitionsvertrag hält fest, wer Partner und wer Tolerierer ist, das versprochene Gewicht und die versprochenen Ressorts je Partei, das Koalitionsgesetz mit Frist, die Rotation mit Datum und das Datum der Regierungsbildung.

Prüffall ist die Regierungsbildung 2015. Herauskommen muss eine Koalition aus Likud, Kulanu, Jüdischem Heim, Shas und UTJ mit 61 Sitzen. In der Sondierung empfehlen Likud, Kulanu, Jüdisches Heim, Shas, UTJ und Yisrael Beiteinu Netanyahu, zusammen 67 Sitze wie 2015, Awoda, Hatnua und Meretz Herzog mit 29, Yesh Atid und die Parteien der Gemeinsamen Liste niemanden. Yisrael Beiteinu fällt erst im Versuch heraus, über Liebermans Groll, den Beziehungswert und das Koalitionsgesetz zum Wehrdienst für UTJ, die Zionistische Union über Lager und Beziehungswert. Kulanu bekommt Finanzen, das Jüdische Heim holt sich die Justiz im letzten Versuch per Gegenangebot, nachdem Lieberman abgesprungen ist. Wegen des verdeckten Werts läuft der Verhandlungstest 1000 Mal. Diese Koalition muss in der Mehrheit der Läufe herauskommen, aber nicht in allen.

Nachverhandlung

Hat die Koalition zu wenig Sitze, verhandelt sie als Ganzes mit Parteien außerhalb, nach denselben Regeln wie bei der Regierungsbildung. Das ist der einzige Weg, das Kabinett umzubilden, Minister entlassen gibt es nicht.

| Punkt | Regel |
| --- | --- |
| Auslöser | die Koalition hat keine Mehrheit mehr, weil eine Partei geht oder Abgeordnete ihre Fraktion verlassen. Solange sie 61 hat, wird nicht nachverhandelt. Ob eine Partei geht, entscheidet sie unabhängig davon. Lieberman 2016 kommt so nicht heraus, das ist ein anderer, aber möglicher Verlauf |
| freie Ressorts | bleiben leer, bis nachverhandelt ist, und so lange kommen aus ihnen keine neuen Gesetze. In der Nachverhandlung sind sie die erste Verhandlungsmasse. Findet sich in 3 Versuchen (S) niemand oder hat die Koalition noch eine Mehrheit, übernimmt sie die größte Partei der Koalition, nicht unbedingt die des Ministerpräsidenten |
| wer verhandelt | der Ministerpräsident für die ganze Koalition. Der Spieler bekommt dafür einen Knopf, solange die Mehrheit fehlt |
| Optionen | die Koalition plus so wenige Parteien wie nötig, meist eine, höchstens eine überzählig, auch mit Tolerierern. Der Computer wählt wie beim Versuch nach seinem Wert mal der Erfolgschance |
| alte Partner | stimmen nicht ab, rechnen ihre Summe aber neu, mit dem neuen Partner und der neuen Verteilung. Eine Option, bei der ein alter Partner unter −15 fiele, versucht der Computer nicht, sonst verlöre er einen Partner, um einen zu gewinnen |
| Angebot | Ressorts und ein neues Koalitionsgesetz, keine Rotation |
| wer abgibt | zuerst die freien Ressorts, auch wenn die größte Partei sie schon übernommen hat, dann die Partei des Ministerpräsidenten, weil er umbildet und die Abmachungen mit den Partnern nicht brechen will. Hat sie außer seinem Amt keins, gibt der Partner mit den meisten Ressorts je Sitz ab, und für ihn zählt das wie eine gebrochene Zusage. Das Amt eines Parteichefs wird nie abgegeben |
| Schutz | sein wichtigstes Ressort gibt der Ministerpräsident auch hier nicht ab, außer ein harter Chef wird damit einen Rivalen los, der es hält (Rivale siehe Personal, Anwerben und Austritt). So gab Netanyahu 2016 die Verteidigung an Lieberman, und Ya'alon ging |
| Minister | innerhalb der Partei verliert ein Amt, wer nach dem Führungsstil des Chefs am wenigsten kostet, ausgleichend der mit dem niedrigsten Rang, Gefolgsleute zuerst einer aus einer fremden Gruppe, hart zuerst ein Rivale. Wer sein Amt verliert, obwohl er nach Rang noch Anspruch hätte, ist übergangen |
| verdeckter Wert | bleibt aus der Regierungsbildung und wird nach 6 Monaten neu gewürfelt (S), mit einem neuen Chef sofort. Wer gerade abgesagt hat, sagt zwei Wochen später nicht plötzlich zu |
| Takt | ein Versuch alle 2 Wochen. Eine gescheiterte Option versucht der Computer erst wieder, wenn sich die Summen ihrer Partner verbessert haben oder der verdeckte Wert neu ist |
| Bestätigung | neue Minister bestätigt die Knesset mit mehr Ja als Nein, wie bei der Vertrauensabstimmung |
| Scheitern | die Koalition regiert als Minderheit weiter und versucht es weiter, bis Auflösungsgesetz, jährliche Bestätigung oder Misstrauensvotum sie beenden, wie 2022 bei Bennett und Lapid |
| Bildschirme | wie bei der Regierungsbildung. Als Ministerpräsident sieht der Spieler die Optionen mit Farben und Erfolgschance, als Partei außerhalb das Angebot, als alter Partner die Vorschau seiner neuen Summe |

Zwischen 2015 und 2019 hat keine Koalition ihre Mehrheit verloren, Prüffall ist deshalb ein gebauter Fall mit den Daten von 2015. Geht das Jüdische Heim, hat die Koalition 53 Sitze. Geprüft wird, mit wem Netanyahu nachverhandelt, wer die freien Ressorts bekommt und ob er als Minderheit weiterregiert. Vorbild ist November 2018, als Bennett mit dem Austritt drohte. Im Test kommt die Zionistische Union in allen Läufen dazu, mit Verteidigung, weil Ya'alon sie hält und als Rivale den Schutz aufhebt. Hält kein Rivale die Verteidigung, regiert Netanyahu in vier von fünf Läufen mit 53 als Minderheit weiter, und der Likud übernimmt Justiz und Bau. Yesh Atid und die Optionen mit Tolerierern scheitern meist an Shas und UTJ, die unter −15 fielen.

Kommunale Koalitionen

Stadtregierungen haben keine politische Wirkung (siehe Kommunalwahlen und Regionen). Verhandelt wird deshalb nur um Posten, alles, was an Gesetzen hängt, fällt weg.

| Punkt | Regel |
| --- | --- |
| Kopf | in Großstädten der gewählte Bürgermeister, auch wenn seine Partei im Rat wenige oder keine Sitze hat. In Restregionen die stärkste Partei, danach die zweitstärkste |
| Mehrheit | die Mehrheit der Ratsmitglieder, weil der Rat die Vize-Bürgermeister auf Vorschlag des Bürgermeisters mit dieser Mehrheit bestätigt. Eine Tolerierung gibt es deshalb nicht, eine Enthaltung hilft dort nicht. Hat die Partei des Kopfs allein die Mehrheit, wird wie überall nicht verhandelt, sie bekommt alle Posten |
| Sondierung | wie bei der Knesset, nur ohne Empfehlungen, weil es keinen Präsidenten gibt |
| Vize-Posten | der eine Posten trägt das ganze Gesamtgewicht von 20. Anspruch hat nur der größte Partner, er erwartet seinen Sitzanteil an der Koalition mal 20, die übrigen erwarten nichts. Wer den Posten bekommt, hat +5 je Punkt über seiner Erwartung. Ein kleiner Partner mit gutem Hebel kann trotzdem um ihn pokern (siehe Pokern). Namen haben sie nicht, Wunschressorts und Bedingungen gibt es also nicht. Was der Bürgermeister nicht vergibt, behält seine Partei, wenn sie im Rat sitzt |
| Restregion | dort gibt es nur den Vorsitz des Regionalrats. Er zählt wie das Amt des Ministerpräsidenten und geht an den Kopf, der eine Mehrheit findet. Partner bekommen dort keine Posten. Die zweitstärkste Partei geht deshalb nicht als Partner zur stärksten, solange sie selbst eine markierte Mehrheit hat, weil sie sonst ihre eigene Chance auf den Vorsitz verschenkt. Für eine große Koalition braucht es einen Grund |
| was wegfällt | Koalitionsgesetz, Rotation, Programm je Ressort und Kerninteresse, weil es keine Gesetze gibt, dazu die Umfrage beim Regierungswillen und der Groll aus der nationalen Politik. Der Groll aus kommunalem Pokern zählt |
| was bleibt | Regierungswille, Lager, der Beziehungswert der Parteien und der Ärger der Wähler, dieser halb (S). Parteien wollen auch kommunal regieren, wenn sie einen Weg sehen. Weil es dort keine Gesetze gibt und Regieren nur simuliert ist, zählt der Regierungswille mal 1,5 (S). Bei 1 setzte der größte Partner seinen Anspruch fast immer durch, ab 2 gab ein pragmatischer ihn fast immer auf, 1,5 liegt dazwischen (Schritt 10 Startkoalitionen v2). Dazu zählt der Groll aus dem Pokern (siehe Groll gegen Personen). Das Echo kann trotzdem national sein, wie 2018 beim Vize-Bürgermeister von Hadash in Haifa |
| wer entscheidet | bei Computerparteien rechnet ihr Chef mit seinen Daten wie national, der Spieler entscheidet selbst, wo er beteiligt ist (siehe Kommunalwahlen und Regionen) |
| Versuche | Bürgermeister drei, in Restregionen die stärkste Partei drei, die zweitstärkste zwei |
| ohne Mehrheit | der Bürgermeister regiert allein bis zur nächsten Wahl, ohne Vize-Posten. In Restregionen geht der Vorsitz an die stärkste Partei |
| danach | Ratskoalitionen halten bis zur nächsten Kommunalwahl. Eine Nachverhandlung gibt es kommunal nicht, weil es keine Zufriedenheit mit der Stadtregierung gibt |

Prüffall waren die Ratskoalitionen nach den Kommunalwahlen 2013 mit den Startsitzen aus Schritt 10, 200 Läufe je Rat (Schritt 10 Startkoalitionen v1 bis v3). Mit der alten Erwartung aller Partner fand Haifa in 97 % der Läufe keine Mehrheit, mit dem Anspruch nur des größten Partners bildet jede Stadt eine Koalition. Die Ergebnisse stehen unter Landesaufbau.

### Verteilung der übrigen Ressorts (Entwurf für Schritt 6, Block 2)

Im Original bekommt die stärkste Partei das Amt des Regierungschefs, danach geht der Code die Ministerien in fester Reihenfolge durch, und jede Partei bekommt per Zufall eins, bis sie etwa ein Amt je 9 % Sitzanteil hat. Im Mod bleibt der Proporz, der Zufall fällt weg. Die Parteien wählen nacheinander, so bekommen sie die freien Ressorts, die sie wollen, und die großen setzen sich zuerst durch.

| Punkt | Regel |
| --- | --- |
| Anzahl | die Zahl der Ressorts je Partner kommt aus dem Koalitionsvertrag (Block 1). Den Rest bekommt die Partei des Verhandlers |
| Reihenfolge | wie bei der Sitzverteilung. Sitze geteilt durch die Zahl der schon erhaltenen Ämter plus 1, die Partei mit der höchsten Zahl wählt als Nächste. Das Amt des Ministerpräsidenten und die in Block 1 versprochenen Ressorts zählen schon als erhalten. Wer seine Zahl erreicht hat, wählt nicht mehr |
| was gewählt wird | das beste freie Ressort nach der eigenen Rangfolge (siehe Wunschressorts). Karrieristen und Egoisten nehmen zuerst Verteidigung, Finanzen und Außen, wenn sie in Reichweite sind (Erwartung ab 3) |
| Bedingung | ein Ressort, das ein Partner als Bedingung hat, geht nur an ihn oder eine Klientelpartei mit demselben Zielmilieu und wird sonst übersprungen (siehe Stärke eines Wunsches) |
| Gleichstand | die größere Partei wählt zuerst |
| Vorschau | weil nichts zufällig ist, rechnen die Partner in Block 1 schon mit, was sie hier bekommen. Der Spieler sieht die Verteilung als Vorschau im Verhandlungsfenster |
| kommunal | Vize-Posten haben keine Namen, die Zahl aus Block 1 reicht |
| Minister | wer in der Partei welches Ressort bekommt, entscheidet der Chef nach seinem Führungsstil (siehe Personal, Anwerben und Austritt) |

Vorbild ist Nordirland, das seine Ministerien seit 1998 auf dieselbe Weise verteilt. Prüffall ist wieder 2015. Mit 2 Ressorts für Kulanu, je 2 für Jüdisches Heim und Shas, einem für UTJ und dem Rest für den Likud wählt der Likud Verteidigung, Außen und Inneres, Kulanu danach Bau und Shas Wirtschaft und Soziales.

### Verhandlungen zwischen Parteien (Entwurf für Schritt 6, Block 3)

Bündnisse zwischen Parteien antworten auf verschiedene Probleme, eine Leiter sind sie nicht. Jede Form hat ihren eigenen Auslöser, und nur wo er greift, wird verhandelt. Mit wem und zu welchen Bedingungen, entscheidet dann eine Summe aus den Teilen von Block 1. Allein antreten zählt 0.

| Form | Auslöser | was die Partei will | Vorbild |
| --- | --- | --- | --- |
| gemeinsame Liste ohne Fraktion | Hürde | zusammen reinkommen und danach eigenständig bleiben | Religiöser Zionismus 2022, nach der Wahl drei Fraktionen |
| gemeinsame Liste mit Fraktion | Hürde oder Nähe | zusätzlich die Kraft bündeln, als eine Fraktion mit einem Gewicht in den Verhandlungen. In Koalitionsfragen entscheidet das strengste Mitglied (siehe Sondierung). Die Fraktion verhandelt als eine Partei, ihre Bedingung setzt die größte Partei. Nach jeder Wahl bildet jede Liste eine Fraktion. Gibt es schon eine Fraktion mit denselben Parteien, bleibt sie, sonst entsteht eine neue mit der größten Partei als Chef. Kandidaten für die Regierungsbildung sind die beiden größten Fraktionen (Entscheidung vom 2. Dezember 2026). Bedingungen der kleineren Mitglieder zählen nur als normaler Wunsch, die strengste Grenze beim Mitgehen bleibt (Entscheidung vom 1. Dezember 2026). Über Gesetze stimmt die Fraktion gemeinsam nach der Mehrheit ihrer Sitze ab, eine unzufriedene Partei stimmt bei einzelnen Gesetzen dagegen wie ein unzufriedener Koalitionspartner | wegen der Hürde die Vereinte Liste 2015, wegen der Nähe die Zionistische Union 2015, Blau-Weiß 2019 und B'Yachad 2026, die auch die größte Liste werden wollten |
| Verzicht gegen Zusage | Hürde, aber ohne passenden Partner für eine Liste, oder die Partei will eigenständig bleiben | Einfluss, den sie sonst nicht hätte. Ihre Wähler gehen zum Partner, dafür bekommt sie ein Gesetz oder einen Ministerposten (siehe Antreten oder verzichten) | Zehut 2019 |
| Anschluss | Bedeutungsverlust einer Partei | ihren Einfluss als Teil einer größeren Partei behalten. Name, Typ und Chef der größeren bleiben | Kulanu im Likud 2019 |
| Fusion | Bedeutungsverlust beider | ihren Einfluss gemeinsam als neue Partei behalten | Awoda und Meretz zu den Demokraten 2024 |
| Stimmteilungsabkommen | beide schaffen die Hürde sicher | nur die Restsitze, mit eigener Regel (siehe unten) | Likud mit dem Jüdischen Heim 2015 |
| kommunal | wie national, je Bezirk | gemeinsame Liste mit oder ohne Fraktion wie national, dazu Unterstützung eines Bürgermeisterkandidaten. Die Fraktion gilt im Rat, die Regeln sind dieselben (strengstes Mitglied in Koalitionsfragen). Anschluss und Fusion gibt es nur national, kommunal folgt jede Partei ihrer nationalen Partei | Ra'am und Hadash, national gemeinsam, vor Ort Konkurrenten |

| Auslöser | Regel |
| --- | --- |
| Hürde | nach der letzten eigenen Umfrage fällt die Partei mit mehr als 20 % Chance unter 3,25 % (S), kommunal unter die Hürde des Rats |
| Nähe | ein Partner im eigenen Lager mit Beziehungswert ab 60 (S). Dann reicht der Mehrwert des Bündelns allein, eine Gefahr an der Hürde braucht es nicht. Ob er reicht, zeigt die Summe. Für Klientelparteien selbst gilt die Nähe nicht, sie bündeln keine Kraft und suchen eine Liste nur wegen der Hürde (siehe Parteitypen). Ein Partner kann ihnen trotzdem eine Liste anbieten, wenn bei ihm ein Auslöser greift. Über Nähe wird nur gesprochen, wenn auf jeder gemeinsamen Kernachse (beide Gewichte zusammen mindestens 5) höchstens 25 Punkte zwischen den Parteien liegen, bei Hürdennot reicht dasselbe Lager. Liegen zwei Parteien auf einer Achse, die für beide Kernachse ist, mehr als 50 auseinander, braucht die Liste ein Bindeglied, also eine dritte Partei mit höchstens 50 Abstand zu beiden, wie die Nationale Union. Jede Partei der Liste braucht einen eigenen Auslöser. Die Partei auf Platz 1 der Umfrage geht nie auf eine gemeinsame Liste, weil sie sonst ihre Macht ohne Not teilt (Entscheidungen vom 2. und 3. Dezember 2026) |
| Bedeutungsverlust | die Partei ist an der Hürde gescheitert oder hat in der Wahl oder in den Umfragen mindestens die Hälfte der Sitze verloren, die sie zwei Wahlen vorher hatte (S). Dazu muss sie an der Hürde zu scheitern drohen, mit einer Chance ab 10 % (S, etwa unter 4,3 %). Eine große Partei mit Bindung, Mitgliedern und Gebäuden gibt sich nach einem Einbruch nicht auf, die Vorbilder Kulanu 2019 und Awoda mit Meretz 2024 standen beide an der Hürde (Befund 115, 4. Dezember 2026) |

Anschluss oder Fusion. Verliert nur eine Partei an Bedeutung, sucht sie den Anschluss an eine größere, verlieren beide, fusionieren sie. Der Name wird nicht verhandelt. Beim Anschluss bleibt immer der der größeren Partei. Bei der Fusion bleibt er mit der Chance 1 minus Stärke der kleineren durch Stärke der größeren (S), bei 3 % und 0,5 % also zu 83 %, sonst bekommt die neue Partei einen Namen wie jede Neugründung. Bei der Fusion folgt ihr Typ der Tabelle unter Parteitypen, und den Chef wählen die Gruppen wie bei der Nachfolge unter den beiden mit dem höchsten Politikerwert. Beim Anschluss bekommt der Chef der kleineren Partei eine Zusage. Danach gibt es keine Trennung mehr, nur noch die Abspaltung. Klientelparteien gehen nur mit Klientelparteien desselben Milieus in Anschluss oder Fusion, Parteien mit einem Rat gar nicht, sie halten ihre Wähler über Rat und Milieu. Gemeinsame Listen bleiben ihnen offen (Entscheidung vom 4. Dezember 2026).

Was bei Anschluss und Fusion verhandelt wird. Angebot, Antwort und Gegenangebot laufen wie beim Ereignis Listen und in Block 1, mit dem verdeckten Wert je Paar. Das Gegenangebot verlangt mehr Plätze, den Chef, eine Zusage oder das Gesetz.

| Punkt | Anschluss | Fusion |
| --- | --- | --- |
| Plätze | sichere Plätze für die Gruppen der kleineren Partei bei der nächsten Wahl, als eigener Flügel (siehe Flügel und Listenaufstellung) | fester Schlüssel für die nächste Wahl, nach Stärke beim Abschluss wie die Regel Nach Stärke unter Listenschlüssel, mit der Umfrage beim Abschluss. Er zählt erst mit der Ausbaustufe, weil Plätze sonst namenlos sind |
| Chef | bleibt der der größeren Partei. Wäre der Chef der kleineren dort ein Rivale, entscheidet der Chef der größeren nach seinem Typ wie beim Anwerben, ob er ihn nimmt und ob er ihm als Loyalist die Spitze anbietet (siehe Chef und Rivalen beim Anwerben) | im Angebot vereinbart, sonst wählen die Gruppen wie bei der Nachfolge |
| Zusage | Ministeramt für den Chef der kleineren Partei, wie Kahlon 2019 mit Finanzen. Plätze bekommen ihre Gruppen als Flügel (Zeile Plätze), Knessetplätze bleiben namenlos | dasselbe für den, der nicht Chef wird |
| Gesetz | bei einem Gesetz gilt die Haltung der kleineren Partei, wie beim Koalitionsgesetz. Sonst gilt die Regel für Fusionen unter Haltung neuer Parteien | dasselbe für den kleineren Partner |

Summe eines Bündnisses

| Teil | aus Block 1 | Regel |
| --- | --- | --- |
| Sitze | neu | erwartete Sitze mit dem Bündnis minus allein, aus der letzten eigenen Umfrage mit Messfehler. Die Liste bekommt die Stimmen beider, abzüglich der Wähler, die den Partner nicht mögen, und zuzüglich der Wirkung auf den Verdruss (siehe Verdruss). Dazu kommen die Restsitze, die eine größere Liste nach Bader-Ofer leichter holt. Das ist der Mehrwert des Bündelns, auch ohne Gefahr an der Hürde. Je Sitz +5 (S), der drohende Verlust an der Hürde zählt doppelt, weil es dort um alles geht. Mal Stimmengewicht. Für die Partei eines Kandidaten für das Amt des Ministerpräsidenten zählt ein Sitz dazu, was er an ihrer Chance zu regieren ändert, mal dem Amt, +50 wie in Block 1, beim Egoisten dreifach. So hilft ein Bündnis dem Kandidaten auch über seinen Block, wie der Verzicht von Zehut dem Likud im August 2019 (Test Block 3) |
| Verlust an Wählern | Ärger der Wähler | wie dort gerechnet, auf einer gemeinsamen Liste doppelt, beim Abkommen nicht (S). Steckt in den Sitzen. Dazu kommt die Vorauswahl, weil die Wähler eine Liste als Ganzes sehen. Wer eine Partei auf ihr ausschließt, wählt die ganze Liste nicht (siehe Vom Wähler zur Partei) |
| Plätze | Gewicht über der Erwartung | Anteil an den sicheren Plätzen der Liste gegen den eigenen Anteil an ihren Stimmen, je Platz darüber +5, darunter −5, mal Ämtergewicht. Nach Stärke ist das 0, fester Schlüssel und gesicherte Plätze verschieben es (siehe Listenschlüssel) |
| Spitze | Amt des Ministerpräsidenten | wer die Spitze abgibt, verliert 20 mal seine Chance, allein über die Hürde zu kommen (S), beim Egoisten dreifach. Ein Chef, der allein sicher scheitert, gibt also nichts ab. Zwei Rotationen sind möglich, auch zusammen. Die Rotation im Amt des Ministerpräsidenten ist ein Versprechen für den Fall, dass die Liste die Regierung bildet. Sie zählt wie in Block 1, als Zweiter +20, mal der Chance zu regieren, und wer sie gibt, verliert dasselbe, beim Egoisten dreifach. Die Chance kommt aus Block und Empfehlung wie beim Beitritt (siehe Anwerben). So bekam Livni 2015 Platz 2 und die Rotation mit Herzog. Bei der Rotation an der Spitze der Liste wird der Partner zur Hälfte der Legislatur Chef der Liste und der Fraktion. Dem Zweiten ersetzt sie 40 % dessen, was er für das Abgeben der Spitze verliert, im selben Verhältnis wie in Block 1 (ganzes Amt +50, als Zweiter +20), und wer zuerst Chef ist, verliert dasselbe. Mit Fraktion zählt der Chef der Liste die erwarteten Sitze der Partner halb dazu (S). Eine größere Fraktion hat in den Verhandlungen mehr Gewicht, egal auf welchem Platz sie landet. Ist der Chef eine Klientelpartei, zählt das nicht |
| Inhalte | Programm je Ressort | Abstand zum Partner auf jeder Achse, Abstand 0 volles Plus, 25 nichts, ab 50 volles Minus (S), mal eigene Stufe, zusammen −20 bis +20. Ohne Fraktion halb, mit Fraktion voll, bei Anschluss und Fusion doppelt (S). Programmparteien zählen das Minus doppelt, Klientelparteien alles halb, mal Inhaltegewicht |
| Beziehungswert, Groll, Lager | gleich | Beziehungswert zum Partner im Plus durch 10, im Minus durch 5, Groll durch 4, ab 60 rote Linie, Partner im eigenen Lager +10, sonst −10 |
| Gruppen | Groll der Gruppen | jede eigene Gruppe aus einem Milieu, das die Milieus des Partners nicht mag, bekommt Groll gegen die eigene Partei, je Stufe der Abneigung +15 (S). Der Chef zieht den gewichteten Groll durch 4 ab, der Loyalist doppelt |
| Zusage | Koalitionsgesetz | beim Anschluss und beim Verzicht ein Ministeramt in einer Regierung des Partners +20 mal seiner Chance zu regieren, sichere Plätze für ihre Gruppen bei der nächsten Wahl +10 (S), beides mal Ämtergewicht des Typs, als Flügel, weil Knessetplätze namenlos bleiben. Beim Verzicht auch ein Gesetz, das der Partner einbringt, bei dem die Wähler aber die verzichtende Partei als Einbringer sehen, wie beim Koalitionsgesetz den, der es ausgehandelt hat. Ein Ministerposten zählt gegen den Ressortanteil des Partners. Wird sie gebrochen, merkt sich das das Gedächtnis |
| Gewichte | Was die Typen tun | Inhalte, Ämter und Stimmen wie in Block 1 |

Nähe macht eine Liste billiger, aber nicht lohnend. Gegen allein antreten zählen Inhalte, Beziehungswert und Lager deshalb nur als Kosten, ein Plus gibt es dort nicht, sonst ginge jedes nahe Paar zusammen. Unter den möglichen Partnern entscheidet dagegen die volle Summe, mit wem. So landet Tkuma beim Jüdischen Heim und nicht beim Likud (Test Block 3). Mit der alten Grenze von 50 kosteten nahe Partner gar nichts, Hatnua ging deshalb meist mit Meretz statt mit der Awoda, obwohl die Awoda zwischen beiden liegt. Mit 25 entsteht 2015 meist die Zionistische Union, Kulanu geht 2019 zum Likud und Awoda und Meretz fusionieren wie 2024 (Verhandlungstest Pokern Block 3 v2).

Ablauf beim Ereignis Listen

| Schritt | Regel |
| --- | --- |
| Angebote | bis zu 3 Runden. In Runde 1 ist eine Liste der letzten Wahl das erste Angebot an ihre Mitglieder, mit dem Listenschlüssel nach den neuen Umfragen. Jedes Mitglied prüft sie mit derselben Summe wie eine neue Liste, sagt es nein, geht es (Ta'al 2019 im Streit um die Plätze, Gabbay mit dem Ende der Zionistischen Union 2019, Ra'am 2021). Daneben macht in jeder Runde jede Liste gleichzeitig ihr bestes Angebot nach Wert mal Erfolgschance. Wer mehrere Angebote bekommt, lässt die Bieter gegeneinander bieten (Zeile Versteigerung). Angeboten wird nur, wo ein Auslöser greift, mit Plätzen nach Stärke. Wer nach den 3 Runden allein und klar unter der Hürde steht, löst sich auf (siehe Antreten oder verzichten) |
| Antwort | wie in Block 1, ja ab 0, Gegenangebot von −15 bis 0, sonst nein, mit einem verdeckten Wert je Paar (siehe Wissen und Zufall). Das Gegenangebot verlangt mehr Plätze, die Spitze, eine Rotation an der Spitze der Liste oder im Amt des Ministerpräsidenten, eine Liste ohne statt mit Fraktion oder eine Zusage. Der Spieler kann beide Rotationen auch schon ins Angebot nehmen |
| mehr als zwei | eine Liste wächst Partner für Partner. Jeder Neue verhandelt mit der ganzen Liste, und alle Mitglieder müssen ja sagen |
| Versteigerung | werben mehrere Listen in derselben Runde um denselben Partner und wollen nicht selbst zusammen auf eine Liste, wird aus den Angeboten eine Versteigerung. Der Partner verlangt von jedem mehr, mit denselben Punkten wie beim Gegenangebot, also Plätze, die Spitze, eine Rotation oder eine Zusage. Jeder bessert nach, bis er selbst bei 0 steht, wer nicht mehr mitgeht, scheidet aus. Der Partner nimmt das beste Angebot nach seiner Summe mit dem verdeckten Wert, der Gewinner gibt nur so viel, wie es braucht, um den Zweiten zu schlagen. So gewinnt, wem der Partner am meisten wert ist. Wollen die Bieter auch miteinander, wird daraus eine Liste zu dritt (Zeile mehr als zwei). Vorbild ist Livni 2014, um die Herzog und Lapid warben. Herzog gewann mit der Rotation und sechs Plätzen unter den ersten 25 (Test Block 3) |
| Spieler | sieht die Angebote an ihn mit Farben wie bei Koalitionen und kann selbst anbieten. Bei einer Versteigerung erfährt er, dass ein anderer mehr bietet, aber nicht was, und kann nachbessern |

Feste Stichtage haben nur das Ereignis Listen, also gemeinsame Listen, Verzicht und Auflösung, und das Ereignis Stimmteilungsabkommen. Anschluss und Fusion sind an keinen Stichtag gebunden. Der Computer prüft sie alle 4 Wochen, sobald ein Bedeutungsverlust vorliegt (S), und sie erscheinen als Nachricht. Ist der Spieler beteiligt, kommt das Angebot als Nachricht und öffnet das Verhandlungsfenster. Der Spieler kann selbst jederzeit jeder Partei Anschluss oder Fusion anbieten und braucht dafür keinen Auslöser. Er sieht sofort an der Farbe aus ihrer Summe ohne verdeckten Wert, ob sie reden will, bei Rot sagt sie gleich ab. Der Computer bietet nur an, wenn bei ihm ein Auslöser greift. Die angefragte Partei braucht keinen Auslöser, nur einen Vorteil.

Das Stimmteilungsabkommen bleibt bei seiner Regel. Es entsteht nur, wenn beide einander wollen, nach dem höchsten gegenseitigen Beziehungswert, mit höchstens einem Partner, und bei einer gemeinsamen Liste müssen alle Teile zustimmen (siehe Wie der Computer plant).

Trennung

| Fall | Regel |
| --- | --- |
| ohne Fraktion | gleich nach der Wahl, wie vereinbart |
| mit Fraktion | Austritt einer ganzen Partei ab Groll 60 ihres Chefs gegen den Chef des Partners, also wie bei der Koalitionssperre. Oder wenn ein Mitglied in eine Koalition will, die der Partner blockiert, und ihm diese Koalition mehr bringt als das Bündnis. Vorbild ist Gantz, der 2020 Blau-Weiß verließ, um mit Netanyahu zu regieren. Oder inhaltlich über die Zufriedenheit mit der Fraktion, mit denselben Stufen und Werten wie bei der Koalition, Stufe 4 ist hier der Austritt aus der Fraktion (siehe Koalitionszufriedenheit). Sie sinkt, wenn die Partei in der Fraktion überstimmt wird, Listenplätze, Rotation oder Zusagen gebrochen werden, ein Partner ein Kerninteresse ihrer Milieus verletzt oder ihre prinzipientreuen und kompromisslosen Wähler Zugeständnisse nicht mittragen. Die eigene Basis zählt doppelt, weil die Wähler eine Liste als Ganzes sehen. Getestet wird das im Verlaufstest |
| Folgen | das Gedächtnis senkt den Beziehungswert um 20 bei beiden (siehe Gedächtnis), die nächste gemeinsame Liste wird schwer. Eine Mindestzahl gibt es für Parteien einer Liste nicht. Bei der nächsten Wahl ist die alte Liste nur das erste Angebot (siehe Ablauf beim Ereignis Listen) |

Der Neuwahlanreiz aus Schritt 6 steht unter Koalitionszufriedenheit, Neuwahlen und Präsidentenwahl.

### Neue Daten pro Partei

| Feld | Beispiel |
| --- | --- |
| Stufe je Achse | Kern, Neben oder Rand (siehe Stufen der Achsen je Partei) |
| Haltung zu jedem Gesetz | dafür, neutral oder dagegen wie im Original, zum Start aus den Positionen abgeleitet |
| Wunschressorts, sortiert, mit Stärke | werden abgeleitet (siehe Wunschressorts), im Editor nur Ausnahmen |
| Lager | wird nicht eingetragen, sondern ergibt sich aus den Milieu-Verhältnissen (siehe Lager und Unvereinbarkeiten). Gilt auch für gemeinsame Listen, Stimmteilungsabkommen und Bürgermeisterunterstützung |
| Beziehungswert zu jeder anderen Partei | von minus 100 bis plus 100, automatisch aus Achsennähe, Lager und Gedächtnis (siehe Lager und Unvereinbarkeiten), im Editor nur Ausnahmen |
| Prioritäten | werden nicht eingetragen, sondern ausgerechnet (siehe Prioritäten der Parteien), im Editor nur Ausnahmen |

### Wunschressorts

Wunschressorts werden nicht eingetragen, sondern aus den Gesetzen der Ressorts abgeleitet.

| Punkt | Regel |
| --- | --- |
| Rangfolge | jedes Ressort bekommt einen Wert aus seinen Gesetzen. Ein Gesetz zählt nach der Stufe seiner Achse bei der Partei (Kern dreifach, Neben doppelt, Rand einfach, wie beim Beziehungswert) und danach, wie weit die Partei es verändern will (bei Beträgen höchstens 30 Punkte, S). Kerninteressen der Zielmilieus zählen extra, bei Klientelparteien doppelt. Die drei besten Ressorts sind die Wunschressorts. Ein Gesetz mit Zustimmung eines zweiten Ressorts zählt auch dort (siehe Zustimmung eines zweiten Ressorts) |
| Stärke 3 (Bedingung) | nur bei Klientelparteien und nur für ihre zwei wichtigsten Wunschressorts, wenn darin ein Kerninteresse ihrer Milieus liegt, bei Shas Wirtschaft und Soziales und Religionsangelegenheiten. Das Ressort darf nur an die Partei selbst oder eine Klientelpartei mit demselben Zielmilieu gehen, bei Shas also nur an UTJ. Verteidigung liegt bei Shas und UTJ erst auf Rang 3, so bleibt Lieberman 2016 möglich. Eine Bedingung hat auch eine Partei mit nur einer Kernachse, wenn ihr wichtigstes Wunschressort auf dieser Achse liegt, wer vor allem ein Thema hat, will dessen Ministerium. So besteht Kulanu von selbst auf Finanzen |
| Stärke 2 und 1 | sonst bekommt das beste Ressort 2, die beiden anderen 1 |
| Ministerpräsident | zählt für die Partei, die die Regierung bildet. Eine kleine Partei kann es über die Rotation verlangen (siehe Rotation) |
| Ausnahmen | im Editor, für Vorlieben, die sich nicht aus Gesetzen ergeben |

Prüfliste ist die echte Verteilung 2015.

| Partei | Ressorts 2015 | ergibt sich aus der Regel? |
| --- | --- | --- |
| Likud | Ministerpräsident, Verteidigung, Außen | ja, Kernachsen Sicherheit und Nation |
| Kulanu | Finanzen, Bau | ja, Kernachse Wirtschaft, Wohnungsbau und Mehrwertsteuer |
| Shas | Wirtschaft und Soziales, Religionsangelegenheiten, ab 2016 Inneres | ja, über Kindergeld, religiöse Einrichtungen und Zuweisungen an die Städte (Inneres) |
| Yisrael Beiteinu (2016) | Verteidigung, Inneres für die Einwanderung | ja, Kernachse Sicherheit und Eingliederung |
| Jüdisches Heim | Bildung, Justiz | teilweise. Justiz folgt aus der Richterwahl, Bildung nicht. Die Regel will Verteidigung, die hält aber der Likud. Bildung ist eine Ausnahme im Editor |
| UTJ | Gesundheit | nein. Litzman wollte Gesundheit wegen der Krankenhäuser und der Versorgung der Gemeinden, das steht in keinem Kerninteresse. Ausnahme im Editor |

### Stärke eines Wunsches

| Stärke | Bedeutung | Beispiel |
| --- | --- | --- |
| 1 | nette Zugabe | kleiner Bonus |
| 2 | starker Wunsch | Democrats und Arbeitsministerium, großer Bonus, aber kein Abbruchgrund |
| 3 | Bedingung | UTJ und Religion, ohne das Ressort bei sich oder bei Shas keine Koalition |

Ob ein Wunsch Bedingung oder nur großer Bonus ist, hängt von der Partei ab.

### Reaktion je nachdem, wer das Ressort bekommt

Wie ein Partner reagiert, je nachdem, wer ein Ressort bekommt, rechnet die Summe in Block 1 mit Zahlen, also Wunschressort, Gewicht über der Erwartung und Beziehungswert. Eine Bedingung kann nicht an einen anderen gehen, Block 2 überspringt sie.

### Vertrauen und Folgen

Ein eigenes Vertrauen gibt es nicht. Was Parteien einander antun, halten Beziehungswert und Gedächtnis mit Zahlen und Abklingen fest (siehe Gedächtnis und Startwerte der Beziehungen), rote Linien entstehen ab Groll 60. Das gilt für alle Parteien untereinander, nicht nur gegenüber dem Spieler. Umbildungen laufen über die Nachverhandlung, eine Abspaltung beginnt mit leerem Gedächtnis.

Computerkoalitionen verteilen Ressorts ebenfalls nach Wünschen, Koalitionen mit zwei gleichen Bedingungen kommen kaum zustande.

### Lager und Unvereinbarkeiten

Feste Blöcke aus Parteien gibt es nicht. Grundlage sind die Verhältnisse zwischen den 8 Milieus, also wie nah oder fern sich die Gruppen als Gemeinschaften stehen, unabhängig von einzelnen Sachfragen (soziale Identität). Daraus ergeben sich die Lager, die erlaubten Zielmilieus einer Partei, die Vorauswahl der Wähler und der Ärger über Koalitionen.

Verhältnisse 2015 (Entwurf) in fünf Stufen, +2 liebt sich, +1 mag sich, 0 neutral, −1 mag sich nicht, −2 hasst sich. Die Tabelle ist symmetrisch und misst nur Sympathie oder Abneigung zwischen den Gemeinschaften. Was schon über die Achsen läuft (z. B. Religion bei Ultraorthodoxen und Russischsprachigen), zählt hier nicht noch einmal, deshalb sind die Werte eher gemäßigt.

|  | Zentrum | Peripherie | Traditionelle | Nationalrel. | Ultraorth. | Russischspr. | Arab. Bürger | Drusen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Säkulares Zentrum |  | 0 | 0 | −1 | −1 | 0 | −1 | +1 |
| Säkulare Peripherie | 0 |  | +2 | 0 | −1 | 0 | −2 | +1 |
| Traditionelle | 0 | +2 |  | +1 | +1 | 0 | −2 | +1 |
| Nationalreligiöse | −1 | 0 | +1 |  | −1 | 0 | −2 | +1 |
| Ultraorthodoxe | −1 | −1 | +1 | −1 |  | −1 | −2 | 0 |
| Russischsprachige | 0 | 0 | 0 | 0 | −1 |  | −2 | +1 |
| Arabische Bürger | −1 | −2 | −2 | −2 | −2 | −2 |  | 0 |
| Drusen | +1 | +1 | +1 | +1 | 0 | +1 | 0 |  |

Nationalreligiöse und Ultraorthodoxe stehen bei −1. Religiös sind sie verbündet, beim Zionismus, beim Wehrdienst und beim Oberrabbinat aber Gegner. Deshalb gibt es keine gemeinsame Partei, und 2013 hielt das Jüdische Heim zusammen mit Yesh Atid die Ultraorthodoxen aus der Regierung heraus. Regieren können beide trotzdem zusammen, wenn die Achsen passen. Der Rechentest lief noch mit 0, ob −1 trägt, zeigt der Verlaufstest.

Der Grundwert gilt für die Milieus als Ganzes. Je nachdem, welche Anteile aufeinandertreffen, wird er angepasst. Radikale rücken dabei nicht nur von ihren Gegnern weg, sondern auch enger an ihre Verbündeten heran (z. B. Yachad und Otzma 2015 als gemeinsame Liste kleiner Parteien vom traditionellen und vom nationalreligiösen Rand).

| Welche Anteile treffen aufeinander | Wirkung auf den Grundwert |
| --- | --- |
| beide pragmatisch | eine Stufe freundlicher, höchstens +2 (aus −2 wird −1) |
| beide kompromisslos | Zuneigung und Abneigung je eine Stufe stärker (aus +1 wird +2, aus −1 wird −2) |
| ein Kompromissloser mit jemand anderem | nur die Abneigung wird schärfer |
| sonst | Grundwert |

Paare mit 0 haben eine Tendenz, damit es dort nicht vom Zufall abhängt. Sie ergibt sich daraus, wo die Radikalen beider Milieus auf ihren Kern- und Nebenachsen stehen.

| Paar mit 0 | Tendenz | Begründung |
| --- | --- | --- |
| Zentrum und Peripherie | negativ | radikale Linke gegen den radikalen Rand der Peripherie (Sicherheit, Nation, Elitenkritik) |
| Zentrum und Traditionelle | negativ | wie oben, dazu Gegensätze bei Religion |
| Zentrum und Russischsprachige | negativ | bei Religion verbündet, bei Nation und Sicherheit Gegner, und das wiegt bei den Russischsprachigen schwerer |
| Peripherie und Nationalreligiöse | positiv | beide harte Linie bei Nation und Sicherheit |
| Peripherie und Russischsprachige | positiv | wie oben |
| Traditionelle und Russischsprachige | neutral | bei Nation verbündet, bei Religion Gegner, beides wiegt ähnlich |
| Nationalreligiöse und Russischsprachige | negativ | bei Nation verbündet, aber Religion ist für die Russischsprachigen Kernachse, für die Nationalreligiösen Nebenachse und steht gegeneinander |
| Ultraorthodoxe und Drusen | neutral | kaum Berührungspunkte |
| Arabische Bürger und Drusen | negativ | die Radikalen der Drusen stehen am zionistischen Ende ihrer Spanne, die arabischen am antizionistischen |

| Welche Anteile treffen aufeinander | 0 mit Tendenz positiv | 0 neutral | 0 mit Tendenz negativ |
| --- | --- | --- | --- |
| beide pragmatisch | +1 | +1 | +1 |
| beide kompromisslos | +1 | 0 | −1 |
| sonst | 0 | 0 | 0 |

| Wofür | Regel |
| --- | --- |
| Wähler | Vorauswahl. Gemessen wird das Verhältnis zu den Milieus, aus denen die Wähler einer Partei kommen. Pragmatische schließen eine Partei aus, wenn sie das Milieu hassen (−2), Abneigung kostet sie je Stufe unter 0 einen Abzug. Prinzipientreue und Kompromisslose wählen nur im eigenen Lager, also Parteien mit einem Verhältnis von mindestens 0, das folgt ihrer Wechselregel. Eine Partei ist kein Anteil, deshalb gilt für Pragmatische und Prinzipientreue der Grundwert, bei Kompromisslosen wird die Abneigung schärfer (siehe Tabelle oben). Klientelparteien sind nur in ihren Zielmilieus wählbar. Alles andere folgt aus Achsen, Kerninteressen und Schmerzgrenzen, Ausnahmen bleiben über die Streuung möglich. So wählen Ultraorthodoxe keine arabische Liste und Araber weder Likud noch Shas, Meretz und die Zionistische Union bleiben für pragmatische Araber aber wählbar |
| Lager | für jede Partei gehören die Parteien zum eigenen Lager, deren Wähler im Schnitt ein Verhältnis von mindestens 0 zu den eigenen Wählern haben. Lager verschieben sich also mit den Wählern und gelten auch für neue Parteien |
| Zielmilieus und Neugründungen | +2 sehr wahrscheinlich gemeinsam in einer Partei, +1 wahrscheinlich, 0 möglich, −1 und −2 nie als gemeinsame Zielmilieus. Einzelne Wähler aus solchen Milieus kommen nur über die Streuung, z. B. die wenigen jüdischen Wähler einer arabischen Partei |
| Ärger über Koalitionen | jede Wählergruppe bewertet einen Partner sachlich (Abstand auf ihren Kern- und Nebenachsen und Kerninteressen) und nach Identität (Verhältnis zu den Milieus, aus denen seine Wähler kommen). Je Stufe Abneigung geht ein Anteil von 5 % des Milieus (S). Sachlich zählt ein Partner, der außerhalb der Spanne des Milieus liegt, auf dessen Kernachse bis zu einer Stufe und auf einer Nebenachse bis zu einer halben, voll ab 50 Punkten außerhalb der Spanne |
| Anzeige | Umfragen und Nachrichten zählen Lager nach den Empfehlungen an den Präsidenten („61 für das rechte Lager“). Das ist nur Anzeige, keine eigene Regel |

Wie stark sich jemand über einen Koalitionspartner ärgert, hängt nur am angepassten Wert. Wohin er bei Ärger geht, hängt am Anteil. So zählt der Unterschied zwischen den Anteilen nicht doppelt.

| angepasster Wert | Wirkung auf die Zufriedenheit |
| --- | --- |
| +2 | deutlich zufriedener |
| +1 | etwas zufriedener |
| 0 | keine |
| −1 | unzufrieden, sichtbare Ergebnisse können das ausgleichen |
| −2 | sehr wütend |

| Anteil | Wohin bei Ärger |
| --- | --- |
| Pragmatisch | bleibt meist und wechselt nur, wenn keine Ergebnisse kommen, zur passendsten Partei |
| Prinzipientreu | zur härteren Partei im eigenen Lager |
| Kompromisslos | zu einer radikalen Partei oder in eine Abspaltung, ein Teil geht in den Boykott |

- Der Ärger trifft die Wähler beider Partner.
- Unterstützung von außen (die Regierung dulden, ohne Ministerposten) kostet etwa die Hälfte.
- Computerparteien rechnen den erwarteten Ärger ihrer Wähler in die Verhandlung ein, der Spieler sieht ihn im Verhandlungsfenster als Vorschau.
- Vorbild für −2 ist 2021, als erstmals eine arabische Partei einer Regierung beitrat und Teile der Wähler der rechten Partner das als Verrat sahen.
- Die Verhältnisse ändern sich durch Ereignisse und Politik, dauerhaft aber nur über die Generationen (Tabelle unten).

Wie sich Verhältnisse ändern

| Regel | Inhalt (S) |
| --- | --- |
| Wert | Grundwert aus der Tabelle plus eine Verschiebung mit Kommastellen. Gerechnet wird mit dem gerundeten Wert, höchstens ±2, danach die Anpassung nach Anteilen wie bisher |
| Krieg mit Hamas oder Hisbollah, Aufstand in Judäa und Samaria | −1 zwischen allen jüdischen Milieus und den arabischen Bürgern, dazu zwischen Drusen und arabischen Bürgern. Das wirkt vor allem beim Säkularen Zentrum (−1 wird −2) und bei den Drusen (0 wird −1), die übrigen stehen schon bei −2 |
| Unruhen (Ereignis ab Innerer Spannung 70) | −1 zwischen den beteiligten Milieus, Vorbild Mai 2021 |
| Diskriminierung durch ein Gesetz | −1 zwischen dem getroffenen Milieu und den Zielmilieus der Parteien, die dafür stimmten, Vorbild Drusen und Nationalstaatsgesetz 2018 |
| gemeinsame Regierung | +0,2 je volles Jahr, in dem Parteien mit den beiden Milieus als Zielmilieus zusammen regieren. Kontakt baut Vorurteile ab (Pettigrew und Tropp 2006) |
| Abklingen | alle Verschiebungen, negative wie positive, halbieren sich in einem Jahr, bei Kompromisslosen in zwei. Dauerndes gemeinsames Regieren pendelt sich so bei etwa +0,3 bis +0,4 ein und kippt allein nie eine Stufe, es federt aber Schocks ab |
| dauerhaft | nur über die Generationen, wie bei der Ruhelage der Anteile. Der Grundwert folgt dem aktuellen Wert mit dem Anteil der Erstwähler, etwa 2 bis 3 % im Jahr. Nach Jahren voller Kriege rutscht er langsam ab, nach langer Ruhe erholt er sich langsam |
| warum so | Likud, Shas und UTJ regierten fast durchgehend zusammen, trotzdem wurde das Verhältnis zwischen Säkularen und Ultraorthodoxen nicht besser. Ein Plus, das bliebe, hätte Ultraorthodoxe und Peripherie nach 20 Jahren auf +1 gebracht |
| Prüfpunkt im Verlaufstest | Mai 2021, Unruhen und danach trotzdem Ra'am in der Regierung, mit dem Ärger bei den Wählern der rechten Partner |

Der Beziehungswert zwischen zwei Parteien ergibt sich aus Achsen, Lager und Gedächtnis. Abstände zählen dabei quadratisch, ein extremer Abstand auf einer wichtigen Achse wiegt also stärker als Nähe auf mehreren. Gewichtet wird mit den Stufen der Achsen beider Parteien (siehe Stufen der Achsen je Partei) und der aktuellen Wichtigkeit der Achse, und liegt der Abstand auf einer Kernachse über einer Grenze, fällt die Beziehung stark ab. So entsteht z. B. die Feindschaft zwischen einer streng säkularen russischsprachigen Partei und den Ultraorthodoxen, die bei Religion und Staat an entgegengesetzten Polen stehen. Weil die Wichtigkeit zählt, können solche Parteien trotzdem zusammen regieren, solange Themen wie Sicherheit vorne liegen, und brechen, sobald Religion und Staat zum Hauptthema wird. Vorbild sind die gemeinsamen Regierungen 2009 bis 2013 und 2016 bis 2018 und der Bruch 2019 am Streit um den Wehrdienst.

#### Gedächtnis und Startwerte der Beziehungen

Der Beziehungswert ist der Grundwert aus Achsen und Lager plus das Gedächtnis zwischen den beiden Parteien, begrenzt auf −100 bis +100. Der Grundwert wird laufend neu gerechnet, wenn sich Positionen oder Wähler verschieben, im Test als 100 minus 100 mal quadratischer Abstand, minus 30 bei einer Kernachse über der Grenze, plus 20 mal Lagerwert (S). Bei Klientelparteien zählen die Achsen aus ihrer Sicht nur zu 2/3 (S), weil sie Leistungen für ihre Gruppe tauschen und nicht um Ideologie kämpfen. Die Sperre gegen sie kommt deshalb meist von der anderen Seite, wie bei Lieberman gegen UTJ, ihre eigenen Grenzen ziehen die Kerninteressen. Die Siedlerpartei Tkuma ist deshalb Programmpartei, ihr Konflikt mit Ra'am ist ideologisch (siehe Verhandlungstest Bericht v28). Das Gedächtnis hält fest, was die Parteien miteinander erlebt haben, und zählt je Richtung. Was Personen einander antun, etwa Übergehen, Herausforderung oder eine Koalition mit einer verhassten Partei, bleibt beim Groll der Chefs und zählt hier nicht noch einmal.

| Ereignis | Gedächtnis | bei wem |
| --- | --- | --- |
| Gesetz eingebracht, das für die Partei schwarz ist | −20 (S), siehe Farben der Partner | bei ihr gegen die einbringende Partei |
| Zusage gebrochen, auch Rauswurf und gebrochene Rotation | −20 (S) | bei der betroffenen Partei gegen die, die gebrochen hat |
| Trennung einer gemeinsamen Liste | −20 (S) | bei beiden |
| ein volles Jahr gemeinsam in der Regierung | +5 (S) | bei allen Parteien der Regierung untereinander |
| gemeinsame Liste bei einer Wahl | +10 (S) | bei beiden |

Das Gedächtnis halbiert sich in 2 Jahren (S). Ein Bruch ist nach einer Wahlperiode also fast vergessen, viele gemeinsame Jahre pendeln sich bei etwa +17 ein. Das Plus für gemeinsame Jahre hält die −20 im Rahmen. Ohne es brächte schon Liebermans Wehrdienstgesetz UTJ 2019 über die rote Linie gegen Yisrael Beiteinu, mit den zwei Jahren gemeinsamer Regierung bleibt es knapp darunter (siehe Verhandlungstest Bericht v26).

| Fall | Grundwert | Gedächtnis |
| --- | --- | --- |
| Neugründung | aus den Achsen wie immer. Das Lager zählt bis zur ersten Wahl mit den Zielmilieus zu gleichen Teilen statt mit den Wählern, im Test höchstens 14 Punkte neben dem Wert mit echten Wählern | leer |
| Abspaltung | wie bei der Neugründung | leer, die Feindschaft trägt der Groll der Chefs (siehe Groll gegen Personen) |
| Fusion | neu aus der gemeinsamen Position und den Wählern beider | Mittel beider nach Sitzen |
| Anschluss | der der größeren Partei | das der größeren Partei |
| Start 2015 | aus den Startdaten | aus den Ereignissen davor, abgeklungen bis zum Start. Das sind der Rauswurf von Yesh Atid und Hatnua im Dezember 2014 (je −20 gegen den Likud und −20 vom Likud gegen beide, der Bruch gilt in beide Richtungen, Entscheidung vom 4. Dezember 2026), die Regierung 2013 bis 2014 (+5 zwischen Likud, Yisrael Beiteinu, Yesh Atid, Jüdischem Heim und Hatnua) und die Zionistische Union (+10 zwischen Awoda und Hatnua) |

Rote Linien sind kein eigenes System mit eigenen Daten. Sie werden aus Werten abgeleitet, die es schon gibt, im Editor gibt es nur Ausnahmen über den Beziehungswert.

| Art | Regel | Beispiel 2015 |
| --- | --- | --- |
| Partner | nie mit einer Partei, deren Beziehungswert unter einer Grenze liegt (Startwert −60) | Likud, Jüdisches Heim, Yisrael Beiteinu und Otzma nie mit Hadash, Balad und Ta'al, umgekehrt genauso. Awoda, Meretz und Yesh Atid nie mit Otzma |
| Kerninteresse | keine feste Sperre mehr, sondern ein Abzug (siehe Angebote und Antworten). Der Regierungswille hält dagegen, je nach Beziehungswert und Groll kippt es mal so und mal so | Shas und UTJ mit Yesh Atid −30, solange deren wichtigste Priorität der Wehrdienst für Ultraorthodoxe ist |

Ra'am fällt durch die Klientelregel heraus. Bei ihr zählen die Achsen in Verhandlungen nur halb, deshalb kann sie über die Lagergrenze gehen, wenn ihre Kerninteressen bedient werden, wie 2021. Ob für 2015 ungefähr diese Linien herauskommen, prüft der Verhandlungstest.

Angekündigte Linien als Verhandlungstaktik gibt es nicht. Ihre Wirkung entsteht über den Typ des Chefs, der bestimmt, wie teuer er sich macht, und über den Ärger der Wähler über Partner, der Gantz 2020 und Bennett 2021 getroffen hat.

### Rotation

Zwei Parteien können in den Verhandlungen vereinbaren, sich das Amt des Ministerpräsidenten zu teilen. In Koalitionsverhandlungen gibt es nur diese eine Form als Verhandlungspunkt, ein eigenes Gesetz dazu gibt es nicht. Bei gemeinsamen Listen kommt die Rotation an der Spitze der Liste dazu (siehe Verhandlungen zwischen Parteien).

| Punkt | Regel |
| --- | --- |
| Wechsel | immer zur Halbzeit nach 2 Jahren |
| Verhandlung | wer zuerst Ministerpräsident wird, ist Teil des Angebots und zählt wie ein starker Ressortwunsch |
| Verhandlungsmasse | alle Ämter sind Verhandlungsmasse, das Amt des Ministerpräsidenten über die Rotation |
| kleine Partei verlangt das Amt | über das Pokern (siehe Pokern), also wenn es ohne sie keine Mehrheit gibt und ihr Chef Karrierist, Egoist oder Strippenzieher ist. Vorbild ist Bennett, der 2021 mit 7 Sitzen zuerst Ministerpräsident wurde und mit beiden Seiten zugleich verhandelte |
| große Partei gibt den ersten Teil ab | nur unter Zwang, also wenn es ohne die kleine Partei keine Mehrheit gibt und sonst Opposition oder Neuwahl drohen |
| Egoist an der Spitze der großen Partei | bietet es erst in letzter Minute an, und sein Angebot zählt nur so viel, wie man ihm vertraut. Netanyahu bot Bennett 2021 einen Tag vor Ablauf seines Auftrags das erste Jahr an, nach dem geplatzten Wechsel mit Gantz 2020 glaubte ihm das aber keiner mehr (Gedächtnis) |
| Bruch | der Amtsinhaber kann den Wechsel nur verhindern, wenn die Regierung vorher über die Seite des Zweiten platzt, etwa weil der nach gebrochenen Zusagen austritt. Platzt sie über ihn selbst, wird der Zweite bis zur Wahl Ministerpräsident (Zeile Auflösung vor dem Wechsel). Beides kostet sehr viel Vertrauen beim Partner und bei dessen Lager |
| Koalitionszufriedenheit | je näher der Wechsel rückt, desto größer der Anreiz des Amtsinhabers, die Regierung platzen zu lassen, und desto misstrauischer der Partner |
| Wechsel-Ministerpräsident | der Zweite hat bis zum Wechsel statt eines Ressorts einen eigenen Posten, den es nur in einer Rotation gibt. Er darf Gesetze aus jedem Ressort einbringen wie der Ministerpräsident, braucht dafür aber auch dessen Zustimmung (siehe Zustimmung eines zweiten Ressorts). Die Nachverhandlung führt nur der Ministerpräsident, selbst auflösen kann der Wechsel-Ministerpräsident nur ohne dessen Veto (siehe Wege zur vorgezogenen Neuwahl). Die Ressorts seiner Partei kann der Ministerpräsident auch in einer Nachverhandlung nicht wegnehmen, wie im Gesetz von 2020. Der Posten zählt mit Gewicht 4 (siehe Gewicht der Ressorts), die Bekanntheit wächst wie beim Ministerpräsidenten bis 99. Beim Wechsel tauschen beide die Posten, wie Bennett und Lapid 2022 |
| Tod des Ersten | stirbt der Erste, wird der Zweite sofort Ministerpräsident, für den Rest der Legislatur |
| der Zweite fällt weg | stirbt er oder verlässt er seine Partei, bleibt der Anspruch bei seiner Partei. Ihr neuer Chef wird Zweiter, wenn der Erste zustimmt. Lehnt der Erste ab, gilt die Rotation als gebrochen, mit den Folgen für Gedächtnis und Zufriedenheit. Der Computer rechnet das mit seiner Summe aus |
| Spaltung | spaltet sich die Partei des Zweiten und bleiben beide Teile in der Regierung, geht der Anspruch an den größeren Teil, bei gleicher Größe an den Teil des Zweiten. Verlässt ein Teil die Regierung, geht er an den Teil, der bleibt. Ist der Zweite nicht in diesem Teil, gilt die Zeile davor. Verliert die Koalition dadurch die Mehrheit, folgt die Nachverhandlung, die Rotation bleibt dort unverändert |
| Auflösung vor dem Wechsel | löst sich die Knesset vor dem Wechsel auf, wird der Zweite Ministerpräsident bis zur Wahl, wie Lapid 2022. Das gilt nicht, wenn die Auflösung von seiner eigenen Seite kommt, also seine Partei die Auflösung einbringt, er sie als Wechsel-Ministerpräsident selbst auslöst oder seine Partei bei der jährlichen Bestätigung mit nein stimmt. Für eine Auflösung zu stimmen, die andere eingebracht haben, zählt nicht, so stimmte 2022 auch Yesh Atid zu |

## Koalitionszufriedenheit, Neuwahlen und Präsidentenwahl

Jede Regierungspartei hat einen Zufriedenheitswert mit der Koalition. Sinkt er, kritisiert sie öffentlich, blockiert und verlässt am Ende die Regierung. Genauso hat jede Partei einer gemeinsamen Fraktion einen Zufriedenheitswert mit der Fraktion, dort endet Stufe 4 mit dem Austritt aus der Fraktion (siehe Trennung unter Verhandlungen zwischen Parteien).

### Was die Zufriedenheit bewegt

| Einfluss | Wirkung (S) |
| --- | --- |
| eigenes Gesetz geht durch | +5, beim Strippenzieher +10 |
| eigenes Gesetz scheitert an einem Partner | −10 |
| Zustimmung in Orange, bei der Abstimmung oder beim Veto | minus den Wert des Gesetzes für sie, also −5 bis −20 (siehe Farben der Partner) |
| überstimmt in Rot, das Gesetz geht ohne sie durch | minus den Wert des Gesetzes für sie |
| Zusage gebrochen, Bedingung fällt weg oder Koalitionsgesetz nicht bis zur Frist | −30 |
| ein Partner verletzt ein Kerninteresse ihrer Zielmilieus | −30 |
| ein Partner gerät in einen Skandal | −10 |
| Ärger der eigenen Basis | −5 je Stufe Empörung der eigenen Zielmilieus (siehe Gegenreaktion) |
| Erholung | alle 4 Wochen +2 Richtung Startwert |

### Stufen

1. Zufrieden, ab 50, volle Toleranz
2. Unzufrieden, 30 bis 49, öffentliche Kritik, halbe Toleranz
3. Blockade, 15 bis 29, keine Toleranz mehr, stimmt nur noch für Gesetze, die für sie grün sind
4. Austritt aus der Koalition, unter 15, beim Karrieristen erst unter 5

Die Skala geht von 0 bis 100 (S). Jede Partei startet mit 60 plus der halben Summe, mit der sie in die Koalition gegangen ist, gekappt auf 40 bis 90. Wer nur knapp ja gesagt hat, startet niedriger. Wieder nach oben geht es nur über Erholung, eigene Gesetze und einen Kopf, der nichts einbringt, das für sie orange oder rot ist. Ein Ultimatum mit Forderung und Frist gibt es nicht, weil es ein eigenes System bräuchte.

### Farben der Partner

Vor dem Einbringen zeigt die Anzeige für jeden Partner eine Farbe. Sie folgt aus dem Wert des Gesetzes für die Partei, gerechnet wie beim Koalitionsgesetz gegen die eigene Position in Block 1. Für jede Stufe, die das Gesetz von ihrer Wunschstufe wegführt, zählt eine Kernachse −20, eine Nebenachse −10 und eine Randachse 0, bei Gesetzen auf zwei Achsen zusammen. Beim Überzeugten zählt eine Kernachse dreifach, beim Loyalisten zählt es doppelt, wenn eine eigene Gruppe Groll bekommt, Karrierist, Egoist und Strippenzieher zählen halb. Führt das Gesetz zu ihrer Wunschstufe hin, ist es grün. Wie viel ein Partner mitträgt, hängt am Anteil des Chefs, wie bei den Schmerzgrenzen der Milieus. Bei Grundgesetzen und allen anderen Gesetzen mit einer Hürde (siehe Hürden unter Gesetze und Ressorts) gibt es weder Toleranz noch halben Wert, jeder negative Wert ist schwarz, Randachsen zählen weiter 0. Sie ändern die Regeln, unter denen alle späteren Geschäfte laufen, deshalb verhandelt dort auch ein Pragmatiker nicht über den Preis. Das betrifft etwa Richterwahl und Gerichte, Sperrklausel, Nationalstaatsgesetz, Wahlen verschieben und die Abgabe von Land, auf dem israelisches Recht gilt. Wer das Gesetz will, bleibt grün, auch wenn er pragmatisch ist, wie Shas bei der Richterwahl. Vorbild ist Kahlon, der sich 2015 ein Veto gegen Gesetze sicherte, die das Höchstgericht schwächen.

| Anteil des Chefs | trägt als Partner mit (orange) bis |
| --- | --- |
| pragmatisch | −20 |
| prinzipientreu | −10 |
| kompromisslos | 0, also nur auf Randachsen |

| Farbe | wann | Stimme | Folge |
| --- | --- | --- | --- |
| grün | Wert ab 0, und immer beim vereinbarten Koalitionsgesetz | dafür | nichts |
| orange | negativ, aber innerhalb der Toleranz | dafür | Zufriedenheit sinkt um den Wert |
| rot | jenseits der Toleranz | dagegen | geht das Gesetz trotzdem durch, sinkt die Zufriedenheit um den Wert |
| schwarz | verletzt ein Kerninteresse ihrer Zielmilieus oder eine rote Linie, beim Überzeugten auch Rot auf einer Kernachse, bei Grundgesetzen jeder negative Wert | dagegen | Beziehungswert zur einbringenden Partei −20 (S). Geht das Gesetz durch, tritt sie aus |

Dieselben Farben gelten für die Zustimmung beim Eingriff in ein fremdes Ressort (siehe Zustimmung eines zweiten Ressorts). Getestet an Litzman 2017 (UTJ rot, rutscht in die Blockade und bleibt), am Minimarkt-Gesetz 2018 (alle grün), am Wehrdienstgesetz 2018 (UTJ und Shas schwarz), an Lapid 2013 (Yesh Atid schwarz bei der Freistellung) und an Kahlon (schwarz bei der Richterwahl), siehe Verhandlungstest Bericht v24 und v25. Bennetts Drohung 2018 ist kein Abstimmungsfall, sie läuft über die Verteilung frei gewordener Ressorts und den Neuwahlanreiz.

### Reihenfolge der Gesetze

Im Original würfelt der Computer jede Woche mit 10 % ein Ressort und ein Thema, und solange ein Gesetz läuft, kann niemand ein weiteres einbringen. Der Spieler legt so direkt nach jeder Abstimmung nach und beherrscht die Koalition, die Computerparteien kommen kaum dran. Im Mod gibt es stattdessen einen festen Takt mit Runden nach Proporz.

| Punkt | Regel |
| --- | --- |
| Takt | alle 8 Wochen eine Runde, abgestimmt wird 4 Wochen nach dem Einbringen, also 6 Gesetze im Jahr (S). Mit jeder neuen Regierung beginnt die Zählung neu |
| Reihenfolge | nach Proporz wie die Sitzverteilung nach Bader-Ofer. Dran ist die Partei der Regierung mit der höchsten Zahl aus Sitzen geteilt durch ihre bisherigen Runden plus 1. Der Wechsel-Ministerpräsident zählt bei seiner Partei, Tolerierer halten kein Ressort und haben keine Runden. 2015 ergibt das in 4 Jahren Likud 12, Kulanu 4, Jüdisches Heim 3, Shas 3 und UTJ 2 Gesetze |
| Minister ohne eigene Fraktion | wer über eine Zusage beim Anschluss oder Verzicht Minister wurde (siehe Zusage unter Verhandlungen zwischen Parteien), zählt als Minister der Partei, mit der er den Deal hat. Von ihren Runden bekommt er den Anteil seines Amts an ihren Ministern, bei 5 Ministern also jede fünfte, der Reihe nach wie zwischen den Parteien. In seiner Runde bringt er aus seinem Ressort ein, nach der Reihenfolge seiner eigenen Partei. Passt er, geht die Runde an diese Partei und nicht an die nächste der Koalition. Vorbild ist die Zusage an Zehut 2019 |
| gemeinsame Fraktion | eine gemeinsame Liste, die nach der Wahl eine Fraktion bleibt, zählt in der Koalition als eine Partei. Innen hat sie eine eigene Reihenfolge nach den Sitzen jeder Partei, wieder nach Bader-Ofer. Hatnua hätte so in einer Regierung der Zionistischen Union etwa jede fünfte Runde der Liste bekommen. Reicht es für eine kleine Partei in 4 Jahren für keine Runde, bekommt sie keine. In ihrer Runde bringt jede Partei aus allen Ressorts der Fraktion ein, auch ohne eigenen Minister, nach ihrer eigenen Reihenfolge. Ein Veto innerhalb der Fraktion gibt es nicht, weil die Fraktion nach der Mehrheit ihrer Sitze abstimmt und die Prüfung auf 61 schon aussortiert, was der größere Partner nicht will. Passt eine Partei, geht die Runde an die andere Partei der Fraktion |
| Koalitionsgesetze zuerst | die ersten Runden gehen an die vereinbarten Koalitionsgesetze, die größere Partei zuerst. Sie zählen beim Proporz mit |
| Auswahl beim Computer | das oberste Gesetz seiner Reihenfolge in den eigenen Ressorts (siehe was die Partei einbringt unter Prioritäten der Parteien), beim Ministerpräsidenten aus allen Ressorts mit Veto. Es muss in der Anzeige 61 haben, darf an keinem Veto scheitern und keinen Partner schwarz machen, den die Mehrheit braucht. Bei Orange zählt der Abzug beim Partner gegen den Wert. Will die Partei laut Neuwahlanreiz wählen, fällt die Prüfung weg |
| Vormerken beim Spieler | der Spieler merkt jederzeit ein Gesetz vor und kann es jederzeit ändern. In seiner Runde wird es eingebracht, ohne dass er an den Termin denken muss. Ist es seit dem Vormerken für einen nötigen Partner schwarz geworden oder fehlen die 61, fragt das Spiel in der Runde einmal nach, ohne Vormerkung ebenso |
| Passen | wer nichts hat, was die Prüfung besteht, oder als Spieler passt, gibt die Runde an die nächste Partei. Sie zählt trotzdem als genutzt |
| Notfall | hebt Druck aus einer schlechten Kennzahl ein Gesetz beim Ressortinhaber über seine Prioritäten (siehe Druck durch schlechte Kennzahlen), darf er es sofort einbringen, auch wenn gerade ein anderes läuft. Es zählt als seine nächste Runde, und der Takt beginnt neu. Will er nicht, darf der Ministerpräsident es mit dem Veto des Ministers einbringen. Militäreinsätze sind Beschlüsse der Regierung und warten auf keine Runde |
| Opposition | bringt keine Gesetze ein, außer dem Auflösungsgesetz bei 61 (siehe Wege zur vorgezogenen Neuwahl) |
| Wahlpause | vom Ereignis Listen einer Knessetwahl bis zur neuen Regierung wird kein Gesetz eingebracht, auch nicht im Notfall. Was schon läuft, wird noch abgestimmt. Beschlüsse der Regierung wie Militäreinsätze gehen weiter, die jährliche Bestätigung fällt in dieser Zeit aus. Kommunalwahlen sperren nichts. Vorbild ist die Wahlpause der Knesset nach ihrer Auflösung |

### Rauswurf

| Punkt | Regel |
| --- | --- |
| wen | nur einen Partner auf Stufe 3 (Blockade), nie den Partner des Wechsel-Ministerpräsidenten, dessen Ressorts geschützt sind |
| wer | nur der Ministerpräsident, er entlässt die Minister. Das gilt für den Spieler genauso wie für den Computer |
| wann der Computer es tut | geprüft wird alle 4 Wochen zusammen mit dem Neuwahlanreiz. Hat die Regierung ohne den Partner weiter 61, wirft er ihn raus, dessen Stimmen fehlen ohnehin, und die Ressorts werden frei. Braucht er ihn, wirft er ihn nur raus, wenn eine Nachverhandlung ohne ihn nach Wert mal Erfolgschance mindestens +10 (S) mehr bringt als die jetzige Koalition oder wenn er nach dem Neuwahlanreiz ohnehin Neuwahlen will. Sonst behält er ihn |
| danach | die freien Ressorts werden verteilt wie die übrigen Ressorts in Block 2. Fehlt danach die Mehrheit, folgt die Nachverhandlung wie bei einem Austritt |
| Folgen | Groll des Chefs der Partei gegen den Ministerpräsidenten +50, wie in den Startdaten bei Lapid und Livni. Für das Gedächtnis zählt es wie eine gebrochene Zusage |

Vorbild ist Dezember 2014, als Netanyahu Lapid und Livni entließ und Neuwahlen wollte. Im November 2018 warf er Bennett nicht hinaus, weil er ohne das Jüdische Heim keine 61 hatte und eine Nachverhandlung nichts Besseres brachte.

### Neuwahlanreiz

Liegt eine Partei in Umfragen deutlich über ihrem Sitzanteil, kann sie auf Neuwahlen drängen, auch wenn sie mit der Koalition zufrieden ist. Gerechnet wird mit denselben Werten wie in den Verhandlungen.

| Teil | Regel |
| --- | --- |
| wann geprüft | alle 4 Wochen (S) für jede Partei in der Knesset, dazu vor jeder jährlichen Bestätigung und bei jedem Auflösungsgesetz |
| Gewinn durch die Neuwahl | Sitze nach der eigenen letzten Umfrage minus jetzige Sitze, je Sitz +5 mal Stimmengewicht wie in Block 3. Dazu die erwarteten Ämter danach, Sitzanteil an 61 mal Gesamtgewicht 20 mal Chance zu regieren aus Block und Empfehlung, je Punkt Gewicht +5 mal Ämtergewicht wie in Block 1. Für einen Kandidaten dazu die Chance auf das Amt des Ministerpräsidenten mal 50, beim Egoisten dreifach. Dazu der Regierungswille aus Block 1 (Parteityp, Typ des Chefs, Lager) mal der Chance zu regieren |
| Verlust | was sie jetzt hat, nach denselben Werten, also ihre Ressorts je Punkt Gewicht +5 mal Ämtergewicht und der Ministerpräsident +50, beim Egoisten dreifach. Für den Wechsel-Ministerpräsidenten zählt sein Posten. Regierungsparteien verlieren dazu ihren Regierungswillen |
| Zeit | Gewinn und Verlust zählen mal der Restzeit der Legislatur als Anteil an 4 Jahren, weil nach der regulären Wahl beides gleich wäre |
| wackelnde Mehrheit | gibt es ohne einen Partner auf Stufe 3 oder 4 keine Mehrheit mehr, zählt der Verlust für den Kopf nur halb (S), weil die Regierung dann wahrscheinlich ohnehin nicht bis zum Ende hält. Hat die Regierung gar keine Mehrheit mehr, zählt der Verlust für alle Regierungsparteien nicht mehr, weil Bleiben dann nichts mehr wert ist |
| Schwelle | eine Partei will Neuwahlen ab einem Anreiz von +10 (S). Der Ministerpräsident will sie nur, wenn seine Regierung keine Mehrheit mehr hat, gute Umfragen und unzufriedene Partner ändern daran nichts. Auch dann sucht er zuerst neue Partner und will Neuwahlen erst nach 12 Wochen erfolgloser Nachverhandlung (S, Entscheidung vom 4. Dezember 2026). Ein Partner, der dafür die Koalition bricht, rechnet mit der halben Chance, danach zu regieren. Für den Kopf gilt das erst recht, er hat am meisten zu verlieren und rechnet ebenso nur mit der halben Chance, danach wieder zu regieren und Ministerpräsident zu werden, außer seine Mehrheit wackelt ohnehin (Entscheidung vom 3. Dezember 2026). Der Bruch kostet −20 Gedächtnis beim Regierungschef und bei jedem Partner, der bleiben wollte, und die Wähler seiner Zielmilieus ärgern oder freuen sich nach ihrer Laune gegenüber der Regierung, höchstens 7,5 (S, Entscheidung vom 3. Dezember 2026). Das steht für die Unsicherheit, ob die Umfrage bis zur Wahl hält |
| Wissen | jede Partei rechnet mit dem Mittel ihrer letzten drei Umfragen seit der Wahl, eigene vor öffentlichen, mit Messfehler und vielleicht veraltet. Gibt es noch keine drei, rechnet sie mit ihren jetzigen Sitzen und wartet so von selbst (Entscheidung vom 3. Dezember 2026) |

| wer Neuwahlen will | tut |
| --- | --- |
| Kopf | bringt ein Auflösungsgesetz ein, wenn die Anzeige 61 Stimmen dafür zeigt. Bei wackelnder Mehrheit löst er auch selbst auf, mit Zustimmung des Präsidenten (siehe Wege zur vorgezogenen Neuwahl). Sonst wartet er auf die jährliche Bestätigung |
| Partner | stimmt für das Auflösungsgesetz und bei der Bestätigung mit nein. Austreten tut er nur, wenn sein Austritt die Mehrheit kostet, sonst gäbe er Ämter für nichts ab |
| Tolerierer | stimmt bei der Bestätigung mit nein und für das Auflösungsgesetz |
| Opposition | stimmt für das Auflösungsgesetz. Ihr Verlust ist 0, es reicht also schon ein Gewinn an Sitzen oder Chancen |

Vorbilder sind Dezember 2014, als Netanyahu in den Umfragen vorn lag und mit Lapid und Livni im Streit stand, Dezember 2018, als die Koalition nach dem Austritt Liebermans nur noch 61 Sitze hatte und Bennett ein Ultimatum stellte, und Juni 2022, als die Regierung keine Mehrheit mehr hatte, Lapid durch die Auflösung Ministerpräsident wurde und die Opposition in den Umfragen vorn lag. Getestet ist das an 2014, 2018, 2022 und 2016 bis 2017 als Gegenprobe (Bericht v23). 2014 und 2018 löst der Ministerpräsident selbst auf, weil die Parteien, die in Umfragen verlieren, kein Auflösungsgesetz mit 61 Stimmen zusammenbringen. 2022 kommt die Auflösung über Lapid und die Opposition, nicht über Bennett, dessen Partei in den Umfragen fiel. Die Regelungen für Judäa und Samaria, die in echt mitspielten, sind ein Kerninteresse mit Frist und bleiben für den Verlaufstest.

### Wege zur vorgezogenen Neuwahl

| Weg | Regel |
| --- | --- |
| Auflösungsgesetz | Mehrheit von mindestens 61, Wahl 18 Wochen später, in Israel sind höchstens 5 Monate erlaubt (siehe Ablauf vor jeder Wahl). Einbringen darf es jede Partei, auch aus der Opposition, es ist kein Gesetz eines Ressorts. Das geht aber nur, wenn die Anzeige 61 Stimmen dafür zeigt (siehe Neuwahlanreiz) ([IDI](https://en.idi.org.il/articles/59621)) |
| Auflösung durch den Ministerpräsidenten | bei wackelnder Mehrheit (siehe Neuwahlanreiz) löst der Ministerpräsident die Knesset mit Zustimmung des Präsidenten auf, wie im echten Gesetz. Der Präsident stimmt dann zu, eine eigene Regel für ihn gibt es nicht. Der Wechsel-Ministerpräsident kann es auch, aber nur, wenn der Ministerpräsident kein Veto einlegt. Die Wahl folgt wie beim Auflösungsgesetz |
| jährliche Bestätigung scheitert | einmal im Jahr, am Jahrestag der Regierungsbildung (S), bestätigt die Knesset die Regierung mit der Mehrheit der Abstimmenden wie bei der Vertrauensabstimmung. Mit dem Haushalt hat das nichts zu tun, es steht für die Haushaltsfrist, mit der in echt jede Regierung einmal im Jahr eine Mehrheit braucht. Partner stimmen dafür, außer auf Stufe 3 oder 4 der Zufriedenheit oder wenn sie Neuwahlen wollen (Neuwahlanreiz). Tolerierer enthalten sich, das reicht bei der Mehrheit der Abstimmenden. Mit nein stimmen sie nur, wenn sie die Regierung loswerden wollen, weil ihre Zusage gebrochen ist oder sich bei ihnen etwas geändert hat, etwa ein neuer Chef, oder weil sie sich von einer Neuwahl mehr versprechen (Neuwahlanreiz). Vorbild für Tolerierer sind Hadash und die Arabische Demokratische Partei, die Rabin ab 1993 von außen stützten. Die Opposition stimmt nach der Regel aus Schritt 7. Fällt sie durch, löst sich die Knesset auf, Wahl 18 Wochen später. Vorbild ist die Auflösung im Dezember 2020 ([IDI](https://en.idi.org.il/articles/63274)) |
| Regierungsbildung scheitert | nach Ablauf aller Fristen beim Präsidenten und der Knesset |

Ohne Neuwahl kann die Opposition die Regierung nur mit einem konstruktiven Misstrauensvotum ablösen, für das 61 Abgeordnete eine Alternativregierung samt Ministerpräsident und Ministern unterstützen müssen ([IDI](https://en.idi.org.il/articles/38731)).

### Präsidentenwahl

Alle 7 Jahre wählt die Knesset geheim den Präsidenten, nötig ist die absolute Mehrheit, sonst folgen weitere Wahlgänge ([Wikipedia](https://en.wikipedia.org/wiki/President_of_Israel)). Weil der Präsident nach jeder Wahl den Regierungsbildner beauftragt, ist die Wahl strategisch wichtig. Unzufriedene Koalitionspartner und verärgerte Flügel stimmen in der geheimen Wahl eher ab.

| Schritt | Regel |
| --- | --- |
| Ereignisse | zwei getrennte Ereignisse, erst die Nominierung, 4 Wochen später die Wahl. Dazwischen sieht der Spieler wie bei Abstimmungen, wer voraussichtlich wen wählt |
| wer nominiert | Parteien mit mindestens 10 Sitzen, weil das Gesetz 10 Abgeordnete verlangt. Kleinere nominieren nicht |
| wer in Frage kommt | Politiker ohne Amt, ab 60 Jahren und ab Bekanntheit 50, die wollen. Egoist und Volkstribun wollen nie, der eine will Macht, der andere Bühne |
| wen der Chef nimmt | nach Führungsstil. Ausgleichend nimmt er den mit dem höchsten Politikerwert, Gefolgsleute zuerst einen aus der eigenen Gruppe, hart am liebsten einen Rivalen, den er so loswird. Der Spieler wählt selbst |
| Wahl | jede Partei stimmt für den Kandidaten der Partei, zu der sie den höchsten Beziehungswert hat, die eigene zählt als +100. Dazu kommen die Abweichler aus der geheimen Wahl |
| Folge | der Gewählte scheidet aus der Parteipolitik aus und wird parteilos, nach den 7 Jahren geht er in den Ruhestand |
| Aufgaben | er beauftragt den Regierungsbildner (siehe Ablauf der Regierungsbildung) und entscheidet über Begnadigungen (siehe Skandale unter Originalspiel und Politiker) |

Meist ist das Amt ein Lohn für alte Größen wie Peres 2007, Rivlin 2014 und Herzog 2021. Wegloben ist in Israel selten, 2014 versuchte Netanyahu sogar, seinen Parteirivalen Rivlin zu verhindern.

---

<!-- Seite Bildschirme -->
# Bildschirme

Sammlung aller Bildschirme des eigenen Spiels mit dem, was darauf stehen muss (Stand 6. Dezember 2026). Sie ersetzt die UI-To-do-Liste im Überblick. Je Bildschirm stehen Zweck, Inhalt, was der Spieler dort tut, und der Abschnitt, aus dem es kommt. Einträge aus Doc-Änderungen, die bisher nur auf dem Zweig fable stehen, tragen deren Nummer (fable 36). Was das Doc nicht festlegt und hier nur vorgeschlagen wird, ist mit Vorschlag markiert.

Grundsätze. Die Oberfläche läuft mit HTML und CSS in einem eigenen Programmfenster (siehe Ausgangslage und Technik). Spiellogik und Fenster sind getrennt, Computerparteien rufen dieselben Funktionen auf wie die Knöpfe des Spielers (siehe Gleiche Regeln für alle). Erfolgschancen zeigt das Spiel nie als Zahl, sondern als Farbe, grün, gelb oder orange, rot und schwarz wie bei Abstimmungen (siehe Farben der Partner).

## Übersicht und Wege

| Bereich | Bildschirme | Erreichbar über (Vorschlag) |
| --- | --- | --- |
| Rahmen | Hauptmenü, Spielstart, Gründungsfenster, Optionen, Laden und Speichern | Programmstart und Menü |
| Spielfenster | Hauptansicht, Nachrichten und Zeitung, Karte | immer sichtbar |
| Eigene Partei | Parteizentrale, Politiker, Politikerprofil, Anwerben, Mitglieder, Gebäude, Finanzen, Wahlkampf, Umfragen | Leiste der Hauptansicht |
| Land und Wähler | Milieus | Leiste der Hauptansicht |
| Knesset und Regierung | Parlament, Politik, Gesetzesfenster, Abstimmung, Kabinett, Ressorts, Neuwahl und Vertrauen | Leiste der Hauptansicht |
| Ereignisse | Listen, Stimmteilungsabkommen, Wahlabend, Regierungsbildung, Nachverhandlung und Erweiterung, Verhandlungen zwischen Parteien, Präsidentenwahl, Kommunalwahl | öffnen sich zum Termin von selbst, vorher in den Nachrichten angekündigt |
| Archiv | Statistik und Chroniken | Leiste der Hauptansicht |
| Editor | Editor | Hauptmenü |

## Rahmen

| Bildschirm | Zweck | Inhalt | Was der Spieler tut | Quelle |
| --- | --- | --- | --- | --- |
| Hauptmenü | Einstieg | Szenarioauswahl, Laden, Speichern, Optionen, Editor | Szenario wählen, Spielstand laden | UI-To-do, Original (Vormenü) |
| Spielstart | Partei festlegen | die 17 Parteien des Szenarios, Knopf neue Partei, Zahl der Spieler (bis 4 an einem Rechner, jede Partei höchstens ein Spieler, Zehut tritt 2015 an, wenn ein Spieler sie spielt) | Partei übernehmen oder gründen, später im Spiel gründet er nicht neu | Eigene Partei des Spielers, Mehrere Spieler |
| Gründungsfenster | eigene Partei anlegen | Name, Logo und Farbe frei, Position je Achse mit Startpunkt nach den Stufenbeschreibungen, Stufen der Achsen mit vorgeschlagenen Kern-, Neben- und Randachsen, Typ mit denselben Bedingungen wie beim Computer, Zielmilieus je Typ, Chef mit Name, Milieu, Anteil, Heimatregion, Typ, Alter 30 bis 70 und Bekanntheit als Schwierigkeit (30, 50 oder 70). Startwerte (100 Gründer, Geld, Parteizentrale Stufe 1) nur als Anzeige | alles festlegen | Eigene Partei des Spielers, UI-To-do |
| Optionen | Spielweise | historische Ereignisse (historisch, locker, aus), Kommunalwahlen verteilt nach Bezirk oder an einem Tag, Geschwindigkeit, mit der Verhandlungen ohne den Spieler ablaufen | einstellen | Historische Ereignisse, Kommunalwahlen und Regionen, Ablauf der Regierungsbildung |
| Laden und Speichern | Spielstände | Liste der Spielstände mit Datum im Spiel | laden, speichern | Original |

## Spielfenster

| Bildschirm | Zweck | Inhalt | Was der Spieler tut | Quelle |
| --- | --- | --- | --- | --- |
| Hauptansicht | Rahmen für alles | Datum und Woche, nächster Wahltermin, Kontostand, Wege zu allen Bereichen. In der Wahlwoche ein Hinweis, dass Entscheidungen dieser Woche noch wirken. Bei mehreren Spielern, wer am Zug ist | Woche beenden, bei mehreren Spielern Zug beenden | Wöchentliche Ereignisse (Entscheidung vom 1. Dezember 2026), Mehrere Spieler |
| Nachrichten und Zeitung | was passiert ist | Meldungen zu Austritten mit Grund (Entscheidung oder Posten), Protesten mit Milieu, Anlass und Größe, vereitelten und geglückten Anschlägen ab mittlerer Stärke, Ermittlungen und Skandalen, guten Taten, PR-Aktionen ab Bekanntheit 60 und immer bei der eigenen Partei, historischen Ereignissen (schwere nüchtern, ohne Punkte für irgendwen), Rosch ha-Schana ohne Wirkung, Wahl und Amtswechsel in den USA, automatisch gebildeten Ratskoalitionen und lokalen Bündnissen, Auflösung einer Partei beim Ereignis Listen. Angebote an den Spieler zu Listen, Abkommen, Anschluss und Fusion, Abfragen an ihn (Herausforderung des Chefs, Nominierungen, Zustimmungen, Vetos). Kleineres steht in der Monatsbilanz. Zeitungsmeldungen zur Wichtigkeit der Achsen. Umfragen und Nachrichten zählen Lager nach den Empfehlungen an den Präsidenten („61 für das rechte Lager“) | Meldung öffnen, auf Angebote und Abfragen antworten, ein Angebot öffnet das Verhandlungsfenster | Personal, Anwerben und Austritt, Proteste und Unruhen, Zwischenfälle, Skandale, Gute Taten und PR-Aktionen, Historische Ereignisse, Wöchentliche Ereignisse, Ressorts, Lager und Unvereinbarkeiten, Mehrere Spieler, UI-To-do |
| Karte | Land auf einen Blick | Israel mit den 17 Regionen und den 10 Großstädten als Punkten statt Bundesländern. Vorschlag, je Region Ergebnis der letzten Wahl, Bürgermeister und nächster Wahltermin | Region anklicken | UI-To-do, Landesaufbau |

## Eigene Partei

| Bildschirm | Zweck | Inhalt | Was der Spieler tut | Quelle |
| --- | --- | --- | --- | --- |
| Parteizentrale | Überblick über die eigene Partei | Chef, Typ, Position und Stufen der Achsen, Sitze. Raster aus Milieus und Anteilen mit Größe und Groll jeder Gruppe, bei anderen Parteien geschätzt, dazu die Flügel | Anschluss oder Fusion anbieten (sofort mit Farbe, ob die Partei reden will, dann Verhandlungsfenster), Listenaufstellung nach Flügeln | Flügel und Listenaufstellung, UI-To-do |
| Politiker | Personal aller Parteien | je Partei jeder Politiker mit Typ, Amt, Anspruch, Bekanntheit und Beliebtheit. Groll gegen die eigene Partei und den eigenen Chef als Farbe von grün bis schwarz. Nach einem Skandal „gesperrt, noch N Wochen“. Wie nachtragend einer ist, bleibt verborgen | Profil öffnen | Was der Spieler sieht, Skandale |
| Politikerprofil | eine Person | Bild, Name, Milieu, Anteil, Typ, Heimatstadt, Bekanntheit, Beliebtheit. Lebenslauf mit Ämtern, Spitzenkandidaturen, Parteiwechseln mit Grund, Skandalen und guten Taten, Flügel und Karriereende. Einfache Abgeordnete gibt es nicht, die Listenplätze bleiben namenlos | ansehen | UI-To-do (Kandidatenprofil, Lebenslauf), Lebenslauf eines Politikers |
| Anwerben | Politiker holen | Politiker anderer Parteien und Parteilose, dazu Bewerbungen von Politikern, die selbst kommen wollen. Je Politiker vorher eine Farbe, grün heißt beste Wahl für ihn, gelb, er käme, ginge aber lieber woandershin, rot, er kommt nicht | Angebot machen (Amt sofort, Zusage für nach der Wahl, Kandidatur bei einer Kommunalwahl), je Politiker einmal pro Woche | Personal, Anwerben und Austritt, UI-To-do |
| Mitglieder | wer zahlt | Zahl je Milieu und Anteil, Eintritte und Austritte nach Grund, Verlauf. Kein Beitragsregler | ansehen | Mitglieder, UI-To-do |
| Gebäude | Ausbau der Partei | Parteizentrale, Anwerbebüro und Propaganda Center mit Stufen, Bau, Unterhalt, Bauzeit und Aufrüsten. Größe der Partei aus den Anhängern der letzten eigenen Umfrage (Wahlabsicht mal Wahlberechtigte, mit Datum und Messfehler), genaue Mitglieder, Kapazität und Überlast der Parteizentrale, Obergrenze der Mitglieder. Keine Einnahmegebäude | bauen und aufrüsten, über der Grenze für laufende Ausgaben grau mit dem fehlenden Betrag | Gebäude, Parteienfinanzierung, UI-To-do |
| Finanzen | Geld der Partei | Konto, Einnahmen nach Staatsgeld und Beiträgen, beide Ausgabengrenzen mit dem, was noch frei ist, Kredit vom Staat mit Rahmen, Schuld, Zins und Monatsrate, Rücklage, Hinweis bei gesperrtem Konto. Ab Schritt 9 Prüfbericht des Staatskontrolleurs und Großspenden | Kredit mit Betrag im Feld aufnehmen, Rücklage ein- und auszahlen | Finanzfenster, UI-To-do |
| Wahlkampf | Werbung buchen | Werbeart (Flyer, Plakate, Internet, Großveranstaltung), Ziel (Region oder ganzes Land, beim Internet ein Milieu oder alle), Dauer, Preis, Kampagnenagentur mit Stufe (einmal je Wahl, ab dem Stichtag bis zur Wahl), Übersicht der Termine der Großveranstaltungen. Vor dem Stichtag zeigt das Menü, wann die Frist beginnt. Auf einer gemeinsamen Liste plant der Spieler für die ganze Liste und sieht, was jeder Partner zahlt, bei zwei Spielern plant der mit der größeren Partei. Kommunal Preis nach dem Anteil der Wahlberechtigten | Aktion buchen, über der Ausgabengrenze grau mit dem freien Betrag | Wahlkampf nach Regionen, Kampagnenagentur, Wahlkampf gemeinsamer Listen, UI-To-do |
| Umfragen | Wissen kaufen | Menü mit den Stufen Wahlabsicht, Milieu, Milieu im Detail und Gesetz, je Stufe Befragte, Gebiet (landesweit oder Region) und Preis. Ergebnisfenster mit Datum, Messfehler und Verlauf, alles im Archiv. Die öffentliche Umfrage alle 4 Wochen, in der Wahlkampffrist jede Woche, mit allen drei Instituten und ihrem Schnitt (fable 29 und 36). Wahlbeteiligung je Gruppe | Umfrage bestellen | Umfragen, UI-To-do |

## Land und Wähler

| Bildschirm | Zweck | Inhalt | Was der Spieler tut | Quelle |
| --- | --- | --- | --- | --- |
| Milieus | Wählerschaft verstehen | Wählerkarte mit den Spannen der Milieus und den Positionen der Parteien je Achse. Frei sichtbar sind Größe, Kernachsen, Kerninteressen mit Wunsch und Stand, Verhältnisse zu anderen Milieus und Kennzahlen wie Gewalt, Armut und Wohnpreise. Zufriedenheit je Lebenslage, Wichtigkeit und Stimmung der Achsen, Laune, Empörung mit Verlauf und den letzten Auslösern, Verdruss, Anteile von pragmatisch bis Boykott mit Verlauf, Wahlbeteiligung und die Parteien im Milieu kommen aus der letzten Umfrage, mit Alter und Messfehler | Umfrage zum Milieu bestellen | Was der Spieler sieht, UI-To-do |

## Knesset und Regierung

| Bildschirm | Zweck | Inhalt | Was der Spieler tut | Quelle |
| --- | --- | --- | --- | --- |
| Parlament | Sitze | Sitzverteilung nach Fraktionen und Wahltermin. Beim Start im Januar 2015 bis zur Wahl keine Sitzverteilung, nur der Wahltermin | ansehen | UI-To-do |
| Politik | Gesetze und Haltungen | ein Reiter je Ressort, je Gesetz aktueller Stand, Haltung und Markierungen (Kerninteresse mit Milieu und Wunsch, aktuelles Thema, Priorität, rote Linie eines Koalitionspartners). Oben die Partei wählen, die eigene ist änderbar, andere nur zu sehen. Im Kopf ihre Kernachsen, Prioritäten und roten Linien. Ohne eigene Festlegung grau die Haltung aus der Position. Gesetze mit Auswahl zeigen Namen statt Zahlen, auch die Startstufe heißt nach ihrem Inhalt, „entfällt“ bei Gesetzen, die ein anderes gegenstandslos macht, ausgegraut mit Grund bei Gesetzen, die erst ein Ereignis freischaltet. Anzeige der Runden, wer als Nächstes dran ist und in welcher Woche | Haltung ändern, Gesetz vormerken (jederzeit änderbar, in der eigenen Runde eingebracht, in der Wahlpause grau mit Hinweis), Passen | Was der Spieler sieht, Aktuelle Themen, UI-To-do |
| Gesetzesfenster | wer auf ein Gesetz reagiert | Kerninteressen (etwa „Ultraorthodoxe wollen Freistellung, sehr stark dagegen“), Milieus mit dem Gesetz auf einer Kernachse („geteilt“ bei gespaltenen), Lebenslagen, die es spüren, Parteien mit Priorität, roter Linie oder Kerninteresse ihrer Zielmilieus, Einheiten aus Sicherheit und Außen mit roter Linie, erwartete Wirkung auf die Zufriedenheit jedes Partners, Haltung jeder Fraktion mit Sitzen, nötige Zustimmung eines zweiten Ressorts mit Inhaber und Blockade. Stärke in Worten, bei den eigenen Zielmilieus genauer | Umfrage zum Gesetz bestellen | Was der Spieler sieht, Umfragen |
| Abstimmung | Mehrheit vor dem Einbringen | Haltung und Sitze jeder Fraktion, erwartete Mehrheit, je Partner eine Farbe (grün stimmt zu, orange mit Abzug bei der Zufriedenheit, rot und schwarz blockieren). Blockiert der Minister des Ressorts, bleibt der Knopf grau mit dem Hinweis, wer blockiert | einbringen | Farben der Partner, Gesetze je Ressort, UI-To-do |
| Kabinett | Regierung | Minister je Ressort, Wechsel-Ministerpräsident mit der Anzeige, wann gewechselt wird, Koalitionszufriedenheit je Partner mit Stufe und Ultimaten | Partner rauswerfen (nur bei Stufe 3, nicht beim Partner des Wechsel-Ministerpräsidenten), als Spieler in einer Koalition Austritt | Rauswurf, Mehrere Spieler, UI-To-do |
| Ressorts | Fenster je Ressort | 11 Ressorts mit neuen Namen und Menübildern, neu Religionsangelegenheiten, je Ressort seine Gesetze. Außen zeigt Beziehungen zu USA, EU, Russland, Golfstaaten, Ägypten und Jordanien und die Zusammenarbeit der Autonomiebehörde statt der Ansehensregionen, dazu die Zeile USA mit der Regierung in Washington (Partei, Ende der Amtszeit, nächste Wahl). Verteidigung zeigt die Bedrohungen und die Zeile Militäreinsatz | Einsatzfenster mit Ziel, Umfang, Hilfe der USA (nur wenn möglich) und Beenden, in der Meldung zu einem Angriff die Knöpfe Einsatz und Zurückhaltung | Ressorts, Verteidigung, UI-To-do |
| Neuwahl und Vertrauen | Regierung stürzen oder halten | Auflösungsgesetz für jede Partei, aktiv nur, wenn die Anzeige 61 Stimmen zeigt, sonst grau mit den fehlenden Stimmen. Auflösung durch den Ministerpräsidenten nur bei wackelnder Mehrheit, beim Wechsel-Ministerpräsidenten mit der Anzeige, ob ein Veto kommt. Misstrauensvotum mit Alternativregierung, Knopf für den Oppositionsführer, sobald die Regierung keine Mehrheit hat oder ein Partner im Ultimatum steht, nach einem Fehlschlag erst nach 6 Monaten wieder. Jährliche Bestätigung der Regierung | Gesetz einbringen, auflösen, Misstrauensvotum stellen | Wege zur vorgezogenen Neuwahl, Angebote und Antworten, UI-To-do |

## Ereignisse vor und nach Wahlen

| Bildschirm | Zweck | Inhalt | Was der Spieler tut | Quelle |
| --- | --- | --- | --- | --- |
| Ereignis Listen | 16 Wochen vor jeder Wahl, Knesset und kommunal, bei zwei Wahlen kurz nacheinander ein gemeinsamer Bildschirm | Angebote an den Spieler und seine eigenen in bis zu 3 Runden, je Partner Farbe und Erfolgschance, Form (Liste ohne oder mit Fraktion, Verzicht gegen Zusage), Listenschlüssel, Spitze, Rotation an der Spitze der Liste oder im Amt des Ministerpräsidenten, Zusage, Vorschau der erwarteten Sitze und des Grolls der eigenen Gruppen, kommunal je Bezirk antreten oder verzichten. Bei einer Versteigerung der Hinweis, dass ein anderer mitbietet. Am Ende stehen alle Listen fest | anbieten, annehmen, Gegenangebot, nachbessern | Ablauf vor jeder Wahl, Verhandlungen zwischen Parteien, UI-To-do |
| Ereignis Stimmteilungsabkommen | 2 Wochen vor jeder Wahl | mögliche Partner nach gegenseitigem Beziehungswert, Vorschau, ob das Abkommen einen Restsitz bringt | Abkommen schließen | Ablauf vor jeder Wahl, UI-To-do |
| Wahlabend | Ergebnis der Knessetwahl | Ergebnis je Liste mit Gewinn und Verlust, Wahlbeteiligung je Gruppe, neue Sitzverteilung | ansehen | Original (Wahl, neue Sitzverteilung), UI-To-do |
| Regierungsbildung | 3 bis 4 Wochen nach der Wahl | Sondierung, jede Partei markiert jede Kombination mit 61 Sitzen mit ja oder nein, Tolerierer mit tolerieren oder nein, alle Markierungen öffentlich, dazu die Stufe je Parteienpaar (koalieren, tolerieren lassen, nichts). Empfehlungen an den Präsidenten, Auftrag und Fristen, Phase und Versuch (Kandidat 1, Versuch 2 von 3) | Markierungen vor jedem Versuch umstellen, empfehlen | Ablauf der Regierungsbildung, UI-To-do |
| Verhandlungsfenster | Koalition verhandeln, in drei Fassungen | nicht beteiligt sieht die Liste mit allen Markierungen, wer verhandelt, welche Kombination er versucht und was herauskommt. Partner sieht je Versuch das Angebot an die eigene Partei. Verhandler sieht die übrigen Optionen mit Farbe und Erfolgschance und je Partner die Antwort, höchstens 2 Runden Gegenangebote je Versuch. Für alle die Vorschau der Verteilung der übrigen Ressorts und des erwarteten Ärgers der Wähler, keine Zahlen beim Angebot, nur Farben | annehmen, Gegenangebot (Wunschressort, Koalitionsgesetz oder mehr Gewicht), ablehnen, als Verhandler Angebot je Partner bauen, Rotation vereinbaren | Ablauf der Regierungsbildung, Angebote und Antworten, Verteilung der übrigen Ressorts, Lager und Unvereinbarkeiten, UI-To-do |
| Nachverhandlung und Erweiterung | Koalition ergänzen | wie bei der Regierungsbildung. Der Ministerpräsident sieht die Optionen mit Farbe und Erfolgschance, eine Partei außerhalb das Angebot, ein alter Partner die Vorschau seiner neuen Summe. Knopf für den Ministerpräsidenten, solange die Mehrheit fehlt, und bei knapper Mehrheit für die Erweiterung (fable 94). Gespräche über einen Eintritt kosten schon vorher (fable 95), der Inhalt zählt als Unterschied mit und ohne die Partei (fable 105) | verhandeln | Angebote und Antworten, UI-To-do |
| Verhandlungen zwischen Parteien | Anschluss und Fusion | kommen ohne Stichtag als Nachricht und öffnen das Verhandlungsfenster mit Plätzen, Chef, Zusage und Gesetz. Unter Computerparteien nur als Meldung | anbieten, antworten | Verhandlungen zwischen Parteien, UI-To-do |
| Präsidentenwahl | alle 7 Jahre in der Knesset | erst die Nominierung (Parteien ab 10 Sitzen), 4 Wochen später die Wahl. Dazwischen wie bei Abstimmungen, wer voraussichtlich wen wählt | Kandidaten nominieren | Präsidentenwahl, UI-To-do |
| Kommunalwahl | Wahlen in Städten und Regionalräten | Ergebnisbildschirm je Wahl, bei der Option „an einem Tag“ gemeinsam für alle. Bürgermeisterwahl und Stichwahl. Verhandlungsfenster der Stadträte mit Vize-Bürgermeister, nur wo der Spieler den Bürgermeister stellt, die Mehrheit entscheidet oder ein lokales Bündnis eingehen will, sonst eine Nachricht mit den Ratskoalitionen. Beim Pokern ein Gegenangebot mit dem Hinweis „pokert“ ohne echte Farbe | als Verhandler nachgeben, ablehnen oder andere Option | Kommunalwahlen und Regionen, UI-To-do |

## Archiv und Editor

| Bildschirm | Zweck | Inhalt | Was der Spieler tut | Quelle |
| --- | --- | --- | --- | --- |
| Statistik und Chroniken | Geschichte des Spiels | Chronik je Partei (Gründung, Vorsitzende, Wahlergebnisse, Regierungsbeteiligungen, Fusionen, Abspaltungen, Auflösung), Regierungen (Kabinett, Ministerpräsident, Parteien, Minister, Dauer, Art des Endes), Ämterlisten (Präsidenten, Ministerpräsidenten, Bürgermeister je Stadt), Wahlen mit Abkommen und gemeinsamen Listen, Archiv der Umfragen mit Verläufen | ansehen | Chroniken, Umfragen, UI-To-do |
| Editor | Startdaten ändern | Startstufe der Sperrklausel, Felder für Heimatstadt, Parteityp, Wunschressorts, Beziehungen, Wählergruppen, Gesetze, Milieu-Verhältnisse und Kerninteressen | bearbeiten | UI-To-do |

## Bilder und Sonderfälle

| Punkt | Inhalt | Quelle |
| --- | --- | --- |
| Grafiken | Flaggen, Parteilogos und Porträts für Israel, Menübilder der Ressorts | UI-To-do |
| gemeinsamer Staat | Staatsname und Flagge änderbar, wenn der gemeinsame Staat beschlossen ist (Name eingeben, Flagge aus wenigen Entwürfen wählen) | UI-To-do |
| zurückgestellt | zweiter Stimmzettel für die Direktwahl des Ministerpräsidenten, erst mit der zurückgestellten Idee | UI-To-do |

## Offene Fragen

Das Doc legt bei diesen Punkten nicht fest, ob und wo sie angezeigt werden.

| Frage | Vorschlag |
| --- | --- |
| Kennzahlen des Landes (Wirtschaft mit Leitzins, Staatshaushalt, Sicherheitslage je Region, Wohnpreise, Bevölkerung). Das UI-To-do nennt nur „Anzeige der Wirtschaft“ | im Ressort, das sie bewegt, und gesammelt in einem Bildschirm Lage des Landes |
| Rat oder Rabbiner einer Partei | in der Parteizentrale, der Rabbiner auch im Politikerprofil des Politikers, an dem er hängt |
| Flügel je Milieu und ihre Verschiebung (fable 65 und 77) | im Milieubildschirm mit Anteil und Verlauf |
| Beliebtheit der Chefs folgt den Umfragen (fable 91 und 104) | Verlauf der Beliebtheit im Politikerprofil |
| Terminübersicht | Kalender mit Knessetwahl, Kommunalwahlen je Bezirk, Stichtag, Ereignis Listen, Stimmteilungsabkommen, jährlicher Bestätigung und Präsidentenwahl |
| Tolerieren mit Gegenleistung je jährlicher Bestätigung (Folgeauftrag zu v11, noch nicht gebaut) | im Fenster der jährlichen Bestätigung, sobald gebaut |

---

<!-- Seite Theorie -->
# Theorie

## Theoretischer Unterbau

Jedes System im Mod stützt sich auf eine Theorie aus der Politikwissenschaft. Kommt ein neues System dazu, wird sein Unterbau hier eingetragen.

| Baustein im Mod | Theorie | Literatur |
| --- | --- | --- |
| Milieus | Konfliktlinien (Cleavages) prägen dauerhafte Wählerbindungen. In Israel sind das vor allem Nation, Religion und Staat, Herkunft, Klasse sowie Zentrum und Peripherie | Lipset und Rokkan 1967, Horowitz und Lissak 1989 |
| Säkulares Zentrum und Säkulare Peripherie | Zentrum-Peripherie-Konfliktlinie, Vorherrschaft und Niedergang der Achusalim | Kimmerling 2001 |
| Lagerwahl und Identität | kollektive Identität bestimmt in Israel die Wahl stärker als einzelne Sachfragen | Shamir und Arian 1999 |
| Nation | nationale Konfliktlinie zwischen jüdischer Mehrheit und arabischer Minderheit, Israel als ethnische Demokratie | Smooha 1997, Horowitz und Lissak 1989 |
| Kerninteressen | Eigeninteresse wirkt anders als symbolische Politik und Weltbild | Sears und Funk 1991 |
| Lebenslagen | Konfliktlinie zwischen Arbeit und Kapital als Eigeninteresse neben dem Weltbild auf der Achse Wirtschaft | Lipset und Rokkan 1967, Sears und Funk 1991 |
| Lebenslagen und Regierung | Wähler urteilen eher nach der Lage des Landes als nach dem eigenen Geldbeutel | Kinder und Kiewiet 1981 |
| Bonus für das Einbringen | in Koalitionen bekommt vor allem die Partei des Regierungschefs Erfolge zugerechnet | Duch und Stevenson 2008 |
| Quadratische Abstände | im räumlichen Modell wächst der Nutzenverlust mit dem Quadrat des Abstands | Enelow und Hinich 1984 |
| Milieu-Verhältnisse und Lager | soziale Identität und Abgrenzung von der Fremdgruppe, Polarisierung aus Abneigung statt aus Sachfragen | Tajfel und Turner 1979, Iyengar, Sood und Lelkes 2012 |
| Wahlentscheidung | Ann-Arbor-Modell aus Parteiidentifikation, Kandidat und Sachfragen | Campbell, Converse, Miller und Stokes 1960 |
| Parteiidentifikation | Bindung als laufende Bilanz früherer Wahlentscheidungen, in Mehrparteiensystemen an mehrere Parteien zugleich | Fiorina 1981, van der Eijk und andere 2006 |
| Erbe der Bindung | Eltern geben ihre Parteibindung an die Kinder weiter, abgeschwächt | Jennings und Niemi 1968 |
| Beliebtheit | Valenz, also Eigenschaften eines Kandidaten, die Wähler unabhängig von ihrer Position schätzen, wirkt neben dem Abstand auf den Achsen. Gemeint ist Eignung, nicht Sympathie, schnelle Urteile über Kompetenz sagten etwa 70 % der Wahlen zum US-Kongress voraus | Stokes 1963, Schofield und Sened 2006 (mit Daten zu Israel), Todorov und andere 2005 |
| Nähe auf den Achsen | räumliches Modell, Wähler wählen die nächstgelegene Partei | Downs 1957 |
| Feste Stufen auf den Achsen | Ankerbeschreibungen machen Werte vergleichbar, über Parteien, Politiker und Gesetze hinweg | King, Murray, Salomon und Tandon 2004 |
| Schmerzgrenze | Akzeptanzbereich, außerhalb dessen eine Partei unwählbar ist | Rabinowitz und Macdonald 1989 |
| Stufen der Achsen bei Milieus | je wichtiger ein Thema, desto größer der abgelehnte Bereich, die Schmerzgrenze wird also enger | Sherif und Hovland 1961 |
| Stufen der Achsen bei Parteien | Parteien setzen auf Themen, die sie besitzen, und haben je Achse eine Position und eine eigene Wichtigkeit | Petrocik 1996, Budge und Farlie 1983, Laver und Hunt 1992 |
| Wahrscheinlichkeit statt nächster Partei | probabilistische Wahlmodelle (Logit) | McFadden 1974 |
| Pragmatisch, prinzipientreu, kompromisslos und Boykott | Abwanderung, Widerspruch und Loyalität als Reaktion auf Unzufriedenheit | Hirschman 1970 |
| Wahlbeteiligung und Mobilisierung | Nutzen der eigenen Stimme und Mobilisierung über soziale Netzwerke | Riker und Ordeshook 1968, Rosenstone und Hansen 1993 |
| Abbau der Werbewirkung | Werbung wirkt stark, aber nur kurz, nach ein bis zwei Wochen ist die Wirkung fast verschwunden | Gerber, Gimpel, Green und Shaw 2011 |
| bleibender Rest der Werbewirkung | der Großteil verfliegt schnell, ein kleiner Teil hält | Hill, Lo, Vavreck und Zaller 2013 |
| Wirkung des Wahlkampfs | in 49 Feldexperimenten kaum Überzeugungswirkung zwischen zwei Lagern, in Israel große späte Wechsel zwischen Nachbarparteien | Kalla und Broockman 2018, JTA 2015, Middle East Forum 2026 |
| Drohung gegen ein Kerninteresse | der Wunsch, eine drohende ungewollte Änderung der Politik abzuwenden, treibt zur Beteiligung | Miller und Krosnick 2004 |
| Wichtigkeit einer Achse | Agenda-Setting durch Medien und Ereignisse | McCombs und Shaw 1972 |
| Kennzahlen machen Gesetze zum Thema | echte Zustände bestimmen mit, welche Themen wichtig sind | Behr und Iyengar 1985 |
| Defizit und Wiederwahl | in entwickelten Demokratien senken Defizite die Chance der Regierung auf Wiederwahl | Brender und Drazen 2008 |
| Prioritäten der Parteien | Koalitionsverträge schreiben die wichtigsten Gesetze der Partner fest | Müller und Strøm 2008 |
| Aktuelle Themen | Priming, was in den Nachrichten ist, zählt bei der Bewertung von Parteien stärker | Iyengar und Kinder 1987 |
| Neutrale Haltung ohne Abzug | Wähler bestrafen unklare Haltungen kaum | Tomz und Van Houweling 2009 |
| Parteitypen | Parteien streben nach Stimmen, Ämtern und Inhalten, der Typ sagt, was sie im Konflikt opfern | Strøm 1990, Müller und Strøm 1999 |
| Flügel | Aktive und mittlere Parteiebene sind ideologischer als Wähler und Führung | May 1973 |
| Politikertypen | Politiker streben wie Parteien nach Ämtern, Inhalten oder Stimmen, daraus folgen Treue, Wechsel und Abspaltung | Strøm 1990, Müller und Strøm 1999 |
| Koalitionsbildung | kleinste Gewinnkoalition und Koalition aus benachbarten Parteien | Riker 1962, Axelrod 1970 |
| Unverzichtbare Partei verlangt das Amt des Ministerpräsidenten | wer für die Mehrheit den Ausschlag gibt, hat mehr Macht, als seine Sitze zeigen | Shapley und Shubik 1954 |
| Ressortverteilung | Ressorts etwa im Verhältnis der Sitze, Ressorts als Hebel für Politik | Gamson 1961, Laver und Shepsle 1996 |
| Vorauswahl | Wähler ziehen nur einen Teil der Parteien überhaupt in Betracht, Parteien einer verhassten Gruppe fallen vorher heraus | Oscarsson und Rosema 2019, Shamir und Arian 1999 |
| Bündelregel | Ansichten sind bei den Engagierten stärker gebündelt, in Israel bündelt die Links-rechts-Achse Sicherheit, Nation und Religion, kaum die Wirtschaft | Converse 1964, Shamir und Arian 1999 |
| Streuung je Milieu | wer nicht mehr übereinstimmt, verlässt eine Gemeinschaft, wenn er kann. Gemeinschaften, die man verlassen kann, bleiben einheitlicher | Hirschman 1970 |
| Kandidaten aus dem Milieu und regionales Personal | persönliche Stimmen für Kandidaten, die die eigene Gemeinschaft vertreten, und mehr Stimmen in der Heimat eines Kandidaten | Cain, Ferejohn und Fiorina 1987, Key 1949 |
| Klientelregel und Ausnahmen nach Person | Klientelparteien und Patronage tauschen Stimmen gegen Leistungen für eine bestimmte Gruppe | Kitschelt und Wilkinson 2007 |
| Abzug für Abneigung | Abneigung gegen die Fremdgruppe senkt die Bereitschaft, ihre Parteien zu wählen | Tajfel und Turner 1979, Iyengar, Sood und Lelkes 2012 |
| Bedrohung | ein Wert für Fähigkeit und Absicht des Gegners zusammen, er steuert Häufigkeit und Schwere der Zwischenfälle | Singer 1958 |
| Sicherheitslage je Region | Raketen und Anschläge verschieben Stimmen nach rechts, am stärksten dort, wo sie treffen können | Getmansky und Zeitzoff 2014, Berrebi und Klor 2008 |
| Außenbeziehungen | Regierungen verhandeln zugleich mit dem Ausland und daheim, beide Ebenen schränken sich gegenseitig ein | Putnam 1988 |
| Abwanderung | wer unzufrieden ist und gehen kann, wandert ab, statt zu widersprechen | Hirschman 1970 |
| Rote Linien | Staaten und Gruppen reagieren auf erkennbar feindliche Absichten, nicht nur auf Macht | Walt 1987 |
| Störer bei Friedensverhandlungen | Extremisten greifen an, wenn eine Einigung näher rückt | Kydd und Walter 2002 |
| Militäreinsatz | Einsätze schwächen den Gegner nur auf Zeit und schaffen Ruhephasen, danach rüstet er wieder auf | Inbar und Shamir 2014 |
| Unterstützer | Staaten wie der Iran rüsten Gruppen wie Hisbollah und Hamas auf und bestimmen so mit, wie gefährlich sie sind | Byman 2005 |
| Innere Spannung | Unruhen entstehen, wenn eine Gruppe ihre Erwartungen verletzt sieht, egal auf welcher Seite | Gurr 1970 |
| Gesetze mit Stufen | räumliches Modell auf das einzelne Gesetz angewandt, der Nutzenverlust wächst mit dem Quadrat des Abstands zur Wunschstufe | Downs 1957, Enelow und Hinich 1984 |
| Verluste im Einsatz | die Zustimmung zu einem Krieg sinkt mit der Summe der Toten, bei den ersten am stärksten | Mueller 1973 |
| Öffentliche Diplomatie | weiche Macht wirkt nur begrenzt, die eigene Politik zählt mehr als die Werbung dafür | Nye 2004 |
| Kerninteressen mit Betrag | Bewertung nach einem Bezugspunkt, Verluste wiegen etwa doppelt so schwer wie gleich große Gewinne | Kahneman und Tversky 1979 |
| Regierung in Washington | je länger eine Partei das Weiße Haus hält, desto eher gewinnt die andere die nächste Wahl | Abramowitz 1988 |
| Krieg mit Ägypten und Jordanien | Herrscher wiegen Gefahren für ihre Macht im Inneren schwerer als äußere, der Frieden hält, solange ein Krieg für sie das größere Risiko ist | David 1991 |
| Krieg und Wahlen in den USA | ein Krieg kostet die Partei des Präsidenten Stimmen, je mehr eigene Tote, desto mehr | Karol und Miguel 2007 |
| Richterwahl und Gerichte | eine Elite, die ihre Mehrheit schwinden sieht, stärkt die Gerichte, um ihre Stellung zu sichern, ihre Gegner greifen sie deshalb an | Hirschl 2004 |
| Todesstrafe | eine abschreckende Wirkung der Todesstrafe ist nicht belegt | National Research Council 2012 |
| Proteste | Gruppen protestieren, wenn sie einen Verlust sehen und organisiert genug sind, ihn sichtbar zu machen | McCarthy und Zald 1977 |
| Wechsel zwischen Milieus | wer existenziell sicher ist, wird im Schnitt weniger religiös, religiöse Gruppen wachsen trotzdem über mehr Kinder | Norris und Inglehart 2004 |
| Anteile über Anerkennung | wer sich vom Staat gerecht behandelt fühlt, erkennt dessen Entscheidungen eher an und wird kompromissbereiter | Tyler 1990 |
| Freude und Ärger nach Anteilen | wer heilige Werte hat, reagiert auf Haltung statt auf Ergebnisse, materielle Angebote verstärken die Ablehnung | Ginges und andere 2007 |
| Laune bei der Wahl | Regierungsparteien verlieren im Schnitt 2 bis 3 Punkte je Legislatur (Kosten des Regierens) | Nannestad und Paldam 1999, Cuzán 2022 |
| Erfolg radikaler Parteien | nach dem Einzug ins Parlament zeigen Anhänger ihre Unterstützung offener, ihre Haltung bleibt | Valentim 2021 |
| Geburten | finanzielle Anreize wie das Kindergeld verändern die Zahl der Geburten messbar | Cohen, Dehejia und Romanov 2013 |
| Gegenreaktion | eine Politik, die eine Gruppe bedroht, mobilisiert sie stärker als die Aussicht auf Erfolge, und Wähler wollen weniger von einer Politik, die lange in eine Richtung läuft (Thermostat) | Miller und Krosnick 2004, Wlezien 1995 |
| Erstwähler | die Bindung an Parteien wächst mit den Jahren, Einstellungen sind in jungen Jahren beweglich und verfestigen sich danach | Converse 1969, Krosnick und Alwin 1989 |
| Sammlung hinter der Regierung | nach einem Angriff stellt sich die Bevölkerung hinter die Regierung, je schwerer der Angriff, desto breiter | Mueller 1973 |

### Literatur

- Abramowitz, Alan I. (1988), An Improved Model for Predicting Presidential Election Outcomes. PS: Political Science and Politics 21 (4).
- Axelrod, Robert (1970), Conflict of Interest. Chicago, Markham.
- Behr, Roy L. und Iyengar, Shanto (1985), Television News, Real-World Cues, and Changes in the Public Agenda. Public Opinion Quarterly 49 (1).
- Brender, Adi und Drazen, Allan (2008), How Do Budget Deficits and Economic Growth Affect Reelection Prospects? Evidence from a Large Panel of Countries. American Economic Review 98 (5).
- Berrebi, Claude und Klor, Esteban F. (2008), Are Voters Sensitive to Terrorism? Direct Evidence from the Israeli Electorate. American Political Science Review 102 (3).
- Budge, Ian und Farlie, Dennis J. (1983), Explaining and Predicting Elections. Issue Effects and Party Strategies in Twenty-Three Democracies. London, Allen and Unwin.
- Byman, Daniel (2005), Deadly Connections. States that Sponsor Terrorism. Cambridge, Cambridge University Press.
- Cain, Bruce, Ferejohn, John und Fiorina, Morris (1987), The Personal Vote. Constituency Service and Electoral Independence. Cambridge (MA), Harvard University Press.
- Campbell, Angus, Converse, Philip E., Miller, Warren E. und Stokes, Donald E. (1960), The American Voter. New York, Wiley.
- Cohen, Alma, Dehejia, Rajeev und Romanov, Dmitri (2013), Financial Incentives and Fertility. Review of Economics and Statistics 95 (1).
- Converse, Philip E. (1964), The Nature of Belief Systems in Mass Publics. In Apter, David E. (Hg.), Ideology and Discontent. New York, Free Press.
- Converse, Philip E. (1969), Of Time and Partisan Stability. Comparative Political Studies 2 (2).
- David, Steven R. (1991), Explaining Third World Alignment. World Politics 43 (2).
- Downs, Anthony (1957), An Economic Theory of Democracy. New York, Harper.
- Duch, Raymond M. und Stevenson, Randolph T. (2008), The Economic Vote. How Political and Economic Institutions Condition Election Results. Cambridge, Cambridge University Press.
- Eijk, Cees van der, Brug, Wouter van der, Kroh, Martin und Franklin, Mark (2006), Rethinking the Dependent Variable in Voting Behavior. On the Measurement and Analysis of Electoral Utilities. Electoral Studies 25 (3).
- Enelow, James M. und Hinich, Melvin J. (1984), The Spatial Theory of Voting. An Introduction. Cambridge, Cambridge University Press.
- Fiorina, Morris P. (1981), Retrospective Voting in American National Elections. New Haven, Yale University Press.
- Gamson, William A. (1961), A Theory of Coalition Formation. American Sociological Review 26 (3).
- Getmansky, Anna und Zeitzoff, Thomas (2014), Terrorism and Voting. The Effect of Rocket Threat on Voting in Israeli Elections. American Political Science Review 108 (3).
- Ginges, Jeremy, Atran, Scott, Medin, Douglas und Shikaki, Khalil (2007), Sacred Bounds on Rational Resolution of Violent Political Conflict. Proceedings of the National Academy of Sciences 104 (18).
- Gurr, Ted Robert (1970), Why Men Rebel. Princeton, Princeton University Press.
- Hirschl, Ran (2004), Towards Juristocracy. The Origins and Consequences of the New Constitutionalism. Cambridge (MA), Harvard University Press.
- Hirschman, Albert O. (1970), Exit, Voice, and Loyalty. Cambridge (MA), Harvard University Press.
- Horowitz, Dan und Lissak, Moshe (1989), Trouble in Utopia. The Overburdened Polity of Israel. Albany, SUNY Press.
- Inbar, Efraim und Shamir, Eitan (2014), Mowing the Grass. Israel's Strategy for Protracted Intractable Conflict. Journal of Strategic Studies 37 (1).
- Iyengar, Shanto und Kinder, Donald R. (1987), News That Matters. Television and American Opinion. Chicago, University of Chicago Press.
- Iyengar, Shanto, Sood, Gaurav und Lelkes, Yphtach (2012), Affect, Not Ideology. A Social Identity Perspective on Polarization. Public Opinion Quarterly 76 (3).
- Jennings, M. Kent und Niemi, Richard G. (1968), The Transmission of Political Values from Parent to Child. American Political Science Review 62 (1).
- Kahneman, Daniel und Tversky, Amos (1979), Prospect Theory. An Analysis of Decision under Risk. Econometrica 47 (2).
- Key, V. O. (1949), Southern Politics in State and Nation. New York, Knopf.
- Kimmerling, Baruch (2001), Ketz Shilton HaAchusalim (Das Ende der Herrschaft der Achusalim). Jerusalem, Keter.
- Kinder, Donald R. und Kiewiet, D. Roderick (1981), Sociotropic Politics. The American Case. British Journal of Political Science 11 (2).
- King, Gary, Murray, Christopher J. L., Salomon, Joshua A. und Tandon, Ajay (2004), Enhancing the Validity and Cross-Cultural Comparability of Measurement in Survey Research. American Political Science Review 98 (1).
- Kitschelt, Herbert und Wilkinson, Steven I. (Hg.) (2007), Patrons, Clients, and Policies. Patterns of Democratic Accountability and Political Competition. Cambridge, Cambridge University Press.
- Karol, David und Miguel, Edward (2007), The Electoral Cost of War. Iraq Casualties and the 2004 U.S. Presidential Election. Journal of Politics 69 (3).
- Krosnick, Jon A. und Alwin, Duane F. (1989), Aging and Susceptibility to Attitude Change. Journal of Personality and Social Psychology 57 (3).
- Kydd, Andrew und Walter, Barbara F. (2002), Sabotaging the Peace. The Politics of Extremist Violence. International Organization 56 (2).
- Laver, Michael und Hunt, W. Ben (1992), Policy and Party Competition. New York, Routledge.
- Laver, Michael und Shepsle, Kenneth A. (1996), Making and Breaking Governments. Cambridge, Cambridge University Press.
- Lipset, Seymour M. und Rokkan, Stein (1967), Cleavage Structures, Party Systems, and Voter Alignments. In dies. (Hg.), Party Systems and Voter Alignments. New York, Free Press.
- May, John D. (1973), Opinion Structure of Political Parties. The Special Law of Curvilinear Disparity. Political Studies 21 (2).
- McCarthy, John D. und Zald, Mayer N. (1977), Resource Mobilization and Social Movements. A Partial Theory. American Journal of Sociology 82 (6).
- McCombs, Maxwell E. und Shaw, Donald L. (1972), The Agenda-Setting Function of Mass Media. Public Opinion Quarterly 36 (2).
- McFadden, Daniel (1974), Conditional Logit Analysis of Qualitative Choice Behavior. In Zarembka, Paul (Hg.), Frontiers in Econometrics. New York, Academic Press.
- Miller, Joanne M. und Krosnick, Jon A. (2004), Threat as a Motivator of Political Activism. A Field Experiment. Political Psychology 25 (4).
- Mueller, John E. (1973), War, Presidents and Public Opinion. New York, Wiley.
- Müller, Wolfgang C. und Strøm, Kaare (Hg.) (1999), Policy, Office, or Votes? How Political Parties in Western Europe Make Hard Decisions. Cambridge, Cambridge University Press.
- Müller, Wolfgang C. und Strøm, Kaare (2008), Coalition Agreements and Cabinet Governance. In Strøm, Kaare, Müller, Wolfgang C. und Bergman, Torbjörn (Hg.), Cabinets and Coalition Bargaining. Oxford, Oxford University Press.
- National Research Council (2012), Deterrence and the Death Penalty. Washington, National Academies Press.
- Norris, Pippa und Inglehart, Ronald (2004), Sacred and Secular. Religion and Politics Worldwide. Cambridge, Cambridge University Press.
- Nye, Joseph S. (2004), Soft Power. The Means to Success in World Politics. New York, PublicAffairs.
- Oscarsson, Henrik und Rosema, Martin (2019), Consideration Set Models of Electoral Choice. Theory, Method, and Application. Electoral Studies 57.
- Petrocik, John R. (1996), Issue Ownership in Presidential Elections, with a 1980 Case Study. American Journal of Political Science 40 (3).
- Putnam, Robert D. (1988), Diplomacy and Domestic Politics. The Logic of Two-Level Games. International Organization 42 (3).
- Rabinowitz, George und Macdonald, Stuart E. (1989), A Directional Theory of Issue Voting. American Political Science Review 83 (1).
- Riker, William H. (1962), The Theory of Political Coalitions. New Haven, Yale University Press.
- Riker, William H. und Ordeshook, Peter C. (1968), A Theory of the Calculus of Voting. American Political Science Review 62 (1).
- Rosenstone, Steven J. und Hansen, John Mark (1993), Mobilization, Participation, and Democracy in America. New York, Macmillan.
- Schofield, Norman und Sened, Itai (2006), Multiparty Democracy. Elections and Legislative Politics. Cambridge, Cambridge University Press.
- Sears, David O. und Funk, Carolyn L. (1991), The Role of Self-Interest in Social and Political Attitudes. Advances in Experimental Social Psychology 24.
- Shamir, Michal und Arian, Asher (1999), Collective Identity and Electoral Competition in Israel. American Political Science Review 93 (2).
- Shapley, Lloyd S. und Shubik, Martin (1954), A Method for Evaluating the Distribution of Power in a Committee System. American Political Science Review 48 (3).
- Sherif, Muzafer und Hovland, Carl I. (1961), Social Judgment. Assimilation and Contrast Effects in Communication and Attitude Change. New Haven, Yale University Press.
- Singer, J. David (1958), Threat-Perception and the Armament-Tension Dilemma. Journal of Conflict Resolution 2 (1).
- Smooha, Sammy (1997), Ethnic Democracy. Israel as an Archetype. Israel Studies 2 (2).
- Stokes, Donald E. (1963), Spatial Models of Party Competition. American Political Science Review 57 (2).
- Strøm, Kaare (1990), A Behavioral Theory of Competitive Political Parties. American Journal of Political Science 34 (2).
- Tajfel, Henri und Turner, John C. (1979), An Integrative Theory of Intergroup Conflict. In Austin, William G. und Worchel, Stephen (Hg.), The Social Psychology of Intergroup Relations. Monterey, Brooks/Cole.
- Tomz, Michael und Van Houweling, Robert P. (2009), The Electoral Implications of Candidate Ambiguity. American Political Science Review 103 (1).
- Tyler, Tom R. (1990), Why People Obey the Law. New Haven, Yale University Press.
- Walt, Stephen M. (1987), The Origins of Alliances. Ithaca, Cornell University Press.
- Wlezien, Christopher (1995), The Public as Thermostat. Dynamics of Preferences for Spending. American Journal of Political Science 39 (4).

---

<!-- Seite Startdaten Personen 2015 -->

# Startdaten Personen 2015 (Entwurf für Schritt 5)

Start ist Anfang Januar 2015. Die Knesset hat sich im Dezember 2014 aufgelöst, gewählt wird am 17. März. Bis zur neuen Regierung regiert die Übergangsregierung aus Likud, Yisrael Beiteinu und Jüdischem Heim mit 43 Sitzen. Die Ressorts der entlassenen und zurückgetretenen Minister von Yesh Atid und Hatnua bleiben unbesetzt, der Ministerpräsident führt sie mit, so wie Netanyahu die Finanzen vom 2. Dezember 2014 bis zum 14. Mai 2015 (Wikipedia). Ein Politiker hat trotzdem nur ein Amt, Bennett war in echt auch für Religionsangelegenheiten zuständig, im Spiel nur für Wirtschaft und Soziales. Oppositionsführer ist nach der Regel der Chef der größten Oppositionsfraktion, also Lapid mit 19 Sitzen. Die Beliebtheit steht seit v238 für das Ansehen bei den Wählern, für die die Partei in Frage kommt (siehe Bekanntheit und Beliebtheit). Die Werte hier sind noch nach Sympathie gesetzt und werden im Verlaufstest neu gesetzt, Lieberman ist schon umgestellt. Jede Partei bekommt so viele Politiker wie ihre Zielzahl, also die Hälfte ihrer Sitze und mindestens 1, dazu kommen die Bürgermeister. Vier kleine Parteien haben 2, weil dort eine spätere Hauptfigur sitzt (Raam mit Abbas, Balad mit Zoabi, Tkuma mit Smotrich, Otzma mit Ben-Gvir). Otzma hat dazu Gopstein, der als Chef von Lehava schon Mitglied war, und beim Likud steht Glick, der 2015 auf Platz 33 der Liste kandidierte. Unsichere Angaben sind mit (S) markiert. Vize-Bürgermeister und Vorsitzende der Regionalräte entstehen über den Bedarf mit den kommunalen Startdaten in Schritt 10.

| Amt Januar 2015 | Politiker | Partei |
| --- | --- | --- |
| Ministerpräsident und Amt des Ministerpräsidenten | Netanyahu | Likud |
| Finanzen | unbesetzt, der Ministerpräsident führt es mit |  |
| Verteidigung | Ya'alon | Likud |
| Außen | Lieberman | Yisrael Beiteinu |
| Bildung | unbesetzt, der Ministerpräsident führt es mit |  |
| Gesundheit | unbesetzt, der Ministerpräsident führt es mit |  |
| Wirtschaft und Soziales | Bennett | Jüdisches Heim |
| Inneres | Erdan | Likud |
| Justiz | unbesetzt, der Ministerpräsident führt es mit |  |
| Bau, Verkehr und Infrastruktur | Katz | Likud |
| Religionsangelegenheiten | unbesetzt, der Ministerpräsident führt es mit |  |
| Oppositionsführer | Lapid | Yesh Atid |
| Staatspräsident | Rivlin | parteilos |
| Bürgermeister | Barkat (Jerusalem), Huldai (Tel Aviv-Jaffa), Zeibert (Bnei Brak), Tzur (Rischon LeZion), Braverman (Petach Tikwa), Feirberg (Netanja), Yahav (Haifa), Sallam (Nazareth), Lasri (Aschdod), Danilovich (Be'er Scheva) | Likud, Kulanu, Yesh Atid, UTJ und Raam |

| Punkt | Regel |
| --- | --- |
| Bürgermeister ohne Partei | sieben der zehn liefen 2013 mit eigenen Stadtlisten, bei Lasri ist die Partei unsicher. Sie bekommen die Startpartei, die ihnen auf den Achsen am nächsten liegt, gemessen wie beim Anwerben als Summe der Abstände. So kommen Barkat zum Likud, Huldai und Yahav zu Yesh Atid, Lasri, Tzur, Braverman und Danilovich zu Kulanu und Sallam zu Raam. Rivlin bleibt als Präsident parteilos |
| Außen | Netanyahu hielt das Außenministerium 2015 selbst. Weil im Spiel jeder nur ein Amt hat, bekommt es Hotovely, die es als Vize-Ministerin führte |
| Lieberman | kam schon 1978, also vor 1989, zählt aber als Russischsprachiger, weil Yisrael Beiteinu als Personenpartei ihr Zielmilieu aus ihm ableitet |
| Spannen | alle liegen in der Spanne ihres Milieus, damit das Spiel solche Politiker auch selbst erzeugen kann. Wo nötig, ist das Milieu gewechselt oder ein Wert an den Rand der Spanne gesetzt. Ausreißer sind Elkin als religiöser Siedler unter den Russischsprachigen und Khenin als jüdischer Kommunist (siehe Ausreißer). Einzige Ausnahme ist Feiglin, weil Zehut selbst außerhalb aller Spannen liegt. Für die säkulare Rechte aus dem Zentrum gibt es kein Milieu, dessen Spanne bei Sicherheit reicht dort nur bis +40. Netanyahu, Sa'ar, Levin, Danon, Shaked, Barkat und Rivlin stehen deshalb bei den Traditionellen, Ya'alon, Steinitz, Galant und Tzur bei der Peripherie. Bei der Wirtschaft reichen die Spannen bis +60, nur Shaked steht deshalb bei +60 statt +70 |
| Rat | Shas, UTJ und Raam (siehe Chef) |
| Abkühlung | Gantz darf bis Februar 2018 weder eintreten noch gründen |
| Ruhestand | Peres startet im Ruhestand, sein Tod kommt wie bei allen über die Chance nach Alter |
| Ereignisse | Rücktritte, Ämterwechsel und Todesfälle von Politikern sind keine festen Ereignisse, sie entstehen im Spiel |

#### Fiktive Namen der Startpolitiker (Schritt 11)

Jeder Politiker der Startdaten bekommt einen fiktiven Namen, der zu Milieu und Geschlecht passt, wo es ging mit denselben Anfangsbuchstaben. Namen bekannter echter Personen sind vermieden. Alle Werte der Tabellen unten bleiben, nur der Name wechselt. Begründungen im Doc behalten die echten Namen, weil sie die echte Geschichte erzählen (Schritt 11 Startpolitiker fiktiv v1).

| echt | fiktiv | Partei (fiktiv) |
| --- | --- | --- |
| Benjamin Netanyahu | Boaz Nachmani | Maoz |
| Moshe Ya'alon | Menachem Yardeni | Maoz |
| Tzipi Hotovely | Tehila Harari | Maoz |
| Silvan Shalom | Shaul Saadon | Maoz |
| Gilad Erdan | Gil Elkayam | Maoz |
| Yisrael Katz | Yigal Kaspi | Maoz |
| Yuval Steinitz | Yoram Shaltiel | Maoz |
| Miri Regev | Merav Rokach | Maoz |
| Ze'ev Elkin | Zakhar Elman | Maoz |
| Yariv Levin | Yaron Lavi | Maoz |
| Danny Danon | Dudi Dror | Maoz |
| Ayoob Kara | Anwar Kabalan | Maoz |
| Gideon Sa'ar | Gadi Segev | Maoz |
| Yehuda Glick | Yedidya Gilboa | Maoz |
| Miriam Feirberg | Malka Friedler | Maoz |
| Nir Barkat | Nadav Bar-Or | Maoz |
| Isaac Herzog | Ilan Horesh | HaPoalim |
| Shelly Yachimovich | Shira Yanai | HaPoalim |
| Amir Peretz | Avner Pinto | HaPoalim |
| Eitan Cabel | Eyal Kaduri | HaPoalim |
| Stav Shaffir | Sivan Shefer | HaPoalim |
| Itzik Shmuli | Ido Shalev | HaPoalim |
| Omer Bar-Lev | Oded Bar-Natan | HaPoalim |
| Merav Michaeli | Maya Mendel | HaPoalim |
| Erel Margalit | Eran Matalon | HaPoalim |
| Saleh Saad | Sami Salameh | HaPoalim |
| Yair Lapid | Yoav Linder | Machar |
| Ofer Shelah | Oren Shefi | Machar |
| Yael German | Yardena Gutman | Machar |
| Meir Cohen | Moti Carmi | Machar |
| Yaakov Peri | Yosef Paz | Machar |
| Ron Huldai | Rami Hadar | Machar |
| Yona Yahav | Yechiel Yanuv | Machar |
| Yehiel Lasri | Yaakov Lugasi | Kol Echad |
| Moshe Kahlon | Meni Kadosh | Kol Echad |
| Yoav Galant | Yariv Gefen | Kol Echad |
| Avi Gabbay | Asher Gabso | Kol Echad |
| Eli Alalouf | Ezra Atiya | Kol Echad |
| Akram Hasson | Adel Hamoud | Kol Echad |
| Dov Tzur | Dani Tzarfati | Kol Echad |
| Itzik Braverman | Ilan Bergman | Kol Echad |
| Ruvik Danilovich | Roni Davidov | Kol Echad |
| Aryeh Deri | Avraham Dadon | Keter Sfarad |
| David Azoulay | Daniel Ankri | Keter Sfarad |
| Yaakov Margi | Yehuda Mamane | Keter Sfarad |
| Naftali Bennett | Netanel Barzilai | HaBayit HaLeumi |
| Ayelet Shaked | Avital Shoham | HaBayit HaLeumi |
| Eli Ben-Dahan | Elazar Ben-Haim | HaBayit HaLeumi |
| Avigdor Lieberman | Arkady Lebedev | Artzeinu |
| Orly Levy | Ortal Lahav | Artzeinu |
| Hamad Amar | Hamza Asad | Artzeinu |
| Yaakov Litzman | Yosef Lefkowitz | Brit HaTorah |
| Moshe Gafni | Mordechai Grinfeld | Brit HaTorah |
| Hanoch Zeibert | Hillel Zilber | Brit HaTorah |
| Tzipi Livni | Talia Levanon | HaDerech |
| Yoel Hasson | Yuval Haikin | HaDerech |
| Zehava Gal-On | Zehavit Gilad | Oz |
| Tamar Zandberg | Tali Zilberstein | Oz |
| Ayman Odeh | Anwar Awad | Chashal |
| Dov Khenin | Danny Kaminer | Chashal |
| Abdullah Abu Ma'aruf | Atef Abu Shah | Chashal |
| Masud Ghnaim | Mahmoud Ghazawi | Shura |
| Mansour Abbas | Murad Agbaria | Shura |
| Ali Sallam | Adnan Sabbagh | Shura |
| Jamal Zahalka | Jamil Zidan | Watan |
| Haneen Zoabi | Hiba Zayed | Watan |
| Uri Ariel | Uriel Ashri | Hitchadshut |
| Bezalel Smotrich | Baruch Shalvi | Hitchadshut |
| Ahmad Tibi | Amin Tarabin | Nida |
| Eli Yishai | Eliyahu Yitzhaki | Magen Yehudi |
| Itamar Ben-Gvir | Itiel Bar-Gil | Magen Yehudi |
| Benzi Gopstein | Benny Gutfeld | Magen Yehudi |
| Moshe Feiglin | Matityahu Fein | Ribonut |
| Reuven Rivlin | Rafael Rubin | Präsident, parteilos |
| Gabi Ashkenazi | Gadi Avivi | parteilos |
| Benny Gantz | Barak Geva | parteilos |
| Ehud Barak | Eitan Brosh | parteilos |
| Avi Nissenkorn | Amos Nachtigal | parteilos |
| Raed Salah | Riyad Saadi | parteilos |
| Daphni Leef | Dana Lotan | parteilos |
| Shimon Peres | Shmuel Perlman | Ruhestand |

Personen je Partei

Likud, 30 Sitze, Zielzahl 15

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Benjamin Netanyahu | Ministerpräsident, Chef | Peripherie, Jerusalem, 1949 | Egoist, prinzipientreu, nachtragend | 99, 60 | +70 / +70 / +10 / +55 / +45 | Ministerpräsident 1996 bis 1999 und seit 2009 |
| Moshe Ya'alon | Verteidigung | Peripherie, Scharon und Schefela, 1950 | Überzeugter, prinzipientreu, nachtragend | 85, 55 | +75 / +55 / −30 / +35 / −20 | Generalstabschef 2002 bis 2005, Verteidigungsminister seit 2013 |
| Tzipi Hotovely | kein | Nationalreligiöse, Scharon und Schefela, 1978 | Überzeugter, kompromisslos, normal | 55, 45 | +85 / +75 / +40 / +40 / +60 | Vize-Außenministerin 2015, Netanyahu hielt das Ressort selbst |
| Silvan Shalom | kein | Traditionelle, Be'er Scheva, 1958 | Karrierist, pragmatisch, normal | 80, 45 | +50 / +60 / +10 / +40 / +30 | Außenminister 2003 bis 2006, Innenminister 2015, Rücktritt Dezember 2015 (Ereignis) |
| Gilad Erdan | Inneres | Peripherie, Negev, 1970 | Karrierist, prinzipientreu, normal | 65, 50 | +70 / +70 / −10 / +40 / +50 | Minister seit 2009, 2015 Öffentliche Sicherheit |
| Yisrael Katz | Bau, Verkehr und Infrastruktur | Peripherie, Negev, 1955 | Strippenzieher, pragmatisch, normal | 65, 45 | +65 / +70 / −10 / +35 / +45 | Verkehrsminister seit 2009, Herr über den Parteiapparat |
| Yuval Steinitz | kein | Peripherie, Jerusalemer Berge, 1958 | Loyalist, prinzipientreu, normal | 60, 45 | +60 / +60 / −20 / +60 / +20 | Finanzminister 2009 bis 2013, 2015 Energie |
| Miri Regev | kein | Traditionelle, Scharon und Schefela, 1965 | Volkstribun, kompromisslos, nachtragend | 70, 40 | +70 / +75 / +25 / 0 / +70 | Armeesprecherin, 2015 Kultur und Sport |
| Ze'ev Elkin | kein | Russischsprachige, Ausreißer, Judäa und Samaria, 1971 | Strippenzieher, prinzipientreu, normal | 50, 45 | +80 / +75 / +30 / +40 / +60 | 1990 aus Charkiw eingewandert, Koalitionsmanager, 2015 Einwanderung und Jerusalem |
| Yariv Levin | kein | Traditionelle, Scharon und Schefela, 1969 | Loyalist, kompromisslos, nachtragend | 45, 45 | +70 / +75 / +15 / +20 / +70 | Anwalt, 2015 Tourismus |
| Danny Danon | kein | Traditionelle, Tel Aviv-Jaffa, 1971 | Egoist, kompromisslos, normal | 55, 45 | +80 / +75 / +10 / +20 / +60 | 2014 als Vize-Verteidigungsminister entlassen, 2015 Wissenschaft |
| Ayoob Kara | kein | Drusen, Karmel, 1955 | Karrierist, pragmatisch, normal | 40, 45 | +80 / +60 / 0 / −10 / +40 | drusischer Abgeordneter seit 1999, Offizier |
| Gideon Sa'ar | kein | Peripherie, Tel Aviv-Jaffa, 1966 | Egoist, prinzipientreu, normal | 75, 55 | +75 / +70 / +10 / +20 / +40 | Bildungs- und Innenminister, 2014 Pause von der Politik |
| Yehuda Glick | kein | Nationalreligiöse, Judäa und Samaria, 1965 | Überzeugter, prinzipientreu, versöhnlich | 35, 40 | +75 / +70 / +70 / +20 / +20 | Tempelberg-Aktivist, überlebte 2014 ein Attentat, 2015 auf Platz 33 der Likud-Liste, rückt 2016 nach |
| Miriam Feirberg | Bürgermeisterin Netanja | Traditionelle, Netanja, 1951 | Loyalist, pragmatisch, normal | 35, 60 | +50 / +60 / 0 / 0 / +20 | Bürgermeisterin seit 1998 |
| Nir Barkat | Bürgermeister Jerusalem | Peripherie, Jerusalem, 1959 | Egoist, prinzipientreu, normal | 65, 60 | +70 / +75 / 0 / +60 / +30 | Hightech-Unternehmer, Bürgermeister seit 2008, tritt im Dezember 2015 in den Likud ein |

Awoda, 19 Sitze, Zielzahl 9

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Isaac Herzog | Chef | Zentrum, Tel Aviv-Jaffa, 1960 | Loyalist, pragmatisch, versöhnlich | 85, 45 | −30 / +25 / −50 / −30 / −50 | Anwalt, Minister unter Olmert, Chef seit 2013 |
| Shelly Yachimovich | kein | Zentrum, Tel Aviv-Jaffa, 1960 | Überzeugter, prinzipientreu, nachtragend | 75, 55 | −10 / +30 / −50 / −60 / −50 | Journalistin, Chefin 2011 bis 2013, verlor den Vorsitz an Herzog |
| Amir Peretz | kein | Peripherie, Negev, 1952 | Volkstribun, prinzipientreu, normal | 80, 45 | 0 / +50 / −30 / −60 / −20 | Chef der Histadrut, Verteidigungsminister 2006 bis 2007 |
| Eitan Cabel | kein | Zentrum, Scharon und Schefela, 1959 | Strippenzieher, pragmatisch, normal | 40, 45 | −10 / +35 / −40 / −40 / −30 | Generalsekretär der Partei, Minister 2006 bis 2007 |
| Stav Shaffir | kein | Zentrum, Tel Aviv-Jaffa, 1985 | Volkstribun, kompromisslos, normal | 45, 55 | −50 / +15 / −80 / −60 / −70 | Anführerin der Sozialproteste 2011 |
| Itzik Shmuli | kein | Zentrum, Tel Aviv-Jaffa, 1980 | Karrierist, pragmatisch, normal | 40, 55 | −20 / +30 / −50 / −60 / −40 | Studentenführer der Proteste 2011 |
| Omer Bar-Lev | kein | Zentrum, Scharon und Schefela, 1953 | Loyalist, pragmatisch, normal | 30, 50 | −10 / +40 / −50 / −30 / −30 | Kommandeur der Sajeret Matkal (Heimat S) |
| Merav Michaeli | kein | Zentrum, Tel Aviv-Jaffa, 1966 | Überzeugter, kompromisslos, normal | 45, 45 | −50 / +10 / −85 / −50 / −75 | Journalistin, Feministin |
| Erel Margalit | kein | Zentrum, Jerusalem, 1961 | Egoist, pragmatisch, normal | 30, 50 | −30 / +25 / −50 / +10 / −50 | Risikokapitalgeber |
| Saleh Saad | kein | Drusen, Galiläa und Golan, 1963 | Karrierist, pragmatisch, normal (S) | 15, 50 (S) | +20 / +20 / 0 / −30 / −10 (S) | aus Beit Jann, zwölf Jahre in den Sicherheitskräften, Gewerkschafter. 2015 auf Platz 26 der Zionistischen Union, einem für Drusen reservierten Platz |

Yesh Atid, 11 Sitze, Zielzahl 5

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Yair Lapid | Oppositionsführer, Chef | Zentrum, Tel Aviv-Jaffa, 1963 | Überzeugter, pragmatisch, normal | 95, 45 | +10 / +40 / −65 / +25 / −30 | Journalist und Moderator, Finanzminister 2013 bis 2014, im Dezember 2014 entlassen |
| Ofer Shelah | kein | Zentrum, Tel Aviv-Jaffa, 1960 | Überzeugter, prinzipientreu, normal | 35, 50 | −10 / +30 / −60 / +10 / −50 | Journalist, Mitgründer |
| Yael German | kein | Zentrum, Gusch Dan, 1947 | Überzeugter, prinzipientreu, normal | 40, 55 | −30 / +20 / −80 / −10 / −60 | Bürgermeisterin von Herzlia, Gesundheitsministerin 2013 bis 2014 |
| Meir Cohen | kein | Peripherie, Negev, 1955 | Loyalist, pragmatisch, versöhnlich | 35, 55 | +10 / +50 / −30 / −20 / −20 | Bürgermeister von Dimona, Sozialminister 2013 bis 2014 |
| Yaakov Peri | kein | Zentrum, Gusch Dan, 1944 | Karrierist, pragmatisch, normal | 50, 50 | 0 / +40 / −50 / +20 / −20 | Chef des Schin Bet 1988 bis 1994, Wissenschaftsminister 2013 bis 2014 |
| Ron Huldai | Bürgermeister Tel Aviv-Jaffa | Zentrum, Tel Aviv-Jaffa, 1944 | Karrierist, pragmatisch, normal | 65, 55 | −20 / +35 / −70 / +20 / −50 | Pilot, früher Awoda, Bürgermeister seit 1998 |
| Yona Yahav | Bürgermeister Haifa | Zentrum, Haifa, 1944 | Karrierist, pragmatisch, normal | 45, 50 | −20 / +30 / −50 / 0 / −40 | früher Awoda und Kadima, Bürgermeister seit 2003 |

Kulanu, 10 Sitze, Zielzahl 5

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Yehiel Lasri | Bürgermeister Aschdod | Traditionelle, Aschdod, 1957 | Karrierist, pragmatisch, normal | 35, 55 | +40 / +55 / +10 / −10 / +20 | Arzt, Likud-Abgeordneter 2002 bis 2003, Bürgermeister seit 2008 |
| Moshe Kahlon | Chef | Peripherie, Karmel, 1960 | Karrierist, pragmatisch, versöhnlich | 80, 55 | +30 / +50 / −10 / −20 / −20 | Kommunikationsminister, öffnete den Mobilfunkmarkt, verließ den Likud 2012 |
| Yoav Galant | kein | Peripherie, Karmel, 1958 | Karrierist, prinzipientreu, normal | 55, 50 | +80 / +65 / −20 / +30 / +30 | General, Kommandeur Süd |
| Avi Gabbay | kein | Zentrum, Tel Aviv-Jaffa, 1967 | Karrierist, pragmatisch, normal | 35, 50 | −10 / +40 / −40 / 0 / −40 | Chef von Bezeq, Quereinsteiger aus der Wirtschaft, 2015 Umweltminister |
| Eli Alalouf | kein | Traditionelle, Galiläa und Golan, 1945 | Überzeugter, pragmatisch, versöhnlich | 30, 55 | +20 / +50 / 0 / −50 / 0 | Leiter des Ausschusses gegen Armut |
| Akram Hasson | kein | Drusen, Karmel, 1959 | Karrierist, pragmatisch, normal | 25, 50 | +40 / +40 / 0 / −20 / +10 | drusischer Abgeordneter |
| Dov Tzur | Bürgermeister Rischon LeZion | Peripherie, Rischon LeZion, 1958 | Karrierist, pragmatisch, normal | 30, 50 | +30 / +50 / −30 / +20 / 0 | Bürgermeister seit 2008 (Geburtsjahr S) |
| Itzik Braverman | Bürgermeister Petach Tikwa | Peripherie, Petach Tikwa, 1960 | Karrierist, pragmatisch, normal | 20, 50 | +40 / +55 / −10 / +10 / +20 | Bürgermeister seit 2013 (Geburtsjahr S) |
| Ruvik Danilovich | Bürgermeister Be'er Scheva | Peripherie, Be'er Scheva, 1971 | Karrierist, pragmatisch, versöhnlich | 40, 70 | +40 / +55 / −20 / −20 / +10 | früher Awoda und Kadima, 2013 mit 92 % wiedergewählt |

Shas, 7 Sitze, Zielzahl 3

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Aryeh Deri | Chef | Ultraorthodoxe, Jerusalem, 1959 | Strippenzieher, pragmatisch, normal | 90, 50 | +30 / +55 / +70 / −55 / +40 | Innenminister mit 29, Haft wegen Bestechung, 2013 vom Rat zurückgeholt |
| David Azoulay | kein | Ultraorthodoxe, Galiläa und Golan, 1954 | Loyalist, prinzipientreu, normal | 25, 50 | +30 / +55 / +80 / −50 / +40 | Abgeordneter seit 1996 |
| Yaakov Margi | kein | Ultraorthodoxe, Be'er Scheva, 1960 | Loyalist, pragmatisch, normal | 35, 50 | +35 / +55 / +70 / −55 / +40 | Minister für Religionsangelegenheiten 2009 bis 2013 |

Jüdisches Heim, 6 Sitze, Zielzahl 3

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Naftali Bennett | Wirtschaft und Soziales, Chef | Nationalreligiöse, Scharon und Schefela, 1972 | Egoist, pragmatisch, normal | 90, 60 | +80 / +75 / +20 / +60 / +45 | Hightech-Unternehmer, Bürochef Netanyahus 2006 bis 2008, Chef seit 2012 |
| Ayelet Shaked | kein | Peripherie, Tel Aviv-Jaffa, 1976 | Überzeugter, prinzipientreu, normal | 65, 55 | +80 / +75 / −10 / +60 / +70 | Ingenieurin, mit Bennett aus Netanyahus Büro |
| Eli Ben-Dahan | kein | Nationalreligiöse, Jerusalem, 1954 | Loyalist, prinzipientreu, normal | 25, 45 | +80 / +80 / +65 / +10 / +50 | Rabbiner, Vize-Minister |

Yisrael Beiteinu, 6 Sitze, Zielzahl 3

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Avigdor Lieberman | Außen, Chef | Russischsprachige, Judäa und Samaria, 1958 | Strippenzieher, prinzipientreu, nachtragend | 95, 50 (Ruhewert 65) | +80 / +80 / −70 / +25 / +60 | 1978 aus Kischinjow, Generaldirektor unter Netanyahu, Außenminister 2009 bis 2015 |
| Orly Levy | kein | Peripherie, Galiläa und Golan, 1973 | Überzeugter, pragmatisch, normal | 55, 60 | +40 / +60 / −20 / −50 / +20 | Moderatorin, Abgeordnete seit 2009, sozialer Schwerpunkt |
| Hamad Amar | kein | Drusen, Galiläa und Golan, 1964 | Karrierist, pragmatisch, normal | 20, 50 | +60 / +40 / 0 / −20 / +20 | drusischer Abgeordneter (Geburtsjahr S) |

UTJ, 6 Sitze, Zielzahl 3

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Yaakov Litzman | Chef | Ultraorthodoxe, Jerusalem, 1948 | Loyalist, prinzipientreu, normal | 50, 50 | +30 / +45 / +95 / −40 / +35 | Gerrer Chassid, Agudat Yisrael, Vize-Minister mit Ministerrang |
| Moshe Gafni | kein | Ultraorthodoxe, Bnei Brak, 1952 | Strippenzieher, prinzipientreu, nachtragend | 45, 40 | +30 / +45 / +95 / −45 / +40 | Degel HaTora, Chef des Finanzausschusses |
| Hanoch Zeibert | Bürgermeister Bnei Brak | Ultraorthodoxe, Bnei Brak, 1956 | Loyalist, prinzipientreu, normal | 20, 50 | +30 / +45 / +95 / −40 / +40 | Agudat Yisrael, Bürgermeister seit 2013 (Geburtsjahr S) |

Hatnua, 5 Sitze, Zielzahl 2

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Tzipi Livni | Chefin | Zentrum, Tel Aviv-Jaffa, 1958 | Überzeugter, prinzipientreu, normal | 90, 45 | −40 / +25 / −60 / −10 / −65 | Außenministerin, Chefin von Kadima, Justizministerin 2013 bis 2014, im Dezember 2014 entlassen |
| Yoel Hasson | kein | Zentrum, Scharon und Schefela, 1972 | Loyalist, pragmatisch, normal | 25, 45 | −30 / +30 / −60 / 0 / −60 | Abgeordneter seit 2006 (Heimat S) |

Meretz, 5 Sitze, Zielzahl 2

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Zehava Gal-On | Chefin | Zentrum, Tel Aviv-Jaffa, 1956 | Überzeugter, prinzipientreu, normal | 60, 50 | −70 / +10 / −85 / −55 / −80 | Gründerin von B'Tselem, Chefin seit 2012 (Heimat S) |
| Tamar Zandberg | kein | Zentrum, Tel Aviv-Jaffa, 1976 | Überzeugter, kompromisslos, normal | 35, 50 | −70 / +10 / −90 / −60 / −85 | Stadträtin in Tel Aviv, Abgeordnete seit 2013 |

Hadash, 5 Sitze, Zielzahl 2

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Ayman Odeh | Chef | Arabische Bürger, Haifa, 1975 | Überzeugter, pragmatisch, versöhnlich | 55, 60 | −80 / −45 / −50 / −70 / −75 | Anwalt, 2015 Chef von Hadash und Spitzenkandidat der Vereinten Liste |
| Dov Khenin | kein | Zentrum, Ausreißer, Tel Aviv-Jaffa, 1958 | Überzeugter, prinzipientreu, normal | 35, 55 | −80 / −40 / −80 / −85 / −85 | Abgeordneter seit 2006, jüdisch-arabische Linke |
| Abdullah Abu Ma'aruf | kein | Drusen, Galiläa und Golan, 1956 | Überzeugter, prinzipientreu, normal (S) | 15, 50 (S) | −50 / −55 / −20 / −60 / −40 (S) | Arzt aus Yarka, einer der ersten drusischen Verweigerer, Gründer des drusischen Initiativkomitees. 2015 auf Platz 13 der Vereinten Liste |

Ra'am, 3 Sitze, Zielzahl 1

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Masud Ghnaim | Chef | Arabische Bürger, Galiläa und Golan, 1965 | Loyalist, prinzipientreu, normal | 25, 45 | −80 / −50 / +50 / −45 / −40 | Historiker, Abgeordneter seit 2009 |
| Mansour Abbas | kein | Arabische Bürger, Galiläa und Golan, 1974 | Strippenzieher, pragmatisch, versöhnlich | 10, 50 | −60 / −40 / +45 / −40 / −30 | Zahnarzt, Vize-Chef der südlichen Islamischen Bewegung |
| Ali Sallam | Bürgermeister Nazareth | Arabische Bürger, Nazareth, 1951 | Strippenzieher, pragmatisch, nachtragend | 30, 45 | −50 / −40 / 0 / −40 / −30 | früher Hadash, gewann die Wiederholungswahl 2014 (Geburtsjahr S) |

Balad, 3 Sitze, Zielzahl 1

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Jamal Zahalka | Chef | Arabische Bürger, Karmel, 1955 | Überzeugter, kompromisslos, normal | 40, 40 | −95 / −70 / −35 / −55 / −85 | Pharmakologe, Abgeordneter seit 2003 |
| Haneen Zoabi | kein | Arabische Bürger, Nazareth, 1969 | Volkstribun, kompromisslos, nachtragend | 60, 25 | −95 / −80 / −40 / −60 / −85 | fuhr 2010 auf der Mavi Marmara mit |

Tkuma, 2 Sitze, Zielzahl 1

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Uri Ariel | Chef | Nationalreligiöse, Judäa und Samaria, 1952 | Überzeugter, kompromisslos, normal | 55, 40 | +90 / +85 / +75 / +10 / +65 | Siedlerführer, 2015 Landwirtschaftsminister |
| Bezalel Smotrich | kein | Nationalreligiöse, Judäa und Samaria, 1980 | Überzeugter, kompromisslos, nachtragend | 25, 40 | +90 / +85 / +75 / +30 / +70 | Siedleraktivist, seit 2015 Abgeordneter |

Ta'al, 2 Sitze, Zielzahl 1

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Ahmad Tibi | Chef | Arabische Bürger, Scharon und Schefela, 1958 | Volkstribun, pragmatisch, normal | 80, 40 | −80 / −55 / −20 / −50 / −75 | Arzt, Berater Arafats, Abgeordneter seit 1999 |

Yachad und Otzma Yehudit, gemeinsame Liste, keine Sitze, 2,97 %, Zielzahl 1. Yishai ist Chef von Yachad. Chef von Otzma ist Baruch Marzel, Nationalreligiöse, Judäa und Samaria, 1959, Volkstribun, kompromisslos, nachtragend, Bekanntheit 35, Beliebtheit 15, +100 / +100 / +60 / 0 / +85, Mitgründer von Otzma, Kahanist (S, Entscheidung vom 4. Dezember 2026)

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Eli Yishai | Chef | Ultraorthodoxe, Jerusalem, 1962 | Egoist, prinzipientreu, nachtragend | 80, 40 | +60 / +75 / +80 / −30 / +60 | Chef von Shas 1999 bis 2013, Innenminister, gründete 2014 Yachad |
| Itamar Ben-Gvir | kein | Nationalreligiöse, Judäa und Samaria, 1976 | Volkstribun, kompromisslos, nachtragend | 30, 20 | +100 / +100 / +60 / −10 / +80 | Anwalt, Kahanist |
| Benzi Gopstein | kein | Nationalreligiöse, Judäa und Samaria, 1969 | Volkstribun, kompromisslos, nachtragend | 20, 10 | +100 / +100 / +70 / 0 / +80 | Anführer von Lehava, Mitglied von Otzma (Geburtsjahr S) |

Zehut, keine Sitze, Zielzahl 1

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Moshe Feiglin | Chef | Nationalreligiöse, Ausreißer, Judäa und Samaria, 1962 | Überzeugter, kompromisslos, nachtragend | 55, 35 | +90 / +85 / −40 / +95 / −50 | forderte Netanyahu 2012 und 2014 heraus, verließ den Likud im Januar 2015 |

Parteilose

| Name | Posten | Milieu, Heimat, Jahrgang | Typ, Anteil, Nachtragend | Bekanntheit, Beliebtheit | Sicherheit, Nation, Religion, Wirtschaft, Freiheit | Laufbahn bis 2015 |
| --- | --- | --- | --- | --- | --- | --- |
| Reuven Rivlin | Staatspräsident | Traditionelle, Jerusalem, 1939 | Überzeugter, prinzipientreu, normal | 90, 65 | +60 / +60 / +10 / +20 / 0 | Likud, Knessetpräsident, seit 2014 Staatspräsident |
| Gabi Ashkenazi | kein | Zentrum, Scharon und Schefela, 1954 | Karrierist, pragmatisch, normal | 75, 60 | +40 / +45 / −40 / +20 / −20 | Generalstabschef 2007 bis 2011 |
| Benny Gantz | kein | Zentrum, Scharon und Schefela, 1959 | Egoist, pragmatisch, versöhnlich | 80, 65 | +30 / +40 / −40 / +10 / −30 | Generalstabschef 2011 bis Februar 2015, in der Abkühlung bis Februar 2018 |
| Ehud Barak | kein | Zentrum, Tel Aviv-Jaffa, 1942 | Egoist, pragmatisch, nachtragend | 95, 30 | +10 / +35 / −60 / +30 / −40 | Generalstabschef, Ministerpräsident 1999 bis 2001, Verteidigungsminister bis 2013 |
| Avi Nissenkorn | kein | Zentrum, Tel Aviv-Jaffa, 1967 | Strippenzieher, pragmatisch, normal | 40, 50 | −20 / +30 / −40 / −50 / −40 | Chef der Histadrut seit 2014 (Heimat S) |
| Raed Salah | kein | Arabische Bürger, Karmel, 1958 | Überzeugter, kompromisslos, nachtragend | 55, 15 | −100 / −100 / +50 / −50 / −40 | Anführer der nördlichen Islamischen Bewegung, boykottiert Wahlen, verboten ab November 2015 |
| Daphni Leef | kein | Zentrum, Tel Aviv-Jaffa, 1986 | Volkstribun, kompromisslos, normal | 45, 45 | −60 / +10 / −80 / −60 / −80 | löste 2011 die Zeltproteste aus, linker Rand |
| Shimon Peres (Ruhestand) | kein | Zentrum, Tel Aviv-Jaffa, 1923 | Strippenzieher, pragmatisch, versöhnlich | 99, 70 | −40 / +30 / −50 / 0 / −40 | Ministerpräsident und Staatspräsident bis 2014, stirbt im September 2016 (Ereignis) |

Die Beliebtheit ist zugleich der Ruhewert. Bei den Spitzenkandidaten kommen Bekanntheit und Beliebtheit aus dem Rechentest. Die Achsen folgen der Partei und dem, was jeder öffentlich vertreten hat. Auch unter Radikalen gibt es Stufen. Den Pol +100 bei Nation und Sicherheit haben nur die Kahanisten Ben-Gvir und Gopstein, den Pol −100 nur Raed Salah von der nördlichen Islamischen Bewegung, so wie es die Stufen der Achsen vorgeben. Harte Rechte, die keine Kahanisten sind, wie Smotrich, Ariel oder Hotovely, und arabische Abgeordnete wie Zoabi bleiben deutlich darunter.

Startfeindschaften

| Wer | gegen | Groll | Grund |
| --- | --- | --- | --- |
| Yair Lapid | Benjamin Netanyahu | 50 | im Dezember 2014 entlassen, 70 statt 50, damit er 2015 nicht mit Netanyahu koaliert (Entscheidung vom 4. Dezember 2026) |
| Tzipi Livni | Benjamin Netanyahu | 50 | im Dezember 2014 entlassen |
| Benjamin Netanyahu | Yair Lapid | 30 | Bruch der Koalition 2014 |
| Benjamin Netanyahu | Tzipi Livni | 30 | Bruch der Koalition 2014 |
| Eli Yishai | Aryeh Deri | 70 | der Rat setzte 2013 Deri wieder an die Spitze, Yishai ging 2014 |
| Aryeh Deri | Eli Yishai | 50 | Neugründung durch einen früheren Parteifreund |
| Moshe Feiglin | Benjamin Netanyahu | 50 | zwei verlorene Herausforderungen, Austritt im Januar 2015 |
| Benjamin Netanyahu | Moshe Feiglin | 30 | Herausforderer |
| Avigdor Lieberman | Benjamin Netanyahu | 40 | Ende der gemeinsamen Liste 2014, 65 statt 40, Lieberman blieb 2015 draußen und trat 2016 bei, als der Groll abgebaut war (Entscheidung vom 4. Dezember 2026) |
| Naftali Bennett | Benjamin Netanyahu | 30 | Streit seit der Zeit in seinem Büro |
| Benjamin Netanyahu | Naftali Bennett | 30 | Rivale im eigenen Lager |
| Moshe Kahlon | Benjamin Netanyahu | 30 | Bruch mit dem Likud 2012 |
| Gideon Sa'ar | Benjamin Netanyahu | 30 | 2014 aus der Politik gedrängt |
| Danny Danon | Benjamin Netanyahu | 30 | 2014 als Vize-Verteidigungsminister entlassen |
| Shelly Yachimovich | Isaac Herzog | 30 | verlor den Vorsitz 2013 an Herzog |
| Reuven Rivlin | Benjamin Netanyahu | 40 | Netanyahu wollte seine Wahl 2014 verhindern |

Dazu kommt eine Blockade von beiden Seiten zwischen Lapid und den Ultraorthodoxen (Entscheidung vom 4. Dezember 2026). Deri, Litzman und Gafni haben je 80 Groll gegen Lapid wegen des Wehrdienstgesetzes und der Kürzungen 2013 bis 2014, Lapid hat 80 gegen Deri und Litzman, weil er ebenso nicht mit ihnen regieren wollte. Ab 60 koaliert ein Chef nicht mit dem anderen.

---

<!-- Seite Quellen -->
# Quellen

Quellen zum Konzept, in der Reihenfolge, in der sie dazukamen.

- Knesset, Wahlsystem und Bader-Ofer: https://m.knesset.gov.il/EN/activity/mmm/me03504.pdf
- Israel Democracy Institute, Sperrklausel und Stimmteilungsabkommen: https://en.idi.org.il/articles/63750
- Jerusalem Post, Stimmteilungsabkommen: https://jpost.com/israel-election-2026/article-911522
- Jerusalem Post, Fristen der Regierungsbildung: https://www.jpost.com/israel-election-2026/article-914151
- Wikipedia, Kommunalwahlen in Israel: https://en.wikipedia.org/wiki/Municipal_elections_in_Israel
- Hamichlol, Kommunalwahlen in Israel (Hürde im Stadtrat): https://www.hamichlol.org.il/הבחירות_לרשויות_המקומיות_בישראל
- IDI, nationale Parteien in der Kommunalpolitik 2018: https://www.idi.org.il/articles/51835
- IDI, Bürgermeister aus Tochterlisten und unabhängige Listen 2018: https://www.idi.org.il/articles/51867
- Jerusalem Post, Vize-Bürgermeister und Ressorts in Jerusalem: https://stgmobile.jpost.com/israel-news/politics-and-diplomacy/article-790755
- Israel Democracy Institute, Auflösung bei fehlendem Haushalt: https://en.idi.org.il/articles/63274
- Al Jazeera, Vorwahlen im Likud: https://www.aljazeera.com/news/2026/8/17/netanyahus-likud-party-holds-primaries-ahead-of-israels-general-elections
- Wikipedia, Präsident Israels: https://en.wikipedia.org/wiki/President_of_Israel
- Israel Democracy Institute, Auflösungsgesetz: https://en.idi.org.il/articles/59621
- Israel Democracy Institute, konstruktives Misstrauensvotum: https://en.idi.org.il/articles/38731
- IDEA, Parteienfinanzierung Israel: https://idea.int/node/124334
- Israel Democracy Institute, Wahlkampfvorschuss: https://en.idi.org.il/articles/45951
- Jerusalem Post, Spendengrenzen: https://www.jpost.com/israel-elections/state-funding-of-israeli-elections-is-highest-in-western-world-662292
- Staatskontrolle Israel, Prüfung der Parteienfinanzierung: https://www.mevaker.gov.il/En/mimun/Pages/default.aspx
- bpb, Parteiidentifikation, Kandidatenorientierung und Streitfragen: https://www.bpb.de/themen/politisches-system/wahlen-in-deutschland/335668/parteiidentifikation-kandidatenorientierung-und-politische-streitfragen/
- Jerusalem Post, Geschichte der Sperrklausel: https://www.jpost.com/jerusalem-report/article-911529
- Jewish Virtual Library, Wahlbeteiligung: https://www.jewishvirtuallibrary.org/israeli-central-elections-committee
- Doha Institute, arabisches Wahlverhalten: https://www.dohainstitute.org/en/PoliticalStudies/Pages/Arab-Israeli-Voting-Patterns-and-their-Ramifications-in-the-24th-Knesset-Elections.aspx
- Times of Israel, Wahlbeteiligung 2022: https://www.timesofisrael.com/low-voter-turnout-projected-among-arab-israelis-amid-frustration-party-squabbles/amp/
- Wikipedia, Wahl 2015: https://en.wikipedia.org/wiki/2015_Israeli_legislative_election
- Wikipedia, National Union–Tkuma: https://en.wikipedia.org/wiki/National_Union%E2%80%93Tkuma
- Israel National News, Yachad 2015: https://www.israelnationalnews.com/news/236450
- Wikipedia, Zionist Union (Programm 2015 mit Zivilehe auch für gleichgeschlechtliche Paare): https://en.wikipedia.org/wiki/Zionist_Union
- Israel National News, Livni und die Ehe für alle 2015: https://www.israelnationalnews.com/news/191632
- Israel Democracy Institute, arabische Politik und Boykott: https://en.idi.org.il/articles/46056
- IDI, Wahlbeteiligung 2015 und Eingetragene im Ausland: https://www.idi.org.il/articles/3458
- IDI, Kommunalwahlen 2013: https://en.idi.org.il/articles/6916
- INSS, Kommunalwahlen 2013 in arabischen Gemeinden: https://www.inss.org.il/publication/the-2013-municipal-elections-in-the-israeli-arab-communities/
- Ynet, Beschäftigung nach Gruppen 2014: https://www.ynetnews.com/articles/0,7340,L-4699516,00.html
- Jerusalem Post, Beschäftigung von Haredi-Männern 2015: https://m.jpost.com/business-and-innovation/more-haredi-men-working-as-arab-women-drop-out-of-labor-force-444176
- CBS, Bevölkerung nach Gruppen Ende 2015: https://www.cbs.gov.il/he/publications/DocLib/2024/2.ShnatonPopulation/st02_01.pdf
- Israel at 69, Großstädte Ende 2015 nach CBS: https://embassies.gov.il/delhi/NewsAndEvents/Pages/Israel-at-69.aspx
- JIIS, Religiosität in Jerusalem, Tel Aviv, Haifa und Israel: https://jerusaleminstitute.org.il/wp-content/uploads/2019/05/PUB_505_facts-and-trends_eng_2019_web.pdf
- Pew, Israel's Religiously Divided Society: https://www.pewresearch.org/religion/2016/03/08/israels-religiously-divided-society/
- IDI, Wahl 2015 und Wahlberechtigte: https://en.idi.org.il/israeli-elections-and-parties/elections/2015/
- INSS, arabisches Wahlverhalten 2015: https://www.inss.org.il/wp-content/uploads/systemfiles/Bayan%20no-5%20June-15%20ENG.pdf
- Dayan Center, arabische Stimmen 2015: https://dayan.org/file-download/download/public/16721
- Zentrales Wahlkomitee, Ergebnisse 2015 je Wahllokal (Datensatz Israel-Data): https://github.com/JacobWeinbren/Israel-Data
- Times of Israel, russischsprachige Wähler 2015: https://www.timesofisrael.com/the-russian-vote-is-disintegrating/
- Jerusalem Post, Jerusalemer Fraktion 2015: https://www.jpost.com/Israel-Elections/Haredi-leader-says-theres-no-one-to-vote-for-in-election-effectively-ruling-out-UTJ-394090
- Israel Democracy Institute, Wahlverhalten nach religiöser Selbstzuordnung 2021 (Anteil von Shas und UTJ unter Haredim): https://en.idi.org.il/articles/39417
- Zionist Union, Sitze nach Parteien: https://wikiwand.com/simple/Zionist_Union
- Wikipedia, Shas und seine Wählerschaft: https://en.wikipedia.org/wiki/Shas
- Israel Democracy Institute, Personalisierung und auf den Anführer zugeschnittene Parteien: https://en.idi.org.il/articles/9907
- Jerusalem Post 2024, Liberman und die Einwanderer aus der früheren Sowjetunion: https://jpost.com/opinion/article-823272
- Wikipedia, Zehut (Gründung 2015): https://en.wikipedia.org/wiki/Zehut
- JTA, Zehut verzichtet 2019 gegen ein Ministeramt: https://jta.org/quick-reads/far-right-candidate-takes-party-out-of-elections-in-agreement-with-netanyahu
- Bank of Israel, Jahresbericht 2015: https://boi.org.il/en/communication-and-publications/press-releases/the-boi-2015-annual-report-published-today/
- Globes, Haushalt 2015: https://en.globes.co.il/en/article-2015-fiscal-deficit-undershoots-1001094114
- Nationale Versicherung, Armut 2015: https://www.btl.gov.il/English%20Homepage/Publications/AnnualSurvey/2016/Documents/appendices_poverty%20and%20inequality%20tables.pdf
- Globes, Wohnpreise je Stadt 2015: https://en.globes.co.il/en/article-govt-assessor-home-prices-up-4-in-past-year-1001036881
- ITIC, Gaza zwei Jahre nach dem Krieg 2014: https://www.terrorism-info.org.il/en/21068/
- Times of Israel, Hisbollah 150.000 Raketen: https://www.timesofisrael.com/israel-raises-hezbollah-rocket-estimate-to-150000/
- Carnegie, Atomabkommen mit dem Iran: https://carnegieendowment.org/research/2015/08/parsing-the-iran-deal
- Times of Israel, Terroropfer 2015: https://www.timesofisrael.com/number-of-israelis-injured-by-terrorism-jumps-284-in-2015/
- Al Jazeera, EU-Kennzeichnung 2015: https://www.aljazeera.com/news/2015/11/30/israel-halts-eu-peace-process-role-over-labelling
- Jerusalem Post, Abwanderung 2015: https://jpost.com/israel-news/cbs-more-israelis-moving-abroad-than-are-returning-502778
- IDI, Ultraorthodoxe 2016: https://www.idi.org.il/media/12433/
- Ynet, Jerusalemer Fraktion 2015: https://www.ynetnews.com/articles/0,7340,L-4637945,00.html
- IDI, Parteienfinanzierung 2015: https://en.idi.org.il/articles/28197
- Al Jazeera, Abbas kündigt Abkommen 2020: https://www.aljazeera.com/amp/news/2020/5/20/palestinian-president-abbas-says-accords-with-israel-us-are-void
- Times of Israel, König Abdullah zur Annexion 2020: https://www.timesofisrael.com/jordans-king-warns-of-major-clash-if-israel-annexes-land-in-west-bank
- UAE-Botschaft, Al Otaiba zu Annexion und Normalisierung 2020: https://www.uae-embassy.org/news/ambassador-al-otaiba-op-ed-annexation-will-be-serious-setback-better-relations-arab-world-0
- Washington Institute, Sicherheitskräfte der Autonomiebehörde: https://www.washingtoninstitute.org/policy-analysis/evolution-palestinian-authority-security-forces
- USIP, Angriff des Iran im April 2024: https://iranprimer.usip.org/node/12621
- Al Jazeera, Steuergelder der Autonomiebehörde eingefroren 2015: https://www.aljazeera.com/amp/news/2015/1/4/israel-freezes-palestinian-tax-funds
- CS Monitor, Freigabe der Steuergelder März 2015: https://csmonitor.com/World/Middle-East/2015/0327/Israel-unfreezes-Palestinian-tax-revenues-under-US-pressure-to-ease-tensions
- Euronews, PLO stimmt für Ende der Sicherheitszusammenarbeit 2015: https://www.euronews.com/2015/03/06/palestinian-leadership-halts-security-ties-with-israel
- AP über Star Tribune, Rede von Abbas vor der UN 2015: https://www.startribune.com/abbas-says-palestinians-no-longer-bound-by-agreements-with-israel-asks-for-global-protection/330117571/
- GlobalSecurity, Syrien 2015: https://www.globalsecurity.org/military/world/war/syria-2015.htm
- Wikipedia, russischer Einsatz in Syrien 2015 bis 2024: https://en.wikipedia.org/wiki/Russian_intervention_in_the_Syrian_civil_war
- NPR, Sweida und israelische Angriffe Juli 2025: https://www.npr.org/2025/07/16/nx-s1-5469719/israel-syria-druze-sweida-damascus-ceasefire
- Times of Israel, israelische Drusen an der Grenze Juli 2025: https://www.timesofisrael.com/israel-and-syria-have-agreed-to-ceasefire-announces-us-envoy/
- Erklärung Netanyahus zum Atomabkommen 14. Juli 2015: https://embassies.gov.il/la/NewsAndEvents/Pages/-Statement-by-PM-Netanyahu-on-Iran.aspx
- Jerusalem Post, Eisenkot zum Atomabkommen 2016: https://www.jpost.com/middle-east/kochavi-signals-to-biden-netanyahu-top-security-agree-on-iran-this-time-656923
- Times of Israel, Streit um die Enkelklausel 2022: https://www.timesofisrael.com/bid-to-scrap-law-of-return-grandchild-clause-likely-to-fail-but-part-of-wider-fight/
- Times of Israel, Anteil nicht halachischer Einwanderer: https://www.timesofisrael.com/knesset-votes-to-end-passport-on-arrival-policy-for-new-immigrants/
- Ynet, Einwanderung aus der früheren Sowjetunion 2021 und 2022: https://www.ynetnews.com/jewish-world/article/bjg8xfv5n
- Wikipedia, Judea and Samaria Area: https://en.wikipedia.org/wiki/Judea_and_Samaria_Area
- Jerusalem Post, Bennett und der Begriff West Bank: https://jpost.com/israel-news/politics-and-diplomacy/article-702459
- Fox 9 nach AP, Herzog will Ausgleichspaket 2015: https://www.fox9.com/news/israeli-premier-criticizes-iran-deal-his-rival-to-lobby-us
- Al-Monitor, Netanyahu lehnt Sicherheitspaket ab 2015: https://www.al-monitor.com/originals/2015/07/qassem-suleimani-iran-nuclear-agreement-security-package.html
- Wikipedia, Ausstieg der USA aus dem Atomabkommen 2018: https://en.wikipedia.org/wiki/United_States_withdrawal_from_the_Joint_Comprehensive_Plan_of_Action
- Wikipedia, Reaktionen auf das Atomabkommen: https://en.wikipedia.org/wiki/Reactions_to_the_Joint_Comprehensive_Plan_of_Action
- IDI, Balad: https://en.idi.org.il/israeli-elections-and-parties/parties/balad/
- Jewish Press, Abu Shehadeh zu Flagge, Hymne und Rückkehrgesetz 2022: https://jewishpress.com/news/israel/israeli-arabs/arab-israeli-mk-calls-to-eliminate-israeli-flag-jewish-statehood-national-anthem-and-law-of-return/2022/08/21
- Jerusalem Post, Grundgesetz Volksabstimmung 2014: https://www.jpost.com/national-news/knesset-passes-first-basic-law-in-22-years-referendum-on-land-concessions-345169
- Times of Israel, Smotrichs Plan 2017: https://www.timesofisrael.com/pm-welcomes-attendees-at-confab-promoting-arab-emigration-from-israel/
- Yahoo, Konferenz zur Besiedlung Gazas Januar 2024: https://uk.news.yahoo.com/israeli-ministers-attend-conference-calling-150537116.html
- Ynet, Behörde für die freiwillige Ausreise März 2025: https://ynetnews.com/article/bkbnvha3jl
- Arutz Sheva, Aufhebung des Abkopplungsgesetzes nur für Nordsamaria 2023: https://www.israelnationalnews.com/news/368693
- CBC, freiwillige Auswanderung als beschönigender Begriff: https://www.cbc.ca/1.7099090
- Al Jazeera, Sisi und Abdullah gegen Vertreibung 2025: https://www.aljazeera.com/news/2025/1/29/egypts-el-sisi-rejects-trumps-suggestion-to-take-in-palestinians
- Carnegie, Jordanien nennt erzwungene Umsiedlung eine Kriegserklärung: https://carnegieendowment.org/emissary/2025/02/trump-gaza-plan-displacement-egypt-jordan-saudi-response?lang=en
- Africanews, Trump will Gaza dauerhaft leeren 2025: https://www.africanews.com/2025/02/17/gaza-egypt-jordan-step-up-efforts-to-counter-trump-proposal/
- Wikipedia, Ausnahmezustand in Israel: https://en.wikipedia.org/wiki/Israeli_state_of_emergency
- Jerusalem Post, Ausnahmezustand seit 1948: https://jpost.com/national-news/high-court-upholds-state-of-emergency
- Times of Israel, Deri gibt das Wirtschaftsministerium für das Gasabkommen ab 2015: https://www.timesofisrael.com/pm-deri-quits-economy-ministry-paving-way-for-gas-deal/
- Jerusalem Post, Entschädigung für Deri 2015: https://jpost.com/israel-news/politics-and-diplomacy/pm-expected-to-authorize-gas-deal-after-deri-quits-economy-ministry-431686
- Jewish Press, Senkung von Mehrwert- und Unternehmenssteuer 2015: https://jewishpress.com/news/breaking-news/netanyahu-kahlon-cut-taxes-to-spur-sluggish-economy/2015/09/03
- Wikipedia, Steuern in Israel: https://en.wikipedia.org/wiki/Taxation_in_Israel
- Times of Israel Blog, Stufen der Einkommensteuer 2014: https://blogs.timesofisrael.com/2014-payroll-changes-for-salaried-employees-in-israel/
- Globes, Einkommensteuer seit 2013 nicht erhöht: https://en.globes.co.il/en/article-employee-tax-burden-rising-in-israel-1001117484
- Globes, Grunderwerbsteuer für Investoren 2015: https://en.globes.co.il/en/article-mortgage-taking-reached-record-nis-7b-in-june-1001052372
- Globes, Wirkung der Grunderwerbsteuer auf Investoren: https://en.globes.co.il/en/article-treasury-seeks-instant-investment-property-tax-hike-1001046833
- Jerusalem Post, Wehrdienst für Männer ab Juli 2015 nur noch 32 Monate: https://www.jpost.com/israel-news/idf-cuts-male-soldiers-service-from-36-to-32-months-408154
- INSS, Kürzung des Wehrdienstes 2014 bis 2021: https://www.inss.org.il/publication/short-service/
- Israel Policy Forum, Freistellung der Ultraorthodoxen und Gesetz von 2014: https://www.israelpolicyforum.org/wp-content/uploads/2024/04/The-Haredi-Exemption.pdf
- KAS, Quoten für Ultraorthodoxe 2015 bis 2017: https://www.kas.de/de/web/israel/laenderberichte/detail/-/content/wehrpflicht-fuer-ultrareligioese
- Jerusalem Post, Quoten für Ultraorthodoxe verfehlt: https://www.jpost.com/Israel-News/Defense-Ministry-Haredi-enlistment-targets-of-current-conscription-law-not-being-met-432510
- Jerusalem Post, Verteidigungsbudget 2015: https://www.jpost.com/Israel-News/Politics-And-Diplomacy/Knesset-kicks-off-budget-debates-434288
- Globes, Verteidigungsbudget 2015 mit Nachträgen: https://en.globes.co.il/en/article-nis-25b-israel-defense-budget-supplement-approved-1001091536
- IDI, Entscheidung über Krieg nach dem Grundgesetz Die Regierung: https://en.idi.org.il/articles/51077
- Wikipedia, israelische Verluste in Kriegen: https://en.wikipedia.org/wiki/Israel_casualties_of_war
- Times of Israel, Gefallene im Gazakrieg 2014: https://www.timesofisrael.com/fallen-idf-soldiers-in-operation-protective-edge
- Außenministerium Israel, Gefallene im Gazakrieg 2014: https://embassies.gov.il/MFA/FOREIGNPOLICY/Terrorism/Pages/IDF-soldiers-killed-in-Operation-Protective-Edge.aspx
- Israel Hayom, Libanon 1985 bis 2000 und Krieg 2006: https://www.israelhayom.com/2020/05/24/israel-marks-20-years-from-historic-lebanon-withdrawal/
- OECD, Entwicklungshilfe Israels: https://www.oecd.org/en/publications/development-co-operation-profiles_2dcf1367-en/full-report/israel_fdb72fa3.html
- Times of Israel, Budget gegen Delegitimierung 2016: https://www.timesofisrael.com/israel-seen-as-a-pariah-state-says-top-strategy-official/
- Times of Israel, Gesetz zu den Geldern der Autonomiebehörde 2018: https://www.timesofisrael.com/knesset-passes-law-freezing-pa-funding-over-terror-payouts/
- Jewish Chronicle, Abstimmung über das Gesetz 2018: https://thejc.com/news/israel/israel-freezes-palestinian-authority-funds-over-terror-payouts-spemxl3s
- Ynet, Budget des Bildungsministeriums 2015 und 2016: https://www.ynetnews.com/article/4698277
- Jerusalem Post, Hochschulbudget 2014: https://www.jpost.com/Israel-News/Universities-Colleges-and-students-band-together-to-fight-budget-cuts-409859
- Bar-Ilan-Universität, Studiengebühren 2020/21: https://www.biu.ac.il/sites/default/files/inline-files/Tuition_2_Asubmitted.pdf
- Times of Israel, Kernfächer an ultraorthodoxen Schulen 2015: https://www.timesofisrael.com/knesset-rolls-back-haredi-secular-studies-requirement/
- Ynet, Abstimmung über die Kernfächer 2015: https://www.ynetnews.com/article/4836192
- Times of Israel, Haushalt 2015 und 2016 mit Gesundheitsministerium: https://www.timesofisrael.com/knesset-narrowly-passes-first-reading-of-massive-2-year-budget/
- Jerusalem Post, Erweiterung des Gesundheitskorbs 2015: https://www.jpost.com/israel-news/health/treasury-allocation-for-expanding-health-basket-remains-nis-300-376043
- Nationalversicherung, Sätze der Gesundheitssteuer: https://www.btl.gov.il/English%20Homepage/Insurance/Ratesandamount/Pages/forSalaried.aspx
- Wikipedia, Cannabis in Israel: https://en.wikipedia.org/wiki/Cannabis_in_Israel
- Jewish Chronicle, Kabinett für Bußgeld statt Strafe 2017: https://www.thejc.com/news/israel/israeli-cabinet-approves-decriminalising-use-of-marijuana-1.433874
- Times of Israel, Gesetz zur Legalisierung 2020: https://www.timesofisrael.com/cannabis-legalization-bill-clears-first-hurdle
- Times of Israel, Unterstützer über die Parteien hinweg: https://www.timesofisrael.com/marijuana-decriminalization-bill-penalizes-users-under-21/
- Nationalversicherung, Beiträge 2015: https://www.btl.gov.il/English%20Homepage/Publications/AnnualSurvey/2015/Documents/Chapter%204_Collection.pdf
- Nationalversicherung, Altersrente und Renteneintrittsalter 2015: https://www.btl.gov.il/English%20Homepage/Publications/AnnualSurvey/2015/Documents/Chapter%203_Old%20Age.pdf
- Bank of Israel, Mindestlohn 2015 bis 2017: https://boi.org.il/media/jd0bwyd4/chap-5.pdf
- Nationalversicherung, Kindergeld 2015 und 2016: https://www.btl.gov.il/English%20Homepage/Publications/AnnualSurvey/2016/Documents/Chapter%203_Children.pdf
- Arutz Sheva, Rentenzuschlag im Koalitionsvertrag mit Yisrael Beiteinu 2016: https://www.israelnationalnews.com/news/212785
- Times of Israel, Streit um Renten für Einwanderer 2016: https://www.timesofisrael.com/coalition-talks-snag-over-immigrant-pensions/
- Al Jazeera, Gesetz zur Familienzusammenführung: https://www.aljazeera.com/features/2022/3/15/devastating-how-israel-is-pulling-palestinian-families-apart
- Wikipedia, Gesetz über Staatsbürgerschaft und Einreise: https://en.wikipedia.org/wiki/Citizenship_and_Entry_into_Israel_Law
- Adalah, Gesetz zum Entzug der Staatsbürgerschaft 2023: https://www.adalah.org/en/law/view/608
- Adalah, Entzug wegen Illoyalität seit 2008: https://www.adalah.org/en/content/view/10693
- Al Jazeera, Jordanien zieht 2023 seinen Botschafter ab: https://www.aljazeera.com/news/2023/11/1/jordan-recalls-ambassador-to-israel-to-protest-gaza-catastrophe
- ABC News, Stopp der Hilfsgüter 2025 mit der Regierung Trump abgestimmt: https://www.goodmorningamerica.com/news/story/israel-blocks-aid-gaza-hamas-ceasefire-phase-1-119338884
- VOA über GlobalSecurity, Ägypten und Katar zum Stopp 2025: https://www.globalsecurity.org/military/library/news/2025/03/mil-250303-voa03.htm
- The Journal, EU ohne Maßnahme im Juli 2025: https://www.thejournal.ie/eu-israel-trade-deal-6763140-Jul2025
- Euronews, EU ohne Aussetzung des Abkommens im April 2026: https://www.euronews.com/2026/04/21/eu-ministers-reject-calls-to-suspend-israeli-trade-agreement-over-war-crimes
- Wikipedia, Abramowitz und das Modell der Zeit für einen Wechsel: https://en.wikipedia.org/wiki/Alan_Abramowitz
- NPR, Anschlag an der Allenbybrücke 2024: https://www.npr.org/2024/09/08/g-s1-21433/3-israelis-killed-shooting-west-bank-jordan-border-crossing
- FDD, Gasabkommen mit Ägypten 2025 trotz Gaza-Krieg: https://www.fdd.org/analysis/egypt-inks-multi-billion-dollar-energy-deal-with-israel-despite-gaza-tensions/
- TBS News, Jordanien nennt Vertreibung eine Kriegserklärung: https://www.tbsnews.net/hamas-israel-war/jordan-fears-worst-coming-gaza-war-722726
- Al Jazeera, Jordanien stoppt das Abkommen Wasser gegen Strom 2023: https://www.aljazeera.com/news/2023/11/16/jordan-says-it-will-not-sign-energy-and-water-exchange-deal-with-israel
- The National, Sisi nennt Israel einen Feind 2025: https://www.thenationalnews.com/news/mena/2025/09/18/egypt-strengthens-sinai-security-and-mobilises-forces-amid-rising-tension-with-israel
- Middle East Eye, ägyptische Truppen im Nordsinai 2025: https://www.middleeasteye.net/news/israel-concerned-about-egypts-military-buildup-sinai-report-says
- CBS News, Ägypten kündigt 2012 das Gasabkommen: https://www.cbsnews.com/news/egypt-terminates-natural-gas-deal-with-israel
- Reuters über Forth, Trumps Zustimmung im November 2026: https://www.forth.news/articles/Cgt2mGhhDtc9UwNRnJKx6
- NPR über OPB, Demokraten gewinnen 2026 beide Kammern: https://www.opb.org/article/2026/11/04/2026-midterms-democrats-win-the-senate/
- DeFi Rate, Wettmärkte zur Wahl 2028 im Oktober 2026: https://defirate.com/odds/us-president/snapshot/2026-10-24T2357/
- AP über PBS, die USA greifen im Juni 2025 in den Krieg gegen den Iran ein: https://www.pbs.org/newshour/world/trump-says-u-s-has-struck-3-iranian-nuclear-sites-joining-israeli-military-campaign
- Yahoo, gemeinsamer Krieg der USA und Israels gegen den Iran ab Februar 2026: https://www.yahoo.com/news/articles/trump-says-us-started-major-072612802.html
- Spokesman-Review, Biden gegen Angriffe auf die Atomanlagen 2024: https://www.spokesman.com/stories/2024/oct/02/biden-says-he-wont-support-an-israeli-strike-on-ir
- Arms Control Association, Fordow nur mit amerikanischen Bomben: https://www.armscontrol.org/act/2024-11/news/under-us-pressure-israel-avoids-iran-nuclear-targets
- Karol und Miguel, Kosten des Irakkriegs bei der Wahl 2004: https://www.american.edu/spa/faculty/upload/electoralcostofwar.pdf
- Jerusalem Post, Wahlausschuss für Richter bis 2025: https://www.jpost.com/israel-news/article-846691
- AP über ClickOrlando, Gesetz zur Richterwahl 2025: https://www.clickorlando.com/news/world/2025/03/27/israels-parliament-approves-a-key-part-of-netanyahus-divisive-judicial-overhaul/
- Times of Israel, Gesetz zur Richterwahl 2025: https://www.timesofisrael.com/liveblog_entry/knesset-passes-contentious-law-to-increase-political-control-over-judicial-appointments/
- Jerusalem Post, Todesstrafe für Terroristen 2026: https://www.jpost.com/israel-news/politics-and-diplomacy/article-891688
- The JC, Todesstrafe für Terroristen 2026: https://www.thejc.com/news/israel/knesset-passes-death-penalty-bill-e4tetyee
- AP über ADN, Todesstrafe als Regelstrafe 2026: https://www.adn.com/nation-world/2026/03/30/israels-parliament-approves-death-penalty-by-hanging-for-palestinians-convicted-of-deadly-attacks/
- JTA, Mindeststrafen für Steinewürfe: https://www.jta.org/?p=1088764
- Times of Israel, Mindeststrafen für illegale Waffen 2021: https://www.timesofisrael.com/knesset-okays-minimum-sentences-for-possession-trafficking-illegal-weapons/
- Times of Israel, Mindestalter für Haft: https://www.timesofisrael.com/ministers-approve-lowering-minimum-incarceration-age-to-12/
- Al Jazeera, Jugendgesetz 2016: https://www.aljazeera.com/news/2016/8/3/israel-imprisonment-of-palestinian-children-decried
- Jerusalem Post, Sorgerecht für kleine Kinder: https://www.jpost.com/Israel/Ctee-End-gender-discrimination-in-custody-cases
- Globes, Ziel für Wohnungen auf Staatsland 2015: https://en.globes.co.il/en/article-housing-cabinet-approves-subsidized-housing-program-1001046916
- Staatskontrolleur, Programm für verbilligte Wohnungen: https://library.mevaker.gov.il/sites/DigitalLibrary/Documents/2020/70a/EN/204-mehir-lamishtaken-Taktzir-EN.pdf
- Globes, Gesetz für faire Mietverträge 2017: https://en.globes.co.il/en/article-knesset-enacts-fair-rents-law-1001197670
- Jerusalem Post, Entwurf zur Mietpreisbremse 2015: https://www.pressreader.com/israel/jerusalem-post/20150729/281732678188885
- I-REC, Strommix 2015: https://www.trackingstandard.org/wp-content/uploads/I-REC-Country-Assessment-Israel_v1.pdf
- Times of Israel, Gasrahmen und Artikel 52: https://www.timesofisrael.com/high-court-challenges-stability-clause-in-controversial-gas-deal/
- Reuters über York, Leviathan wartet auf den Rahmen: https://mideastenvironment.apps01.yorku.ca/2016/03/israeli-court-blocks-governments-natural-gas-plan-in-blow-to-energy-firms-reuters-ynet/
- Engineer Live, Urteil und neue Fassung 2016: https://www.engineerlive.com/node/12890
- Al-Monitor, Regulierungsgesetz aufgehoben 2020: https://al-monitor.com/originals/2020/06/israel-west-bank-benjamin-netanyahu-high-court-settlement.html
- Axios, neun Außenposten legalisiert 2023: https://www.axios.com/2023/02/12/israel-legalizes-west-bank-outposts-settlements-biden-objection
- Peace Now, Aufhebung des Abzugsgesetzes für Nord-Samaria: https://peacenow.org.il/en?p=38616
- Jewish Press, Kaminitz-Gesetz und Ra'am: https://jewishpress.com/news/israel/israeli-arabs/lapid-may-repeal-the-kaminitz-law/2022/10/19
- Globes, Staugebühr eingefroren: https://en.globes.co.il/en/article-transport-ministry-freezes-tel-aviv-congestion-charge-plan-1001441496
- Globes, Kaufsteuer auf Autos: https://en.globes.co.il/en/article-1000674116
- Ynet, Kaufsteuer auf Autos und Elektroautos: https://www.ynetnews.com/business/article/r1fcg5z00me
- Globes, Kraftstoffsteuer je Liter 2015: https://en.globes.co.il/en/article-gasoline-to-fall-below-nis-6-per-liter-saturday-night-1001077272
- Globes, Einnahmen aus der Kraftstoffsteuer 2015: https://en.globes.co.il/en/article-fuel-in-israel-more-expensive-than-most-of-eu-1001098240
- Pew, Wechsel zwischen jüdischen Gruppen 2024: https://www.pewresearch.org/short-reads/2025/03/26/4-facts-about-religious-switching-within-judaism-in-israel/
- Jerusalem Post nach IDI, arabische Parteien in der Regierung 2021: https://jpost.com/israel-elections/nearly-half-of-israelis-support-government-enabled-by-arab-parties-664041
- Universität Tel Aviv, Umfrage unter arabischen Bürgern 2026: https://english.tau.ac.il/node/3932
- JNS, arabische Beteiligung 2026 und Ben Gvir: https://jns.org/analysis/decoding-israels-vote-electorate-divided-netanyahu-resilient-arabs-rising
- Jerusalem Post, Beteiligung in Rahat 2026: https://jpost.com/israel-election-2026/article-913383
- Al Jazeera, Gesamtbeteiligung 2026: https://aljazeera.com/news/2026/10/27/israel-election-turnout-highest-in-50-years-as-voting-continues
- Kursiv, Sitze der arabischen Parteien 2026: https://uz.kursiv.media/en/2026-10-30/israel-elections-arab-parties-netanyahu/
- INSS, arabische Beteiligung 2022: https://www.inss.org.il/wp-content/uploads/2022/11/No.-1661.pdf
- INSS, Wählerschaft 2022: https://www.inss.org.il/?p=108769
- Doha Institute, Ergebnisse 2022: https://www.dohainstitute.org/en/Lists/ACRPS-PDFDocumentLibrary/israeli-knesset-elections-the-rise-of-the-religious-right.pdf
- Dayan Center, Umfrage unter arabischen Bürgern Ende 2024: https://dayan.org/file-download/download/public/18301
- Jerusalem Post, Budget der Jeschiwot 2016: https://jpost.com/israel-news/yeshiva-budget-hits-all-time-high-after-israel-approves-new-increase-483284
- Jerusalem Post, Budget der Jeschiwot 2014: https://www.jpost.com/israel-news/budget-for-religious-services-and-yeshivas-doubled-by-current-government-in-2015-449331
- JTA, Konversionsreform 2014 und Rücknahme 2015: https://www.jta.org/2015/07/07/politics/5-things-to-know-about-israels-failed-conversion-reform
- Times of Israel, Minimarkt-Gesetz 2018: https://www.timesofisrael.com/minister-says-he-wont-enforce-law-to-shut-mini-markets-on-shabbat/
- Jerusalem Post, Schiedsgerichte der religiösen Gerichte 2026: https://jpost.com/israel-news/article-891046
- IDI, Zehut mit Trennung von Staat und Religion: https://en.idi.org.il/israeli-elections-and-parties/parties/zehut/
- Tablet, Zehut und das Oberrabbinat: https://www.tabletmag.com/sections/israel-middle-east/articles/israels-spiritual-gangster
- JNS nach IDI, junge Israelis rechts 2022: https://www.jns.org/news/poll-israelis-remain-proud-of-identity-youth-identify-more-as-right-wing
- Reichman-Universität, junge Israelis und Demokratie: https://www.runi.ac.il/en/research-institutes/government/libres/research/democratic-values-and-challenges-to-democracy/young-israelis-are-drifting-away-from-democracy
- Research and Politics, Jahrgänge und Haltung zum Konflikt 1981 bis 2019: https://journals.sagepub.com/doi/full/10.1177/20531680241258512
- Jerusalem Post nach Midgam, Zehut und junge Rechte 2019: https://jpost.com/Breaking-News/Feiglin-popular-among-right-wing-young-voters-says-polling-czar-585990
- Jerusalem Post, Bayit Yehudi gegen Strafen 2014: https://m.jpost.com/national-news/knesset-committee-decides-on-criminal-sanctions-for-haredi-draft-evaders-341952
- Jerusalem Post, Bennett und die Rücknahme der Strafen 2015: https://m.jpost.com/israel-news/yesh-atid-file-high-court-petition-against-annulment-of-obligatory-military-service-for-haredi-men-435187
- Asharq al-Awsat, Budget von Mossad und Schin Bet: https://eng-archive.aawsat.com/?p=55373335
- Walla, Mitglieder und Beitrag im Likud 2017: https://news.walla.co.il/item/3090345
- Walla, Beitrag der Awoda 2013: https://news.walla.co.il/item/2601263
- Arutz Sheva, Vorwahl im Likud 2014: https://www.israelnationalnews.com/tags/Elections_2015/15
- Times of Israel, Vorwahl der Awoda 2015: https://www.timesofisrael.com/labor-members-kick-off-party-primaries/
- Times of Israel, Mitglieder des Jüdischen Heims 2014: https://www.timesofisrael.com/likuds-bleak-lifeless-primary-good-news-for-netanyahu/
- Arutz Sheva, Mitglieder des Jüdischen Heims 2019: https://www.israelnationalnews.com/news/223362
- Jerusalem Post, Mitglieder von Meretz 2015: https://m.jpost.com/israel-elections/analysis-meretz-plays-inside-baseball-and-strikes-out-388341
- Nevo, Gesetz über die Parteienfinanzierung, Wahlausgaben und laufende Ausgaben: https://www.nevo.co.il/law_html/law00/72482.htm
- Staatskontrolleur, Prüfung der Wahl zur 23. Knesset, Gutachten und Anstellung von Kandidaten: https://library.mevaker.gov.il/sites/DigitalLibrary/Documents/2022/2022-Mimun-Knesset23.pdf
- Staatskontrolleur, Grundsätze 2026, Wahlausgaben und laufende Ausgaben: https://media.mevaker.gov.il/mevaker/media/mfzpwmc4/2026-emphasis-and-principles.pdf
- Wikipedia, Yachad 2015 mit Rabbi Meir Mazuz: https://en.wikipedia.org/wiki/Yachad_(political_party)
- Arutz Sheva, Rabbiner wechseln 2015 von Shas zu Yachad: https://www.israelnationalnews.com/news/191495
- Jerusalem Post, Rabbinerkomitee von Haredi Public 2026: https://www.jpost.com/israel-election-2026/article-911772
- JFeed, Ergebnis von Haredi Public 2026: https://www.jfeed.com/hareidim/tno0l1
- Arutz Sheva, Genauigkeit der Umfragen 2015: https://www.israelnationalnews.com/news/260263
- Madad, Genauigkeit der Umfragen 2022: https://themadad.com/english/poll-accuracy-2022/
- Jewlicious, Richtung der Umfragefehler 2019 und 2022: https://jewlicious.com/2026/10/israel-election-2026-polls-who-will-win/
- Jerusalem Post, Umfragen und Ergebnis 2026: https://www.jpost.com/opinion/article-913538
- Nannestad und Paldam, Kosten des Regierens: https://repec.econ.au.dk/repec/afn/wp/99/wp99_9.pdf
- Cuzán 2022, Kosten des Regierens neu geprüft: https://ircommons.uwf.edu/esploro/outputs/journalArticle/The-first-two-laws-of-politics/99380171950706600
- Valentim 2021, Einzug ins Parlament und Normalisierung: https://papers.ssrn.com/abstract=3289275
- IDI, arabische Wähler vor der Wahl 2022: https://en.idi.org.il/articles/46164
- Dayan Center, arabische Bürger im Mai 2023: https://runi.ac.il/media/vuwlmcil/arab-survey-arik-rudnitzky23.pdf
- Dayan Center, 77,2 % für eine arabische Partei in der Regierung: https://dayan.org/content/integration-and-influence-survey-arab-citizens-israel
- IDI, Religiöser Zionismus zehn Jahre nach dem Abzug aus Gaza: https://www.idi.org.il//en.idi.org.il/articles/5173
- Spielmechanik aus dem zurückübersetzten Code der Vollversion 1.02 und der Demo 1.02 sowie der Spielanleitung
- JDN, Likud zahlt über 300.000 Schekel an Direct Polls: https://www.jdn.co.il/?p=1840831
- Times of Israel, Out for Change, 12,5 % der 1997 bis 2001 Geborenen aus ultraorthodoxen Familien nicht mehr ultraorthodox: https://www.timesofisrael.com/study-finds-growing-numbers-leaving-haredi-community-but-many-staying-religious/
- Times of Israel, Yotzim L'Shinui, bis 30 gehen 15,3 % der Männer und 11,9 % der Frauen: https://www.timesofisrael.com/more-young-haredim-leaving-the-fold-than-previously-thought-study-finds/
- Jewish Press, etwa 3.000 Aussteiger im Jahr, 64 % bleiben religiös: https://jewishpress.com/news/israel/survey-64-of-israelis-who-left-haredi-society-remained-religious/2021/12/10
- Yahoo nach Jerusalem Post, die meisten ultraorthodoxen Rekruten hatten das Milieu schon verlassen: https://www.yahoo.com/news/articles/most-haredi-idf-recruits-had-092533673.html
- Wikipedia, Religion in Israel, Anteile der jüdischen Gruppen 2022: https://en.wikipedia.org/wiki/Religion_in_Israel
- IDI, Likud Beitenu 2013 mit 11 Sitzen weniger als beide Parteien zuvor: https://en.idi.org.il/israeli-elections-and-parties/parties/likud-beitenu/
- Israel Education Center, Gründe für den Verlust von Likud Beiteinu 2013: https://israeled.org/nineteenth-knesset-elections-held
- Wikipedia, Yisrael BaAliyah 1996 bis 2003: https://en.wikipedia.org/wiki/Yisrael_BaAliyah
- JTA, Umfragen erwarteten für Yisrael BaAliyah 1996 drei bis vier Sitze: https://www.jta.org/archive/behind-the-headlines-yisrael-baaliyahs-success-uplifts-spirits-of-immigrants
- Times of Israel, Ergebnis April 2019, Neue Rechte 3,22 %, Union der rechten Parteien 3,70 %: https://www.timesofisrael.com/4335320-ballots-cast-who-got-what/
- Wikipedia, Saleh Saad, Platz 26 der Zionistischen Union, für Drusen reserviert: https://en.wikipedia.org/wiki/Saleh_Saad
- Wikipedia, Abdullah Abu Ma'aruf, Platz 13 der Vereinten Liste, Hadash: https://en.wikipedia.org/wiki/Abdullah_Abu_Ma%27aruf
- Mondoweiss, Abu Ma'aruf als einziger drusischer Abgeordneter der Vereinten Liste: https://mondoweiss.net/2015/03/meet-the-joint-list
- Bank of Israel, Arbeitslosenquote 2003 10,7 %: https://boi.org.il/en/communication-and-publications/additional-publications/general/the-labor-market/
- Jerusalem Post nach Abraham Initiatives, getötete arabische Bürger 2019 bis 2023: https://www.jpost.com/israel-news/crime-in-israel/article-780239
- Pettigrew, Thomas F. und Tropp, Linda R. (2006), A Meta-Analytic Test of Intergroup Contact Theory. Journal of Personality and Social Psychology 90 (5).
- Al-Monitor nach Daily Alert, Tibi verlässt die Vereinte Liste nach gescheiterten Versuchen, mehr Plätze zu bekommen: https://dailyalert.org/archive/index.php?id=73392

- Cohen, Dehejia und Romanov, Elastizität der Geburten auf das Kindergeld 0,12 bis 0,18: https://ageconsearch.umn.edu/record/275719/files/15-2008.pdf
- Globes, Senkung von Mehrwertsteuer und Unternehmenssteuer kostet 5,7 Mrd. Schekel im Jahr: https://en.globes.co.il/en/article-israels-budget-deficit-down-to-2-1001072429
- Bank of Israel, Jahresbericht 2019, Wachstum 2015 bis 2019: https://www.boi.org.il/media/mv2iblrj/chap-2e.pdf
- Bank of Israel, Jahresbericht 2020, Wachstum des BIP je Einwohner 2016 bis 2020: https://www.boi.org.il/media/wmdnye4c/chap-2.pdf
- Bank of Israel, Jahresbericht 2009, Wachstum 0,7 % in der Weltfinanzkrise: https://boi.org.il/en/communication-and-publications/additional-publications/general/the-governors-letter-1/
- Bank of Israel, Jahresbericht 2008, Wachstum 2004 bis 2007 5,0 bis 5,4 %: https://boi.org.il/media/pxge5o1q/pe_1.pdf
- IWF, Artikel-IV-Bericht 2017, reales Wachstum des BIP: https://imf.org/-/media/Files/Publications/CR/2017/cr1775.ashx

- OECD, Health at a Glance 2017, 10 % mehr Gesundheitsausgaben je Einwohner bringen 3,5 Monate: https://www.oecd-ilibrary.org/what-has-driven-life-expectancy-gains-in-recent-decades-a-cross-country-analysis-of-oecd-member-states_5jfksz209pxw.pdf
- Nationale Versicherung, Vorausschau der Lebenserwartung bis 2065: https://www.btl.gov.il/Mediniyut/BakashatNetunim/dohot/Documents/TachazitTmuta.pdf
- PopulationPyramid nach UN, Lebenserwartung 2082: https://www.populationpyramid.net/mortality/israel/2082/
- Times of Israel, Lebenserwartung 2023 83,8 Jahre: https://www.timesofisrael.com/topic/life-expectancy/
- Statistikamt, Sterbefälle 2015 nach Gruppe: https://www.odata.org.il/dataset/6071929f-3e8d-40cc-9d21-3e935ff656b4/resource/8edb9711-4da9-4d3e-b3d5-181942213602/download/3fc97296-cfa3-4f7b-a874-190ba5e0bc18.pdf
- Jewish Virtual Library nach Statistikamt, Einwanderer 2013 bis 2025: https://www.jewishvirtuallibrary.org/jsource/Immigration/Immigration_to_Israel.html
- IDI, Anteil der jüdischen Einwanderer aus der früheren Sowjetunion: https://en.idi.org.il/articles/47418
- Algemeiner, 85 % der nichtjüdischen Einwanderer über die Enkelklausel: https://www.algemeiner.com/?p=651955
- MEI, Anträge auf Familienzusammenführung nach dem Auslaufen 2021: https://mei.edu/?p=38831
- JNS, über 130.000 Einbürgerungen 1993 bis 2003: https://www.jns.org/israel-news/citizenship-law-gets-second-chance-as-knesset-passes-first-reading
- Times of Israel, Abwanderung 2022 bis 2024 und Schnitt 2009 bis 2021: https://www.timesofisrael.com/hidden-cost-of-war-125000-israelis-emigrated-between-2022-and-2024/
- Globes, Abwanderung der in Israel Geborenen: https://en.globes.co.il/en/article-1001526265
- Jewish Press nach Statistikamt, Wanderungsbilanz Jerusalem 2015: https://jewishpress.com/news/israel/jerusalem/statistics-bureau-on-eve-of-jerusalem-day-more-haredim-fewer-residents/2017/05/17
- Ynet, Wanderungsbilanz Tel Aviv 2014: https://www.ynetnews.com/articles/0,7340,L-4774260,00.html
- Arutz Sheva, Wanderungsbilanz Haifa 2014: https://www.israelnationalnews.com/news/208449
- Jerusalem Post (Assaf-Shapira), 3,1 Zuzüge je gebauter Wohnung: https://www.jpost.com/In-Jerusalem/Maintaining-migration-balance-565541
- Peace Now nach Statistikamt, Baubeginne in den Siedlungen 2015 und 2016: https://peacenow.org.il/en?p=28352
- Times of Israel, Wachstum der Siedler 2017: https://www.timesofisrael.com/settler-growth-rate-declines-for-sixth-straight-year/
- Israel in Figures, Judäa, Samaria und Gaza als Gebiet des Statistikamts ab 1972: https://cdn.ruarxive.org/public/saved_istmat/books/47765_1.pdf

- Chalfin und McCrary, Elastizität der Kriminalität auf die Polizei etwa −0,5: https://www.nber.org/system/files/working_papers/w18815/w18815.pdf
- BESA, neun von zehn Raketen auf geschützte Gebiete abgefangen 2014: https://besacenter.org/wp-content/uploads/2015/02/111eng_web1.pdf
- CSIS, neun Batterien zu Beginn des Kriegs 2014: https://missilethreat.csis.org/defsys/iron-dome/
- Forward nach JTA und Kanal 2, Zustimmung zu Netanyahu 2014: https://forward.com/fast-forward/204773/gaza-war-done-benjamin-netanyahus-political-fight
- Jerusalem Post, Zustimmung in der ersten Woche 2014 57 %: https://www.jpost.com/Israel-News/Politics-And-Diplomacy/Poll-finds-huge-fall-in-PMs-approval-rating-372293
- Irish Times, qualifizierte Mehrheit für die Aussetzung der Handelsvorteile: https://www.irishtimes.com/world/europe/2025/09/17/explainer-what-would-the-suspension-of-the-eu-israel-trade-deal-mean
- BTA, Sanktionen gegen Minister brauchen Einstimmigkeit: https://www.bta.bg/en/news/968878-european-commission-proposes-sanctions-against-israel-including-suspension-of-t
- Euronews, 227 Mio. Euro Zoll im Jahr: https://www.euronews.com/my-europe/2025/09/17/eu-moves-to-sanction-israel-over-gaza-west-bank-humanitarian-crisis

- Al Jazeera, Angriff von USA und Israel auf den Iran am 28.02.2026: https://www.aljazeera.com/news/2026/2/28/us-israel-bomb-iran-a-timeline-of-talks-and-threats-leading-up-to-attacks
- CFR, Hisbollah greift am 02.03.2026 ein: https://cfr.org/global-conflict-tracker/conflict/political-instability-lebanon
- AP über KSAT, Waffenruhe im April und neuer Beschuss im Juni 2026: https://www.ksat.com/news/world/2026/06/08/a-timeline-of-the-escalating-tensions-between-iran-and-israel-over-lebanon/
- Wikipedia, Knessetwahl am 27.10.2026: https://en.wikipedia.org/wiki/2026_Israeli_legislative_election
