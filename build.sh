#!/bin/bash
# Build-Skript für BKA Chargeback Tool
# Erstellt ausführbare Dateien für die aktuelle Plattform

echo "BKA Chargeback Tool - Build-Skript"
echo "==================================="
echo ""

# Farben für Ausgabe
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Plattform erkennen
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    PLATFORM="linux"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    PLATFORM="macos"
else
    PLATFORM="unknown"
fi

echo -e "${BLUE}Erkannte Plattform: ${PLATFORM}${NC}"
echo ""

# Prüfen ob pyinstaller installiert ist
if ! command -v pyinstaller &> /dev/null
then
    echo "PyInstaller nicht gefunden. Installiere Dependencies..."
    pip install -r requirements.txt
fi

echo -e "${GREEN}Erstelle ausführbare Datei für check_descriptors.py...${NC}"
pyinstaller --onefile \
    --name "check_descriptors_${PLATFORM}" \
    --add-data "daten/deskriptoren.txt:daten" \
    --add-data "src:src" \
    --hidden-import consolemenu \
    --hidden-import pdfplumber \
    --clean \
    check_descriptors.py

if [ $? -eq 0 ]; then
    echo ""
    echo -e "${GREEN}✓ Build erfolgreich!${NC}"
    echo ""
    echo "Ausführbare Datei befindet sich in: dist/check_descriptors_${PLATFORM}"
    echo ""

    # Für macOS: Start-Script kopieren
    if [[ "$PLATFORM" == "macos" ]]; then
        echo -e "${BLUE}Kopiere Start-Script für Doppelklick-Ausführung...${NC}"
        cp start_dist.command dist/start.command
        chmod +x dist/start.command
        echo -e "${GREEN}✓ start.command wurde nach dist/ kopiert${NC}"
        echo ""
        echo -e "${BLUE}Tipp: Per Doppelklick auf start.command das Programm starten!${NC}"
        echo ""
    fi

    echo "==================================="
    echo -e "${GREEN}Build abgeschlossen!${NC}"
    echo ""
    echo "Ausführbare Datei:"
    ls -lh dist/check_descriptors_${PLATFORM}
    if [[ "$PLATFORM" == "macos" ]]; then
        ls -lh dist/start.command
    fi
    echo ""
    echo "Hinweis: Die Datei 'daten/deskriptoren.txt' ist im Bundle enthalten."
else
    echo ""
    echo "✗ Build fehlgeschlagen!"
    exit 1
fi
