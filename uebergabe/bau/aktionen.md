# Aktionen des Spielers

Stand 24. Dezember 2026. Alles läuft über kern/api.py. „Im Kern“ nennt die Funktion, die auch der Computer benutzt oder in der seine Entscheidung abgetrennt wurde. Alle Tests stehen in tests/test_spieler_aktionen.py, dazu spielt tests/test_spieler_verlauf.py ganze Partien.

## Aktionen im eigenen Zug

| Aktion | Bereich | Quelle im Konzept | Funktion im Kern | Stand | Test |
| --- | --- | --- | --- | --- | --- |
| gebaeude_bauen | Gebaeude | Bildschirme, Gebäude | finanzen.bauen | fertig | test_gebaeude |
| gebaeude_abstufen | Gebaeude | Bildschirme, Gebäude, Entwurf Gebaeude (abstufen, abreißen ist Stufe 0) | finanzen.abstufen | fertig | test_gebaeude |
| kredit_aufnehmen | Finanzen | Bildschirme, Finanzen. Finanzfenster | finanzen.kredit | fertig | test_finanzen |
| kredit_zurueckzahlen | Finanzen | Entwurf Finanzen | Konto | fertig | test_finanzen |
| ruecklage_einzahlen | Finanzen | Bildschirme, Finanzen | Konto | fertig | test_finanzen |
| ruecklage_auszahlen | Finanzen | Bildschirme, Finanzen | Konto | fertig | test_finanzen |
| umfrage_bestellen | Umfragen | Bildschirme, Umfragen, Milieus, Gesetzesfenster | umfragen.bestellen | fertig | test_umfragen, test_lesen |
| haltung_aendern | Politik | Bildschirme, Politik. Gründung und Position einer Partei | parteien.haltung_festlegen, haltung_folgen | fertig | test_thema_und_haltung |
| thema_setzen | Parteizentrale | Aktuelle Themen | themen.partei_themen | fertig | test_thema_und_haltung |
| rat_ablegen | Parteizentrale | Rat ablegen, Entwurf ParteizentraleRat | politiker.rat_weg, rat_gruendet | fertig | test_rat |
| werbung_buchen | Wahlkampf | Bildschirme, Wahlkampf. Wahlkampf nach Regionen | wahlkampf.buchung_bauen, faellig, _ausfuehren, wahlkampf_kommunal._ausfuehren | fertig | test_wahlkampf |
| agentur_buchen | Wahlkampf | Bildschirme, Wahlkampf. Kampagnenagentur | wahlkampf.AGENTUR, _woche | fertig | test_wahlkampf |
| anwerben | Anwerben | Bildschirme, Anwerben. Personal, Anwerben und Austritt | politiker.werbe_wert, geworben | fertig | test_anwerben |
| politiker_entlassen | Politiker | Personal, Zeile Entlassen | politiker.entlassen | fertig | test_entlassen_und_chef |
| chef_wechseln | Politiker | Chef, Zeile Spielerpartei | politiker.chef_absetzen, chef_wechsel | fertig | test_entlassen_und_chef |
| aufstellung_festlegen | Politiker | Bildschirme, Parteizentrale. Flügel und Listenaufstellung | politiker.listenaufstellung | fertig | test_aufstellung |
| gesetz_vormerken | Politik | Bildschirme, Politik und Abstimmung | koalition.einbringbar, _runde_spieler, vorlage_einbringen | fertig | test_gesetze |
| runde_auslassen | Politik | Bildschirme, Politik (Passen) | koalition._runde_spieler | fertig | test_gesetze |
| vormerkung_loeschen | Politik | Bildschirme, Politik (jederzeit änderbar) | s.vorgemerkt | fertig | test_gesetze |
| stimme_festlegen | Abstimmung | Mehrere Spieler. Farben der Partner | koalition.stimme_mensch, abstimmen | fertig | test_stimme |
| notfall_einbringen | Abstimmung | Notfall bei vollem Druck (Lücke 58) | koalition.einbringbar, vorlage_einbringen | fertig | test_notfall |
| aufloesungsgesetz | Neuwahl | Bildschirme, Neuwahl und Vertrauen | koalition.aufloesen | fertig | test_neuwahl |
| knesset_aufloesen | Neuwahl | Bildschirme, Neuwahl und Vertrauen | koalition.aufloesen | fertig | test_neuwahl |
| misstrauensvotum | Neuwahl | Bildschirme, Neuwahl und Vertrauen. Änderung 417 | koalition.alternativregierung, regierung.bilden | fertig | test_misstrauen |
| koalition_verlassen | Kabinett | Bildschirme, Kabinett. Mehrere Spieler | koalition.austreten | fertig | test_austritt |
| partner_entlassen | Kabinett | Bildschirme, Kabinett. Rauswurf | koalition.rauswerfen | fertig | test_partner_entlassen |
| koalition_erweitern | Erweiterung | Bildschirme, Nachverhandlung und Erweiterung | koalition.nv_vollziehen, nv_gescheitert | fertig | test_erweitern |
| einsatz_beginnen | Verteidigung | Bildschirme, Ressorts. Militäreinsatz | land.einsatz_beginnen, verdeckt, einsatz_zustimmung | fertig | test_verteidigung |
| einsatz_beenden | Verteidigung | Bildschirme, Ressorts | land.einsatz_beenden | fertig | test_verteidigung |
| dauerbefehl_setzen | Verteidigung | Kampf zwischen den Kriegen | land.dauerbefehl, kzk | fertig | test_verteidigung |
| staat_benennen | GemeinsamerStaat | Bilder und Sonderfälle, gemeinsamer Staat | s.staat | fertig | test_gemeinsamer_staat |
| buendnis_anbieten | Anbieten | Bildschirme, Parteizentrale und Verhandlungen zwischen Parteien | buendnis.zusammenlegen | fertig | test_buendnis, test_zwei_spieler |
| fraktion_verlassen | Parteizentrale | Trennung | listenereignis.fraktion_verlassen | fertig | test_buendnis, test_zwei_spieler |

## Fragen an den Spieler

„jetzt“ heißt, die Woche wartet auf die Antwort. „Zug“ heißt, die Frage steht im nächsten Zug da, ohne Antwort gilt nach Ablauf die Standardantwort.

| Frage | Bildschirm | Inhalt | Wann |
| --- | --- | --- | --- |
| sondierung | Regierungsbildung | Optionen ja oder nein, vor jedem Versuch umstellbar | jetzt |
| empfehlung | Regierungsbildung | wen der Präsident beauftragen soll, auch sich selbst | jetzt |
| angebot | Koalition | annehmen, ablehnen, Gegenangebot | jetzt |
| tolerieren | Koalition | ja, Enthaltung, nein | jetzt |
| verhandeln | Verhandler | Option wählen und Angebot bauen | jetzt |
| nachbessern | Verhandler | nachgeben, ablehnen, neues Angebot | jetzt |
| ministeramt | Kabinett | neue Ressorts besetzen | jetzt |
| eintritt | Erweiterung | Angebot, in die Regierung einzutreten | jetzt |
| erweiterung_antwort | Erweiterung | Forderungen beim eigenen Angebot | jetzt |
| runde | Politik | eigene Runde, einbringen oder passen | jetzt |
| abstimmung | Abstimmung | Stimme zu einer Vorlage | Zug |
| zustimmung | Zustimmung | Vorlage im eigenen Ressort zulassen | jetzt |
| oeffentlich | Abstimmung | Blockade öffentlich machen | Zug |
| bestaetigung | Bestaetigung | jährliche Bestätigung | jetzt |
| aufloesung | Neuwahl | fehlende Stimmen zur Auflösung | jetzt |
| rotation_anspruch | KabinettRotation | neuer Chef des Partners | jetzt |
| einsatz | Verteidigung | Antwort auf einen Angriff | jetzt |
| veto | Veto | Einsatz oder Auflösung zulassen | jetzt |
| einheitsregierung | Kabinett | im Krieg eintreten, danach bleiben | jetzt |
| tempelberg | Nachrichten | Ereignis 2017 als Ministerpräsident | jetzt |
| alte_liste | Listen | alte Liste weiterführen | jetzt |
| plaetze | Listen | mehr Plätze für den Partner | jetzt |
| listen | Listen | 3 Runden Angebote | jetzt |
| liste_erweitern | Listen | dritte Partei auf der Liste | jetzt |
| liste_angebot | Listen | Angebot eines anderen Spielers | jetzt |
| verzicht_zusage | Listen | Zusage gegen Verzicht | jetzt |
| verzicht_angebot | Listen | selbst verzichten | jetzt |
| stimmteilung | Stimmteilung | Abkommen | jetzt |
| stimmteilung_angebot | Stimmteilung | Angebot eines anderen Spielers | jetzt |
| kommunal_listen | KommunalListen | antreten, Bündnis, Kandidat je Ort | jetzt |
| kommunal_stimmteilung | KommunalStimmteilung | Abkommen je Ort | jetzt |
| rat_verhandeln | Stadtrat | Koalition im Rat | jetzt |
| rat_nachgeben | Kommunalwahl | nachgeben, ablehnen, andere Koalition | jetzt |
| rat_angebot | Stadtrat | Angebot an die eigene Ratsfraktion | jetzt |
| bewerbung | Anwerben | aufnehmen oder ablehnen | Zug |
| anwerben_gegenangebot | Anwerben | Gegenangebot eines Politikers | Zug |
| herausforderung | Politiker | Wahl des Vorsitzes annehmen oder ablehnen | Zug, Pflicht |
| nachfolge | Politiker | neuer Chef, wenn der alte ausfällt | jetzt |
| nominierung | Praesident | Kandidat zur Präsidentenwahl | Zug |
| zielmilieu | Parteizentrale | neues Zielmilieu | Zug |
| grossspende | Finanzen | annehmen oder ablehnen | Zug |
| buendnis | Verhandlung | Anschluss oder Fusion, Angebot eines Computers | Zug |
| buendnis_gegenangebot | Verhandlung | seine Forderung | Zug |
| buendnis_spieler | Verhandlung | Angebot eines anderen Spielers | Zug |

## Nicht als Aktion gebaut

| Punkt | Warum |
| --- | --- |
| Mitglieder, Parlament, Karte, Wahlabend, Archiv, Profil | nur ansehen |
| Kabinett umbilden, Minister entlassen | gibt es laut Konzept nicht |
| gebuchte Werbung zurücknehmen | steht nicht im Konzept |
| 2015 gar nicht antreten | die Listen der Startwahl stehen fest |
| Tolerierung vorzeitig beenden | steht nicht im Konzept, der Tolerierer stimmt bei der jährlichen Bestätigung ab |
