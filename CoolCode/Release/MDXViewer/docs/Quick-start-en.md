# MDXViewer quick start

Documentation revision 1.1 · 2 December 2026

Windows 1.19.0 · Linux 1.3.0

MDXViewer reads and edits local Markdown and supported MDX documents. No account is required. The interface supports English, Spanish, Catalan, French, German, Italian and Portuguese. The complete Spanish manual is in Manual-es.md alongside this guide.

## Everyday work

Open a .md, .markdown or .mdx file, or choose New. The view button cycles through Preview, Code and Both. Edit in Code and review the result in Preview; drag the divider to resize the panels. Each tab keeps its own pending changes. Save writes the source; exporting does not save or modify it.

Use the editor toolbar for formatting, Undo, Redo, Components and Image. The theme toggle changes the editor background. Ctrl+mouse wheel and Ctrl+/− zoom text and images; Ctrl+0 resets zoom.

## Folders and search

Open several folders in the explorer. Click a document once to open it. Filter by name/path or show only folders containing Markdown documents. Global content search (Ctrl+Shift+F) searches all roots, including unsaved buffers with a file path. New unnamed documents are not included. Results are limited and a partial-search message means some content was not inspected.

Use the explorer context menu to create, rename, move or send items to the trash. Review the affected references. Optional relative-link updates require resolving unsaved changes in that root. Links from outside the root are not covered. Do not assume moving files in another application updates their links.

## Images and components

Save the document before importing images. Choose Image to select or paste an image, set alternative text, size, alignment, margins and appearance. Crop and Annotate provides crop, freehand drawing, lines, arrows, shapes, text and an eraser. Apply creates a PNG copy with flattened annotations; the original remains intact.

Components inserts supported static MDX templates such as notes, cards, card groups, steps and accordions. These are MDXViewer extensions, not standard Markdown. Arbitrary JSX, React components, imports and JavaScript are not executed. Mermaid diagrams use fenced code blocks labelled mermaid.

GFM tables, task lists and strikethrough are supported. Single or double matching tildes strike text; runs of three or more remain literal outside code fences. Use explicit HTML sub tags for subscripts.

## Export

- PDF: rendered pages for reading and printing.
- Standalone HTML: a complete page with styles and local resources embedded.
- HTML fragment / Copy fragment: content for another page; global styling comes from the destination.
- ZIP with resources: editable source documents and local resources. Extract the whole archive and open its entry document.
- DOCX: editable text, lists, tables, card columns, notice panels and images. SVG/Mermaid become PNG. Accordions are expanded and arbitrary CSS is not reproduced.

Exports use the current editor buffer. Missing resources or cancellation preserve a previous destination. Relative resources must stay within the open workspace root, or the document folder when no root is open. Remote images are not downloaded. DOCX pagination depends on the editor and installed fonts; Visual layout, editing, saving and reopening have been checked with Microsoft Word 2021.

## Keyboard and exit

Ctrl+N: New; Ctrl+O: Open; Ctrl+S: Save; Ctrl+Shift+S: Save As. Ctrl+F: document search; Ctrl+Shift+F: workspace content search. Ctrl+W: close tab; Ctrl+Tab / Ctrl+Shift+Tab: switch tabs. Ctrl+1 / Ctrl+2: Preview / Code. F5: reload from disk.

If a tray is available, closing the window may keep MDXViewer running. Choose Exit from the tray menu to close it fully. A Linux desktop without a tray closes the application normally.

## Install, update and remove

Windows installers create desktop and Start menu shortcuts. WebView2 Runtime is required; .NET is bundled. Close the app before updating. Remove it through Windows Installed apps.

On supported Debian/Ubuntu systems, install the DEB with sudo apt install ./package.deb. Remove it with sudo apt remove coolcode-mdxviewer-linux. Desktop environments may ask you to trust the launcher.

For a portable distribution, extract everything into a fresh folder. Run MDXViewer.exe or MDXViewer.Linux. Portable extraction does not install system dependencies or create shortcuts. Keep documents outside the application folder before removing an old portable version.
