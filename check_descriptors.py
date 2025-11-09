#!/usr/bin/env python3
"""
CSV Deskriptor-Prüfer

Dieses Programm lädt eine CSV-Datei und prüft jede Zeile auf das Vorhandensein
von Deskriptoren (Domains), die in deskriptoren.txt aufgelistet sind.
Übereinstimmende Zeilen werden auf der Konsole ausgegeben und in eine
Ausgabedatei protokolliert.
"""

import sys
import csv
from datetime import datetime
import os
from src.fileselect import file_menu


def get_resource_path(relative_path):
    """
    Ermittelt den absoluten Pfad zu einer Ressourcen-Datei.
    Funktioniert sowohl im normalen Python-Modus als auch im PyInstaller-Bundle.

    Args:
        relative_path: Relativer Pfad zur Ressource

    Returns:
        Absoluter Pfad zur Ressource
    """
    # PyInstaller erstellt ein temporäres Verzeichnis und speichert dort den Pfad in _MEIPASS
    if hasattr(sys, '_MEIPASS'):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


def load_descriptors(descriptor_file='deskriptoren.txt'):
    """
    Lädt Deskriptoren (Domains) aus der Deskriptor-Datei.

    Args:
        descriptor_file: Pfad zur Deskriptor-Datei

    Returns:
        Set von Deskriptoren (Domains), nach denen gesucht werden soll
    """
    descriptors = set()

    try:
        with open(descriptor_file, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            # Kopfzeile überspringen
            next(reader, None)

            for row in reader:
                if row:  # Leere Zeilen überspringen
                    # Domain hinzufügen (erste Spalte)
                    descriptors.add(row[0].strip().lower())

        print(f"{len(descriptors)} Deskriptoren aus {descriptor_file} geladen")
        return descriptors

    except FileNotFoundError:
        print(f"Fehler: Deskriptor-Datei '{descriptor_file}' nicht gefunden.")
        sys.exit(1)
    except Exception as e:
        print(f"Fehler beim Laden der Deskriptoren: {e}")
        sys.exit(1)


def check_line_for_descriptors(line_text, descriptors):
    """
    Prüft, ob Deskriptoren im gegebenen Zeilentext vorkommen.

    Args:
        line_text: Der zu durchsuchende Textinhalt (gesamte CSV-Zeile als String)
        descriptors: Set von Deskriptoren, nach denen gesucht werden soll

    Returns:
        Liste der gefundenen Deskriptoren in der Zeile
    """
    line_lower = line_text.lower()
    matches = []

    for descriptor in descriptors:
        if descriptor in line_lower:
            matches.append(descriptor)

    return matches


def process_csv_file(input_file, descriptors, output_file=None):
    """
    Verarbeitet eine CSV-Datei und prüft jede Zeile auf Deskriptoren.

    Args:
        input_file: Pfad zur zu prüfenden CSV-Datei
        descriptors: Set von Deskriptoren, nach denen gesucht werden soll
        output_file: Pfad zur Ausgabe-Logdatei (optional)
    """
    if output_file is None:
        # Ausgabedateiname basierend auf Eingabedateiname und Zeitstempel generieren
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        base_name = os.path.splitext(os.path.basename(input_file))[0]
        output_file = f"{base_name}_treffer_{timestamp}.txt"

    matches_found = 0
    total_lines = 0

    try:
        # Ausgabedatei zum Schreiben öffnen
        with open(output_file, 'w', encoding='utf-8') as out_f:
            # Kopfzeile in Ausgabedatei schreiben
            header = f"Deskriptor-Übereinstimmungsbericht\n"
            header += f"Eingabedatei: {input_file}\n"
            header += f"Geprüft gegen: deskriptoren.txt\n"
            header += f"Zeitstempel: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            header += f"{'-' * 80}\n\n"
            out_f.write(header)
            print(header)

            # CSV-Datei lesen und verarbeiten
            with open(input_file, 'r', encoding='utf-8') as in_f:
                reader = csv.reader(in_f)

                # Kopfzeile verarbeiten
                try:
                    header_row = next(reader)
                    total_lines += 1
                except StopIteration:
                    print("Warnung: Eingabedatei ist leer")
                    return

                # Jede Zeile verarbeiten
                for row_num, row in enumerate(reader, start=2):  # Start bei 2 (nach Kopfzeile)
                    total_lines += 1

                    # Gesamte Zeile in String für Suche umwandeln
                    row_text = ','.join(row)

                    # Auf Deskriptor-Übereinstimmungen prüfen
                    matches = check_line_for_descriptors(row_text, descriptors)

                    if matches:
                        matches_found += 1

                        # Ausgabe formatieren
                        output = f"Zeile {row_num}: {row_text}\n"
                        output += f"  Gefundene Deskriptoren: {', '.join(matches)}\n\n"

                        # Auf Konsole ausgeben
                        print(output, end='')

                        # In Ausgabedatei schreiben
                        out_f.write(output)

        # Zusammenfassung
        summary = f"\n{'-' * 80}\n"
        summary += f"Verarbeitung abgeschlossen!\n"
        summary += f"Verarbeitete Zeilen gesamt: {total_lines}\n"
        summary += f"Zeilen mit Übereinstimmungen: {matches_found}\n"
        if matches_found > 0:
            summary += "###" * 80 + "\n"
            summary += "###!!! ACHTUNG: VERDÄCHTIGE ADRESSEN GEFUNDEN!!!###\n"
            summary += "###" * 80 + "\n"
        else:
            summary += "Anscheindend alles OK."
        summary += f"Ergebnisse gespeichert in: {output_file}\n"

        print(summary)

        # Zusammenfassung an Ausgabedatei anhängen
        with open(output_file, 'a', encoding='utf-8') as out_f:
            out_f.write(summary)

    except FileNotFoundError:
        print(f"Fehler: Eingabedatei '{input_file}' nicht gefunden.")
        sys.exit(1)
    except Exception as e:
        print(f"Fehler bei der Dateiverarbeitung: {e}")
        sys.exit(1)


def main():
    """
    Hauptfunktion zum Ausführen des Deskriptor-Prüfers.
    """
    print("CSV Deskriptor-Prüfer")
    print("=" * 80)
    print("Gleicht eine CSV-Datei (z.B. einen Kontendaten-Export) Zeile für Zeile")
    print("mit der Liste der Webadressen ab, die die 'Chargeback'-Betrüger für ihre")
    print("unberechtigten Abbuchungen verwendet haben.")
    print()

    # Deskriptoren laden (einmalig beim Start)
    descriptor_path = get_resource_path('daten/deskriptoren.txt')
    descriptors = load_descriptors(descriptor_path)
    print()

    # Kommandozeilenargument-Modus (einmalige Ausführung)
    if len(sys.argv) >= 2:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) >= 3 else None

        print(f"Verarbeite: {input_file}")
        print()
        process_csv_file(input_file, descriptors, output_file)
        return

    # Interaktiver Modus (Schleife bis EXIT)
    while True:
        print("\nBitte wählen Sie die zu prüfende CSV-Datei aus...")
        print("(Wählen Sie EXIT im Menü, um das Programm zu beenden)")
        print()

        input_file = file_menu("CSV-Datei zum Prüfen auswählen", ".", ".csv")

        # Prüfen, ob EXIT gewählt wurde (gibt Verzeichnis zurück)
        if os.path.isdir(input_file):
            print(f"\nProgramm beendet. Bis zum nächsten Mal!")
            break

        # Datei verarbeiten
        print(f"\nVerarbeite: {input_file}")
        print()
        process_csv_file(input_file, descriptors, output_file=None)

        print("\n" + "=" * 80)
        print("Verarbeitung abgeschlossen. Bereit für die nächste Datei...")
        print("=" * 80)
        input("Drücken Sie ENTER, um fortzufahren... (oder Ctrl-C, um abzubrechen)")


if __name__ == "__main__":
    main()
