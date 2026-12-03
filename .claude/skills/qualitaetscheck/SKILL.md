---
name: qualitaetscheck
description: Prüft eine Prozesskarte der Community handwerksmAIster mit ihrem Material gegen Kartenstandard, Stil und Leitplanken und schreibt ein Prüfprotokoll. Nutzen vor jeder Freigabe.
argument-hint: "[Karten-ID]"
allowed-tools: Read, Edit, Glob, Grep, Bash
---

# Qualitätscheck

Karte: $ARGUMENTS

## Prüfpunkte

Prüf jeden Punkt und notiere ok oder was fehlt.

1. Alle IDs im Datenkopf und im Text gibt es in der Datenbasis. Das Build-Skript meldet keine Fehler.
2. So geht's hat höchstens fünf Schritte, jeder mit (KI), (Regel) oder (Mensch).
3. Prüfen und freigeben hat höchstens drei Punkte.
4. Die Karte erklärt nichts, was eine Grundlage, ein Methodenvideo oder eine Tech-Demo erklärt, sondern verweist.
5. Datenschutzklasse stimmt mit dem Text überein, bei Klasse 3 stehen beide Wege drin.
6. Rechtliche Hinweise haben eine Quelle in `quellen`, und die Quelle hat einen Link.
7. Kein Zeitversprechen, keine Ersparnis als Zusage.
8. Beispiele sind als Beispiel gekennzeichnet, kein erfundener Erfahrungsbericht.
9. Keine Klickanleitung für ein Werkzeug in der Karte.
10. Stil nach `00-system/stil.md`. Du-Form, keine Gedankenstriche, kaum Doppelpunkte, ganze Sätze, keine Sätze mit „Nicht weil“ oder „Sondern weil“, keine Floskeln.
11. Kein `[FEHLT]` und kein `[PRÜFEN]` in Karte und Material.
12. Die Platzhalter `<!-- auto:du-brauchst -->`, `<!-- auto:material -->` und `<!-- auto:wirtschaftlichkeit -->` stehen noch da.
13. Anne hat die Karte einmal selbst durchgespielt. Das fragst du sie.

## Ergebnis

Schreib das Protokoll als Kommentar direkt unter den Datenkopf, so dass es beim Export verschwindet.

```
<!-- Qualitätscheck JJJJ-MM-TT: 11 von 13 ok. Offen: 6 Quelle Q-004 ohne Link, 13 Test durch Anne -->
```

Behebe, was du selbst beheben darfst, also Stil, Länge, Verweise. Inhaltliches und Rechtliches gibst du an Anne zurück. Sind alle Punkte ok, sag Anne, dass sie mit `/freigeben $ARGUMENTS` freigeben kann.
