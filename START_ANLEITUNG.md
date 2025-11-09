# Start-Anleitung für macOS

Dieses Projekt enthält zwei Start-Skripte für einfache Ausführung per Doppelklick auf macOS:

## Dateien

### 1. `start.command`
**Verwendung:** Hauptverzeichnis → startet das Binary aus `dist/`

**Wann verwenden:**
- Während der Entwicklung
- Zum Testen nach dem Build
- Wenn Sie im Projektverzeichnis arbeiten

**Verwendung:**
```bash
# Doppelklick auf start.command im Hauptverzeichnis
# Oder im Terminal:
./start.command
```

### 2. `start_dist.command`
**Verwendung:** Template für das `dist/`-Verzeichnis

**Wann verwenden:**
- Wird automatisch beim Build nach `dist/start.command` kopiert
- Für die Verteilung zusammen mit dem Binary

**Nach dem Build:**
```
dist/
├── check_descriptors_macos    # Hauptprogramm
└── start.command               # Starter (kopiert von start_dist.command)
```

## Schnellstart

### Für Entwickler (vor dem Build):

1. Build durchführen:
   ```bash
   ./build.sh
   ```

2. Programm starten:
   ```bash
   # Option 1: Doppelklick auf start.command
   # Option 2: Terminal
   ./start.command
   ```

### Für Endnutzer (nach dem Build):

1. Navigieren Sie zum `dist/`-Ordner
2. Doppelklick auf `start.command`
3. Das Programm startet im Terminal-Fenster

## Verteilung

Wenn Sie das Tool verteilen möchten, packen Sie zusammen:
```
BKA_Chargeback_Tool/
├── check_descriptors_macos    # Hauptprogramm
└── start.command               # Starter für Doppelklick
```

Die Empfänger können dann einfach per Doppelklick auf `start.command` das Tool starten!

## Hinweise

- **Beim ersten Start:** macOS Gatekeeper könnte eine Warnung anzeigen
  - Lösung: Rechtsklick → "Öffnen" wählen
- **Ausführungsrechte:** Die Build-Skripte setzen automatisch die korrekten Rechte
- **Terminal bleibt offen:** Nach Programmende auf ENTER drücken zum Schließen

## Fehlerbehebung

**"Permission denied"**
```bash
chmod +x start.command
```

**"Binary nicht gefunden"**
- Stellen Sie sicher, dass der Build erfolgreich war
- Prüfen Sie, ob `dist/check_descriptors_macos` existiert

**Gatekeeper-Warnung**
```bash
# Quarantäne-Flag entfernen:
xattr -d com.apple.quarantine start.command
xattr -d com.apple.quarantine dist/check_descriptors_macos
```
