# Schema der Datenbasis

Jede Datei beginnt mit einem Datenkopf zwischen zwei Zeilen `---`. Obsidian zeigt ihn als Eigenschaften. Listen stehen als eingerückte Zeilen mit Bindestrich, Texte in doppelten Anführungszeichen. Codes und Namen der Codes stehen in `stammdaten.json`.

## Felder für alle Dateien mit Inhalt

| Feld | Bedeutung |
|---|---|
| typ | prozess, methode, grundlage, techdemo, material, pfad, kette, werkzeug, quelle |
| id | gleich dem Dateinamen, nie ändern |
| version | "0.1" im Entwurf, "1.0" bei Veröffentlichung, Korrektur 1.1, neuer Ablauf 2.0 |
| freigabe | entwurf, in-pruefung, freigegeben, veroeffentlicht, veraltet, archiviert |
| geaendert | Datum der letzten Änderung |
| aenderung | ein Satz, was sich geändert hat. Daraus entsteht Was ist neu |
| verantwortlich | heute immer Anne |
| naechste_pruefung | Datum. Tech-Demos nach 3 Monaten, Karten und Material nach 6, Methoden und Grundlagen nach 12 |
| pruefen | nein, oder ein Satz mit dem Grund, warum geprüft werden muss |
| skool_url | Link zur Seite in Skool, leer heißt noch nicht online |

## Prozess

| Feld | Bedeutung |
|---|---|
| kartenname | Name für Mitglieder |
| titel_analyse | Name aus der Prozessanalyse |
| status | eigene-karte, teilprozess, zusammengefuehrt, variante, methode, grundlage, leitplanke, menschlich, fachsoftware, community-service |
| elternkarte | bei Teilprozess, Variante, Zusammengeführt und Methode die ID der Karte, in der der Abschnitt steht |
| bereich | Code aus der Prozesslandkarte, etwa SI oder KB |
| bereich_mitglieder | Bereich, unter dem Mitglieder die Karte finden |
| sekundaere_bereiche | weitere Bereiche |
| methoden | Methodencluster, das erste ist die Hauptmethode |
| grundlagen | GL-IDs, die die Karte voraussetzt |
| braucht | Prozesse oder Grundlagen, die vorher erledigt sein sollten |
| material | Material-IDs aus 40-material |
| tech_demos | TD-IDs |
| werkzeuge | Werkzeug-IDs aus 70-werkzeuge |
| werkzeuge_hinweis | Text aus der Analyse, welche Werkzeuge wie helfen |
| quellen | Quellen-IDs aus 80-quellen |
| zielstufe | 0 bis 4, oder C für Community-Service |
| lernformat | T, D, K, A, W, G, -, X, Namen in stammdaten.json |
| lernpfade | F, S, K, B, P |
| welle | 1 bis 4, leer bei Abschnitten ohne eigene Karte |
| mvp | M, S, C, N, - |
| datenschutzklasse | 1 bis 4 |
| skool_kurs, skool_ordner | Ort in Skool |
| ausgangslage, ausloeser, haeufigkeit, eingangsdaten, ergebnis, kontrolle_mensch, datenschutz_hinweis, warum_wichtig, hinweis | Texte aus der Prozessanalyse |
| grad_phase1, art, zeit_heute_h_monat, ersparnis_h_monat, komplexitaet, einrichtung, wartung, nutzen, prioritaet | Bewertung aus der Prozessanalyse, Zeiten sind Schätzungen |

## Material

art ist prompt, vorlage, checkliste oder anleitung. erste_karte ist die Karte, für die es zuerst entstand. Welche Karten es nutzen, steht im Feld material der Prozesse.

## Methode, Grundlage, Tech-Demo

Methode hat name, handwerk, video und anpassung. Grundlage hat name, beschreibung, fuer_prozesse, pflicht, wann, welle, video_url. Tech-Demo hat name, werkzeug, fuer_prozesse, welle, stand_oberflaeche, video_url.

## Pfad und Kette

Pfade haben die Reihenfolge im Text. Jede Überschrift ist ein Ordner in Skool, jede Zeile darunter beginnt mit einer ID. Ketten haben ausloeser, eingang, knoten, folge und voraussetzung im Datenkopf.

## Werkzeug und Quelle

Werkzeug hat name, anbieter, aenderungsseite, stand. Quelle hat titel, link, abgerufen.
