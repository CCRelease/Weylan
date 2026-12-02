# Manual de Project Zipper

Revisión 1.0 · 2 de diciembre de 2026

[Volver a la ficha de Project Zipper](https://coolcode.ai/productos/projectzipper?culture=es)

Project Zipper empaqueta una solución de Visual Studio y permite recuperar espacio eliminando las carpetas de compilación que selecciones.

1. Abre Project Zipper. Si prefieres usar el clic derecho en el Explorador, pulsa **Registrar / actualizar opciones** una vez. En Windows 11 puede estar dentro de **Mostrar más opciones**.
2. Selecciona la carpeta raíz de tu solución. Usa **sin paquetes NuGet** cuando el destinatario pueda restaurarlos. Usa **incluyendo paquetes NuGet** cuando necesite la carpeta local `packages`.
3. Abre el ZIP generado y comprueba que tiene el código y los archivos de proyecto que esperas. Las carpetas `bin` y `obj` se omiten en ambas opciones. La solución original permanece en su carpeta.

<img src="../screenshots/ProjectZipper-1.2.2-tienda.png" alt="Árbol completo de la solución en disco y del ZIP generado" width="60%">

## Liberar espacio en disco

1. Abre **Limpiar carpetas bin y obj** desde Project Zipper o desde el menú contextual.
2. Revisa las rutas, las casillas y el total antes de pulsar **Borrar carpetas seleccionadas…**. Comprueba que las carpetas seleccionadas contienen solo salidas de compilación.
3. Confirma la selección. El borrado es permanente. Al compilar de nuevo, Visual Studio puede regenerar las salidas.

<img src="../screenshots/ProjectZipper-1.2.2-limpieza.png" alt="Cuatro carpetas de compilación, casillas de selección y total" width="60%">

[Minimanual ilustrado en PDF](ProjectZipper_Mini_manual_ES.pdf) · [Instalación y desinstalación](../versions/1.2.2/INSTALL.md)
