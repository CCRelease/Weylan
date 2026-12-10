# TodoList 1.15.0 para Windows x64

El instalador incluye .NET y crea accesos en el escritorio y el menú Inicio. Abre TodoList e inicia sesión o crea una cuenta. Desde la aplicación instalada, las actualizaciones se descargan al abrir y se aplican al cerrar.

Para usar la edición portable, extrae el ZIP completo en una carpeta y ejecuta **TodoList.exe** en la raíz. Puedes crear un acceso directo a ese ejecutable desde el Explorador. Para retirar esta edición, cierra TodoList y elimina la carpeta extraída. El instalador se desinstala desde **Configuración → Aplicaciones → Aplicaciones instaladas**.

## Integridad y firma

Compara el SHA-256 de cada paquete con [SHA256SUMS.txt](SHA256SUMS.txt). La firma Authenticode cubre el instalador y el lanzador y el ejecutable de TodoList dentro de la edición portable. El ZIP se verifica por su SHA-256.

Puedes revisar el firmante con **Get-AuthenticodeSignature**. El certificado público del editor es [CoolCode-Publisher.cer](CoolCode-Publisher.cer) y su SHA-256 es **947a61a1899de3dbf5903392f298da625575f8086bd0dd95ad57ed0cddaaa91f**. La firma usa el certificado de publicación de CoolCode y carece de sello de tiempo.

## Cambios

Edición de iconos desde la lista, colores visuales e iconos recientes, filtro global de proyectos y marca TodoList by CoolCode.AI.
