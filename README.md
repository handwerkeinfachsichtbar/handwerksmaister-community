# Datenbasis und Werkstatt handwerksmAIster

Hier liegen alle Inhalte der Community an einer Stelle. Das sind 93 Prozesse mit Datenkopf, 139 Materialien, 11 Methoden, 7 Grundlagen, 17 Tech-Demos, 5 Lernpfade, 7 Ereignisketten, 16 Werkzeuge und 7 Quellen. Die Werkstatt in Claude Code schreibt daraus Karten, Material und Videoskripte. Du prüfst, testest und gibst frei.

## Einrichten, einmal

1. Den Ordner `handwerksmaister-community` in Obsidian als eigenen Vault öffnen, über den Vault-Wechsler unten links und Ordner als Vault öffnen. Er liegt bewusst nicht im Vault KI-Team, damit sich die Regeln des KI-Teams und der Werkstatt in Claude Code nicht mischen. Die Datenköpfe erscheinen als Eigenschaften.
2. Im Terminal in den Ordner wechseln und ein Git-Repository anlegen.
   ```
   git init
   git add .
   git commit -m "Datenbasis aus der Prozessanalyse"
   ```
   Danach ein privates Repository auf GitHub anlegen und verbinden, so wie bei deiner Website.
3. In `werkstatt/config.json` steht der Pfad zum Community Manager. Wenn du den Ordner verschiebst, pass ihn dort an. Dann bekommt er nach jedem Build die aktuellen Daten.
4. Einmal das Build-Skript laufen lassen.
   ```
   python3 werkstatt/build.py
   ```
   Am Ende muss stehen `0 Fehler`.
5. Im Ordner `claude` starten und mit `/agents` prüfen, ob **werkstatt** da ist.

Die Datei `.claude/settings.json` erlaubt Claude Code, das Build-Skript und die Git-Befehle add, commit, status und diff ohne Rückfrage auszuführen. Wenn du das nicht willst, lösch die Datei.

## So läuft eine Karte

1. `/karte-erstellen M-02` schreibt den Kartentext.
2. `/material-erstellen M-02` schreibt Prompts, Vorlagen, Checklisten.
3. Du liest, testest einmal mit deinem eigenen Claude-Konto und ersetzt `[PRÜFEN]`-Stellen.
4. `/qualitaetscheck M-02` prüft gegen den Standard.
5. `/freigeben M-02` gibt frei, das machst nur du.
6. `/skool-export` legt Text und Dateien in `ausgabe/skool/M-02/`. Du stellst sie in Skool ein.
7. `/skool-export M-02 https://www.skool.com/...` trägt den Link ein, die Karte gilt dann als online.

Für Videos `/video-skript GL3` oder `/video-skript TD-09`. Einmal im Monat oder nach einer Meldung aus deinem Plattform-Monitoring `/pruefliste`.

## Betriebscheck-Seite

Bei jedem Build entsteht `ausgabe/betriebscheck/index.html`. Die Seite kennt die Karten und weiß, welche schon online sind. Solange keine Karte einen Skool-Link hat, läuft sie als Vorschau mit dem ganzen Startpaket.

1. In `werkstatt/config.json` den Link zur Skool-Gruppe und die Links zu Impressum und Datenschutz deiner Website eintragen.
2. Build laufen lassen und die Datei per FTP bei All-Inkl hochladen, etwa in einen Ordner `betriebscheck`.
3. Nach jeder Veröffentlichung neuer Karten wieder hochladen.

Die Seite speichert nichts, setzt keine Cookies und lädt keine Schriften von Google. Wenn deine Website Bebas Neue und Inter selbst hostet, kann die Werkstatt sie einbinden.

## In Obsidian

- `Übersicht.base` zeigt Tabellen mit allen Prozessen, dem Startpaket, offenen Entwürfen, Material und Videos. Dafür muss das Kern-Plugin Bases an sein.
- Datenköpfe kannst du in den Eigenschaften ändern. Die Codes stehen in `00-system/stammdaten.json`, die Felder in `00-system/schema.md`.
- In `ausgabe/` nichts von Hand ändern, der Ordner wird bei jedem Build neu geschrieben.

## Was nie hier hineingehört

Namen, Mailadressen oder sonstige Daten von Mitgliedern und deren Kunden. Die bleiben bei CopeCart, Skool, Tally und Brevo. In `90-auswertung/` stehen nur Summen.
