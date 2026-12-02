---
language: de
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Handbuch für MDX Viewer

Windows 1.19.0 · Linux 1.3.0

Mit MDXViewer kannst du Markdown- und MDX-Dokumente lesen und bearbeiten, Dokumentationsordner organisieren und das Ergebnis exportieren. Die Anwendung arbeitet mit lokalen Dateien; ein Konto ist nicht erforderlich. Die Benutzeroberfläche ist auf EN, ES, CA, FR, DE, IT und PT verfügbar. Wähle die Sprache in der Hauptleiste aus, um sie sofort zu ändern.

[Zurück zum Eintrag für MDX Viewer](https://coolcode.ai/productos/mdxviewer?culture=de) · [Schnellstart auf Englisch](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/docs/Quick-start-en.md)

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.19.0-windows.png" alt="MDX Viewer für Windows mit geöffneter Vorschau und geöffnetem Editor" width="60%">

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.3.0-linux.png" alt="Vorschau und Editor von MDX Viewer unter Linux" width="60%">

## Erste Schritte

1. Klicke auf **Öffnen** und wähle eine Datei aus `.md`, `.markdown` oder `.mdx`. Du kannst beim Starten der Anwendung auch ihren Pfad übergeben.
2. Verwende **Neu** um ein Dokument zu erstellen. **Speichern** fragt beim ersten Mal nach einem Speicherort; **Speichern unter** ermöglicht die Auswahl eines anderen Speicherorts.
3. Die Ansichts-Schaltfläche wechselt zwischen **Vorschau → Code → Beides**. In der Ansicht „Beides“ kannst du den Trenner ziehen, um die Bereiche anzupassen.
4. Schreibe in Code und sieh dir das Ergebnis in der Vorschau an. Die Änderungsanzeige auf dem Tab weist auf nicht gespeicherte Änderungen hin.
5. Speichere, bevor du schließt, oder bestätige bewusst, dass du die Änderungen verwerfen möchtest, wenn du dazu aufgefordert wirst. Beim Exportieren wird das Originaldokument nicht gespeichert.

Jeder Tab behält seinen Inhalt und seine Änderungen bei. Wenn du einen weiteren Tab öffnest, wird eine ausstehende Bearbeitung nicht ersetzt. Beim erneuten Laden wird die gespeicherte Datei erneut eingelesen; überprüfe den Hinweis, wenn es Änderungen im Editor gibt.

## Bearbeitung und Formatierung

Die Editorleiste bietet Überschriften, Fettdruck, Kursivschrift, Listen, Links, Tabellen, Code, Zitate, Bilder und Komponenten. Markiere Text, bevor du eine Formatierung anwendest. Die Schaltflächen **Rückgängig** und **Wiederholen** machen Editoraktionen rückgängig oder wenden sie erneut an. Durch einen Doppelklick wird das Wort ausgewählt, ohne das nachfolgende Leerzeichen hinzuzufügen.

Die Schaltfläche für den hellen/dunklen Modus ändert das Editor-Thema. Der Zoom wirkt sich auf Text und Bilder aus: Verwende die Schaltflächen −/+, **Ctrl + Mausrad** oder **Ctrl +/−**; drücke **Ctrl+0** um zur Ansicht mit 100 % zurückzukehren. Die Synchronisierung verknüpft die Position zwischen Code und Vorschau und kann über die Leiste deaktiviert werden.

Markdown-Beispiel:

```markdown
# Mi documento

Texto **en negrita**, *en cursiva* y ~~tachado~~.

- Primer elemento
- Segundo elemento

| Tarea | Estado |
| --- | --- |
| Revisar | Pendiente |

[Enlace](https://example.com)
![Descripción de la imagen](assets/imagen.png)
```

Tabellen unterstützen Ausrichtung, leere Zellen und das Zeichen `\|` mit Escape-Zeichen innerhalb einer Zelle. Aufgabenlisten werden unterstützt `- [ ]` und `- [x]`. Bei GFM-Durchstreichungen `~texto~` und `~~texto~~` sind gültig; drei oder mehr aufeinanderfolgende Tilden bleiben außerhalb von Codeblöcken wörtlich erhalten. Für tiefgestellten Text verwende `<sub>texto</sub>`.

## Suchen und navigieren

**Suchen** findet Text im aktuellen Dokument. Enter springt zum nächsten Treffer und Umschalt+Enter zum vorherigen; Escape schließt die Suche.

Im Datei-Explorer können mehrere Ordner geöffnet werden, die untereinander angezeigt werden. Klappe die Verzeichniszweige auf und klicke einmal auf ein Dokument, um es zu öffnen. Der Namens-/Pfadfilter sucht in den geöffneten Verzeichnissen nach Dateien. Mit dem Kontrollkästchen für Ordner mit Dokumenten werden Verzeichniszweige ohne MD, MDX oder Markdown ausgeblendet; übergeordnete Ordner bleiben erhalten. Wenn du ein Verzeichnis im Datei-Explorer schließt, werden dessen Tabs nicht geschlossen.

**Im Inhalt suchen** sucht in allen geöffneten Verzeichnissen nach wörtlichem Text. Die Suche kann zwischen Groß- und Kleinschreibung unterscheiden, abgebrochen werden und zu einem Treffer navigieren. Sie umfasst ungespeicherte Änderungen an Dokumenten, für die bereits ein Pfad vorhanden ist; neue Dokumente ohne Pfad sind von der globalen Suche ausgeschlossen. Überlappende Verzeichnisse führen nicht zu doppelten Ergebnissen. Wenn sich der Inhalt nach der Suche ändert, erkennt die Anwendung, dass das Ergebnis veraltet ist.

Für die Suche gelten Einschränkungen: 500 Treffer, 5.000 Dokumente, 128 MiB und 100.000 Einträge; jedes Dokument darf bis zu 8 MiB groß sein. Ein Hinweis auf eine teilweise Suche bedeutet, dass nicht der gesamte Inhalt überprüft wurde. Symbolischen Links wird nicht gefolgt.

## Erstellen, umbenennen, verschieben und löschen

Öffne das Kontextmenü im Datei-Explorer, um Dokumente oder Ordner zu erstellen, umzubenennen, zu verschieben oder in den Papierkorb zu verschieben. Überprüfe immer die Quell- und Zielpfade sowie die betroffenen Verweise.

Beim Umbenennen oder Verschieben kannst du **Relative Links aktualisieren**aktivieren. Bei der Überprüfung werden aktuelle und vorgeschlagene Verweise innerhalb des ausgewählten Verzeichnisses verglichen. Du musst ausstehende Änderungen in diesem Verzeichnis speichern oder verwerfen, bevor du Links aktualisierst. Durch das erneute Laden umgeschriebener Dokumente wird deren Rückgängig-Verlauf zurückgesetzt. Verweise aus anderen Verzeichnissen oder Anwendungen sind von dieser Überprüfung ausgeschlossen.

Der Vorgang prüft, ob Dateien extern geändert wurden. Vorhandene Ziele werden nicht überschrieben und geöffnete Verzeichnisse nicht verschoben. Für den Papierkorb müssen ungespeicherte Änderungen bearbeitet werden. Schlägt eine Wiederherstellung fehl, bewahre die Wiederherstellungskopien auf; ihr Speicherort wird angezeigt. Lösche sie nicht, bevor du den Dateistatus überprüft hast.

## Bilder einfügen und bearbeiten

Speichere das Dokument zuerst, damit ein Ordner zum Speichern der Bilder verfügbar ist. Klicke auf **Bild…**, wähle eine Datei aus oder füge ein Bild aus der Zwischenablage ein. Wenn die Schaltfläche zum Einfügen unter Linux nicht verfügbar ist, versuche es mit Ctrl+V im Dialogfeld.

Lege Alternativtext, Breite, Ausrichtung, Ränder, Rahmen, abgerundete Ecken und Schatten fest. **Zuschneiden und annotieren…** ermöglicht rechteckiges Zuschneiden sowie Stift, Linie, Pfeil, Rechteck, Ellipse, Text und Radierer. Der Editor hat eigene Zoom- und Verlaufsfunktionen; Rückgängig in diesem Dialogfeld wirkt sich auf das gerade bearbeitete Bild aus.

Beim Bestätigen wird eine PNG-Kopie erstellt und ein relativer Verweis eingefügt. Das Originalbild bleibt unverändert. Abbrechen ändert das Dokument nicht. Die Anmerkungen werden in die Pixel der Kopie integriert; nach dem Speichern sind sie keine separaten Objekte. Wenn du das Dokument aus MDXViewer verschiebst, verschiebe auch die zugehörigen Ressourcen oder überprüfe die Pfade.

## MDX-Komponenten und Diagramme

Das Menü **Komponenten** befindet sich in der Editorleiste. Füge Vorlagen für Hinweise, Karten, Kartengruppen, Schritte, Akkordeons und Layoutoptionen ein, die mit dem gemeinsamen Renderer von DocPortal kompatibel sind. Der Inhalt dieser Komponenten kann Markdown enthalten.

```mdx
<Note>
Esta nota contiene **información importante**.
</Note>

<CardGroup cols="2">
<Card title="Preparar">
Escribe el documento.
</Card>
<Card title="Compartir">
Revisa y exporta.
</Card>
</CardGroup>
```

Diese Komponenten sind von MDXViewer unterstützte Erweiterungen; ihre Namen gehören nicht zum Markdown-/GFM-Standard. JavaScript, Imports und beliebige React-Komponenten werden nicht ausgeführt. Unbekannte Komponenten werden als Text angezeigt und lösen einen Hinweis aus. Akkordeons können im Viewer ausgeklappt werden; in DOCX wird ihr Inhalt angezeigt.

Verwende für ein Diagramm einen Codeblock mit der Sprache `mermaid`. Syntaxfehler werden beim Rendern/Exportieren angezeigt; sie werden nicht stillschweigend durch eine andere Zeichnung ersetzt.

## Teilen und exportieren

Das Menü **Exportieren** verwendet den aktuellen Inhalt des Editors, auch wenn Änderungen noch nicht gespeichert wurden. Die Originaldatei wird nicht geändert. Bei längeren Vorgängen wird der Status angezeigt und, sofern verfügbar, kann der Vorgang abgebrochen werden. Bei einem Fehler oder Abbruch bleibt die vorherige Zieldatei erhalten.

| Format | Empfohlene Verwendung | Enthält |
| --- | --- | --- |
| PDF | Ein Dokument zum Lesen oder Drucken bereitstellen | Gerenderte Seiten, Bilder und Diagramme |
| Eigenständiges HTML | Das Dokument in einem Browser öffnen, ohne den Ressourcenordner bereitzustellen | Vollständige Seite, Stile und eingebettete lokale Ressourcen |
| HTML-Fragment | Den Inhalt in eine andere Seite oder einen anderen Editor integrieren | Nur der HTML-Inhalt; der globale Stil hängt von der Zielseite ab |
| Fragment kopieren | Den Inhalt in ein HTML-kompatibles Tool einfügen | Dasselbe Fragment, in der Zwischenablage |
| ZIP mit Ressourcen | Die Quelldateien zur weiteren Bearbeitung bereitstellen | Eingabedokument, verknüpfte Dokumente und lokale Ressourcen |
| DOCX | Das Ergebnis in einem Textverarbeitungsprogramm bearbeiten | Text, Listen und native Tabellen; eingebettete Bilder |

**HTML:** Diagramme werden als SVG eingebunden. Ein Fragment enthält weder die vollständige Seitenstruktur noch die globalen Stile. Daher kann es beim Einfügen an anderer Stelle anders aussehen.

**ZIP:** behält Pfade unter `content/` bei und fügt ein Manifest hinzu, das das Eingabedokument kennzeichnet. Entpacke die gesamte ZIP-Datei, bevor du sie öffnest. Sie enthält Momentaufnahmen der geöffneten Tabs und liest geschlossene Dokumente von der Festplatte. Externe Ressourcen werden nicht heruntergeladen. Unterstützt bis zu 2.000 Dateien und 128 MiB unkomprimierte Daten.

**DOCX:** behält Kartenspalten, Hinweisfelder, verschachtelte Tabellen und verbundene Zellen, Ausrichtung, Seitenumbrüche und Absatzgruppierung bei. Mermaid und SVG werden in PNG umgewandelt. Beliebiges CSS und Interaktivität werden nicht wiedergegeben. Die Seiteneinteilung hängt vom Textverarbeitungsprogramm und dessen Schriftarten ab. Das Open XML-Format wurde validiert; die Datei wurde mit LibreOffice und Microsoft Word 2021 geprüft. In Word wurden außerdem das Bearbeiten, Speichern und erneute Öffnen von Kopien überprüft.

Lokale Bilder müssen sich im spezifischsten geöffneten Stammverzeichnis befinden, das das Dokument enthält; wenn kein Stammverzeichnis geöffnet ist, gilt der Dokumentordner. Wenn beim Export angezeigt wird, dass eine Ressource `../` außerhalb des zulässigen Bereichs liegt, öffne den entsprechenden übergeordneten Ordner im Dateimanager. Symbolische Links werden nicht verfolgt und Remote-Bilder nicht für den Export heruntergeladen.

## Tastenkombinationen

| Aktion | Tastenkombination |
| --- | --- |
| Neu / Öffnen | Ctrl+N / Ctrl+O |
| Speichern / Speichern unter | Ctrl+S / Ctrl+Umschalt+S |
| Im Dokument / in Ordnern suchen | Ctrl+F / Ctrl+Umschalt+F |
| Tab schließen | Ctrl+W |
| Nächster / vorheriger Tab | Ctrl+Tab / Ctrl+Umschalt+Tab |
| Nur Vorschau / Nur Code | Ctrl+1 / Ctrl+2 |
| Zoom / Zoom zurücksetzen | Ctrl +/− oder Ctrl+Mausrad / Ctrl+0 |
| Neu laden | F5 |

Formatierungsbefehle hängen vom Fokus des Editors ab. Um Beide auszuwählen, verwende die Ansichts-Schaltfläche in der Leiste. Der Explorer kann über seine Schaltfläche ein- oder ausgeblendet werden.

## Schließen, installieren und aktualisieren

Wenn die Taskleiste verfügbar ist, kann die Anwendung beim Schließen des Fensters im Infobereich verbleiben. Verwende **Beenden** in ihrem Menü, um sie vollständig zu beenden. Unter Linux ohne Infobereich wird die Anwendung beim Schließen beendet. Die Einstellungen werden getrennt von den Dokumenten gespeichert; bei der Deinstallation werden deine Dokumente nicht gelöscht.

**Windows:** Das Installationsprogramm erstellt Verknüpfungen auf dem Desktop und im Startmenü. WebView2 Runtime wird benötigt; .NET ist im Installationspaket enthalten. Zum Aktualisieren schließe MDXViewer und führe das neue Installationsprogramm aus. Zum Deinstallieren verwende die installierten Apps von Windows.

**Linux:** Das DEB-Paket installiert die Abhängigkeiten, den Menüeintrag und die Desktop-Verknüpfung für vorhandene Benutzer mit einem Desktop-Ordner. Verwende `sudo apt install ./archivo.deb`; um die Anwendung zu entfernen, `sudo apt remove coolcode-mdxviewer-linux`. Möglicherweise muss der Starter auf dem Desktop als vertrauenswürdig markiert werden.

**Portable:** Entpacke das vollständige Archiv in einen neuen Ordner; mische keine Dateien aus verschiedenen Versionen. Führe MDXViewer.exe oder MDXViewer.Linux aus. Bewahre die Dokumente in einem separaten Ordner auf, bevor du eine portable Version löschst. Beim Entpacken werden keine Verknüpfungen erstellt und keine Systemabhängigkeiten installiert.

## Häufige Probleme beheben

- **Ich sehe eine Komponente nicht, die es in einem anderen Tool gibt:** Prüfe, ob sie unter den Komponentenvorlagen aufgeführt ist. MDXViewer führt kein React-Projekt aus.
- **Das Bild wird nicht angezeigt:** Überprüfe den Pfad, ob die Datei vorhanden ist und ob ein Stammordner geöffnet ist. Verwende „Bild einfügen“, um eine kompatible lokale Kopie zu erstellen.
- **Der Export wird nicht abgeschlossen:** Überprüfe die Fehlermeldung, fehlende Ressourcen und die Mermaid-Syntax. Durch Abbrechen bleibt das vorherige Ziel erhalten.
- **Links funktionieren nach dem Verschieben von Dateien nicht mehr:** Wiederhole den Verschiebevorgang im Datei-Explorer mit Referenzprüfung; externe Verschiebevorgänge aktualisieren keine Links.
- **Unter Linux lässt sich das Fenster nicht öffnen:** Überprüfe GTK3, WebKitGTK 4.1 und ob eine grafische Sitzung verfügbar ist. Die portable Version enthält .NET, aber nicht diese Systembibliotheken.
- **Die Formatierung ändert sich in Word oder LibreOffice:** Überprüfe die verfügbaren Schriftarten und Umbrüche; DOCX ist bearbeitbar und kann neu umbrochen werden. Verwende PDF, wenn die gerenderte Darstellung erhalten bleiben soll.

Mit den Dateien in Samples kannst du anhand von Testdokumenten üben, bevor du wichtige Dokumentation änderst.
