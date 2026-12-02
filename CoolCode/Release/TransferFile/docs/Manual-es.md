# Manual de Large File Copy

Revisión 1.0 · 2 de diciembre de 2026

[Volver a la ficha de Large File Copy](https://coolcode.ai/productos/largefilecopy?culture=es)

Large File Copy, distribuido como TransferFile, reúne las opciones de envío, recepción y sincronización. Empieza por una copia a una carpeta a la que tengas acceso de escritura.

1. Abre la pestaña **Enviar** y selecciona el archivo. Si lo enviarás a otro equipo, prepara la recepción en el equipo de destino según el método que hayas elegido.
2. Revisa la ruta final, el espacio libre y las credenciales del destino, si se necesitan. Para la primera prueba, utiliza un archivo pequeño y una carpeta de prueba.
3. Inicia la transferencia y consulta el progreso. Cuando termine, abre el archivo de destino y comprueba su tamaño. Si necesitas constatar que la copia es idéntica, compara el SHA-256 de origen y destino.
4. Si vas a sincronizar, revisa qué carpeta actúa como origen y cuál como destino antes de activar la operación.

<img src="../screenshots/transferfile-2.2.4-linux.png" alt="Subpestañas de envío, recepción y sincronización de Large File Copy en Linux" width="60%">

[Instalación en Windows y Linux](../versions/2.2.4/INSTALL.md)
