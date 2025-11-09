@echo off
REM Build-Skript für BKA Chargeback Tool (Windows)
REM Erstellt ausführbare Dateien für Windows

echo BKA Chargeback Tool - Build-Skript (Windows)
echo =============================================
echo.

REM Prüfen ob pyinstaller installiert ist
pyinstaller --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo PyInstaller nicht gefunden. Installiere Dependencies...
    pip install -r requirements.txt
)

echo Erstelle ausführbare Datei für check_descriptors.py...
pyinstaller --onefile ^
    --name "check_descriptors_windows" ^
    --add-data "daten\deskriptoren.txt;daten" ^
    --add-data "src;src" ^
    --hidden-import consolemenu ^
    --hidden-import pdfplumber ^
    --clean ^
    check_descriptors.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo [OK] Build erfolgreich!
    echo.
    echo Ausführbare Datei befindet sich in: dist\check_descriptors_windows.exe
    echo.
    echo =============================================
    echo Build abgeschlossen!
    echo.
    echo Ausführbare Datei:
    dir dist\check_descriptors_windows.exe
    echo.
    echo Hinweis: Die Datei 'daten\deskriptoren.txt' ist im Bundle enthalten.
) else (
    echo.
    echo [FEHLER] Build fehlgeschlagen!
    exit /b 1
)

pause
