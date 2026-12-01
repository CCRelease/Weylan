# ProjectZipper 1.2.2 para Windows x64

ProjectZipper prepara un ZIP con el código de tu solución de Visual Studio y omite las carpetas generadas en la compilación. También puede eliminar `bin` y `obj` del proyecto en disco para liberar espacio.

## Instalador

1. Ejecuta `ProjectZipper-1.2.2-win-x64-setup.exe`.
2. Sigue el asistente. Deja marcada la opción del acceso en el escritorio si quieres abrir ProjectZipper desde ahí.
3. Abre ProjectZipper desde el menú Inicio o el escritorio y comprueba que muestra la versión 1.2.2.
4. Si necesitas el acceso rápido en el Explorador de archivos, usa la opción de integrar ProjectZipper en el menú contextual. En Windows 11 puede aparecer dentro de **Mostrar más opciones**.

## Portable

1. Extrae `ProjectZipper-1.2.2-win-x64-portable.zip` en la carpeta que elijas.
2. Ejecuta `ProjectZipper.exe` desde esa carpeta. Puedes crear un acceso directo a ese ejecutable.

## Crear un ZIP y liberar espacio

- Abre ProjectZipper, elige la carpeta de la solución y crea el ZIP. Revisa antes si quieres incluir la caché NuGet. Si el proyecto puede restaurar sus dependencias, puedes omitirla.
- Para liberar espacio en disco, abre la herramienta de limpieza, revisa las carpetas `bin` y `obj` detectadas y confirma cuáles quieres eliminar. Una compilación vuelve a generar las carpetas necesarias.

## Desinstalar

Usa **Configuración → Aplicaciones → Aplicaciones instaladas → ProjectZipper → Desinstalar**. Si usaste la edición portable, elimina su carpeta. Antes de retirar la edición portable, desregistra la integración con el menú contextual si la activaste.

## Integridad

Los valores de SHA-256 de ambos archivos están en [SHA256SUMS.txt](SHA256SUMS.txt). La firma Authenticode corresponde al instalador y al ejecutable contenido en la edición portable.

## Cambios de 1.2.2

Unifica el nombre ProjectZipper en el ejecutable, el instalador, la edición portable y la documentación. Migra el menú contextual existente al registrar las opciones.
