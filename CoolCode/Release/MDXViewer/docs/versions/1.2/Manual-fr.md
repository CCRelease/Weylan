---
language: fr
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manuel de MDX Viewer

Windows 1.19.0 · Linux 1.3.0

MDXViewer permet de lire et de modifier des documents Markdown et MDX, d’organiser des dossiers de documentation et d’exporter le résultat. Il fonctionne avec des fichiers locaux ; aucun compte n’est requis. L’interface est disponible en EN, ES, CA, FR, DE, IT et PT. Sélectionnez la langue dans la barre principale pour la changer immédiatement.

[Retour à la fiche de MDX Viewer](https://coolcode.ai/productos/mdxviewer?culture=fr) · [Démarrage rapide en anglais](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/docs/Quick-start-en.md)

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.19.0-windows.png" alt="MDX Viewer pour Windows avec l’aperçu et l’éditeur ouverts" width="60%">

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.3.0-linux.png" alt="Aperçu et éditeur de MDX Viewer sous Linux" width="60%">

## Commencer

1. Cliquez sur **Ouvrir** et sélectionnez un fichier `.md`, `.markdown` ou `.mdx`. Vous pouvez également transmettre son chemin au lancement de l’application.
2. Utilisez **Nouveau** pour créer un document. **Enregistrer** demande un emplacement la première fois ; **Enregistrer sous** permet d’en choisir un autre.
3. Le bouton d’affichage fait défiler **Aperçu → Code → Les deux**. En mode Les deux, faites glisser le séparateur pour ajuster les panneaux.
4. Écrivez dans Code et observez le résultat dans Aperçu. L’indicateur de modification de l’onglet signale les changements non enregistrés.
5. Enregistrez avant de fermer ou acceptez consciemment d’abandonner les modifications lorsque vous y êtes invité. L’exportation n’enregistre pas le document d’origine.

Chaque onglet conserve son contenu et ses modifications. Ouvrir un autre onglet ne remplace pas une modification en attente. Recharger relit le fichier enregistré ; vérifiez l’avertissement s’il y a des modifications dans l’éditeur.

## Édition et mise en forme

La barre de l’éditeur propose des titres, du gras, de l’italique, des listes, des liens, des tableaux, du code, des citations, des images et des composants. Sélectionnez du texte avant d’appliquer la mise en forme. Les boutons **Annuler** et **Rétablir** restaurent ou réappliquent les opérations de l’éditeur. Un double-clic sélectionne le mot sans ajouter l’espace qui le suit.

Le bouton clair/sombre modifie le thème de l’éditeur. Le zoom affecte le texte et les images : utilisez les boutons −/+, **Ctrl + molette** ou **Ctrl +/-**; appuie sur **Ctrl+0** pour revenir à 100 %. La synchronisation relie la position entre le code et l’aperçu et peut être désactivée depuis la barre.

Exemple de Markdown :

```markdown
# Mi documento

Texto **en negrita**, *en cursiva* y ~~tachado~~.

- Primer elemento
- Segundo elemento

| Tarea | Estado |
| --- | --- |
| Revisar | Pendiente |

[Enlace](https://example.com)
![Descripción de la imagen](assets/imagen.png)
```

Les tableaux prennent en charge l’alignement, les cellules vides et le caractère `\|` échappé dans une cellule. Les listes de tâches sont prises en charge `- [ ]` et `- [x]`Dans le texte barré GFM, `~texto~` et `~~texto~~` sont valides ; trois tildes consécutives ou plus restent littérales en dehors des blocs de code. Pour l’indice, utilise `<sub>texto</sub>`.

## Rechercher et naviguer

**Rechercher** recherche du texte dans le document actuel. Entrée passe au résultat suivant et Maj+Entrée au précédent ; Échap ferme la recherche.

L’explorateur permet d’ouvrir plusieurs dossiers, affichés les uns sous les autres. Développe les branches et clique une fois sur un document pour l’ouvrir. Le filtre par nom/chemin recherche des fichiers dans les racines ouvertes. La case des dossiers contenant des documents masque les branches sans fichiers MD, MDX ou Markdown ; leurs dossiers ancêtres restent affichés. Fermer une racine dans l’explorateur ne ferme pas ses onglets.

**Rechercher dans le contenu** recherche du texte littéral dans toutes les racines ouvertes. Permet de distinguer les majuscules et les minuscules, d’annuler et d’accéder à une occurrence. Inclut les modifications non enregistrées des documents qui ont déjà un chemin ; les nouveaux documents sans chemin ne sont pas inclus dans la recherche globale. Les racines qui se chevauchent ne dupliquent pas les résultats. Si le contenu change après la recherche, l’application détecte que le résultat est devenu obsolète.

La recherche est soumise à des limites : 500 occurrences, 5 000 documents, 128 Mio et 100 000 entrées ; chaque document peut faire jusqu’à 8 Mio. Un avertissement de recherche partielle indique que tout le contenu n’a pas été examiné. Les liens symboliques ne sont pas suivis.

## Créer, renommer, déplacer et supprimer

Ouvre le menu contextuel de l’explorateur pour créer des documents ou des dossiers, renommer, déplacer ou mettre à la corbeille. Vérifie toujours les chemins source et destination ainsi que les références concernées.

Lors d’un renommage ou d’un déplacement, tu peux activer **Mettre à jour les liens relatifs**. La vérification compare les références actuelles et proposées dans la racine sélectionnée. Tu dois enregistrer ou abandonner les modifications en attente de cette racine avant de mettre à jour les liens. Le rechargement des documents réécrits réinitialise leur historique d’annulation. Les références provenant d’autres racines ou applications ne sont pas incluses dans cette vérification.

L’opération vérifie que les fichiers n’ont pas été modifiés de l’extérieur. Elle n’écrase pas les destinations existantes et ne déplace pas les racines ouvertes. La mise à la corbeille nécessite de résoudre les modifications non enregistrées. Si une restauration échoue, conserve les copies de récupération et consulte leur emplacement : ne les supprime pas avant d’avoir vérifié l’état des fichiers.

## Insérer et modifier des images

Enregistre d’abord le document afin de disposer d’un dossier où enregistrer les images. Clique sur **Image…**, choisis un fichier ou colle une image depuis le presse-papiers. Si le bouton de collage n’est pas disponible sous Linux, essaie Ctrl+V dans la boîte de dialogue.

Configure le texte alternatif, la largeur, l’alignement, les marges, la bordure, les coins arrondis et l’ombre. **Recadrer et annoter…** permet le recadrage rectangulaire, le crayon, la ligne, la flèche, le rectangle, l’ellipse, le texte et la gomme. L’éditeur dispose de son propre zoom et de son propre historique ; l’annulation dans cette boîte de dialogue affecte l’image en cours de modification.

La validation crée une copie PNG et insère une référence relative. L’image originale reste intacte. L’annulation ne modifie pas le document. Les annotations sont intégrées aux pixels de la copie ; ce ne sont pas des objets indépendants après l’enregistrement. Si tu déplaces le document hors de MDXViewer, déplace également ses ressources ou vérifie les chemins.

## Composants MDX et diagrammes

Le menu **Composants** se trouve dans la barre de l’éditeur. Insère des modèles d’encadrés d’information, de cartes, de groupes de cartes, d’étapes, d’accordéons et d’options de mise en page compatibles avec le moteur de rendu partagé avec DocPortal. Le contenu de ces composants peut contenir du Markdown.

```mdx
<Note>
Esta nota contiene **información importante**.
</Note>

<CardGroup cols="2">
<Card title="Preparar">
Escribe el documento.
</Card>
<Card title="Compartir">
Revisa y exporta.
</Card>
</CardGroup>
```

Ces composants sont des extensions prises en charge par MDXViewer ; leurs noms ne font pas partie de la norme Markdown/GFM. Aucun JavaScript, import ni composant React arbitraire n’est exécuté. Les composants inconnus s’affichent sous forme de texte et génèrent un avertissement. Les accordéons peuvent être dépliés dans le visualiseur ; dans DOCX, leur contenu est affiché.

Pour un diagramme, utilise un bloc de code avec le langage `mermaid`. Les erreurs de syntaxe s’affichent lors du rendu/de l’exportation ; elles ne sont pas remplacées silencieusement par un dessin différent.

## Partager et exporter

Le menu **Exporter** utilise le contenu actuel de l’éditeur, même si des modifications ne sont pas enregistrées. Cela ne modifie pas le fichier d’origine. Les opérations longues affichent leur état et, lorsque cette option est disponible, peuvent être annulées. En cas d’erreur ou d’annulation, le fichier de destination précédent est conservé.

| Format | Utilisation recommandée | Contenu |
| --- | --- | --- |
| PDF | Fournir un document à lire ou à imprimer | Pages rendues, images et diagrammes |
| HTML autonome | Ouvrir le document dans un navigateur sans son dossier de ressources | Page complète, styles et ressources locales intégrés |
| Fragment HTML | Intégrer le contenu dans une autre page ou un autre éditeur | Contenu HTML uniquement ; le style global dépend de la page qui le reçoit |
| Copier le fragment | Coller le contenu dans un outil compatible avec HTML | Le même fragment, dans le presse-papiers |
| ZIP avec ressources | Fournir les sources pour poursuivre les modifications | Document source, documents liés et ressources locales |
| DOCX | Modifier le résultat dans un traitement de texte | Texte, listes et tableaux natifs ; images intégrées |

**HTML :** les diagrammes sont inclus au format SVG. Un fragment n’inclut ni la structure complète d’une page ni ses styles globaux ; son apparence peut donc être différente lorsqu’il est collé ailleurs.

**ZIP :** conserve les chemins sous `content/` et ajoute un manifeste qui identifie le document source. Extrayez l’intégralité du ZIP avant de l’ouvrir. Inclut des instantanés des onglets ouverts et lit sur le disque les documents fermés. Ne télécharge pas les ressources externes. Prend en charge jusqu’à 2 000 fichiers et 128 MiB non compressés.

**DOCX :** conserve les colonnes de cartes, les panneaux d’avertissement, les tableaux imbriqués et les cellules fusionnées, l’alignement, les sauts de page et le regroupement des paragraphes. Mermaid et SVG sont convertis en PNG. Ne reproduit ni le CSS arbitraire ni l’interactivité. La pagination dépend du traitement de texte et de ses polices. Open XML a été validé et le résultat a été vérifié avec LibreOffice et Microsoft Word 2021. Dans Word, la modification, l’enregistrement et la réouverture de copies ont également été vérifiés.

Les images locales doivent se trouver dans la racine ouverte la plus spécifique contenant le document ; en l’absence de racine ouverte, la portée est limitée à son dossier. Si une exportation indique qu’une ressource `../` est hors de portée, ouvrez le dossier parent approprié dans l’explorateur. Les liens symboliques ne sont pas suivis et les images distantes ne sont pas téléchargées pour l’exportation.

## Raccourcis clavier

| Action | Raccourci |
| --- | --- |
| Nouveau / Ouvrir | Ctrl+N / Ctrl+O |
| Enregistrer / Enregistrer sous | Ctrl+S / Ctrl+Maj+S |
| Rechercher dans le document / dans les dossiers | Ctrl+F / Ctrl+Maj+F |
| Fermer l’onglet | Ctrl+W |
| Onglet suivant / précédent | Ctrl+Tab / Ctrl+Maj+Tab |
| Aperçu seul / Code seul | Ctrl+1 / Ctrl+2 |
| Zoom / Rétablir le zoom | Ctrl +/− ou Ctrl+molette / Ctrl+0 |
| Recharger | F5 |

Les commandes de format dépendent du focus de l’éditeur. Pour choisir les deux, utilisez le bouton d’affichage de la barre. L’explorateur peut être affiché ou masqué à l’aide de son bouton.

## Fermer, installer et mettre à jour

Lorsque la zone de notification est disponible, fermer la fenêtre peut laisser l’application dans la zone de notification. Utilisez **Quitter** dans son menu pour la fermer complètement. Sous Linux sans zone de notification, fermer la fenêtre ferme l’application. Les préférences sont enregistrées séparément des documents ; la désinstallation ne supprime pas vos documents.

**Windows :** le programme d’installation crée des raccourcis sur le Bureau et dans le menu Démarrer. WebView2 Runtime est requis ; la distribution inclut .NET. Pour mettre à jour, fermez MDXViewer et exécutez le nouveau programme d’installation. Pour désinstaller, utilisez Applications installées de Windows.

**Linux :** le paquet DEB installe les dépendances, l’entrée du menu et le raccourci sur le bureau pour les utilisateurs existants disposant d’un dossier de bureau. Utilisez `sudo apt install ./archivo.deb` ; pour supprimer l’application, `sudo apt remove coolcode-mdxviewer-linux`. Il peut être nécessaire de marquer le lanceur comme fiable sur le bureau.

**Portable :** extrayez l’archive complète dans un nouveau dossier ; ne mélangez pas les fichiers de différentes versions. Exécutez MDXViewer.exe ou MDXViewer.Linux. Conservez les documents dans un dossier séparé avant de supprimer une version portable. L’extraction ne crée pas de raccourcis et n’installe pas les dépendances système.

## Résoudre les problèmes courants

- **Je ne vois pas de composant comme dans un autre outil :** vérifiez qu’il figure parmi les modèles de Composants. MDXViewer n’exécute pas de projet React.
- **L’image n’apparaît pas :** vérifiez le chemin, l’existence du fichier et la racine ouverte. Utilisez Insérer une image pour créer une copie locale compatible.
- **L’exportation ne se termine pas :** vérifiez le message d’erreur, les ressources manquantes et la syntaxe Mermaid. Annuler conserve la destination précédente.
- **Les liens ne fonctionnent plus après le déplacement de fichiers :** répétez le déplacement depuis l’explorateur avec vérification des références ; les déplacements externes ne mettent pas les liens à jour.
- **Linux n’ouvre pas la fenêtre :** vérifiez la présence de GTK3, WebKitGTK 4.1 et d’une session graphique. La version portable inclut .NET, mais pas ces bibliothèques système.
- **La mise en forme change dans Word ou LibreOffice :** vérifiez les polices disponibles et les sauts de page ; DOCX est modifiable et peut être repaginé. Utilisez PDF si vous devez conserver la présentation rendue.

Les fichiers de Samples permettent de s’entraîner avec des documents de test avant de modifier une documentation importante.
