---
language: es
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manual de MDX Viewer

Windows 1.19.0 · Linux 1.3.0

MDXViewer permite leer y editar documentos Markdown y MDX, organizar carpetas de documentación y exportar el resultado. Trabaja con archivos locales; no requiere una cuenta. La interfaz está disponible en EN, ES, CA, FR, DE, IT y PT. Selecciona el idioma en la barra principal para cambiarlo inmediatamente.

[Volver a la ficha de MDX Viewer](https://coolcode.ai/productos/mdxviewer?culture=es) · [Quick start in English](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/docs/Quick-start-en.md)

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.19.0-windows.png" alt="MDX Viewer para Windows con la vista previa y el editor abiertos" width="60%">

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.3.0-linux.png" alt="Vista previa y editor de MDX Viewer en Linux" width="60%">

## Empezar

1. Pulsa **Abrir** y selecciona un archivo `.md`, `.markdown` o `.mdx`. También puedes pasar su ruta al ejecutar la aplicación.
2. Usa **Nuevo** para crear un documento. **Guardar** solicita una ubicación la primera vez; **Guardar como** permite elegir otra.
3. El botón de vista alterna **Preview → Código → Ambos**. En Ambos, arrastra el separador para ajustar los paneles.
4. Escribe en Código y observa el resultado en Preview. El indicador de modificación de la pestaña avisa de cambios sin guardar.
5. Guarda antes de cerrar o acepta conscientemente descartar los cambios cuando se te pregunte. Exportar no guarda el documento original.

Cada pestaña conserva su contenido y sus cambios. Abrir otra pestaña no sustituye una edición pendiente. Recargar vuelve a leer el archivo guardado; revisa el aviso si hay cambios en el editor.

## Edición y formato

La barra del editor ofrece encabezados, negrita, cursiva, listas, enlaces, tablas, código, citas, imágenes y componentes. Selecciona texto antes de aplicar formato. Los botones **Deshacer** y **Rehacer** recuperan o reaplican operaciones del editor. El doble clic selecciona la palabra sin añadir el espacio posterior.

El botón claro/oscuro modifica el tema del editor. El zoom afecta a texto e imágenes: usa los botones −/+, **Ctrl + rueda** o **Ctrl +/−**; pulsa **Ctrl+0** para volver al 100 %. La sincronización vincula la posición entre código y vista previa y se puede desactivar desde la barra.

Ejemplo de Markdown:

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

Las tablas admiten alineación, celdas vacías y el carácter `\|` escapado dentro de una celda. Se admiten listas de tareas `- [ ]` y `- [x]`. En el tachado GFM, `~texto~` y `~~texto~~` son válidos; tres o más tildes consecutivas permanecen literales fuera de bloques de código. Para subíndice utiliza `<sub>texto</sub>`.

## Buscar y navegar

**Buscar** localiza texto en el documento actual. Intro avanza y Mayús+Intro retrocede; Escape cierra la búsqueda.

El explorador permite abrir varias carpetas, mostradas una debajo de otra. Expande las ramas y haz un solo clic en un documento para abrirlo. El filtro por nombre/ruta busca archivos dentro de las raíces abiertas. La casilla de carpetas con documentos oculta ramas sin MD, MDX o Markdown; conserva sus carpetas antecesoras. Cerrar una raíz del explorador no cierra sus pestañas.

**Buscar en el contenido** busca texto literal en todas las raíces abiertas. Permite distinguir mayúsculas, cancelar y navegar a una coincidencia. Incluye cambios sin guardar de documentos que ya tienen ruta; los documentos nuevos sin ruta no forman parte de la búsqueda global. Las raíces solapadas no duplican resultados. Si el contenido cambia después de buscar, la aplicación detecta que el resultado ha quedado obsoleto.

La búsqueda tiene límites: 500 coincidencias, 5.000 documentos, 128 MiB y 100.000 entradas; cada documento admite hasta 8 MiB. Un aviso de búsqueda parcial indica que no se revisó todo el contenido. No se siguen enlaces simbólicos.

## Crear, renombrar, mover y eliminar

Abre el menú contextual del explorador para crear documentos o carpetas, renombrar, mover o enviar a la papelera. Revisa siempre las rutas origen/destino y las referencias afectadas.

Al renombrar o mover puedes activar **Actualizar enlaces relativos**. La revisión compara referencias actuales y propuestas dentro de la raíz seleccionada. Debes guardar o descartar las ediciones pendientes de esa raíz antes de actualizar enlaces. La recarga de documentos reescritos reinicia su historial de deshacer. Las referencias procedentes de otras raíces o aplicaciones quedan fuera de esa revisión.

La operación comprueba que los archivos no hayan cambiado externamente. No sobrescribe destinos existentes ni mueve raíces abiertas. La papelera requiere resolver los cambios sin guardar. Si una recuperación falla, conserva las copias de recuperación y muestra su ubicación: no las borres antes de revisar el estado de los archivos.

## Insertar y editar imágenes

Guarda primero el documento para disponer de una carpeta donde guardar las imágenes. Pulsa **Imagen…**, elige un archivo o pega una imagen del portapapeles. Si el botón de pegado no está disponible en Linux, prueba Ctrl+V dentro del diálogo.

Configura texto alternativo, ancho, alineación, márgenes, borde, esquinas redondeadas y sombra. **Recortar y anotar…** permite recorte rectangular, lápiz, línea, flecha, rectángulo, elipse, texto y borrador. El editor tiene zoom e historial propios; deshacer en ese diálogo afecta a la imagen en edición.

Al confirmar se crea una copia PNG y se inserta una referencia relativa. La imagen original permanece intacta. Cancelar no modifica el documento. Las anotaciones se integran en los píxeles de la copia; no son objetos independientes después de guardar. Si mueves el documento fuera de MDXViewer, mueve también sus recursos o revisa las rutas.

## Componentes MDX y diagramas

El menú **Componentes** está en la barra del editor. Inserta plantillas de avisos, tarjetas, grupos de tarjetas, pasos, acordeones y opciones de maquetación compatibles con el renderizador compartido con DocPortal. El contenido dentro de estos componentes puede contener Markdown.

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

Estos componentes son extensiones admitidas por MDXViewer; sus nombres no forman parte del estándar Markdown/GFM. No se ejecutan JavaScript, imports ni componentes React arbitrarios. Los componentes desconocidos se muestran como texto y generan un aviso. Los acordeones pueden desplegarse en el visor; en DOCX se muestra su contenido.

Para un diagrama, utiliza un bloque de código con lenguaje `mermaid`. Los errores de sintaxis se muestran al renderizar/exportar; no se sustituyen silenciosamente por un dibujo distinto.

## Compartir y exportar

El menú **Exportar** utiliza el contenido actual del editor, incluso con cambios sin guardar. No cambia el archivo original. Las operaciones largas muestran estado y, donde está disponible, permiten cancelar. Si se produce un error o una cancelación, se conserva el archivo de destino anterior.

| Formato | Uso recomendado | Qué contiene |
| --- | --- | --- |
| PDF | Entregar un documento para leer o imprimir | Páginas renderizadas, imágenes y diagramas |
| HTML autónomo | Abrir el documento en un navegador sin su carpeta de recursos | Página completa, estilos y recursos locales incrustados |
| Fragmento HTML | Integrar el contenido en otra página o editor | Solo el contenido HTML; el estilo global depende de la página receptora |
| Copiar fragmento | Pegar el contenido en una herramienta compatible con HTML | El mismo fragmento, en el portapapeles |
| ZIP con recursos | Entregar las fuentes para seguir editando | Documento de entrada, documentos enlazados y recursos locales |
| DOCX | Editar el resultado en un procesador de textos | Texto, listas y tablas nativas; imágenes incrustadas |

**HTML:** los diagramas se incluyen como SVG. Un fragmento no incluye la estructura completa de una página ni sus estilos globales; por eso puede tener otro aspecto al pegarlo en otro sitio.

**ZIP:** conserva rutas bajo `content/` y añade un manifiesto que identifica el documento de entrada. Extrae el ZIP completo antes de abrirlo. Incluye instantáneas de las pestañas abiertas y lee de disco los documentos cerrados. No descarga recursos externos. Admite hasta 2.000 archivos y 128 MiB sin comprimir.

**DOCX:** conserva columnas de tarjetas, paneles de avisos, tablas anidadas y celdas combinadas, alineación, saltos de página y agrupación de párrafos. Mermaid y SVG se convierten en PNG. No reproduce CSS arbitrario ni interactividad. La paginación depende del procesador de textos y sus fuentes. Se ha validado Open XML y revisado con LibreOffice y Microsoft Word 2021. En Word se han comprobado también edición, guardado y reapertura de copias.

Las imágenes locales deben estar dentro de la raíz abierta más específica que contiene el documento; sin raíz abierta, el alcance es su carpeta. Si una exportación indica que un recurso `../` está fuera de alcance, abre la carpeta superior apropiada en el explorador. No se siguen enlaces simbólicos ni se descargan imágenes remotas para exportarlas.

## Atajos

| Acción | Atajo |
| --- | --- |
| Nuevo / Abrir | Ctrl+N / Ctrl+O |
| Guardar / Guardar como | Ctrl+S / Ctrl+Mayús+S |
| Buscar en documento / en carpetas | Ctrl+F / Ctrl+Mayús+F |
| Cerrar pestaña | Ctrl+W |
| Pestaña siguiente / anterior | Ctrl+Tab / Ctrl+Mayús+Tab |
| Solo Preview / Solo Código | Ctrl+1 / Ctrl+2 |
| Zoom / Restaurar zoom | Ctrl +/− o Ctrl+rueda / Ctrl+0 |
| Recargar | F5 |

Los comandos de formato dependen del foco del editor. Para elegir Ambos, usa el botón de vista de la barra. El explorador se puede mostrar u ocultar desde su botón.

## Cerrar, instalar y actualizar

Cuando la bandeja está disponible, cerrar la ventana puede dejar la aplicación en la bandeja. Usa **Salir** en su menú para terminarla completamente. En Linux sin bandeja, cerrar termina la aplicación. Las preferencias se guardan aparte de los documentos; desinstalar no elimina tus documentos.

**Windows:** el instalador crea accesos en Escritorio e Inicio. Se necesita WebView2 Runtime; la distribución incluye .NET. Para actualizar, cierra MDXViewer y ejecuta el instalador nuevo. Para desinstalar, utiliza Aplicaciones instaladas de Windows.

**Linux:** el paquete DEB instala las dependencias, la entrada del menú y el acceso del escritorio para los usuarios existentes con carpeta de escritorio. Usa `sudo apt install ./archivo.deb`; para retirar la aplicación, `sudo apt remove coolcode-mdxviewer-linux`. Puede ser necesario marcar el lanzador como confiable en el escritorio.

**Portable:** extrae el archivo completo en una carpeta nueva; no mezcles archivos de versiones distintas. Ejecuta MDXViewer.exe o MDXViewer.Linux. Conserva los documentos en una carpeta independiente antes de borrar una versión portable. La extracción no crea accesos ni instala dependencias del sistema.

## Resolver problemas habituales

- **No veo un componente como en otra herramienta:** comprueba que esté entre las plantillas de Componentes. MDXViewer no ejecuta un proyecto React.
- **La imagen no aparece:** revisa la ruta, la existencia del archivo y la raíz abierta. Usa Insertar imagen para crear una copia local compatible.
- **La exportación no termina:** revisa el mensaje de error, los recursos ausentes y la sintaxis Mermaid. Cancelar conserva el destino anterior.
- **Los enlaces fallan después de mover archivos:** repite el traslado desde el explorador con revisión de referencias; los movimientos externos no actualizan enlaces.
- **Linux no abre la ventana:** comprueba GTK3, WebKitGTK 4.1 y la disponibilidad de una sesión gráfica. La edición portable incluye .NET, pero no esas bibliotecas del sistema.
- **El formato cambia en Word o LibreOffice:** revisa las fuentes disponibles y los saltos; DOCX es editable y puede repaginarse. Usa PDF si necesitas conservar la presentación renderizada.

Los archivos de Samples permiten practicar con documentos de prueba antes de modificar documentación importante.
