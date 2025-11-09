#!/bin/bash
#
# Start-Skript für BKA Chargeback Checker (macOS)
#
# Verwendung:
# 1. Nach dem Build diese Datei ausführbar machen: chmod +x start.command
# 2. Per Doppelklick starten
#

# Wechsle ins Verzeichnis, wo dieses Skript liegt
cd "$(dirname "$0")"

# Farben für Ausgabe
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo ""
echo -e "${BLUE}=====================================${NC}"
echo -e "${BLUE}  BKA Chargeback Checker - Starter${NC}"
echo -e "${BLUE}=====================================${NC}"
echo ""

# Prüfe, ob das Binary existiert
BINARY_PATH="dist/check_descriptors_macos"

if [ ! -f "$BINARY_PATH" ]; then
    echo -e "${RED}Fehler: Binary nicht gefunden!${NC}"
    echo ""
    echo "Das Programm wurde noch nicht kompiliert."
    echo "Bitte führen Sie zuerst den Build aus:"
    echo ""
    echo "  ./build.sh"
    echo ""
    echo -e "${BLUE}=====================================${NC}"
    read -p "Drücken Sie ENTER zum Beenden..."
    exit 1
fi

# Prüfe, ob das Binary ausführbar ist
if [ ! -x "$BINARY_PATH" ]; then
    echo -e "${BLUE}Setze Ausführungsrechte...${NC}"
    chmod +x "$BINARY_PATH"
fi

# Starte das Programm
echo -e "${GREEN}Starte Chargeback Checker...${NC}"
echo ""
echo -e "${BLUE}=====================================${NC}"
echo ""

"$BINARY_PATH"

# Warte auf Eingabe, bevor das Fenster geschlossen wird
echo ""
echo -e "${BLUE}=====================================${NC}"
echo -e "${GREEN}Programm beendet.${NC}"
echo -e "${BLUE}=====================================${NC}"
read -p "Drücken Sie ENTER zum Schließen..."
