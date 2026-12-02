---
language: fr
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manuel de Repo Saver

[Retour à la fiche de Repo Saver](https://coolcode.ai/productos/reposaver?culture=fr)

Repo Saver enregistre une révision précise d’un dépôt GitHub sous forme d’archive locale ou vers une destination configurée. Pour la première sauvegarde, utilisez une révision et une destination auxquelles vous avez déjà accès.

## Avant de commencer

Préparez le dépôt et l’identifiant de la version. Une branche évolue au fil du temps ; pour pouvoir reproduire l’archive ultérieurement, il est donc préférable de noter l’identifiant du commit.

## Enregistrer et vérifier une version

1. Ouvrez le dépôt dans Repo Saver. Sélectionnez la branche et le commit qui ont été remis au destinataire.
2. Choisissez le profil de stockage. Pour une première vérification, utilisez un dossier local et confirmez le chemin.
3. Lancez la sauvegarde et vérifiez son état. Ouvrez le fichier ZIP depuis la destination et vérifiez qu’il contient les fichiers de la révision sélectionnée.
4. Si vous devez répéter le processus, conservez ensemble l’identifiant du commit et le chemin de la sauvegarde.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/RepoSaver/screenshots/reposaver-lista.png" alt="Repo Saver affichant la liste des dépôts et l’état des copies" width="60%">
