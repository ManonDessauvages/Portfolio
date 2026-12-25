# Mettre la V2 en ligne (à faire une seule fois)

Dossier à déposer : **1-A-DEPOSER-SUR-GITHUB**. Le dossier 2 reste chez toi.

## 1. Déposer les fichiers

1. Décompresse le zip.
2. Sur GitHub, ouvre ton dépôt `Portfolio`, onglet « Code ».
3. « Add file » > « Upload files ».
4. Ouvre le dossier `1-A-DEPOSER-SUR-GITHUB`, sélectionne **tout son contenu** (fichiers et dossiers : `_quarto.yml`, `index.qmd`, `realisations`, `scripts`, `images`…) et glisse-le dans la page. Ne glisse pas le dossier lui-même.
5. Les fichiers déjà présents sont remplacés. « Commit changes ».

## 2. Supprimer les restes de la V1

Ces éléments ne servent plus et ne doivent pas rester dans le dépôt public :

- le fichier `styles.css` ;
- le fichier `LISEZ-MOI.md` ;
- le dossier `_modeles`.

Pour un fichier : ouvre-le, clique sur le menu « ⋯ » en haut à droite, puis « Delete file » et « Commit changes ».
Pour le dossier : ouvre le dossier `_modeles`, menu « ⋯ » en haut à droite, « Delete directory », puis « Commit changes ».

Le fichier `.github/workflows/publish.yml` ne change pas : n'y touche pas.

## 3. Vérifier

1. Onglet « Actions » : une ligne « Publier le site » apparaît ; attends la coche verte (2 à 3 minutes).
2. Ouvre https://manondessauvages.github.io/Portfolio/ (recharge la page avec Ctrl+F5 si l'ancienne version s'affiche).
3. Si la ligne est rouge, ouvre-la : les messages « ERREUR » en français indiquent la fiche à corriger.

## Ce que tu verras au lancement

L'accueil, Parcours, Compétences, Contact et Mentions légales sont visibles, avec des textes « à compléter ». Toutes les fiches projets et publications sont en brouillon : les pages Réalisations affichent « publiées prochainement ».
