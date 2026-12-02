# Manuales de CoolCode

Revisión de documentación 1.1 · 2 de diciembre de 2026

[Consultar los manuales en CoolCode](https://coolcode.ai/manuales)

| Producto | Markdown | PDF |
| --- | --- | --- |
| Repo Saver | [Leer](../Release/RepoSaver/docs/Manual-es.md) | [PDF](../Release/RepoSaver/docs/Manual-es.pdf) |
| Project Zipper | [Leer](../Release/ProjectZipper/docs/Manual-es.md) | [PDF](../Release/ProjectZipper/docs/Manual-es.pdf) |
| SQL DB Copy | [Leer](../Release/SQLDbCopier/docs/Manual-es.md) | [PDF](../Release/SQLDbCopier/docs/Manual-es.pdf) |
| Large File Copy | [Leer](../Release/TransferFile/docs/Manual-es.md) | [PDF](../Release/TransferFile/docs/Manual-es.pdf) |
| DAL Factory | [Leer](../Release/DALFactory/docs/Manual-es.md) | [PDF](../Release/DALFactory/docs/Manual-es.pdf) |
| Acronym Atlas | [Leer](../Release/AcronymAtlas/docs/Manual-es.md) | [PDF](../Release/AcronymAtlas/docs/Manual-es.pdf) |
| MDX Viewer | [Leer](../Release/MDXViewer/docs/Manual-es.md) | [PDF](../Release/MDXViewer/docs/Manual-es.pdf) |
| Codex Switch | [Leer](../Release/CodexSwitch/docs/Manual-es.md) | [PDF](../Release/CodexSwitch/docs/Manual-es.pdf) |
| Speed Test | [Leer](../Release/SpeedTest/docs/Manual-es.md) | [PDF](../Release/SpeedTest/docs/Manual-es.pdf) |
| MultiModelAI | [Leer](../Release/MultiModelAI/docs/Manual-es.md) | [PDF](../Release/MultiModelAI/docs/Manual-es.pdf) |
| Full API | [Leer](../Release/FullAPI/docs/Manual-es.md) | [PDF](../Release/FullAPI/docs/Manual-es.pdf) |

MDX Viewer también incluye una guía breve en inglés. [Markdown](../Release/MDXViewer/docs/Quick-start-en.md) · [PDF](../Release/MDXViewer/docs/Quick-start-en.pdf)

## Actualizar un manual

Edita la fuente Markdown dentro del directorio `docs` del producto. El PDF y la vista de lectura de CoolCode se generan desde esa fuente. Las ilustraciones y capturas se referencian con rutas relativas al repositorio.

Instala las dependencias y ejecuta el generador desde la raíz de Weylan. Con `--web-root` también quedan preparados los archivos que se publican en CoolCode.

```powershell
python -m pip install -r CoolCode/Manuals/requirements.txt
python CoolCode/Manuals/build_manuals.py --web-root "C:/ruta/a/CoolCodeAIWebLike/wwwroot"
```

El generador usa las fuentes Segoe UI y Consolas de Windows. La opción `--fonts` acepta otra carpeta que contenga esos archivos.
