---
language: en
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# MDX Viewer Manual

Windows 1.19.0 · Linux 1.3.0

MDXViewer lets you read and edit Markdown and MDX documents, organize documentation folders, and export the result. It works with local files; no account is required. The interface is available in EN, ES, CA, FR, DE, IT, and PT. Select a language in the main bar to switch immediately.

[Return to the MDX Viewer product page](https://coolcode.ai/productos/mdxviewer?culture=en) · [Quick start in English](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/docs/Quick-start-en.md)

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.19.0-windows.png" alt="MDX Viewer for Windows with the preview and editor open" width="60%">

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.3.0-linux.png" alt="MDX Viewer preview and editor on Linux" width="60%">

## Get started

1. Press **Open** and select a file `.md`, `.markdown` or `.mdx`. You can also pass its path when launching the application.
2. Use **New** to create a document. **Save** prompts for a location the first time; **Save As** lets you choose another.
3. The view button switches between **Preview → Code → Both**. In Both, drag the divider to adjust the panes.
4. Type in Code and see the result in Preview. The tab's modified indicator signals unsaved changes.
5. Save before closing, or consciously choose to discard changes when prompted. Exporting does not save the original document.

Each tab retains its content and changes. Opening another tab does not replace a pending edit. Reload reads the saved file again; check the warning if there are changes in the editor.

## Editing and formatting

The editor toolbar offers headings, bold, italics, lists, links, tables, code, quotes, images, and components. Select text before applying formatting. The buttons **Undo** and **Redo** undo or reapply editor operations. Double-clicking selects the word without adding the following space.

The light/dark button changes the editor theme. Zoom affects text and images: use the −/+ buttons, **Ctrl + scroll wheel** or **Ctrl +/-**; press **Ctrl+0** to return to 100%. Synchronization links the position between the code and preview and can be disabled from the toolbar.

Markdown example:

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

Tables support alignment, empty cells, and the character `\|` escaped within a cell. Task lists are supported `- [ ]` and `- [x]`. In GFM strikethrough, `~texto~` and `~~texto~~` are valid; three or more consecutive tildes remain literal outside code blocks. For subscript, use `<sub>texto</sub>`.

## Search and navigate

**Search** finds text in the current document. Enter moves forward and Shift+Enter moves backward; Escape closes the search.

The explorer lets you open multiple folders, displayed one below another. Expand branches and single-click a document to open it. The name/path filter searches for files within the open roots. The folders with documents checkbox hides branches without MD, MDX, or Markdown files; it keeps their ancestor folders. Closing an explorer root does not close its tabs.

**Search content** searches for literal text across all open roots. It supports case sensitivity, cancellation, and navigating to a match. It includes unsaved changes in documents that already have a path; new documents without a path are not included in the global search. Overlapping roots do not duplicate results. If content changes after a search, the application detects that the result is out of date.

Search limits: 500 matches, 5,000 documents, 128 MiB, and 100,000 entries; each document can be up to 8 MiB. A partial search warning indicates that not all content was reviewed. Symbolic links are not followed.

## Create, rename, move, and delete

Open the explorer context menu to create documents or folders, rename, move, or send items to the trash. Always review the source/destination paths and affected references.

When renaming or moving, you can enable **Update relative links**. The review compares current and proposed references within the selected root. You must save or discard pending edits in that root before updating links. Reloading rewritten documents resets their undo history. References from other roots or applications are excluded from that review.

The operation checks that files have not changed externally. It does not overwrite existing destinations or move open roots. The trash operation requires resolving unsaved changes. If recovery fails, keep the recovery copies and note their location: do not delete them before checking the file status.

## Insert and edit images

Save the document first so there is a folder where images can be saved. Click **Image…**, choose a file or paste an image from the clipboard. If the paste button is unavailable on Linux, try Ctrl+V inside the dialog.

Set alt text, width, alignment, margins, border, rounded corners, and shadow. **Crop and annotate…** lets you use rectangular cropping, pencil, line, arrow, rectangle, ellipse, text, and eraser tools. The editor has its own zoom and history; undo in that dialog affects the image being edited.

Confirming creates a PNG copy and inserts a relative reference. The original image remains untouched. Canceling does not modify the document. Annotations are incorporated into the copy's pixels; they are not separate objects after saving. If you move the document outside MDXViewer, also move its resources or check the paths.

## MDX components and diagrams

The **Components** menu is in the editor toolbar. Insert templates for callouts, cards, card groups, steps, accordions, and layout options compatible with the renderer shared with DocPortal. Content inside these components can contain Markdown.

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

These components are extensions supported by MDXViewer; their names are not part of the Markdown/GFM standard. JavaScript, imports, and arbitrary React components are not executed. Unknown components are displayed as text and generate a warning. Accordions can be expanded in the viewer; their content is displayed in DOCX.

For a diagram, use a code block with language `mermaid`. Syntax errors are shown when rendering/exporting; they are not silently replaced with a different drawing.

## Share and export

The **Export** uses the editor’s current content, including unsaved changes. It does not change the original file. Long operations show their status and, where available, can be canceled. If an error occurs or an operation is canceled, the previous destination file is preserved.

| Format | Recommended use | What it contains |
| --- | --- | --- |
| PDF | Deliver a document to read or print | Rendered pages, images, and diagrams |
| Standalone HTML | Open the document in a browser without its resource folder | Complete page, styles, and embedded local resources |
| HTML fragment | Integrate the content into another page or editor | HTML content only; global styling depends on the receiving page |
| Copy fragment | Paste the content into an HTML-compatible tool | The same fragment, on the clipboard |
| ZIP with resources | Deliver the source files for continued editing | Input document, linked documents, and local resources |
| DOCX | Edit the result in a word processor | Text, lists, and native tables; embedded images |

**HTML:** diagrams are included as SVG. A fragment does not include the complete structure of a page or its global styles; therefore, it may look different when pasted elsewhere.

**ZIP:** preserves paths under `content/` and adds a manifest identifying the input document. Extract the entire ZIP before opening it. Includes snapshots of open tabs and reads closed documents from disk. Does not download external resources. Supports up to 2,000 files and 128 MiB uncompressed.

**DOCX:** preserves card column layouts, notice panels, nested tables and merged cells, alignment, page breaks, and paragraph grouping. Mermaid and SVG are converted to PNG. Does not reproduce arbitrary CSS or interactivity. Pagination depends on the word processor and its fonts. Open XML has been validated and reviewed with LibreOffice and Microsoft Word 2021. Editing, saving, and reopening copies have also been checked in Word.

Local images must be inside the most specific open root that contains the document; if no root is open, the scope is its folder. If an export indicates that a resource `../` is out of scope, open the appropriate parent folder in the file explorer. Symbolic links are not followed, and remote images are not downloaded for export.

## Shortcuts

| Action | Shortcut |
| --- | --- |
| New / Open | Ctrl+N / Ctrl+O |
| Save / Save as | Ctrl+S / Ctrl+Shift+S |
| Search in document / in folders | Ctrl+F / Ctrl+Shift+F |
| Close tab | Ctrl+W |
| Next / previous tab | Ctrl+Tab / Ctrl+Shift+Tab |
| Preview only / Code only | Ctrl+1 / Ctrl+2 |
| Zoom / Restore zoom | Ctrl +/− or Ctrl+wheel / Ctrl+0 |
| Reload | F5 |

Formatting commands depend on the editor focus. To choose Both, use the view button on the bar. The explorer can be shown or hidden using its button.

## Close, install, and update

When the tray is available, closing the window may leave the application in the tray. Use **Quit** in its menu to exit it completely. On Linux without a tray, closing exits the application. Preferences are saved separately from documents; uninstalling does not delete your documents.

**Windows:** the installer creates shortcuts on the Desktop and in Start. WebView2 Runtime is required; the distribution includes .NET. To update, close MDXViewer and run the new installer. To uninstall, use Windows Installed apps.

**Linux:** the DEB package installs dependencies, the menu entry, and the desktop shortcut for existing users with a desktop folder. Use `sudo apt install ./archivo.deb`; to remove the application, `sudo apt remove coolcode-mdxviewer-linux`. You may need to mark the launcher as trusted on the desktop.

**Portable:** extract the entire archive into a new folder; do not mix files from different versions. Run MDXViewer.exe or MDXViewer.Linux. Keep documents in a separate folder before deleting a portable version. Extracting does not create shortcuts or install system dependencies.

## Troubleshooting common issues

- **I don't see a component like one in another tool:** check that it is among the Components templates. MDXViewer does not run a React project.
- **The image does not appear:** check the path, that the file exists, and the open root. Use Insert image to create a compatible local copy.
- **The export does not finish:** check the error message, missing resources, and Mermaid syntax. Cancel preserves the previous destination.
- **Links fail after moving files:** repeat the move from the file browser with reference checking; external moves do not update links.
- **Linux does not open the window:** check for GTK3, WebKitGTK 4.1, and an available graphical session. The portable edition includes .NET, but not these system libraries.
- **Formatting changes in Word or LibreOffice:** check the available fonts and page breaks; DOCX is editable and may repaginate. Use PDF if you need to preserve the rendered layout.

The files in Samples let you practice with test documents before modifying important documentation.
