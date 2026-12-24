# Portfolio – Manon Dessauvages (Quarto + GitHub Pages)

## Mettre le site en ligne (une seule fois)

1. Crée un compte sur github.com, puis un nouveau dépôt public (ex. `portfolio`).
2. Dans le dépôt : « Add file » > « Upload files », glisse tout le contenu de ce dossier
   (y compris le dossier caché `.github` : s'il ne passe pas, crée le fichier
   `.github/workflows/publish.yml` à la main en copiant son contenu).
3. Dans « Settings » > « Pages », choisis la source « GitHub Actions ».
4. Attends 2 à 3 minutes (onglet « Actions ») : le site apparaît sur
   `https://TON-PSEUDO.github.io/portfolio/`.

## Ajouter un projet

1. Copie `_modeles/fiche-projet.qmd` dans le bon dossier (`realisations/recherche/`, `conseil/` ou `innovation/`).
2. Renomme-le (ex. `mon-projet.qmd`) et remplis les champs en haut + les sections.
3. Dépose-le dans le dépôt : le site se reconstruit tout seul.

## Ajouter une publication

1. Copie `_modeles/publication.qmd` dans `realisations/publications/`.
2. Renseigne `categories` (Article, Communication ou Podcast), la `date`
   et `projet:` = nom du fichier du projet concerné, sans `.qmd` (ex. `acta-bsv`).
3. Elle apparaît dans le répertoire des publications ET sur la page du projet
   (à condition que la page du projet contienne le bloc `listing` du modèle).

## Images et documents

- Images dans `images/`, PDF dans `documents/` (ex. `documents/cv.pdf` pour le lien de CV).
- Vidéos et podcasts : garde-les chez YouTube, Spotify, etc. et colle le lien ou l'embed.
- Ne dépose rien de confidentiel : le dépôt est public.

## Domaine personnalisé (plus tard)

Achète ton nom de domaine chez le registrar de ton choix, puis renseigne-le dans
« Settings » > « Pages » > « Custom domain ».

## Tester sur ton ordinateur (optionnel)

Installe Quarto (quarto.org), puis lance `quarto preview` dans ce dossier.
