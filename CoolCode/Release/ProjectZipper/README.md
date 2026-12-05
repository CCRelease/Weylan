# ProjectZipper

Crea un ZIP de tu solución de Visual Studio para compartir el código o guardar una copia. ProjectZipper excluye las carpetas de compilación y permite elegir si quieres incluir los paquetes NuGet. También puedes revisar qué subcarpetas ocupan espacio y enviarlas a la Papelera de reciclaje.

En **Configurar limpieza…** puedes elegir carpetas estándar, añadir nombres personalizados y guardar tus preferencias. Si una selección afecta al historial local de Git, ProjectZipper pide una confirmación adicional.

<img src="screenshots/ProjectZipper-1.4.0-limpieza.png" alt="Configuración de limpieza con carpetas estándar, nombres personalizados y Papelera de reciclaje" width="60%">

_ProjectZipper 1.4.0 para Windows x64. Configuración de limpieza._

## Descargar ProjectZipper 1.4.0

Publicado el 5 de diciembre de 2026. Ambos paquetes incluyen el runtime para Windows x64.

| Edición | Tamaño | Descarga |
| --- | ---: | --- |
| Instalador | 35,80 MiB | [Descargar instalador](https://github.com/CCRelease/Weylan/raw/refs/heads/main/CoolCode/Release/ProjectZipper/versions/1.4.0/ProjectZipper-1.4.0-win-x64-setup.exe) |
| Portable | 49,33 MiB | [Descargar ZIP portable](https://github.com/CCRelease/Weylan/raw/refs/heads/main/CoolCode/Release/ProjectZipper/versions/1.4.0/ProjectZipper-1.4.0-win-x64-portable.zip) |

El instalador coloca `ProjectZipper.exe` en `%LOCALAPPDATA%\Programs\CoolCode\ProjectZipper` por defecto. Añade el submenú de carpetas del Explorador y accesos en el escritorio y en Inicio. Para usar la edición portable, extrae el ZIP completo en la carpeta que elijas y abre `ProjectZipper.exe`.

Consulta las [instrucciones de instalación, desinstalación y cambios de 1.4.0](versions/1.4.0/INSTALL.md) y los [hashes SHA-256](versions/1.4.0/SHA256SUMS.txt). La versión 1.4.0 consulta Weylan desde **Configuración de la aplicación**.

## Una solución de muestra

En Tienda, el proyecto en disco ocupa 55,00 MiB y el ZIP generado ocupa 3,00 MiB. El árbol de la izquierda muestra las carpetas originales. El de la derecha muestra los archivos extraídos del ZIP.

<img src="screenshots/ProjectZipper-1.2.2-tienda.png" alt="Árboles completos de Tienda en disco y del ZIP generado, sin bin ni obj" width="60%">

_Árbol real de la prueba de ProjectZipper 1.2.2 en Windows._

En una operación aparte, **Limpiar bin/obj** detectó cuatro carpetas de compilación con 40,00 MiB en total. Puedes revisar la selección y liberar el espacio en el proyecto que ya tienes en disco.

<img src="screenshots/ProjectZipper-1.2.2-limpieza.png" alt="ProjectZipper muestra las cuatro carpetas bin y obj seleccionadas y su tamaño total" width="60%">

_Herramienta de limpieza de ProjectZipper 1.2.2 para Windows x64._

[Leer el manual en CoolCode](https://coolcode.ai/blog/manual-projectzipper) · [Original en español (Markdown)](docs/Manual-es.md)

[Ediciones del manual por idioma](docs/versions/) · [Archivo de la edición 1.1 en español](docs/archive/1.1.json)

## Historial

- [1.4.0](versions/1.4.0/INSTALL.md) · Menú del Explorador automático, limpieza con Papelera y protección del historial Git.
- [1.2.2](versions/1.2.2/INSTALL.md) · Unificación del nombre ProjectZipper.
- [Publicaciones anteriores de ZipSolutionTool](../ZipSolutionTool/).
