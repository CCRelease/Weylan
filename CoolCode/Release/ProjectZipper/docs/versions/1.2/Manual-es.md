---
language: es
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manual de Project Zipper

[Volver a la ficha de Project Zipper](https://coolcode.ai/productos/projectzipper?culture=es)

Project Zipper empaqueta una solución de Visual Studio y permite recuperar espacio eliminando las carpetas de compilación que selecciones.

## Crea el ZIP

1. Abre Project Zipper. Si prefieres usar el clic derecho en el Explorador, pulsa **Registrar / actualizar opciones** una vez. En Windows 11 puede estar dentro de **Mostrar más opciones**.
2. Selecciona la carpeta raíz de tu solución. Usa **sin paquetes NuGet** cuando el destinatario pueda restaurarlos. Usa **incluyendo paquetes NuGet** cuando necesite la carpeta local `packages`.
3. Abre el ZIP generado y comprueba que tiene el código y los archivos de proyecto que esperas. Las carpetas `bin` y `obj` se omiten en ambas opciones. La solución original permanece en su carpeta.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-win-x64.png" alt="Project Zipper 1.2.2 confirma que la compresión ha terminado">

## Comprueba el contenido

Compara el árbol del proyecto con el archivo ZIP extraído.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-tienda.png" alt="Árbol completo de la solución en disco y del ZIP generado" width="60%">

### Tamaños orientativos

Estas cifras ilustran el efecto de excluir archivos regenerables. El ahorro de una solución real depende de su contenido.

| Solución | ZIP completo | ZIP con packages | ZIP sin packages |
| --- | ---: | ---: | ---: |
| Tienda | 55,02 MiB | 13,01 MiB | 3,00 MiB |
| TiendaERP | 1.160,37 MiB | 248,08 MiB | 56,03 MiB |

En el ejemplo grande, el ZIP sin packages fue un 95,2 % más pequeño. Ambos ejemplos contienen archivos de prueba que representan salidas de compilación y cachés.

## Liberar espacio en disco

1. Abre **Limpiar carpetas bin y obj** desde Project Zipper o desde el menú contextual.
2. Revisa las rutas, las casillas y el total antes de pulsar **Borrar carpetas seleccionadas…**. Comprueba que las carpetas seleccionadas contienen solo salidas de compilación.
3. Confirma la selección. El borrado es permanente. Al compilar de nuevo, Visual Studio puede regenerar las salidas.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-limpieza.png" alt="Cuatro carpetas de compilación, casillas de selección y total" width="60%">

[Instalación y desinstalación](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/versions/1.2.2/INSTALL.md)
