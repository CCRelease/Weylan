---
language: de
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Project Zipper-Handbuch

[Zurück zur Project Zipper-Produktseite](https://coolcode.ai/productos/projectzipper?culture=de)

Project Zipper packt eine Visual Studio-Lösung und gibt Speicherplatz frei, indem die von dir ausgewählten Build-Ordner entfernt werden.

## ZIP-Datei erstellen

1. Öffne Project Zipper. Wenn du lieber im Explorer mit der rechten Maustaste klickst, klicke einmal auf **Optionen registrieren / aktualisieren** Unter Windows 11 kann sich dies unter **Weitere Optionen anzeigen**.
2. Wähle den Stammordner deiner Lösung aus. Verwende **ohne NuGet-Pakete** wenn der Empfänger sie wiederherstellen kann. Verwende **mit NuGet-Paketen** wenn er den lokalen Ordner `packages`.
3. Öffne die erstellte ZIP-Datei und prüfe, ob sie den erwarteten Code und die erwarteten Projektdateien enthält. Die Ordner `bin` und `obj` werden bei beiden Optionen ausgelassen. Die ursprüngliche Lösung bleibt in ihrem Ordner.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-win-x64.png" alt="Project Zipper 1.2.2 bestätigt, dass die Komprimierung abgeschlossen ist">

## Inhalt prüfen

Vergleiche den Projektbaum mit dem entpackten ZIP-Archiv.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-tienda.png" alt="Vollständiger Lösungsbaum auf dem Datenträger und im erstellten ZIP-Archiv" width="60%">

### Ungefähre Größen

Diese Zahlen veranschaulichen die Auswirkungen des Ausschlusses regenerierbarer Dateien. Wie viel bei einer echten Lösung eingespart wird, hängt von ihrem Inhalt ab.

| Lösung | Vollständiges ZIP | ZIP mit packages | ZIP ohne packages |
| --- | ---: | ---: | ---: |
| Shop | 55,02 MiB | 13,01 MiB | 3,00 MiB |
| TiendaERP | 1.160,37 MiB | 248,08 MiB | 56,03 MiB |

Im großen Beispiel war das ZIP ohne packages 95,2 % kleiner. Beide Beispiele enthalten Testdateien, die Build-Ausgaben und Caches darstellen.

## Festplattenspeicher freigeben

1. Öffne **Bin- und Obj-Ordner bereinigen** über Project Zipper oder das Kontextmenü.
2. Überprüfe die Pfade, Kontrollkästchen und Gesamtzahl, bevor du auf **Ausgewählte Ordner löschen…** klickst. Stelle sicher, dass die ausgewählten Ordner nur Build-Ausgaben enthalten.
3. Bestätige die Auswahl. Das Löschen ist dauerhaft. Beim erneuten Erstellen kann Visual Studio die Ausgaben neu generieren.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-limpieza.png" alt="Vier Build-Ordner, Kontrollkästchen und Gesamtzahl" width="60%">

[Installation und Deinstallation](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/versions/1.2.2/INSTALL.md)
