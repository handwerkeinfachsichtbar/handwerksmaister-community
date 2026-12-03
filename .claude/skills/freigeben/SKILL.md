---
name: freigeben
description: Gibt eine Karte, ein Material, ein Skript oder eine Tech-Demo der Community handwerksmAIster frei, nachdem Anne es ausdrücklich gesagt hat. Setzt Freigabe, Version und Prüfdatum und macht den Commit.
argument-hint: "[ID oder mehrere IDs]"
disable-model-invocation: true
allowed-tools: Read, Edit, Glob, Grep, Bash
---

# Freigeben

IDs: $ARGUMENTS

Dieser Skill läuft nur, wenn Anne ihn selbst aufruft. Die Werkstatt startet ihn nie von sich aus.

## Schritte

1. Prüf für jede ID, dass kein `[FEHLT]` und kein `[PRÜFEN]` mehr im Text steht. Bei Karten gilt das auch für ihr Material. Ist noch etwas offen, gib nichts frei und nenn Anne die Stellen.
2. Setz im Datenkopf
   - `freigabe: "freigegeben"`
   - `version` auf `"1.0"`, wenn es vorher unter 1.0 war, sonst die nächste Nummer nach Annes Angabe, Korrektur 1.1, neuer Ablauf 2.0
   - `geaendert` auf heute und `aenderung` auf einen Satz
   - `naechste_pruefung` nach `pruefintervall_monate` in `00-system/stammdaten.json`, also Tech-Demo 3 Monate, Karte und Material 6, Methode und Grundlage 12
   - `pruefen: "nein"`
3. Gib das Material einer Karte gleich mit frei, wenn Anne nichts anderes sagt.
4. `python3 werkstatt/build.py`, dann Commit mit „Freigabe“ und den IDs.
5. Sag Anne, dass sie mit `/skool-export` die Seiten für Skool erzeugen kann.
