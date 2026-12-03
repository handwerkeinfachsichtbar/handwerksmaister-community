---
name: skool-export
description: Erzeugt aus allen freigegebenen Karten der Community handwerksmAIster die Seiten und Dateien zum Einstellen in Skool und trägt nach dem Einstellen Link und Status veröffentlicht ein. Nutzen, wenn Anne Karten in Skool einstellen will oder Links nachtragen möchte.
argument-hint: "[leer zum Exportieren, oder ID und Skool-Link zum Nachtragen]"
allowed-tools: Read, Edit, Glob, Grep, Bash
---

# Skool-Export

Eingabe: $ARGUMENTS

## Exportieren

1. `python3 werkstatt/build.py` ausführen.
2. Für jede freigegebene Karte liegt jetzt `ausgabe/skool/ID/seite.md` mit dem fertigen Text und `ausgabe/skool/ID/material/` mit den Dateien. Karten mit offenen Markern stehen in `ausgabe/pruefliste.md` unter Nicht exportiert.
3. Gib Anne eine Liste, sortiert nach Kurs und Ordner aus dem Datenkopf, mit
   - Kurs und Ordner in Skool
   - Seitentitel, also ID und Kartenname
   - Pfad zur Datei mit dem Text
   - welche Dateien sie hochladen soll
   - welches Video dazugehört, mit `video_url` aus Grundlage, Methode oder Tech-Demo, oder [FEHLT], wenn es noch nicht aufgenommen ist
4. Erinnere Anne, dass der Text in Skool von Hand eingefügt wird. Eine Schnittstelle dafür gibt es nicht.

## Links nachtragen

Wenn Anne eine ID und einen Link nennt, etwa `M-02 https://www.skool.com/...`, setz im Datenkopf
- `skool_url` auf den Link
- `freigabe: "veroeffentlicht"`
- `geaendert` auf heute

Dann `python3 werkstatt/build.py` und Commit. Die Karte erscheint danach in `ausgabe/was-ist-neu.md` und gilt im Betriebscheck als online.
