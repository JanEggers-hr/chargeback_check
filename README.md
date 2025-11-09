# chargeback_check

Untersucht Kontodaten, ob eine der verdächtigen Addressen aus der BKA-Liste der "Chargeback"-Betrüger in einer Abbuchung auftaucht.


## Worum es geht

Am 5.11.2025 gab das BKA seine ["Operation Chargeback"([)](https://www.bka.de/DE/Presse/Listenseite_Pressemitteilungen/2025/Presse2025/251105_OP_Chargeback.html) - ein Schlag gegen die möglicherweise größte koordinierte Online-Betrugsaktion, die je in Deutschland ausgehoben wurde. Die Betrüger haben Bankdaten gesammelt - über ein Netz von Webseiten für Scheinabos - und haben diese genutzt, um bei über 4 Millionen Menschen immer wieder Kleinstbeträge abzubuchen, im Zeitraum zwischen 2016 und 2021. 
 
![Infografik: "Chargeback"-Betrug](https://www.bka.de/SharedDocs/Bilder/DE/Verschiedenes/Chargeback.png?__blob=normal&v=2)

Wie das alles funktionierte, und wie man die Gangster erwischt hat, hat das BKA auf einer [eigenen Infoseite großartig aufbereitet.](https://www.bka.de/SharedDocs/Kurzmeldungen/DE/Kurzmeldungen/251105_OP_Chargeback.html?nn=240042). Die Informationen, über die man nachprüfen kann, ob man selbst zum Opfer der Online-Betrüger wurde, sind etwas problematischer.

## ...aber bin ich betroffen?

Welche Webseiten-Namen für die betrügerischen Abbuchungen genutzt wurden, hat das BKA auf einer [Liste](https://www.bka.de/SharedDocs/Downloads/DE/AktuelleInformationen/251105_Deskriptoren.html?nn=27906) veröffentlicht - ein PDF-Dokument mit über 600 sehr klein gedruckten Namen.

Da niemandem zuzumuten ist, das von Hand zu prüfen, habe ich ein kleines Tool gebaut. Es baut darauf auf, dass die meisten Banken ihren Kunden die Möglichkeiten bieten, Kontobewegungen als CSV-Datei zu exportieren. Das Tool tut nichts anderes als...

- den Nutzer eine CSV-Datei auswählen lassen...
- diese Datei Zeile für Zeile mit den "Deskriptoren" zu vergleichen, den betrügerischen Webadressen...
- ...und Zeilen, in denen etwas gefunden wurde, auszugeben. 

## Fragen und Antworten: 

### Was, bitte ist eine CSV-Datei?

Eine Textdatei mit Zahlen, die durch Kommas (oder manchmal Semikolons) getrennt sind. Sie kann mit Excel oder LibreOffice Calc geöffnet werden. Die meisten Banken bieten die Möglichkeit, Kontobewegungen als CSV-Datei zu exportieren.

### Liest das Tool jetzt alle meine Kontodaten?

Das Tool vergleicht nur Zeile für Zeile mit der Liste des BKA. **Das Tool ist keine Gefahr für die sehr sensiblen Daten: Es läuft auf dem eigenen Computer. Es speichert nichts, und es überträgt nichts.** 

Damit man das überprüfen kann, liegt der Quellcode hier.

### Was tue ich, wenn noch etwas gefunden wurde? 

Zitat von der BKA-Website:
```
Betroffene, die auf ihrer Kreditkarten- oder Kontoabrechnung unberechtigte Abbuchungen feststellen, sollten schnell handeln:

1. Bank oder Kreditkartenunternehmen informieren:

Melden Sie die verdächtige Abbuchung unverzüglich Ihrer Bank oder Ihrem Kreditkartenanbieter. Dort kann ein sogenanntes Chargeback (Rückbelastungsverfahren) eingeleitet werden. In der Regel ist dies innerhalb von acht Wochen, bei Kreditkarten meist bis zu 120 Tagen nach der Abbuchung möglich.

2. Karte sperren:

Falls ein Missbrauch vermutet wird, sollte die betroffene Karte sofort über den zentralen Sperr-Notruf 116 116 gesperrt werden.

3. Beschwerde und Anzeige:

Wenn der Verdacht besteht, dass es sich um betrügerische Internetseiten oder missbräuchliche Zahlungsdienstleistungen handelt, kann eine Strafanzeige bei der örtlichen Polizei oder Staatsanwaltschaft erstattet werden.

Die Anzeige kann auch online über die Internetwache des jeweiligen Bundeslandes erfolgen.
```

## Technisches

### Für Normalnutzer

Das Programm nutzt die so genannte "Kommandozeile", die Terminal-Funktion in Windows, MacOS und Linux. Herunterladen, in ein Verzeichnis speichern, ausführen durch 

- ```

### Für Menschen, die Python nutzen

Wer auf seinem Rechner Python hat, wird wahrscheinlich keine Hilfe beim Ausführen brauchen. Wie üblich: Repository klonen und 

```pip install -r requirements.txt```
```python chargeback_check.py````

Das Programm hat einen einfachen Mechanismus, um durchs Dateisystem zu navigieren und CSV-Dateien zu laden; alternativ kann man das Skript auch mit Parametern aufrufen: 

```python chargeback_check.py /path/to/input.csv /path/to/output.txt```