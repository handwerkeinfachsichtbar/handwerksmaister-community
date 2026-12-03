---
name: karte-erstellen
description: Schreibt den Kartentext einer Prozesskarte der Community handwerksmAIster nach dem Kartenstandard, aus den Daten im Datenkopf. Nutzen, wenn Anne eine Karte neu schreiben oder überarbeiten lassen will.
argument-hint: "[Karten-ID, etwa M-02]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Karte erstellen

Karte: $ARGUMENTS

## Vorbereitung

1. Lies `10-prozesse/$ARGUMENTS.md`. Die Karte muss `status: "eigene-karte"` haben. Sonst sag Anne, in welcher Elternkarte der Abschnitt steht, und bearbeite dort den Abschnitt.
2. Lies alle Prozesse, deren `elternkarte` diese ID ist. Sie werden Abschnitte am Ende der Karte.
3. Lies die Hauptmethode in `20-methoden/`, die Grundlagen in `30-grundlagen/`, die Tech-Demos in `35-tech-demos/` und die Quellen in `80-quellen/`, die im Datenkopf stehen.
4. Lies `00-system/kartenstandard.md`, `00-system/stil.md` und `00-system/leitplanken.md`. Das Muster ist `10-prozesse/M-23.md`.

## Schreiben

Fülle nur diese Teile des Textes. Die Platzhalter `<!-- auto:... -->` bleiben unverändert stehen.

- **Das bringt's.** Zwei Sätze aus ausgangslage, ergebnis und warum_wichtig. Problem zuerst, dann was am Ende anders ist.
- **Lohnt sich nicht, wenn.** Ein Satz, für wen die Karte nichts bringt. Ableiten aus Betriebsgröße, Einrichtungsaufwand und Kundschaft. Bist du unsicher, schreib `[PRÜFEN]` dazu.
- **So geht's.** Höchstens fünf Schritte. Jeder endet mit (KI), (Regel) oder (Mensch). Der Auslöser ist Schritt 1. Werkzeugklicks gehören nicht hierher, verweise auf die Tech-Demo.
- **Prüfen und freigeben.** Höchstens drei Punkte aus kontrolle_mensch, als kurze ganze Sätze.
- **Mehr Details.** Auslöser, Eingangsdaten und Datenschutz in zwei bis vier Sätzen. Rechtliches nur so, wie es in datenschutz_hinweis und den Quellen steht. Bei Datenschutzklasse 3 beschreibst du beide Wege, Vorlagen-Variante ohne Kundendaten und Team-Tarif.
- **Nächste Stufe.** Was sich auf der nächsten Reifegradstufe ändert, mit Verweis auf eine Ereigniskette aus `50-pfade-ketten/`, wenn die Karte dort vorkommt.
- **Stolpersteine.** Bleibt „Noch keine.“, bis der Community Manager Fragen liefert.
- **Abschnitte.** Für jeden Teilprozess und jede Variante zwei bis vier Sätze mit dem Unterschied zur Hauptkarte.

## Abschluss

1. Im Datenkopf `freigabe` auf `"in-pruefung"`, `geaendert` auf heute, `aenderung` auf einen Satz setzen. Die Version bleibt.
2. Fehlt Material, frag Anne, ob du gleich `/material-erstellen` anschließen sollst.
3. `python3 werkstatt/build.py`, dann Commit.
4. Sag Anne, welche `[PRÜFEN]`-Stellen offen sind und was sie beim Testen ausprobieren soll.
