# ProjectZipper

Crea en un clic un ZIP de tu proyecto de Visual Studio listo para compartir o guardar como copia. ProjectZipper conserva el código, la solución y sus recursos. Omite las carpetas de compilación `bin` y `obj`, y te deja elegir si incluyes la carpeta local `packages` de NuGet.

También puedes usar **Limpiar bin/obj** para liberar espacio en disco. Revisa las carpetas encontradas, selecciona las que quieras eliminar y conserva el proyecto en su sitio.

<img src="screenshots/ProjectZipper-1.2.2-win-x64.png" alt="ProjectZipper tras comprimir la solución de prueba Tienda" width="60%">

_ProjectZipper 1.2.2 para Windows x64._

## Una solución de muestra

En Tienda, el proyecto en disco ocupa 55,00 MiB y el ZIP generado ocupa 3,00 MiB. El árbol de la izquierda muestra las carpetas originales. El de la derecha muestra los archivos extraídos del ZIP.

<img src="screenshots/ProjectZipper-1.2.2-tienda.png" alt="Árboles completos de Tienda en disco y del ZIP generado, sin bin ni obj" width="60%">

_Árbol real de la prueba de ProjectZipper 1.2.2 en Windows._

En una operación aparte, **Limpiar bin/obj** detectó cuatro carpetas de compilación con 40,00 MiB en total. Puedes revisar la selección y liberar el espacio en el proyecto que ya tienes en disco.

<img src="screenshots/ProjectZipper-1.2.2-limpieza.png" alt="ProjectZipper muestra las cuatro carpetas bin y obj seleccionadas y su tamaño total" width="60%">

_Herramienta de limpieza de ProjectZipper 1.2.2 para Windows x64._

[Leer el manual en CoolCode](https://coolcode.ai/productos/projectzipper/manual) · [Original en español (Markdown)](docs/Manual-es.md) · [PDF](docs/Manual-es.pdf)

[Ediciones del manual por idioma](docs/versions/) · [Archivo de la edición 1.1 en español](docs/archive/1.1.json)

## Descargar ProjectZipper 1.2.2

Publicado el 1 de diciembre de 2026.

| Windows x64 | Tamaño | Descarga |
|---|---:|---|
| Instalador | 35,79 MiB | [Descargar instalador](https://github.com/CCRelease/Weylan/raw/refs/heads/main/CoolCode/Release/ProjectZipper/versions/1.2.2/ProjectZipper-1.2.2-win-x64-setup.exe) |
| Portable | 49,31 MiB | [Descargar portable](https://github.com/CCRelease/Weylan/raw/refs/heads/main/CoolCode/Release/ProjectZipper/versions/1.2.2/ProjectZipper-1.2.2-win-x64-portable.zip) |

El instalador crea accesos en el menú Inicio y en el escritorio con las opciones predeterminadas. Para usar la edición portable, extrae el ZIP y ejecuta `ProjectZipper.exe`.

[Primeros pasos, desinstalación y cambios](versions/1.2.2/INSTALL.md) · [SHA-256 de los paquetes](versions/1.2.2/SHA256SUMS.txt)

Las publicaciones anteriores se conservan en el [historial](../ZipSolutionTool/).
