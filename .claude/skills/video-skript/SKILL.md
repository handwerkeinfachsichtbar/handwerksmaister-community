---
name: video-skript
description: Schreibt Sprechzettel für Grundlagenvideos GL1 bis GL7 und Methodenvideos sowie Drehbücher für Tech-Demos TD-01 bis TD-17 der Community handwerksmAIster, mit Schnittmarken für kurze Fassungen auf YouTube und Instagram. Nutzen vor jeder Aufnahme.
argument-hint: "[GL3, M5 oder TD-09]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, WebFetch
---

# Video-Skript

Eingabe: $ARGUMENTS. GL-IDs liegen in `30-grundlagen/`, Methoden mit Methodenvideo in `20-methoden/`, Tech-Demos in `35-tech-demos/`.

Anne spricht frei nach Stichpunkten. Ein Skript ist deshalb ein Sprechzettel, kein ausformulierter Text.

## Grundlagen- und Methodenvideo

1. Lies die Datei, alle Prozesse aus `fuer_prozesse` oder die Karten mit dieser Hauptmethode, dazu `00-system/leitplanken.md` und bei GL3 `00-system/wissenspaket.md`.
2. Schreib in den Abschnitt `## Skript`:
   - **Ziel** in einem Satz, was das Mitglied danach kann
   - **Länge** als Richtwert, Grundlagen 8 bis 12 Minuten, Methodenvideos 5 bis 8
   - **Einstieg** mit einer Situation aus dem Betriebsalltag, die jeder kennt, als Stichpunkte. Kein erfundenes Erlebnis von Anne.
   - **Drei bis fünf Abschnitte**, je Überschrift, drei bis sechs Stichpunkte, darunter in einer Zeile, was im Bild zu sehen ist
   - **Merksatz** für das Ende
   - **Nächster Schritt**, also welche Karte oder welches Arbeitsblatt
   - **Kurzfassung** mit zwei bis drei Stellen, die sich als Clip für YouTube oder Instagram eignen, jeweils mit Abschnitt und Grund. Karten, Vorlagen und Prompts kommen nicht in die öffentliche Fassung.
3. Bei Grundlagen zusätzlich das Arbeitsblatt im Abschnitt `## Arbeitsblatt`, eine Seite, mit Feldern zum Ausfüllen.

## Tech-Demo

1. Lies die Datei und die Karten aus `fuer_prozesse`.
2. Prüfe mit WebFetch auf der offiziellen Hilfeseite des Werkzeugs, wie der Ablauf heute aussieht. Leg die Seite als Quelle in `80-quellen/` ab. Findest du nichts Offizielles, schreib `[PRÜFEN]` und sag es Anne.
3. Schreib in den Abschnitt `## Drehbuch`:
   - Länge 2 bis 4 Minuten
   - Was vorher offen sein muss
   - Nummerierte Klickfolge, je Schritt was Anne sagt in einem Stichpunkt
   - **Was verdeckt werden muss**, etwa Namen, Adressen, Kundendaten, Kontodaten
4. Trag im Datenkopf `stand_oberflaeche` mit dem heutigen Datum ein.

## Abschluss

`freigabe` auf `"in-pruefung"`, `geaendert` und `aenderung` setzen, `python3 werkstatt/build.py`, Commit. Sag Anne, was sie vor der Aufnahme vorbereiten muss.
