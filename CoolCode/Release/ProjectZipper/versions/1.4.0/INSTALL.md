# ProjectZipper 1.4.0 para Windows x64

## Instalar

Ejecuta `ProjectZipper-1.4.0-win-x64-setup.exe`. El asistente instala la aplicación para el usuario actual en `%LOCALAPPDATA%\Programs\CoolCode\ProjectZipper` de forma predeterminada. El ejecutable es `ProjectZipper.exe`. El paquete incluye el runtime.

El instalador registra el submenú **ProjectZipper** para las carpetas del Explorador y crea accesos en Inicio y en el escritorio con los ajustes predeterminados. En Windows 11 el submenú puede aparecer en **Mostrar más opciones**.

## Edición portable

Extrae todo el contenido de `ProjectZipper-1.4.0-win-x64-portable.zip` en la carpeta que elijas. Abre `ProjectZipper.exe`. Puedes crear un acceso directo a ese archivo y activar el menú contextual desde **Configuración de la aplicación**.

## Uso y actualizaciones

En **Proyecto**, elige una carpeta para crear un ZIP o revisar sus subcarpetas. La limpieza utiliza la Papelera de reciclaje por defecto. El borrado definitivo puede elegirse solo para esa operación o guardarse como preferencia. Revisa el aviso adicional cuando la selección afecta a datos de Git.

En **Configuración de la aplicación**, pulsa **Comprobar ahora** para consultar Weylan. Cuando haya una versión posterior, la aplicación puede descargar el instalador, verificar su tamaño y SHA-256 y abrir el asistente. Para conservar la edición portable, descarga el ZIP de la nueva versión. Si utilizas la 1.2.2, instala la 1.4.0 desde los enlaces de Weylan.

## Desinstalar

Usa **Configuración de Windows → Aplicaciones → Aplicaciones instaladas → ProjectZipper → Desinstalar**. El desinstalador retira los accesos directos y el submenú asociado a esa instalación. Para retirar una copia portable, desactiva primero su menú contextual si lo registraste y luego elimina la carpeta extraída.

## Integridad

Compara el SHA-256 de la descarga con [SHA256SUMS.txt](SHA256SUMS.txt), por ejemplo con `Get-FileHash -Algorithm SHA256` en PowerShell. El instalador y el ejecutable de la edición portable llevan firma Authenticode de **CoolCode Sentinel Private Publisher**. La confianza de Windows depende de los certificados instalados en el equipo.

## Cambios de 1.4.0

Reorganiza las pantallas y el menú del Explorador, registra el menú al instalar y añade limpieza con Papelera de reciclaje, borrado permanente opcional y confirmación del historial Git.
