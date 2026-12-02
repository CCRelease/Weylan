---
language: ca
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manual de MDX Viewer

Windows 1.19.0 · Linux 1.3.0

MDXViewer permet llegir i editar documents Markdown i MDX, organitzar carpetes de documentació i exportar-ne el resultat. Treballa amb fitxers locals; no requereix cap compte. La interfície està disponible en EN, ES, CA, FR, DE, IT i PT. Selecciona l’idioma a la barra principal per canviar-lo immediatament.

[Tornar a la fitxa de MDX Viewer](https://coolcode.ai/productos/mdxviewer?culture=ca) · [Inici ràpid en anglès](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/docs/Quick-start-en.md)

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.19.0-windows.png" alt="MDX Viewer per a Windows amb la vista prèvia i l’editor oberts" width="60%">

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.3.0-linux.png" alt="Vista prèvia i editor de MDX Viewer a Linux" width="60%">

## Començar

1. Prem **Obre** i selecciona un fitxer `.md`, `.markdown` o `.mdx`. També pots passar-ne la ruta en executar l’aplicació.
2. Fes servir **Nou** per crear un document. **Desa** demana una ubicació la primera vegada; **Desa com** permet triar-ne una altra.
3. El botó de visualització alterna **Vista prèvia → Codi → Ambdós**. En el mode Ambdós, arrossega el separador per ajustar els panells.
4. Escriu a Codi i observa el resultat a Vista prèvia. L’indicador de modificació de la pestanya avisa dels canvis sense desar.
5. Desa abans de tancar o accepta conscientment descartar els canvis quan se’t demani. Exportar no desa el document original.

Cada pestanya conserva el seu contingut i els seus canvis. Obrir una altra pestanya no substitueix una edició pendent. Tornar a carregar torna a llegir el fitxer desat; revisa l’avís si hi ha canvis a l’editor.

## Edició i format

La barra de l’editor ofereix encapçalaments, negreta, cursiva, llistes, enllaços, taules, codi, citacions, imatges i components. Selecciona text abans d’aplicar-hi format. Els botons **Desfer** i **Refer** recuperen o tornen a aplicar operacions de l’editor. El doble clic selecciona la paraula sense afegir-hi l’espai posterior.

El botó clar/fosc modifica el tema de l’editor. El zoom afecta el text i les imatges: fes servir els botons −/+, **Ctrl + roda** o **Ctrl +/−**; prem **Ctrl+0** per tornar al 100 %. La sincronització vincula la posició entre el codi i la previsualització i es pot desactivar des de la barra.

Exemple de Markdown:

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

Les taules admeten alineació, cel·les buides i el caràcter `\|` escapat dins d’una cel·la. S’admeten llistes de tasques `- [ ]` i `- [x]`. En el ratllat GFM, `~texto~` i `~~texto~~` són vàlids; tres o més titlles consecutives romanen literals fora dels blocs de codi. Per al subíndex, utilitza `<sub>texto</sub>`.

## Cercar i navegar

**Cerca** localitza text al document actual. Intro avança i Majúscules+Intro retrocedeix; Escape tanca la cerca.

L’explorador permet obrir diverses carpetes, que es mostren una sota l’altra. Expandeix les branques i fes un sol clic en un document per obrir-lo. El filtre per nom/camí cerca fitxers dins de les arrels obertes. La casella de carpetes amb documents amaga les branques sense MD, MDX o Markdown; en conserva les carpetes antecessores. Tancar una arrel de l’explorador no tanca les seves pestanyes.

**Cerca al contingut** cerca text literal a totes les arrels obertes. Permet distingir entre majúscules i minúscules, cancel·lar i navegar fins a una coincidència. Inclou els canvis sense desar dels documents que ja tenen una ruta; els documents nous sense ruta no formen part de la cerca global. Les arrels solapades no dupliquen els resultats. Si el contingut canvia després de cercar, l’aplicació detecta que el resultat ha quedat obsolet.

La cerca té límits: 500 coincidències, 5.000 documents, 128 MiB i 100.000 entrades; cada document admet fins a 8 MiB. Un avís de cerca parcial indica que no s’ha revisat tot el contingut. No se segueixen els enllaços simbòlics.

## Crear, canviar el nom, moure i eliminar

Obre el menú contextual de l’explorador per crear documents o carpetes, canviar-ne el nom, moure’ls o enviar-los a la paperera. Revisa sempre les rutes d’origen/destinació i les referències afectades.

En canviar el nom o moure, pots activar **Actualitzar enllaços relatius**. La revisió compara les referències actuals i les proposades dins de l’arrel seleccionada. Has de desar o descartar les edicions pendents d’aquesta arrel abans d’actualitzar els enllaços. La recàrrega dels documents reescrits reinicia l’historial de desfer. Les referències procedents d’altres arrels o aplicacions queden fora d’aquesta revisió.

L’operació comprova que els fitxers no hagin canviat externament. No sobreescriu les destinacions existents ni mou les arrels obertes. La paperera requereix resoldre els canvis sense desar. Si falla una recuperació, conserva les còpies de recuperació i mostra’n la ubicació: no les esborris abans de revisar l’estat dels fitxers.

## Inserir i editar imatges

Desa primer el document per disposar d’una carpeta on desar les imatges. Prem **Imatge…**, tria un fitxer o enganxa una imatge del porta-retalls. Si el botó d’enganxar no està disponible a Linux, prova Ctrl+V dins del diàleg.

Configura el text alternatiu, l’amplada, l’alineació, els marges, la vora, les cantonades arrodonides i l’ombra. **Retalla i anota…** permet fer retalls rectangulars i utilitzar el llapis, la línia, la fletxa, el rectangle, l’el·lipse, el text i la goma d’esborrar. L’editor té zoom i historial propis; desfer en aquest diàleg afecta la imatge en edició.

En confirmar, es crea una còpia PNG i s’insereix una referència relativa. La imatge original roman intacta. Cancel·lar no modifica el document. Les anotacions s’integren als píxels de la còpia; no són objectes independents després de desar. Si mous el document fora de MDXViewer, mou també els seus recursos o revisa’n les rutes.

## Components MDX i diagrames

El menú **Components** és a la barra de l’editor. Insereix plantilles d’avisos, targetes, grups de targetes, passos, acordions i opcions de maquetació compatibles amb el renderitzador compartit amb DocPortal. El contingut d’aquests components pot contenir Markdown.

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

Aquests components són extensions admeses per MDXViewer; els seus noms no formen part de l’estàndard Markdown/GFM. No s’executen JavaScript, imports ni components React arbitraris. Els components desconeguts es mostren com a text i generen un avís. Els acordions es poden desplegar al visor; a DOCX se’n mostra el contingut.

Per a un diagrama, utilitza un bloc de codi amb llenguatge `mermaid`. Els errors de sintaxi es mostren en renderitzar/exportar; no se substitueixen silenciosament per un dibuix diferent.

## Compartir i exportar

El menú **Exportar** utilitza el contingut actual de l’editor, fins i tot amb canvis sense desar. No canvia el fitxer original. Les operacions llargues mostren l’estat i, quan està disponible, permeten cancel·lar-les. Si es produeix un error o una cancel·lació, es conserva el fitxer de destinació anterior.

| Format | Ús recomanat | Què conté |
| --- | --- | --- |
| PDF | Lliurar un document per llegir o imprimir | Pàgines renderitzades, imatges i diagrames |
| HTML autònom | Obrir el document en un navegador sense la seva carpeta de recursos | Pàgina completa, estils i recursos locals incrustats |
| Fragment HTML | Integrar el contingut en una altra pàgina o editor | Només el contingut HTML; l’estil global depèn de la pàgina receptora |
| Copiar fragment | Enganxar el contingut en una eina compatible amb HTML | El mateix fragment, al porta-retalls |
| ZIP amb recursos | Lliurar els fitxers font per continuar editant | Document d’entrada, documents enllaçats i recursos locals |
| DOCX | Editar el resultat en un processador de textos | Text, llistes i taules natives; imatges incrustades |

**HTML:** els diagrames s’inclouen com a SVG. Un fragment no inclou l’estructura completa d’una pàgina ni els seus estils globals; per això pot tenir un altre aspecte en enganxar-lo en un altre lloc.

**ZIP:** conserva les rutes sota `content/` i afegeix un manifest que identifica el document d’entrada. Extreu el ZIP complet abans d’obrir-lo. Inclou instantànies de les pestanyes obertes i llegeix del disc els documents tancats. No descarrega recursos externs. Admet fins a 2.000 fitxers i 128 MiB sense comprimir.

**DOCX:** conserva les columnes de targetes, els panells d’avisos, les taules imbricades i les cel·les combinades, l’alineació, els salts de pàgina i l’agrupació de paràgrafs. Mermaid i SVG es converteixen en PNG. No reprodueix CSS arbitrari ni interactivitat. La paginació depèn del processador de textos i dels seus tipus de lletra. S’ha validat Open XML i s’ha revisat amb LibreOffice i Microsoft Word 2021. A Word també s’han comprovat l’edició, el desament i la reobertura de còpies.

Les imatges locals han d’estar dins de l’arrel oberta més específica que conté el document; si no hi ha cap arrel oberta, l’abast és la seva carpeta. Si una exportació indica que un recurs `../` és fora de l’abast, obre la carpeta superior adequada a l’explorador. No se segueixen enllaços simbòlics ni es descarreguen imatges remotes per exportar-les.

## Dreceres

| Acció | Drecera |
| --- | --- |
| Nou / Obre | Ctrl+N / Ctrl+O |
| Desa / Anomena i desa | Ctrl+S / Ctrl+Mayús+S |
| Cerca al document / a les carpetes | Ctrl+F / Ctrl+Mayús+F |
| Tanca la pestanya | Ctrl+W |
| Pestanya següent / anterior | Ctrl+Tab / Ctrl+Mayús+Tab |
| Només previsualització / Només codi | Ctrl+1 / Ctrl+2 |
| Zoom / Restableix el zoom | Ctrl +/− o Ctrl+roda / Ctrl+0 |
| Torna a carregar | F5 |

Les ordres de format depenen del focus de l'editor. Per triar «Ambdós», utilitza el botó de vista de la barra. L'explorador es pot mostrar o amagar amb el seu botó.

## Tancar, instal·lar i actualitzar

Quan la safata està disponible, tancar la finestra pot deixar l'aplicació a la safata. Utilitza **Surt** al seu menú per tancar-la completament. A Linux sense safata, tancar tanca l'aplicació. Les preferències es desen a part dels documents; desinstal·lar no elimina els teus documents.

**Windows:** l'instal·lador crea dreceres a l'Escriptori i a Inici. Cal WebView2 Runtime; la distribució inclou .NET. Per actualitzar, tanca MDXViewer i executa l'instal·lador nou. Per desinstal·lar, utilitza Aplicacions instal·lades del Windows.

**Linux:** el paquet DEB instal·la les dependències, l'entrada del menú i la drecera de l'escriptori per als usuaris existents que tinguin una carpeta d'escriptori. Utilitza `sudo apt install ./archivo.deb`; per eliminar l'aplicació, `sudo apt remove coolcode-mdxviewer-linux`. Pot ser necessari marcar el llançador com a fiable a l'escriptori.

**Portàtil:** extreu tot el fitxer en una carpeta nova; no barregis fitxers de versions diferents. Executa MDXViewer.exe o MDXViewer.Linux. Desa els documents en una carpeta independent abans d'esborrar una versió portàtil. L'extracció no crea dreceres ni instal·la dependències del sistema.

## Resolució de problemes habituals

- **No veig un component com en una altra eina:** comprova que estigui entre les plantilles de Components. MDXViewer no executa un projecte React.
- **La imatge no apareix:** revisa el camí, l’existència del fitxer i l’arrel oberta. Usa Insereix una imatge per crear una còpia local compatible.
- **L’exportació no s’acaba:** revisa el missatge d’error, els recursos que falten i la sintaxi Mermaid. Cancel·la conserva la destinació anterior.
- **Els enllaços fallen després de moure fitxers:** repeteix el trasllat des de l’explorador amb la revisió de referències; els moviments externs no actualitzen els enllaços.
- **Linux no obre la finestra:** comprova GTK3, WebKitGTK 4.1 i la disponibilitat d’una sessió gràfica. L’edició portable inclou .NET, però no aquestes biblioteques del sistema.
- **El format canvia a Word o LibreOffice:** revisa els tipus de lletra disponibles i els salts; DOCX és editable i pot tornar a paginar-se. Usa PDF si necessites conservar la presentació renderitzada.

Els fitxers de Samples permeten practicar amb documents de prova abans de modificar documentació important.
