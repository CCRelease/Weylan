# Manual de Full API

Revisión 1.0 · 2 de diciembre de 2026

[Volver a la ficha de Full API](https://coolcode.ai/productos/fullapi?culture=es)

Full API permite dar acceso HTTP a tablas de SQL Server con permisos por aplicación, rol, esquema y tabla. Para la primera prueba, utiliza datos de ensayo y empieza con un acceso de solo lectura.

1. En el panel de administración registra la conexión SQL Server y la aplicación que la utilizará.
2. Selecciona el esquema y la tabla. Configura el rol de prueba con permiso de lectura y asigna ese rol a la aplicación.
3. Usa el mecanismo de autenticación indicado en el portal y solicita una página pequeña de resultados.
4. Comprueba que puedes leer la tabla autorizada y que los permisos de la aplicación coinciden con la configuración del panel. Revisa la paginación antes de usar el acceso con conjuntos de datos mayores.

La ficha de CoolCode indica la disponibilidad de la preview.
