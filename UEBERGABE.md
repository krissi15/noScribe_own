# Übergabe

Stand: 9. Dezember 2026, Version 0.7.7. Der bisherige Betreuer arbeitet nicht
mehr an Traudi und gibt das Projekt ab. Diese Datei sagt, was verlässlich
funktioniert, was nie geprüft wurde, was offen ist und woran die Übernahme
hängt.

## In einem Absatz

Traudi 0.7.7 ist als lokales Werkzeug für einzelne Arbeitsplätze brauchbar,
wenn jedes Transkript vollständig mit der Aufnahme abgeglichen wird. Für eine
Verteilung in der Fläche ist es nicht reif: Der Installer ist nicht signiert,
die Hauptoberfläche ist nicht barrierefrei, mehrere Lizenzfragen sind offen,
und außer dem bisherigen Betreuer hat niemand 0.7.7 erprobt. Versionen bis
0.7.6 sollten nicht mehr eingesetzt werden (Nutzungsstatistik an Dritte,
Transkripttext in Logdateien, mögliches Überschreiben fertiger Transkripte).

## Was geprüft ist

- **Automatische Tests** (`tests/`, 259 Stück): laufen bei jedem Push in
  GitHub Actions unter Linux, ohne Modelle und ohne Oberfläche.
- **Windows-Bau** (`.github/workflows/build-windows.yml`): baut den Installer
  und prüft, ob Traudi und der Editor starten, ob die Sprechererkennung im
  gebauten Programm läuft (`--selftest`), ob sich der Installer still über
  0.7.6 installieren und wieder entfernen lässt.
- **Eine echte Aufnahme**: eine öffentlich zugängliche, nachgestellte
  Hauptverhandlung von 74 Minuten, auf einem Dienstlaptop (Intel Core 3 100U,
  16 GB). 0.7.7 lieferte ein vollständiges Transkript mit 8 Sprechern; die
  ersten knapp 19 Minuten stimmen wortgleich mit 0.7.6 überein.

## Was nie geprüft wurde

- **Geschwindigkeit und Fehlerquote.** Der geplante Vergleich auf zwei
  Rechnern hat nicht stattgefunden. Es gibt keine gemessene Dauer und keine
  Wortfehlerrate gegenüber einem geprüften Text. Das Werkzeug dafür ist
  fertig, siehe [Nachmessen](#nachmessen).
- **Grafikkarte.** Die CUDA-Variante wird gebaut und startet, ist aber nie auf
  einer Grafikkarte gelaufen.
- **Andere Anwenderinnen und Anwender.** 0.7.7 hat nur der bisherige Betreuer
  benutzt. Dienstliche Aufnahmen waren nicht dabei.
- **Umgebung einer Behörde.** Proxy mit TLS-Inspektion, AppLocker/WDAC,
  Softwareverteilung als SYSTEM, Terminalserver: alles ungetestet.
- **macOS und Linux.** Die Bauwege stammen von noScribe und wurden für Traudi
  nicht nachgezogen.

## Ein Release veröffentlichen

1. Die Version steht nur in `noScribe/_version.py`. Der Tag muss dazu passen
   (`v0.7.7` für `0.7.7`); geprüft wird das nicht.
2. Auf GitHub unter *Releases* → *Draft a new release* einen neuen Tag
   `v<version>` auf `main` anlegen und veröffentlichen.
3. Der Tag startet den Windows-Bau. Nach etwa 25 Minuten hängt
   `Traudi_setup_<version>.exe` am Release. Schlägt der Bau fehl, bleibt das
   Release ohne Installer; unter *Actions* steht der Grund.

Zum Ausprobieren ohne Release: *Actions* → *Build Windows installer* →
*Run workflow*. Das Ergebnis liegt als Artefakt am Lauf (Installer 90 Tage,
ZIP ohne Installation 14 Tage).

## Woran die Übernahme hängt

- **GitHub-Konto.** Repository und Releases liegen auf dem privaten Konto
  `krissi15`. Wer übernimmt, lässt sich das Repository übertragen oder legt
  einen Fork an. Die Adresse steht in `README.md`, `setup.ps1`,
  `noScribe/main.py`, `noScribe/dialogs/about.py` und
  `pyinstaller/nsis_template.txt`; die (abgeschaltete) Abfrage nach neuen
  Versionen zeigt ebenfalls dorthin.
- **`HF_TOKEN`.** Der Bau lädt die Gewichte der Sprechererkennung mit einem
  persönlichen HuggingFace-Token, das als Repository-Secret hinterlegt ist.
  Ein neues Konto muss die Nutzungsbedingungen von
  `pyannote/speaker-diarization-community-1` bestätigen und ein eigenes Token
  hinterlegen (README, „Sprechererkennung einrichten“).
  **Achtung:** Fehlt das Secret ganz, bleibt der Bau grün und der Installer
  kommt ohne Sprechererkennung heraus. Ist es hinterlegt, aber ungültig,
  scheitert der Bau im Selbsttest.
- **Bindung an pyannote.audio 4.0.x.** Die Beschleunigung der
  Sprechererkennung (`noScribe/diarization_speed.py`) greift in Interna von
  pyannote ein und schaltet sich bei jeder anderen Fassung selbst ab. Die
  Paketfassungen des CPU-Baus stehen fest in
  `environments/constraints_win_cpu.txt`; für CUDA gibt es keine solche Liste.

- **Bau-Rechner von GitHub.** Der Bau läuft auf `windows-latest`, und dieses
  Abbild ändert sich ohne Zutun. Im Dezember 2026 scheiterte der Bau nach
  zwei Monaten Pause an einem dort vorinstallierten Werkzeug (`pipx`), das
  sich mit einer festgeschriebenen Paketfassung nicht vertrug. Vor jedem
  Release deshalb erst den Bau von Hand starten (siehe oben) und nur bei
  grünem Ergebnis den Tag setzen. Letzter grüner Bau: 9. Dezember 2026.

## Herausgeberangabe

Bis 0.7.6 stand „Ministerium der Justiz Rheinland-Pfalz“ als Herausgeber in
der Anwendung, ohne dass ein Auftrag vorlag. Seit 0.7.7 steht dort
„Open-Source-Projekt · GPL-3.0“. Gibt eine Behörde Traudi förmlich heraus,
sind vier Stellen zu ändern:

| Wo | Was |
|---|---|
| `pyinstaller/nsis_template.txt`, `COMP_NAME` | Herausgeber in „Apps & Features“ und in den Dateieigenschaften |
| `trans/noScribe.*.yml`, `app_authority` | Kopfzeile des Hauptfensters, Über-Dialog |
| `noScribe/dialogs/about.py`, `_origin_text` | Herkunftstext im Über-Dialog |
| `scripts/make_assets.py`, danach ausführen | Startbild `img/traudi_splash.png` |

`tests/test_publisher.py` schlägt dann an und gehört mit angepasst. Nicht
geändert wurden die Kennung `de.rlp.justiz.Traudi` (unsichtbar, hält
angeheftete Verknüpfungen zusammen), der Untertitel „Transkription für die
Justiz“ und die Landesfarben; ob die Farben ohne Genehmigung verwendet werden
dürfen, ist rechtlich nicht geprüft. Die Bildschirmfotos im README zeigen noch
die alte Kopfzeile.

## Offene Befunde der Fachprüfung

Im Oktober 2026 wurde der Stand 0.7.6 aus sieben Blickwinkeln geprüft
(Sicherheit und Datenschutz, Korrektheit, Geschwindigkeit, Bedienbarkeit,
Barrierefreiheit, Bau und Verteilung, fachliche Eignung/Wartbarkeit/Lizenzen),
rund 190 Befunde. Die kritischen sind in 0.7.7 behoben (siehe
`CHANGELOG.md`). Die folgenden sind offen. Die Prüfberichte selbst liegen
nicht im Repository; die Angaben hier sind daraus zusammengefasst und nur
dort, wo ein Stern steht, im Dezember 2026 am Code nachgeprüft.

### Vor jeder Verteilung zu klären

- **Keine Codesignatur**, keine Prüfsummen am Release. SmartScreen warnt,
  AppLocker/WDAC können blockieren. Ein Zertifikat hat Vorlaufzeit.
- **Lizenzen.** Drei offene Fragen zu den Modellen stehen in
  `MODELLE_LIZENZEN.md`. Dem Installer fehlen außerdem ein Angebot des
  Quellcodes (GPL-3.0), die Lizenzhinweise der mitgelieferten
  Drittkomponenten (unter anderem Qt/PyQt6, FFmpeg in PyAV) und ein
  Änderungsvermerk gegenüber noScribe im Programm selbst.
- **Barrierefreiheit.** Die Hauptoberfläche (CustomTkinter) ist nicht
  vollständig per Tastatur bedienbar, zeigt keinen Fokus und ist für
  Screenreader praktisch unsichtbar. Laut Prüfung ist das mit Tk nicht zu
  beheben; empfohlen wurde eine Portierung auf Qt. Eine Erklärung zur
  Barrierefreiheit fehlt, ebenso die Beteiligung von
  Schwerbehindertenvertretung und Personalrat.
- **Modelle ohne feste Fassung** \*. `noScribe/model_download.py` lädt die
  Whisper-Modelle ohne `revision` und ohne Prüfsumme; das Modell „fast“ kommt
  vom Konto einer Privatperson (`mukowaty/faster-whisper-int8`). Wer dort
  etwas ändert, ändert, was Traudi lädt.
- **Modell je Benutzerkonto.** Das Sprachmodell (1,6 GB) liegt im
  Benutzerprofil; eine Softwareverteilung als SYSTEM kann es nicht
  vorab ausrollen. Der Download beim ersten Start scheitert vermutlich hinter
  einem Proxy mit TLS-Inspektion.

### Fehler, die Daten oder Arbeit kosten können

- **Editor und fremde Zeichensätze** \*. Eine HTML-Datei, die nicht UTF-8 ist
  (etwa nach „Speichern“ in Word), liest der Editor als UTF-16
  (`noScribeEdit/noScribeEdit.py`, `except`-Zweig beim Öffnen). Das ergibt
  Zeichensalat, und Speichern überschreibt die Datei damit. Transkripte, die
  nur mit Traudi und dem Editor bearbeitet werden, sind nicht betroffen.
- **Abbrechen trifft den falschen Auftrag.** Endet ein Auftrag, während die
  Rückfrage „Abbrechen?“ offen ist, wird der nächste abgebrochen und die
  Warteschlange bleibt hängen.
- **Kein automatisches Sichern im Editor.**
- **Sehr lange Aufnahmen.** Der Arbeitsspeicherbedarf wächst mit der Länge;
  die Prüfung schätzt 7 bis 8 GB bei drei Stunden. Lange Aufnahmen über
  *Start*/*Stopp* teilen.
- **Start/Stopp werden nicht geprüft**; eine falsche Zeitangabe ergibt eine
  unverständliche Fehlermeldung.
- **Kommandozeile ohne Modell „precise“** \* bricht ab
  (`noScribe/main.py`, `keys()[0]`).

### Genauigkeit

- **Die Fachwortliste wirkt nur am Anfang.** Die Begriffe aus der
  mitgelieferten Liste (`prompts/vocab_justiz_de.txt`) und aus der eigenen
  `vocabulary.txt` im Einstellungsordner gehen als `initial_prompt` an
  Whisper und beeinflussen damit nur das erste 30-Sekunden-Fenster. Die Umstellung auf `hotwords`
  wurde zurückgestellt, weil sie eine Messung an echten Aufnahmen braucht.
  Die Wortliste ist im README nicht beschrieben.
- **Erfundener Text** wird nicht verhindert, nur über die Unterstreichung
  unsicherer Wörter angedeutet.
- **`collect_chunks` in faster-whisper 1.2.1** soll bei langen Aufnahmen
  quadratisch langsamer werden (laut Prüfung 32 s bei einer Stunde, 141 s bei
  zwei). Der Befund wurde anhand der falschen Fassung verworfen und nie
  nachgeprüft.

### Sicherheit

- **Editor öffnet Pfade aus dem Transkript ungefragt**, auch Netzwerkpfade
  (`\\server\freigabe`). Eine von außen zugesandte, präparierte HTML-Datei
  kann so eine Verbindung nach außen auslösen.
- **Installer** \*: Das Zielverzeichnis ist frei wählbar, ohne die Rechte zu
  härten; die Fertig-Seite startet Traudi mit Administratorrechten; beim
  Upgrade wird ein Deinstaller aus `HKCU` mit Administratorrechten gestartet.
- **Lieferkette im Bau** \*: GitHub Actions sind nicht auf Commit-Stände
  festgelegt, das Schreibrecht gilt für den ganzen Ablauf, Pakete werden ohne
  Prüfsummen installiert.
- **Der volle Pfad der Audiodatei** steht in jedem Transkript.
- **`gradio` und `speechbrain`** \* werden mitgepackt, obwohl Traudi sie
  nicht braucht (`pyinstaller/noScribe_win.spec`).

### Bedienung

Englische Auswahlwerte (`none`, `auto`, `precise`), rohe englische
Fehlermeldungen, ein Start-Knopf, der ein Menü öffnet, ein Erstlauf-Dialog
ohne Abbrechen, kein Einstellungsdialog, Restzeit nur während der
Sprechererkennung, kein Word- oder PDF/A-Format für die Akte.

### Wartbarkeit

`noScribe/main.py` ist eine sehr große Datei mit einer sehr großen Klasse.
Die Zuordnung von Sprechern zu Textabschnitten, also der fachliche Kern, ist
nicht durch Tests abgedeckt. Die Tests laufen nur unter Linux.

## Nachmessen

```bat
Traudi.exe "C:\Test\aufnahme.wav" "C:\Test\ergebnis.html" --no-gui --benchmark ^
    --language German --model precise --speaker-detection auto
```

schreibt neben das Transkript eine `ergebnis.benchmark.json` (Rechner,
Einstellungen, Dauer je Arbeitsschritt). `scripts/benchmark_report.py`
vergleicht mehrere Läufe und berechnet die Wortfehlerrate gegenüber einem
geprüften Text. Eine Prüfaufnahme mit bekanntem Wortlaut (Reden aus dem
Europäischen Parlament, 14 Minuten, 10 Redner, CC0) erzeugt der Ablauf
*Build benchmark recording* unter *Actions*.
