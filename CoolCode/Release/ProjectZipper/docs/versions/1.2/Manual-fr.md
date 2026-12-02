---
language: fr
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manuel de Project Zipper

[Retour à la fiche de Project Zipper](https://coolcode.ai/productos/projectzipper?culture=fr)

Project Zipper compresse une solution Visual Studio et permet de libérer de l’espace en supprimant les dossiers de compilation que vous sélectionnez.

## Créer le ZIP

1. Ouvrez Project Zipper. Si vous préférez utiliser le clic droit dans l’Explorateur, cliquez sur **Enregistrer / mettre à jour les options** une fois. Sous Windows 11, cette option peut se trouver dans **Afficher plus d’options**.
2. Sélectionnez le dossier racine de votre solution. Utilisez **sans les packages NuGet** lorsque le destinataire peut les restaurer. Utilisez **en incluant les packages NuGet** lorsqu’il a besoin du dossier local `packages`.
3. Les dossiers `bin` et `obj` sont ignorés dans les deux options. La solution d’origine reste dans son dossier.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-win-x64.png" alt="Project Zipper 1.2.2 confirme que la compression est terminée">

## Vérifiez le contenu

Comparez l’arborescence du projet avec celle de l’archive ZIP extraite.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-tienda.png" alt="Arborescence complète de la solution sur le disque et du ZIP généré" width="60%">

### Tailles indicatives

Ces chiffres illustrent l’effet de l’exclusion des fichiers régénérables. Le gain de place d’une solution réelle dépend de son contenu.

| Solution | ZIP complet | ZIP avec packages | ZIP sans packages |
| --- | ---: | ---: | ---: |
| Tienda | 55,02 MiB | 13,01 MiB | 3,00 MiB |
| TiendaERP | 1.160,37 MiB | 248,08 MiB | 56,03 MiB |

Dans le grand exemple, le ZIP sans packages était 95,2 % plus petit. Les deux exemples contiennent des fichiers de test représentant des sorties de compilation et des caches.

## Libérer de l’espace disque

1. Ouvrir **Nettoyer les dossiers bin et obj** depuis Project Zipper ou depuis le menu contextuel.
2. Vérifiez les chemins, les cases à cocher et le total avant de cliquer sur **Supprimer les dossiers sélectionnés…**. Vérifiez que les dossiers sélectionnés contiennent uniquement des sorties de compilation.
3. Confirmez la sélection. La suppression est définitive. Lors d’une nouvelle compilation, Visual Studio peut régénérer les sorties.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-limpieza.png" alt="Quatre dossiers de compilation, cases à cocher et total" width="60%">

[Installation et désinstallation](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/versions/1.2.2/INSTALL.md)
