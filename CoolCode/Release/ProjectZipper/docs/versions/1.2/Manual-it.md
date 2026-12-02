---
language: it
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manuale di Project Zipper

[Torna alla scheda di Project Zipper](https://coolcode.ai/productos/projectzipper?culture=it)

Project Zipper comprime una soluzione di Visual Studio e consente di recuperare spazio eliminando le cartelle di compilazione selezionate.

## Crea lo ZIP

1. Apri Project Zipper. Se preferisci usare il clic destro in Esplora file, premi **Registra / aggiorna le opzioni** una volta. In Windows 11 potrebbe trovarsi in **Mostra altre opzioni**.
2. Seleziona la cartella radice della soluzione. Usa **senza pacchetti NuGet** quando il destinatario può ripristinarli. Usa **includendo i pacchetti NuGet** quando ha bisogno della cartella locale `packages`.
3. Apri lo ZIP generato e verifica che contenga il codice e i file di progetto previsti. Le cartelle `bin` e `obj` vengono escluse con entrambe le opzioni. La soluzione originale rimane nella sua cartella.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-win-x64.png" alt="Project Zipper 1.2.2 conferma che la compressione è terminata">

## Verifica il contenuto

Confronta la struttura del progetto con l'archivio ZIP estratto.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-tienda.png" alt="Struttura completa della soluzione su disco e dello ZIP generato" width="60%">

### Dimensioni indicative

Queste cifre illustrano l'effetto dell'esclusione dei file rigenerabili. Il risparmio ottenuto con una soluzione reale dipende dal suo contenuto.

| Soluzione | ZIP completo | ZIP con packages | ZIP senza packages |
| --- | ---: | ---: | ---: |
| Negozio | 55,02 MiB | 13,01 MiB | 3,00 MiB |
| TiendaERP | 1.160,37 MiB | 248,08 MiB | 56,03 MiB |

Nell'esempio più grande, lo ZIP senza packages era più piccolo del 95,2 %. Entrambi gli esempi contengono file di prova che rappresentano output di compilazione e cache.

## Liberare spazio su disco

1. Apri **Pulisci cartelle bin e obj** da Project Zipper o dal menu contestuale.
2. Controlla i percorsi, le caselle di selezione e il totale prima di premere **Elimina cartelle selezionate…**. Verifica che le cartelle selezionate contengano solo output di compilazione.
3. Conferma la selezione. L'eliminazione è permanente. Quando compili di nuovo, Visual Studio può rigenerare gli output.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-limpieza.png" alt="Quattro cartelle di compilazione, caselle di selezione e totale" width="60%">

[Installazione e disinstallazione](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/versions/1.2.2/INSTALL.md)
