---
language: ca
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manual de Project Zipper

[Torna a la fitxa de Project Zipper](https://coolcode.ai/productos/projectzipper?culture=ca)

Project Zipper empaqueta una solució de Visual Studio i permet recuperar espai eliminant les carpetes de compilació que seleccionis.

## Crea el ZIP

1. Obre Project Zipper. Si prefereixes fer servir el clic amb el botó dret a l'Explorador, prem **Registrar / actualitzar opcions** una vegada. A Windows 11 pot ser dins de **Mostra més opcions**.
2. Selecciona la carpeta arrel de la teva solució. Fes servir **sense paquets NuGet** quan el destinatari els pugui restaurar. Fes servir **incloent-hi els paquets NuGet** quan necessiti la carpeta local `packages`.
3. Obre el ZIP generat i comprova que conté el codi i els fitxers del projecte que esperes. Les carpetes `bin` i `obj` s'ometen en totes dues opcions. La solució original roman a la seva carpeta.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-win-x64.png" alt="Project Zipper 1.2.2 confirma que la compressió ha acabat">

## Comprova el contingut

Compara l'arbre del projecte amb l'arxiu ZIP extret.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-tienda.png" alt="Arbre complet de la solució al disc i del ZIP generat" width="60%">

### Mides orientatives

Aquestes xifres il·lustren l'efecte d'excloure fitxers regenerables. L'estalvi d'una solució real depèn del seu contingut.

| Solució | ZIP complet | ZIP amb packages | ZIP sense packages |
| --- | ---: | ---: | ---: |
| Botiga | 55,02 MiB | 13,01 MiB | 3,00 MiB |
| TiendaERP | 1.160,37 MiB | 248,08 MiB | 56,03 MiB |

En l'exemple gran, el ZIP sense packages era un 95,2 % més petit. Tots dos exemples contenen fitxers de prova que representen sortides de compilació i memòries cau.

## Alliberar espai al disc

1. Obre **Neteja les carpetes bin i obj** des de Project Zipper o des del menú contextual.
2. Revisa els camins, les caselles i el total abans de prémer **Suprimeix les carpetes seleccionades…**. Comprova que les carpetes seleccionades només continguin sortides de compilació.
3. Confirma la selecció. La supressió és permanent. En tornar a compilar, Visual Studio pot regenerar les sortides.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-limpieza.png" alt="Quatre carpetes de compilació, caselles de selecció i total" width="60%">

[Instal·lació i desinstal·lació](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/versions/1.2.2/INSTALL.md)
