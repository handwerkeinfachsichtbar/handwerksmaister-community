---
name: material-erstellen
description: Schreibt Prompts, Vorlagen, Checklisten und Kurzanleitungen für eine Prozesskarte der Community handwerksmAIster in die Dateien in 40-material. Nutzen nach karte-erstellen oder wenn Anne ein Material neu haben will.
argument-hint: "[Karten-ID oder Material-ID]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Material erstellen

Eingabe: $ARGUMENTS. Bei einer Karten-ID bearbeitest du alle Materialien aus ihrem Feld `material`, bei einer Material-ID nur dieses.

## Vor dem Schreiben

1. Lies die Karte in `10-prozesse/` mit Kartentext und Datenkopf.
2. Suche in `40-material/` nach Material mit ähnlichem Zweck. Passt eines, schlag Anne vor, es wiederzuverwenden, und trag dann die vorhandene ID im Feld `material` der Karte ein, statt neu zu schreiben.

## Je nach Art

**Prompt.** Ein Arbeitsauftrag an Claude, den ein Mitglied kopiert. Aufbau in dieser Reihenfolge. Rolle in einem Satz, Verweis auf das Wissenspaket im Claude-Projekt, was das Mitglied einfügt in eckigen Klammern wie [FOTOS] oder [STICHPUNKTE], was rauskommen soll mit Länge und Form, zwei bis vier Regeln aus den Leitplanken, zum Schluss die Bitte, Unklares nachzufragen statt zu raten. Kein Fachjargon.

**Vorlage.** Ein Text oder Formular zum Ausfüllen, mit Platzhaltern in eckigen Klammern. Wenn es um Nachrichten an Kunden geht, eine Fassung für Mail und eine kurze für WhatsApp.

**Checkliste.** Höchstens zehn Punkte, jeder eine prüfbare Frage oder Handlung.

**Anleitung.** Höchstens sieben Schritte. Werkzeugklicks nur, wenn es keine Tech-Demo dafür gibt.

## Regeln

- Stil nach `00-system/stil.md`, auch in Prompts.
- Keine echten Kundennamen, Adressen oder Telefonnummern, nur Platzhalter.
- Bei Datenschutzklasse 3 eine Variante ohne Kundendaten.
- Keine Versprechen zu Ergebnissen oder Zeit.

## Abschluss

1. `[FEHLT]` im Text ersetzen. Im Datenkopf `freigabe` auf `"in-pruefung"`, `geaendert` und `aenderung` setzen.
2. `python3 werkstatt/build.py`, dann Commit.
3. Sag Anne, welches Material sie einmal selbst mit Claude ausprobieren soll.
