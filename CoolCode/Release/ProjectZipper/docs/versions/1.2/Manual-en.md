---
language: en
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Project Zipper Manual

[Back to the Project Zipper page](https://coolcode.ai/productos/projectzipper?culture=en)

Project Zipper packages a Visual Studio solution and lets you reclaim space by deleting the build folders you select.

## Create the ZIP

1. Open Project Zipper. If you prefer to use the right-click menu in File Explorer, click **Register / update options** once. In Windows 11, it may be under **Show more options**.
2. Select your solution's root folder. Use **without NuGet packages** when the recipient can restore them. Use **including NuGet packages** when they need the local folder `packages`.
3. Open the generated ZIP and check that it contains the code and project files you expect. The `bin` and `obj` folders are excluded in both options. The original solution remains in its folder.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-win-x64.png" alt="Project Zipper 1.2.2 confirms that compression is complete">

## Check the contents

Compare the project tree with the extracted ZIP archive.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-tienda.png" alt="Complete solution tree on disk and in the generated ZIP" width="60%">

### Approximate sizes

These figures illustrate the effect of excluding regenerable files. The savings for an actual solution depend on its contents.

| Solution | Full ZIP | ZIP with packages | ZIP without packages |
| --- | ---: | ---: | ---: |
| Tienda | 55.02 MiB | 13.01 MiB | 3.00 MiB |
| TiendaERP | 1,160.37 MiB | 248.08 MiB | 56.03 MiB |

In the large example, the ZIP without packages was 95.2% smaller. Both examples contain test files representing build outputs and caches.

## Free up disk space

1. Open **Clean bin and obj folders** from Project Zipper or from the context menu.
2. Review the paths, checkboxes, and total before clicking **Delete selected folders…**. Check that the selected folders contain only build outputs.
3. Confirm the selection. Deletion is permanent. When you build again, Visual Studio may regenerate the outputs.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-limpieza.png" alt="Four build folders, checkboxes, and total" width="60%">

[Installation and uninstallation](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/versions/1.2.2/INSTALL.md)
