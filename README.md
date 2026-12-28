# Portfolio de supports de communication commerciale

Portfolio de design graphique commercial assisté par IA, pour le marché camerounais : six projets conceptuels complets, un site, un portfolio PDF et les textes de publication.

Toutes les marques présentées sont **fictives**.

## Avant de publier

1. Renseigner `src/identite.json` : nom ou marque, e-mail professionnel, numéro WhatsApp (`+237 6…`), adresse du site. Tant que ces champs sont vides, le site et le PDF affichent « à renseigner ». « Recto » est un nom provisoire.
2. Régénérer : `node outils/site.mjs && node outils/portfolio.mjs && node outils/site.mjs` (le second passage joint le portfolio PDF au site).
3. Mettre en ligne : sur GitHub, *Settings › Pages › Deploy from a branch*, dossier `/docs`.

## Ce que contient le dépôt

| Dossier | Contenu |
|---|---|
| `docs/` | Le site prêt à publier (accueil, réalisations, services, à propos, contact, six études de cas) |
| `portfolio.pdf` | Portfolio à envoyer aux prospects, 16 pages A4 paysage |
| `supports/` | Les supports finis : PDF et aperçus JPG de chaque page |
| `impression/` | Les mêmes documents avec 3 mm de fonds perdus et traits de coupe |
| `textes/` | Textes Behance par projet, messages de prospection, tableau de suivi |
| `src/` | Sources : textes, mises en page, logos, étiquettes, photos, scènes 3D |
| `outils/` | Scripts de génération |

## Les six projets

| Marque fictive | Secteur | Supports |
|---|---|---|
| Kaliso | Logiciel de gestion | Flyer, fiche des fonctionnalités, brochure 6 p., bannière, statut WhatsApp |
| Ondeva | Télécommunications | Brochure 8 p., statut WhatsApp |
| Tanaboa | Agroalimentaire | Catalogue 8 p., deux publications, quatre emballages |
| Habiléa | Immobilier | Flyer, fiche de bien 2 p., présentation 7 p., statut WhatsApp |
| Batoka | Équipements | Trois fiches produits, mini-catalogue 6 p., publication |
| Sevara | Formation | Flyer, programme 2 p., brochure 6 p., publication, statut WhatsApp |

## Régénérer

Il faut Node 22 avec Playwright, ImageMagick, et Python avec `bpy` (Blender) pour les images 3D seulement.

```sh
node outils/textures.mjs                       # écrans et étiquettes
python src/blender/tanaboa.py                  # rendus 3D d'un projet (Q=0.3 pour un essai rapide)
node outils/supports.mjs tanaboa --impression  # PDF et aperçus d'une marque
python3 outils/rogne.py                          # zones de rogne des PDF imprimeur
node outils/vues.mjs                           # vues à plat des supports pour le site
node outils/portfolio.mjs                      # portfolio.pdf
node outils/site.mjs                           # docs/
node outils/textes.mjs                         # textes Behance
```

## Impression

Les PDF du dossier `impression/` sont en RVB. Demandez à l'imprimeur son profil CMJN et une épreuve : le bleu de Batoka, l'orange de Kaliso et le corail d'Ondeva perdront de l'éclat à l'impression.

## Images et polices

Photographies : Pexels (identifiants dans `src/photos/credits.csv`), licence libre avec usage commercial. Les personnes photographiées n'ont aucun lien avec les marques. Emballages, appareils et mises en scène : rendus 3D créés pour ce projet. Polices : Google Fonts, licence OFL.
