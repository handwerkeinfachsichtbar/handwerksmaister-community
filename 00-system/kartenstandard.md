# Prozesskarten-Standard

Vorne steht nur, was man zum Loslegen braucht, und das passt auf einen Bildschirm. Höchstens fünf Schritte und drei Prüfpunkte. Alles andere wird aufgeklappt. In Skool ist eine Karte eine Seite im passenden Kurs, Titel beginnt mit Karten-ID und Tätigkeit.

## Aufbau

| Teil | Inhalt | Quelle im Datenkopf |
|---|---|---|
| Titel | Karten-ID und Kartenname | id, kartenname |
| Das bringt's | Problem und Ergebnis in zwei Sätzen, für wen es passt | ausgangslage, ergebnis, warum_wichtig |
| Lohnt sich nicht, wenn | ein Satz, wann man es lassen soll | neu schreiben |
| Du brauchst | Vorher Erledigtes, Grundlagen, Werkzeuge, Datenschutzklasse | wird beim Export erzeugt aus braucht, grundlagen, werkzeuge, datenschutzklasse |
| So geht's | höchstens fünf Schritte, jeder markiert mit (KI), (Regel) oder (Mensch) | neu schreiben, Hinweise in werkzeuge_hinweis |
| Prüfen und freigeben | höchstens drei Prüfpunkte und wer freigibt | kontrolle_mensch |
| Material | Prompt, Vorlage, Checkliste, Anleitung, Methodenvideo, Tech-Demo | wird beim Export erzeugt aus material, methoden, tech_demos |
| Mehr Details | Auslöser, Eingangsdaten, wer was macht, Datenschutz | ausloeser, eingangsdaten, datenschutz_hinweis, quellen |
| Wirtschaftlichkeit | Einrichtung, Pflege, Ersparnis als Schätzung | wird beim Export erzeugt aus einrichtung, wartung, zeit_heute_h_monat, ersparnis_h_monat |
| Nächste Stufe | was sich ändert, Voraussetzungen, verwandte Karten, Ereigniskette | zielstufe, Ketten in 50-pfade-ketten |
| Stolpersteine | häufige Fragen aus der Community | Fragen-Log des Community Managers |
| Abschnitte | je Teilprozess und Variante ein Abschnitt | Prozesse mit elternkarte gleich dieser Karte |

Die Teile Du brauchst, Material und Wirtschaftlichkeit schreibst du nicht von Hand. Im Text steht dort nur ein Platzhalter wie <!-- auto:material -->, den das Build-Skript beim Export füllt. So bleibt jede Angabe an einer Stelle.

Teilprozesse und Varianten stehen als eigener Abschnitt in der Elternkarte, etwa M-25 Bewertungsmonitoring in M-24.

Karten der Datenschutzklasse 3 bekommen zwei Wege, eine Vorlagen-Variante ohne Kundendaten in der KI und eine Variante für den Team-Tarif mit Auftragsverarbeitung.

## Muster M-23 Nach Bewertungen fragen

- Kopf: M-23, für Mitglieder unter Sichtbar werden, Methode Persönlich antworten mit Bausteinen, Zielstufe 4, leicht, Priorität hoch, spart laut Schätzung etwa 1,2 Stunden im Monat
- Das bringt's: Um Bewertungen wird selten gebeten, und wenn, dann nur bei besonders zufriedenen Kunden. Bewertungen sind der stärkste lokale Hebel, eine feste Regel ersetzt das Bauchgefühl.
- Lohnt sich nicht, wenn du kaum Privatkunden hast und fast nur für Generalunternehmer arbeitest.
- Du brauchst Wissenspaket, Bewertungslink aus dem Google-Profil, Kundenliste mit Einwilligung (G-03), Datenschutzklasse 3, also Team-Tarif oder Vorlagen-Variante.
- So geht's
  1. Abnahme oder Schlussrechnung löst die Bitte aus, bei jedem Kunden (Regel)
  2. Einwilligung in der Kundenliste prüfen. Mit Einwilligung per Mail, sonst persönlich mit QR-Karte (Regel)
  3. Claude macht die Vorlage persönlich mit einem Detail aus dem Projekt (KI)
  4. Monteur oder Inhaber schickt oder übergibt die Bitte (Mensch)
  5. Nach einer Woche einmal erinnern, dann nicht mehr (Regel)
- Prüfen und freigeben: Monteur oder Inhaber sendet, keine Auswahl nach Zufriedenheit. Keine Rabatte oder Geschenke für Bewertungen.
- Material: Bewertungsbitte für Mail, WhatsApp und Karte, QR-Karte, Checkliste richtiger Zeitpunkt, Methodenvideo MV5
- Datenschutz: Mailanfrage ohne ausdrückliche Einwilligung ist unzulässige Werbung (BGH VI ZR 225/17). Keine Anreize und kein selektives Anfragen nach den Richtlinien von Google.
- Nächste Stufe 4: Die Bitte wird Teil der Kette Baustelle abgeschlossen und startet mit dem Projektsteckbrief X-04.
