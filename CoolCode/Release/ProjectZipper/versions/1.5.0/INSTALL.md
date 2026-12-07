# ProjectZipper 1.5.0

Inspector reúne el árbol del proyecto, el inventario y las operaciones en una sola ventana. Puedes cambiar la carpeta desde Inicio, Crear archivo ZIP o Limpiar subcarpetas y volver a Inicio sin cerrar la aplicación. El botón de sol o luna cambia el tema.

## Windows x64

Ejecuta `ProjectZipper-1.5.0-win-x64-setup.exe`. El asistente instala para el usuario actual en `%LOCALAPPDATA%\Programs\CoolCode\ProjectZipper` de forma predeterminada. Crea los accesos de Inicio y escritorio y registra el submenú de carpetas de ProjectZipper. En Windows 11 puede aparecer en **Mostrar más opciones**.

Para la edición portable, extrae **todo** el ZIP en una carpeta propia y abre `ProjectZipper.exe`. El menú del Explorador se administra desde la configuración de la aplicación.

## Linux x64

Paquete autónomo para entornos gráficos Linux x64. Probado en Ubuntu 24.04 con X11 virtual. Necesitas las bibliotecas gráficas del sistema, entre ellas X11, Fontconfig y FreeType. Desde el directorio de descarga, ejecuta lo siguiente como usuario normal.

```sh
mkdir -p "$HOME/.local/opt"
tar -xzf ProjectZipper-1.5.0-linux-x64.tar.gz -C "$HOME/.local/opt"
"$HOME/.local/opt/ProjectZipper-1.5.0/ProjectZipper"
```

Para actualizar en Linux, descarga el siguiente paquete y extráelo en una carpeta nueva. La integración con el Explorador y el asistente de instalación corresponden a Windows.

## Crear un ZIP y limpiar

1. Selecciona el proyecto y revisa el inventario. Al crear el ZIP se excluyen `bin`, `obj`, `.vs` y `.git`. Puedes incluir u omitir `packages`.
2. Para recuperar espacio en disco, entra en **Limpiar subcarpetas**, revisa las rutas y marca las que quieras retirar. Crear un ZIP por sí solo conserva los originales.
3. La opción predeterminada envía a la Papelera. El borrado permanente se puede elegir una vez o guardar como preferencia. Eliminar `.git` borra el historial local, incluidos los cambios confirmados que no hayas enviado a un repositorio remoto.

## Verificar la descarga

Comprueba el SHA-256 en [SHA256SUMS.txt](SHA256SUMS.txt). En Windows, usa `Get-FileHash -Algorithm SHA256` y revisa la firma Authenticode de los ejecutables de CoolCode. La confianza en el certificado privado depende del equipo.

Descarga [la firma CMS](SHA256SUMS.p7s), [el certificado público](publisher.pem) y el archivo de sumas sin modificar los saltos de línea. Compara la huella SHA-256 del certificado con una copia de confianza del editor. Para esta versión es `947A61A1899DE3DBF5903392F298DA625575F8086BD0DD95AD57ED0CDDAAA91F`.

```sh
openssl x509 -in publisher.pem -noout -fingerprint -sha256
openssl cms -verify -binary -inform DER -in SHA256SUMS.p7s -content SHA256SUMS.txt -nointern -certfile publisher.pem -noverify -out /dev/null
sha256sum --check --ignore-missing SHA256SUMS.txt
```

La opción `-noverify` omite la validación de la cadena privada. La firma se verifica con el certificado que has contrastado. El último comando comprueba solo los paquetes presentes en el directorio.

## Desinstalar

En Windows, usa **Configuración → Aplicaciones → Aplicaciones instaladas → ProjectZipper → Desinstalar**. Si usas una edición portable, desactiva primero su integración con el Explorador cuando corresponda. Cierra la aplicación y retira únicamente su carpeta extraída.

## Cambios de 1.5.0

Incorpora Inspector denso en Avalonia para Windows y Linux, con limpieza integrada, carpeta compartida entre tareas y selector de tema claro u oscuro.
