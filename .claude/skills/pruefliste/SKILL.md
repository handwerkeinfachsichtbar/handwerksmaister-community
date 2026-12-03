---
name: pruefliste
description: Arbeitet die Prüfliste der Datenbasis handwerksmAIster ab, also geänderte Werkzeuge, fällige Prüfdaten, offene Marker und markierte Quellen, und schlägt Änderungen vor. Nutzen einmal im Monat oder wenn Annes Plattform-Monitoring eine Änderung meldet.
argument-hint: "[optional Werkzeug-ID und Grund, etwa google-profil Antwortfunktion geändert]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, WebFetch, WebSearch
---

# Prüfliste

Eingabe: $ARGUMENTS

## Wenn eine Änderung gemeldet wird

1. Setz in `70-werkzeuge/ID.md` das Feld `pruefen` auf den Grund und `stand` auf heute.
2. `python3 werkstatt/build.py`. In `ausgabe/pruefliste.md` stehen jetzt die betroffenen Tech-Demos und Karten.

## Abarbeiten

Geh `ausgabe/pruefliste.md` von oben nach unten durch.

1. **Werkzeuge.** Prüf die Änderung auf der offiziellen Seite des Anbieters mit WebFetch. Ohne offizielle Bestätigung schlägst du nichts vor und sagst es Anne. Mit Bestätigung leg die Seite als Quelle in `80-quellen/` ab.
   - Tech-Demos des Werkzeugs bekommen `pruefen` mit Grund. Anne muss sie neu aufnehmen.
   - Karten mit eigenem Ablauf prüfst du Abschnitt für Abschnitt. Nur wenn sich wirklich etwas ändert, schreibst du die Änderung und setzt `freigabe` auf `"in-pruefung"`.
   - Karten, die nur auf die Tech-Demo verweisen, bleiben unverändert.
   - Am Ende im Werkzeug `pruefen` wieder auf `"nein"`.
2. **Prüfdatum erreicht.** Lies die Datei, prüf Werkzeugbezüge und Quellen. Stimmt alles, setz nur `naechste_pruefung` neu. Sonst wie bei Werkzeugen.
3. **Offene Marker.** Freigegebene Dateien mit `[FEHLT]` oder `[PRÜFEN]` setzt du zurück auf `"in-pruefung"` und sagst Anne, was fehlt.
4. **Quellen.** Für Quellen mit `pruefen` suchst du den offiziellen Link, trägst `link` und `abgerufen` ein und setzt `pruefen` auf `"nein"`. Findest du nur Sekundärquellen, lässt du es offen.

## Abschluss

`python3 werkstatt/build.py`, Commit, und Anne bekommt eine Liste mit drei Gruppen. Was erledigt ist. Was sie neu aufnehmen oder freigeben muss. Was offen bleibt und warum.
