---
language: it
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manuale di MDX Viewer

Windows 1.19.0 · Linux 1.3.0

MDXViewer consente di leggere e modificare documenti Markdown e MDX, organizzare cartelle di documentazione ed esportare il risultato. Lavora con file locali; non richiede un account. L'interfaccia è disponibile in EN, ES, CA, FR, DE, IT e PT. Seleziona la lingua nella barra principale per cambiarla immediatamente.

[Torna alla scheda di MDX Viewer](https://coolcode.ai/productos/mdxviewer?culture=it) · [Avvio rapido in inglese](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/docs/Quick-start-en.md)

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.19.0-windows.png" alt="MDX Viewer per Windows con l'anteprima e l'editor aperti" width="60%">

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.3.0-linux.png" alt="Anteprima ed editor di MDX Viewer su Linux" width="60%">

## Per iniziare

1. Premi **Apri** e seleziona un file `.md`, `.markdown` oppure `.mdx`. Puoi anche passare il percorso del file all'avvio dell'applicazione.
2. Usa **Nuovo** per creare un documento. **Salva** chiede una posizione la prima volta; **Salva con nome** consente di sceglierne un'altra.
3. Il pulsante della vista alterna tra **Anteprima → Codice → Entrambi**. In modalità Entrambi, trascina il separatore per regolare i pannelli.
4. Scrivi in Codice e osserva il risultato in Anteprima. L'indicatore di modifica della scheda segnala le modifiche non salvate.
5. Salva prima di chiudere oppure scegli consapevolmente di scartare le modifiche quando richiesto. L'esportazione non salva il documento originale.

Ogni scheda conserva i propri contenuti e le proprie modifiche. Aprire un'altra scheda non sostituisce una modifica in sospeso. Ricarica rilegge il file salvato; controlla l'avviso se ci sono modifiche nell'editor.

## Modifica e formattazione

La barra degli strumenti dell'editor offre titoli, grassetto, corsivo, elenchi, link, tabelle, codice, citazioni, immagini e componenti. Seleziona il testo prima di applicare la formattazione. I pulsanti **Annulla** e **Ripeti** ripristinano o riapplicano le operazioni dell'editor. Il doppio clic seleziona la parola senza aggiungere lo spazio successivo.

Il pulsante chiaro/scuro modifica il tema dell'editor. Lo zoom riguarda testo e immagini: usa i pulsanti −/+, **Ctrl + rotellina** oppure **Ctrl +/−**; premi **Ctrl+0** per tornare al 100 %. La sincronizzazione collega la posizione tra codice e anteprima e può essere disattivata dalla barra.

Esempio di Markdown:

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

Le tabelle supportano l’allineamento, le celle vuote e il carattere `\|` con escape all’interno di una cella. Sono supportate le liste di attività `- [ ]` e `- [x]`. Nel barrato GFM, `~texto~` e `~~texto~~` sono validi; tre o più tilde consecutive rimangono letterali al di fuori dei blocchi di codice. Per il pedice usa `<sub>texto</sub>`.

## Cercare e navigare

**Cerca** trova il testo nel documento corrente. Invio passa al risultato successivo e Maiusc+Invio a quello precedente; Esc chiude la ricerca.

L’esplora risorse consente di aprire più cartelle, visualizzate una sotto l’altra. Espandi i rami e fai un clic su un documento per aprirlo. Il filtro per nome/percorso cerca i file all’interno delle radici aperte. La casella delle cartelle con documenti nasconde i rami senza MD, MDX o Markdown; mantiene le cartelle antenate. Chiudere una radice nell’esplora risorse non chiude le relative schede.

**Cerca nel contenuto** cerca testo letterale in tutte le radici aperte. Consente di distinguere tra maiuscole e minuscole, annullare e passare a una corrispondenza. Include le modifiche non salvate dei documenti che hanno già un percorso; i nuovi documenti senza percorso non sono inclusi nella ricerca globale. Le radici sovrapposte non duplicano i risultati. Se il contenuto cambia dopo la ricerca, l’applicazione rileva che il risultato è diventato obsoleto.

La ricerca ha dei limiti: 500 corrispondenze, 5.000 documenti, 128 MiB e 100.000 voci; ogni documento può avere dimensioni fino a 8 MiB. Un avviso di ricerca parziale indica che non è stato esaminato tutto il contenuto. I collegamenti simbolici non vengono seguiti.

## Creare, rinominare, spostare ed eliminare

Apri il menu contestuale dell’esplora risorse per creare documenti o cartelle, rinominare, spostare o spostare nel cestino. Controlla sempre i percorsi di origine/destinazione e i riferimenti interessati.

Quando rinomini o sposti, puoi attivare **Aggiorna i collegamenti relativi**. La revisione confronta i riferimenti attuali e quelli proposti all’interno della radice selezionata. Prima di aggiornare i collegamenti, devi salvare o annullare le modifiche in sospeso di quella radice. Il ricaricamento dei documenti riscritti reimposta la cronologia di annullamento. I riferimenti provenienti da altre radici o applicazioni non sono inclusi nella revisione.

L’operazione verifica che i file non siano stati modificati esternamente. Non sovrascrive le destinazioni esistenti né sposta le radici aperte. Per spostare nel cestino è necessario risolvere le modifiche non salvate. Se il ripristino non riesce, conserva le copie di recupero e mostra la loro posizione: non eliminarle prima di aver controllato lo stato dei file.

## Inserire e modificare immagini

Salva prima il documento per disporre di una cartella in cui salvare le immagini. Premi **Immagine…**, scegli un file o incolla un’immagine dagli appunti. Se il pulsante per incollare non è disponibile su Linux, prova Ctrl+V all’interno della finestra di dialogo.

Configura il testo alternativo, la larghezza, l’allineamento, i margini, il bordo, gli angoli arrotondati e l’ombra. **Ritaglia e annota…** consente di ritagliare in modo rettangolare e di usare matita, linea, freccia, rettangolo, ellisse, testo e gomma. L’editor ha zoom e cronologia propri; annullare in quella finestra di dialogo influisce sull’immagine in modifica.

Confermando, viene creata una copia PNG e inserito un riferimento relativo. L’immagine originale rimane intatta. Annullare non modifica il documento. Le annotazioni vengono integrate nei pixel della copia; dopo il salvataggio non sono oggetti indipendenti. Se sposti il documento fuori da MDXViewer, sposta anche le relative risorse o controlla i percorsi.

## Componenti MDX e diagrammi

Il menu **Componenti** si trova nella barra dell’editor. Inserisce modelli di avvisi, schede, gruppi di schede, passaggi, fisarmoniche e opzioni di layout compatibili con il renderer condiviso con DocPortal. Il contenuto all’interno di questi componenti può includere Markdown.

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

Questi componenti sono estensioni supportate da MDXViewer; i loro nomi non fanno parte dello standard Markdown/GFM. Non vengono eseguiti JavaScript, import né componenti React arbitrari. I componenti sconosciuti vengono visualizzati come testo e generano un avviso. Le fisarmoniche possono essere espanse nel visualizzatore; in DOCX ne viene mostrato il contenuto.

Per un diagramma, usa un blocco di codice con il linguaggio `mermaid`. Gli errori di sintassi vengono mostrati durante il rendering/l’esportazione; non vengono sostituiti silenziosamente con un disegno diverso.

## Condividere ed esportare

Il menu **Esportare** utilizza il contenuto attuale dell’editor, anche in presenza di modifiche non salvate. Non modifica il file originale. Le operazioni lunghe mostrano lo stato e, quando disponibile, consentono di annullarle. In caso di errore o annullamento, il file di destinazione precedente viene conservato.

| Formato | Uso consigliato | Contenuto |
| --- | --- | --- |
| PDF | Consegnare un documento da leggere o stampare | Pagine renderizzate, immagini e diagrammi |
| HTML autonomo | Aprire il documento in un browser senza la relativa cartella delle risorse | Pagina completa, stili e risorse locali incorporati |
| Frammento HTML | Integrare il contenuto in un’altra pagina o in un editor | Solo il contenuto HTML; lo stile globale dipende dalla pagina di destinazione |
| Copiare frammento | Incollare il contenuto in uno strumento compatibile con HTML | Lo stesso frammento, negli appunti |
| ZIP con risorse | Consegnare i file sorgente per continuare a modificarli | Documento di origine, documenti collegati e risorse locali |
| DOCX | Modificare il risultato in un elaboratore di testi | Testo, elenchi e tabelle native; immagini incorporate |

**HTML:** i diagrammi sono inclusi come SVG. Un frammento non include la struttura completa di una pagina né i relativi stili globali; per questo potrebbe avere un aspetto diverso quando viene incollato altrove.

**ZIP:** conserva i percorsi sotto `content/` e aggiunge un manifest che identifica il documento di origine. Estrai l’intero ZIP prima di aprirlo. Include istantanee delle schede aperte e legge da disco i documenti chiusi. Non scarica risorse esterne. Supporta fino a 2.000 file e 128 MiB non compressi.

**DOCX:** conserva le colonne delle schede, i pannelli di avviso, le tabelle nidificate e le celle unite, l’allineamento, le interruzioni di pagina e il raggruppamento dei paragrafi. Mermaid e SVG vengono convertiti in PNG. Non riproduce CSS arbitrario né interattività. L’impaginazione dipende dall’elaboratore di testi e dai relativi font. È stato convalidato Open XML ed è stato verificato con LibreOffice e Microsoft Word 2021. In Word sono stati verificati anche la modifica, il salvataggio e la riapertura delle copie.

Le immagini locali devono trovarsi all’interno della radice aperta più specifica che contiene il documento; se non è aperta alcuna radice, l’ambito è la relativa cartella. Se un’esportazione indica che una risorsa `../` è fuori ambito, apri la cartella principale appropriata nell’esploratore. Non vengono seguiti collegamenti simbolici né scaricate immagini remote per l’esportazione.

## Scorciatoie

| Azione | Scorciatoia |
| --- | --- |
| Nuovo / Apri | Ctrl+N / Ctrl+O |
| Salva / Salva con nome | Ctrl+S / Ctrl+Maiusc+S |
| Cerca nel documento / nelle cartelle | Ctrl+F / Ctrl+Maiusc+F |
| Chiudi scheda | Ctrl+W |
| Scheda successiva / precedente | Ctrl+Tab / Ctrl+Maiusc+Tab |
| Solo anteprima / Solo codice | Ctrl+1 / Ctrl+2 |
| Zoom / Ripristina zoom | Ctrl +/− o Ctrl+rotellina / Ctrl+0 |
| Ricarica | F5 |

I comandi di formattazione dipendono dal focus dell'editor. Per scegliere Entrambi, usa il pulsante di visualizzazione della barra. Il pannello di navigazione può essere mostrato o nascosto dal relativo pulsante.

## Chiudere, installare e aggiornare

Quando l'area di notifica è disponibile, chiudere la finestra può lasciare l'applicazione nell'area di notifica. Usa **Esci** nel relativo menu per chiuderla completamente. Su Linux senza area di notifica, chiudere termina l'applicazione. Le preferenze vengono salvate separatamente dai documenti; la disinstallazione non elimina i tuoi documenti.

**Windows:** il programma di installazione crea collegamenti sul Desktop e nel menu Start. È necessario WebView2 Runtime; la distribuzione include .NET. Per aggiornare, chiudi MDXViewer ed esegui il nuovo programma di installazione. Per disinstallare, usa App installate di Windows.

**Linux:** il pacchetto DEB installa le dipendenze, la voce di menu e il collegamento sul desktop per gli utenti esistenti con una cartella Desktop. Usa `sudo apt install ./archivo.deb`; per rimuovere l'applicazione, `sudo apt remove coolcode-mdxviewer-linux`. Potrebbe essere necessario contrassegnare il launcher come attendibile sul desktop.

**Portable:** estrai l'intero archivio in una nuova cartella; non mescolare file di versioni diverse. Esegui MDXViewer.exe o MDXViewer.Linux. Prima di eliminare una versione portable, conserva i documenti in una cartella separata. L'estrazione non crea collegamenti né installa dipendenze di sistema.

## Risoluzione dei problemi comuni

- **Non vedo un componente come in un altro strumento:** controlla che sia tra i modelli di Componenti. MDXViewer non esegue un progetto React.
- **L'immagine non viene visualizzata:** controlla il percorso, l'esistenza del file e la radice aperta. Usa Inserisci immagine per creare una copia locale compatibile.
- **L'esportazione non termina:** controlla il messaggio di errore, le risorse mancanti e la sintassi Mermaid. Annulla conserva la destinazione precedente.
- **I collegamenti non funzionano dopo aver spostato i file:** ripeti lo spostamento dall'esplora risorse con il controllo dei riferimenti; gli spostamenti esterni non aggiornano i collegamenti.
- **Linux non apre la finestra:** verifica la presenza di GTK3, WebKitGTK 4.1 e di una sessione grafica disponibile. L'edizione portatile include .NET, ma non queste librerie di sistema.
- **La formattazione cambia in Word o LibreOffice:** controlla i font disponibili e le interruzioni di pagina; DOCX è modificabile e può essere ripaginato. Usa PDF se devi conservare la presentazione renderizzata.

I file in Samples permettono di esercitarsi con documenti di prova prima di modificare documentazione importante.
