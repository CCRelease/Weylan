# ProjectZipper

Prepara un ZIP para compartir el código de un proyecto o revisa las carpetas generadas para liberar espacio. El Inspector muestra el árbol, el tamaño y el número de archivos por carpeta. Puedes cambiar de carpeta y pasar de la limpieza a la creación del ZIP en la misma ventana.

- **Crear archivo ZIP** omite `bin`, `obj`, `.vs` y `.git`. Tú decides si incluyes los paquetes NuGet.
- **Limpiar subcarpetas** permite filtrar por nombre, tamaño, número de archivos y fecha. Revisa la selección antes de eliminarla. La Papelera está activada por defecto y borrar el historial de Git requiere una confirmación adicional.
- **Configuración** guarda las carpetas personalizadas y la frecuencia de búsqueda de actualizaciones. El botón de sol o luna alterna entre los temas claro y oscuro.

<img src="screenshots/ProjectZipper-1.5.0-limpieza.png" alt="Inspector en tema oscuro con filtros de limpieza, detalle de la carpeta seleccionada y opción de envío a la Papelera" width="60%">

_ProjectZipper 1.5.0 en Windows x64. Limpieza integrada con un proyecto de ejemplo._

## Descargar ProjectZipper 1.5.0

Publicado el 7 de diciembre de 2026. Los tres paquetes incluyen el entorno de ejecución de .NET.

| Sistema | Paquete | Tamaño |
| --- | --- | ---: |
| Windows x64 | [Instalador](https://github.com/CCRelease/Weylan/raw/refs/heads/main/CoolCode/Release/ProjectZipper/versions/1.5.0/ProjectZipper-1.5.0-win-x64-setup.exe) | 33,55 MiB |
| Windows x64 | [ZIP portable](https://github.com/CCRelease/Weylan/raw/refs/heads/main/CoolCode/Release/ProjectZipper/versions/1.5.0/ProjectZipper-1.5.0-win-x64-portable.zip) | 45,72 MiB |
| Linux x64 | [Archivo tar.gz](https://github.com/CCRelease/Weylan/raw/refs/heads/main/CoolCode/Release/ProjectZipper/versions/1.5.0/ProjectZipper-1.5.0-linux-x64.tar.gz) | 42,44 MiB |

En **Windows**, ejecuta el instalador para añadir los accesos directos y el menú del Explorador. La ruta predeterminada es `%LOCALAPPDATA%\Programs\CoolCode\ProjectZipper`. Si prefieres el ZIP portable, extrae todo su contenido y abre `ProjectZipper.exe`.

En **Linux**, descomprime el archivo tar.gz y ejecuta `./ProjectZipper-1.5.0/ProjectZipper` desde un entorno gráfico. Probado en Ubuntu 24.04 x64.

Para desinstalar, usa Aplicaciones instaladas de Windows o retira la carpeta extraída si usas una edición portable. Desactiva primero el menú del Explorador si lo registraste desde esa copia portable.

[Instalación, uso y verificación de la firma](versions/1.5.0/INSTALL.md) · [Sumas SHA-256](versions/1.5.0/SHA256SUMS.txt) · [Firma CMS](versions/1.5.0/SHA256SUMS.p7s) · [Certificado público](versions/1.5.0/publisher.pem)

[Manual de las versiones anteriores](docs/Manual-es.md) · [Ediciones por idioma](docs/versions/) · [Manual en CoolCode](https://coolcode.ai/blog/manual-projectzipper)

## Historial

- [1.5.0](versions/1.5.0/INSTALL.md) · Inspector denso en Avalonia para Windows y Linux, limpieza integrada, carpeta compartida y temas claro y oscuro.
- [1.4.0](versions/1.4.0/INSTALL.md) · Menú del Explorador automático, limpieza con Papelera y protección del historial Git.
- [1.2.2](versions/1.2.2/INSTALL.md) · Unificación del nombre ProjectZipper.
- [Publicaciones anteriores de ZipSolutionTool](../ZipSolutionTool/).
