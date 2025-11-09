# Build-Anleitung

Diese Anleitung beschreibt, wie man aus dem Projekt eine per Doppelklick ausführbare Anwendung für Windows, macOS und Linux erstellt.

## Voraussetzungen

- Python 3.8 oder höher muss installiert sein
- Internetzugang für Download der Dependencies

## Schnellstart

### macOS / Linux

```bash
# Dependencies installieren und Build starten
chmod +x build.sh
./build.sh
```

### Windows

```cmd
REM Doppelklick auf build.bat oder im Terminal:
build.bat
```

## Detaillierte Anleitung

### Schritt 1: Vorbereitung

1. **Dependencies installieren**
   ```bash
   pip install -r requirements.txt
   ```

2. **Projektstruktur prüfen**

   Stellen Sie sicher, dass folgende Struktur vorhanden ist:
   ```
   chargeback_check/
   ├── check_descriptors.py        # Hauptprogramm
   ├── daten/
   │   └── deskriptoren.txt        # Wichtig: Deskriptoren-Liste
   ├── src/
   │   ├── extract_urls_from_pdf.py
   │   └── fileselect.py
   ├── build.sh                     # Build-Skript für macOS/Linux
   ├── build.bat                    # Build-Skript für Windows
   └── requirements.txt
   ```

### Schritt 2: Build ausführen

Das Build-Skript erstellt automatisch:
- Eine eigenständige ausführbare Datei
- Integriert alle benötigten Dateien (daten/deskriptoren.txt, src/)
- Integriert Python und alle Dependencies

**Wichtig:** Das Skript erkennt automatisch Ihre Plattform und benennt die Datei entsprechend.

### Schritt 3: Ergebnis prüfen

Nach dem erfolgreichen Build befinden sich die ausführbaren Dateien im Verzeichnis `dist/`:

- **macOS**: `check_descriptors_macos`
- **Linux**: `check_descriptors_linux`
- **Windows**: `check_descriptors_windows.exe`

**Dateigröße:** Die ausführbare Datei ist ca. 15-25 MB groß (enthält Python-Runtime + Dependencies).

## Per Doppelklick ausführen

### Windows

✅ **Direkt ausführbar!**
- Navigieren Sie zu `dist/check_descriptors_windows.exe`
- Doppelklick auf die .exe-Datei
- Das Programm startet im interaktiven Modus

**Optional: Desktop-Verknüpfung erstellen**
1. Rechtsklick auf `check_descriptors_windows.exe`
2. "Verknüpfung erstellen" wählen
3. Verknüpfung auf Desktop verschieben

### macOS

⚠️ **Ausführungsrechte erforderlich**

1. **Erste Ausführung (Terminal):**
   ```bash
   cd dist
   chmod +x check_descriptors_macos
   ./check_descriptors_macos
   ```

2. **Alternative: Doppelklick ermöglichen**

   ✅ **Automatisch beim Build erstellt!**

   Das Build-Skript (`build.sh`) erstellt automatisch eine `start.command`-Datei im `dist/`-Verzeichnis.

   Nach dem Build können Sie einfach per Doppelklick auf `dist/start.command` das Programm starten!

   **Manuelle Erstellung (falls gewünscht):**
   ```bash
   cd dist
   echo '#!/bin/bash
   cd "$(dirname "$0")"
   ./check_descriptors_macos
   read -p "Drücken Sie ENTER zum Beenden..."' > start.command
   chmod +x start.command
   ```

3. **macOS Gatekeeper-Warnung umgehen:**

   Beim ersten Start erscheint evtl. eine Sicherheitswarnung:
   - Rechtsklick → "Öffnen" wählen
   - Oder: Systemeinstellungen → Sicherheit → "Trotzdem öffnen"

### Linux

1. **Terminal-Ausführung:**
   ```bash
   cd dist
   chmod +x check_descriptors_linux
   ./check_descriptors_linux
   ```

2. **Desktop-Starter erstellen (optional):**

   Erstellen Sie `check_descriptors.desktop`:
   ```ini
   [Desktop Entry]
   Type=Application
   Name=BKA Chargeback Checker
   Exec=/vollständiger/pfad/zu/dist/check_descriptors_linux
   Terminal=true
   Icon=utilities-terminal
   Categories=Utility;
   ```

## Verteilung & Deployment

### Variante 1: Einzelne ausführbare Datei (Empfohlen)

✅ **Alle Daten sind bereits enthalten!**

Die Build-Skripte erstellen eine "Standalone"-Version, die **alles** enthält:
- Python-Runtime
- Alle Dependencies (pdfplumber, consolemenu)
- daten/deskriptoren.txt
- src/-Verzeichnis

**Zum Verteilen:**
1. Kopieren Sie die Datei aus `dist/` (z.B. `check_descriptors_windows.exe`)
2. Verteilen Sie diese eine Datei
3. Empfänger kann sie direkt per Doppelklick starten

**Keine zusätzlichen Dateien nötig!**

### Variante 2: Vollständiges Paket (für Updates)

Wenn Sie ein vollständiges Paket verteilen möchten (z.B. für manuelle Updates der Deskriptoren-Liste):

1. Erstellen Sie einen Ordner `BKA_Chargeback_Tool/`
2. Kopieren Sie hinein:
   - `dist/check_descriptors_[platform](.exe)` → umbenennen zu `check_descriptors(.exe)`
   - `daten/deskriptoren.txt` (für manuelle Updates)
   - `README.md` (Nutzungsanleitung)

3. Komprimieren Sie den Ordner als ZIP
4. Empfänger kann den ZIP entpacken und das Tool per Doppelklick starten

## Alternative: GUI-Version erstellen (Für Windows-Nutzer ohne Terminal-Erfahrung)

Falls Sie eine grafische Benutzeroberfläche für den Build-Prozess bevorzugen:

### auto-py-to-exe (Empfohlen für Anfänger)

1. **Installation:**
   ```bash
   pip install auto-py-to-exe
   ```

2. **GUI starten:**
   ```bash
   auto-py-to-exe
   ```

3. **Einstellungen vornehmen:**
   - **Script Location:** `check_descriptors.py`
   - **One File:** ✓ (aktivieren)
   - **Console Window:** ✓ Console Based (aktivieren)
   - **Additional Files:**
     - Add Folder: `daten/` → Ziel: `daten`
     - Add Folder: `src/` → Ziel: `src`
   - **Advanced:**
     - Hidden Imports: `consolemenu`, `pdfplumber`

4. **Convert .PY to .EXE** klicken

5. **Ergebnis:** Die .exe befindet sich im `output/`-Ordner

## Cross-Compilation (Builds für andere Plattformen)

⚠️ **Wichtige Einschränkung:**

PyInstaller kann **nur für die Plattform kompilieren, auf der es läuft**. Cross-Compilation (z.B. Windows-Build auf macOS erstellen) ist **nicht möglich**.

**Um Builds für alle Plattformen zu erstellen:**

| Zielplattform | Benötigte Build-Umgebung |
|---------------|--------------------------|
| Windows .exe  | Windows-PC oder Windows-VM |
| macOS Binary  | macOS-Computer |
| Linux Binary  | Linux-PC oder Linux-VM |

**Empfohlene Vorgehensweise:**
1. Nutzen Sie Ihr aktuelles System für den primären Build
2. Für andere Plattformen:
   - Virtual Machines (VirtualBox, VMware, Parallels)
   - Cloud-Dienste (GitHub Actions, AWS, Azure)
   - Kollegen mit anderen Betriebssystemen

## Prüfung der erstellten Dateien

### 1. Funktionstest

**Interaktiver Modus:**
```bash
cd dist
./check_descriptors_[platform]
```

Das Programm sollte:
- Das Dateiauswahl-Menü anzeigen
- CSV-Dateien auflisten
- Korrekt auf Eingaben reagieren

**Kommandozeilen-Modus:**
```bash
./check_descriptors_[platform] testdatei.csv
```

### 2. Dateigröße prüfen

Typische Größen:
- **Windows:** 18-25 MB
- **macOS:** 15-22 MB
- **Linux:** 15-20 MB

**Zu groß?** (>50 MB)
- Möglicherweise wurden unnötige Module eingebunden
- Prüfen Sie die PyInstaller-Warnungen im Build-Log

**Zu klein?** (<10 MB)
- Evtl. fehlen Dependencies
- Führen Sie einen Funktionstest durch!

### 3. Integrität der eingebetteten Dateien

Prüfen Sie, ob die Deskriptoren-Datei korrekt eingebunden ist:

```bash
# Beim Start sollte ausgegeben werden:
# "XXX Deskriptoren aus daten/deskriptoren.txt geladen"
```

Wenn die Datei nicht gefunden wird:
- Prüfen Sie die `--add-data`-Zeile im Build-Skript
- Beachten Sie die unterschiedliche Syntax für Windows (`;`) und Unix (`:`)

## Fehlersuche & Troubleshooting

### Problem: "Modul nicht gefunden" beim Start

**Lösung 1: Hidden Imports hinzufügen**

Manche Module müssen explizit angegeben werden:
```bash
pyinstaller --onefile \
    --hidden-import consolemenu \
    --hidden-import pdfplumber \
    --hidden-import PIL \
    check_descriptors.py
```

**Lösung 2: Hook-Dateien überprüfen**

PyInstaller erstellt im `build/`-Ordner Analyse-Dateien. Prüfen Sie `check_descriptors.spec` auf fehlende Imports.

### Problem: "deskriptoren.txt nicht gefunden"

**Ursache:** Datei wurde nicht korrekt eingebettet.

**Lösung:**
```bash
# macOS/Linux
pyinstaller --onefile --add-data "daten/deskriptoren.txt:daten" check_descriptors.py

# Windows
pyinstaller --onefile --add-data "daten\deskriptoren.txt;daten" check_descriptors.py
```

**Wichtig:** Beachten Sie das Trennzeichen:
- **Unix** (macOS/Linux): Doppelpunkt `:`
- **Windows**: Semikolon `;`

### Problem: Datei zu groß (>50 MB)

**Optimierungen:**

1. **Ungenutzte Module ausschließen:**
   ```bash
   pyinstaller --onefile \
       --exclude-module matplotlib \
       --exclude-module numpy \
       check_descriptors.py
   ```

2. **UPX-Kompression aktivieren:**
   ```bash
   # UPX installieren (https://upx.github.io)
   pyinstaller --onefile --upx-dir /pfad/zu/upx check_descriptors.py
   ```

3. **Strip-Option (Linux/macOS):**
   ```bash
   pyinstaller --onefile --strip check_descriptors.py
   ```

### Problem: macOS verweigert Ausführung ("nicht verifizierter Entwickler")

**Lösung 1: Gatekeeper umgehen**
1. Rechtsklick auf die Datei
2. "Öffnen" wählen (nicht Doppelklick!)
3. Im Dialog "Öffnen" bestätigen

**Lösung 2: Quarantäne-Flag entfernen**
```bash
xattr -d com.apple.quarantine check_descriptors_macos
```

**Lösung 3: Code Signing (für professionelle Verteilung)**
- Benötigt Apple Developer Account ($99/Jahr)
- Siehe: https://developer.apple.com/support/code-signing/

### Problem: Windows Defender blockiert die .exe

**Ursache:** False-Positive bei PyInstaller-Dateien (häufig!)

**Lösungen:**
1. **Ausnahme hinzufügen** in Windows Defender
2. **Digital signieren** (benötigt Code-Signing-Zertifikat)
3. **VirusTotal-Scan** zum Nachweis der Unschädlichkeit: https://www.virustotal.com

## Erweiterte Optionen

### .spec-Datei anpassen

Nach dem ersten Build erstellt PyInstaller eine `check_descriptors.spec`-Datei. Diese kann für erweiterte Anpassungen bearbeitet werden:

```python
# check_descriptors.spec
a = Analysis(
    ['check_descriptors.py'],
    pathex=[],
    binaries=[],
    datas=[('daten/deskriptoren.txt', 'daten'), ('src', 'src')],
    hiddenimports=['consolemenu', 'pdfplumber'],
    ...
)
```

**Rebuild mit .spec:**
```bash
pyinstaller check_descriptors.spec
```

### Icon hinzufügen (Windows/macOS)

```bash
# Windows
pyinstaller --onefile --icon=icon.ico check_descriptors.py

# macOS
pyinstaller --onefile --icon=icon.icns check_descriptors.py
```

### Version-Informationen (Windows)

Erstellen Sie `version.txt`:
```
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(1, 0, 0, 0),
    prodvers=(1, 0, 0, 0),
    ...
  ),
  StringFileInfo([
    StringTable('040904b0', [
      StringStruct('CompanyName', 'Ihr Name'),
      StringStruct('FileDescription', 'BKA Chargeback Checker'),
      StringStruct('FileVersion', '1.0.0'),
      StringStruct('ProductName', 'Chargeback Tool'),
      ...
    ])
  ])
)
```

Build mit Version-Info:
```bash
pyinstaller --onefile --version-file version.txt check_descriptors.py
```

## Best Practices

✅ **DO:**
- Testen Sie die ausführbare Datei auf der Zielplattform
- Dokumentieren Sie die Build-Umgebung (Python-Version, OS-Version)
- Erstellen Sie Backups der funktionierenden .spec-Dateien
- Versionieren Sie die Builds (z.B. `check_descriptors_v1.2.exe`)

❌ **DON'T:**
- Vertrauen Sie nicht blind auf Cross-Compilation (funktioniert nicht!)
- Vergessen Sie nicht die `--add-data`-Parameter (Dateien fehlen sonst!)
- Committen Sie nicht die `dist/` und `build/`-Ordner in Git

## Weitere Ressourcen

- PyInstaller Dokumentation: https://pyinstaller.org/
- auto-py-to-exe GitHub: https://github.com/brentvollebregt/auto-py-to-exe
- PyInstaller Troubleshooting: https://github.com/pyinstaller/pyinstaller/wiki

## Support

Bei Problemen:
1. Überprüfen Sie die PyInstaller-Ausgabe auf Warnungen
2. Testen Sie das Python-Skript direkt (vor dem Build)
3. Konsultieren Sie die PyInstaller-Logs in `build/check_descriptors/warn-check_descriptors.txt`
