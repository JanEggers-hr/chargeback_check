#!/bin/bash
#
# Start-Skript für BKA Chargeback Checker (macOS)
# Diese Version ist für das dist/-Verzeichnis gedacht
#
# Verwendung:
# 1. Nach dem Build in dist/-Ordner kopieren
# 2. Per Doppelklick starten
#

# Wechsle ins Verzeichnis, wo dieses Skript liegt
cd "$(dirname "$0")"

# Farben für Ausgabe
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo ""
echo -e "${BLUE}=====================================${NC}"
echo -e "${BLUE}  BKA Chargeback Checker${NC}"
echo -e "${BLUE}=====================================${NC}"
echo ""

# Setze Ausführungsrechte, falls nötig
[ ! -x "check_descriptors_macos" ] && chmod +x check_descriptors_macos

# Starte das Programm
echo -e "${GREEN}Starte Programm...${NC}"
echo ""

./check_descriptors_macos

# Warte auf Eingabe
echo ""
echo -e "${BLUE}=====================================${NC}"
echo -e "${GREEN}Programm beendet.${NC}"
echo -e "${BLUE}=====================================${NC}"
read -p "Drücken Sie ENTER zum Schließen..."
