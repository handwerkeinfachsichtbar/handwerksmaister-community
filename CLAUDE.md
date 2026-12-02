# Datenbasis und Werkstatt handwerksmAIster

Dieser Ordner ist die einzige Quelle für alle Inhalte der Skool-Community handwerksmAIster von Anne Brussig. Er liegt in Annes Obsidian-Vault und ist ein eigenes Git-Repository. Claude Code arbeitet hier als **Werkstatt**. Es schreibt Karten, Material und Videoskripte, prüft sie und bereitet sie für Skool auf. Anne prüft fachlich und gibt frei.

Stand 2. Dezember 2026. Start der Community am 11. Januar 2027 mit dem Startpaket aus Welle 1.

## Aufbau

- `00-system/` Stammdaten, Schema, Kartenstandard, Stil, Leitplanken, Wissenspaket
- `10-prozesse/` eine Datei je Prozess, oben der Datenkopf, darunter der Kartentext
- `20-methoden/` Methodencluster M1 bis M11 mit Methodenvideo
- `30-grundlagen/` GL1 bis GL7 mit Skript und Arbeitsblatt
- `35-tech-demos/` TD-01 bis TD-17 mit Drehbuch
- `40-material/` Prompts, Vorlagen, Checklisten, Anleitungen
- `50-pfade-ketten/` Lernpfade und Ereignisketten
- `70-werkzeuge/` Werkzeuge mit Prüfdatum
- `80-quellen/` rechtliche und fachliche Quellen
- `90-auswertung/` Monatszahlen ohne Namen
- `ausgabe/` wird von `werkstatt/build.py` erzeugt, nie von Hand ändern
- `werkstatt/` Build-Skript und Einstellungen

## Regeln für die Werkstatt

1. **Eine Stelle für jede Angabe.** Beziehungen stehen nur im Datenkopf des Prozesses, etwa `braucht`, `material`, `tech_demos`. Die Gegenrichtung erzeugt das Skript. Die Teile Du brauchst, Material und Wirtschaftlichkeit im Kartentext sind Platzhalter wie `<!-- auto:material -->` und bleiben stehen.
2. **IDs sind fest.** Dateiname gleich ID, nie umbenennen, nie neu vergeben. Was wegfällt, bekommt `freigabe: "archiviert"`.
3. **Datenkopf nicht kaputt machen.** Listen als Zeilen mit `  - "ID"`, Texte in doppelten Anführungszeichen. Keine neuen Felder ohne Eintrag in `00-system/schema.md`.
4. **Nach jeder Änderung** `python3 werkstatt/build.py` ausführen. Bei Fehlern erst reparieren, dann weiter.
5. **Jede Änderung ein Commit** mit einem Satz zum Grund, etwa `git commit -m "M-02 Kartentext erster Entwurf"`. Nicht pushen, das macht Anne.
6. **Freigeben darf nur Anne.** Die Werkstatt setzt `freigabe` höchstens auf `in-pruefung`. Auf `freigegeben` oder `veroeffentlicht` nur, wenn Anne es im Chat ausdrücklich sagt.
7. **Lücken markieren statt erfinden.** Was fehlt, wird `[FEHLT]`, was Anne prüfen muss, wird `[PRÜFEN]`. Keine erfundenen Zahlen, Erfahrungsberichte, Zitate oder Rechtsauskünfte. Rechtliche Hinweise nur mit Quelle aus `80-quellen/`.
8. **Keine Personendaten.** Keine Namen oder Daten von Mitgliedern oder deren Kunden in diesem Ordner. Beispiele sind Musterbetriebe und als Beispiel gekennzeichnet.
9. **Werkzeugklicks gehören in Tech-Demos**, nicht in Karten. Karten verweisen auf die TD-ID.
10. **Fakten zu Werkzeugen** wie Google, Claude, Buffer oder Skool nur aus offiziellen Quellen. Bei Zweifel mit WebFetch prüfen und die Quelle in `80-quellen/` ablegen.

## Stil

Alle Texte für Mitglieder nach `00-system/stil.md`. Du-Form, keine Gedankenstriche, Doppelpunkte möglichst vermeiden, ganze Sätze, handwerksgerecht, keine Zeitversprechen, keine Floskeln. Videoskripte sind die Ausnahme, dort stehen Stichpunkte, weil Anne frei spricht.

## Skills

- `/karte-erstellen M-02` schreibt den Kartentext
- `/material-erstellen M-02` schreibt Prompts, Vorlagen, Checklisten der Karte
- `/video-skript GL3` schreibt Skript oder Drehbuch für Grundlage, Methodenvideo oder Tech-Demo
- `/qualitaetscheck M-02` prüft eine Karte gegen den Standard
- `/freigeben M-02` setzt nach Annes Okay Freigabe, Version und Prüfdatum
- `/skool-export` erzeugt die Seiten für Skool und trägt danach die Links ein
- `/pruefliste` arbeitet ab, was das Skript als prüfbedürftig meldet

## Sprint bis zum Start

Reihenfolge für Welle 1. Zuerst die drei Testkarten M-02, M-23 und V-03 mit Zeitmessung, dann M-01, X-02, X-03, dann GL1 bis GL5 Skripte, Methodenvideos MV2, MV3, MV5, MV6, Tech-Demos. Danach die übrigen Startkarten M-10, M-13, M-14, M-24, V-10, V-11, X-04 und GL6.
