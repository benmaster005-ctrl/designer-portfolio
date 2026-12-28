// Textes prêts à coller dans Behance, un fichier par projet -> textes/behance-*.md
import fs from 'node:fs'; import path from 'node:path'; import {RACINE} from '../src/commun.mjs'; import {projets, categories, MENTION} from '../src/site/contenu.mjs'
const cat = Object.fromEntries(categories.map(c => [c[0], c[1]]))
for (const p of projets) fs.writeFileSync(path.join(RACINE, 'textes', `behance-${p.id}.md`), `# ${p.titre}

**Champ « Titre » :** ${p.marque} – ${p.titre}
**Champ « Outils » :** à compléter avec les outils réellement utilisés
**Mots-clés :** ${[...new Set(p.docs.map(d => cat[d[1]].toLowerCase()))].join(', ')}, ${p.secteur.toLowerCase()}, design graphique, communication commerciale, Cameroun, projet conceptuel

## Ordre des images

1. \`src/rendus/s-${p.id}.jpg\` (couverture)
${p.docs.map((d, i) => `${i + 2}. ${d[2]} : \`supports/${p.id}-${d[0]}-1.jpg\`${d[4] > 1 ? ` à \`-${d[4]}.jpg\`` : ''}`).join('\n')}

## Texte

**Nom du projet :** ${p.marque}
**Secteur :** ${p.secteur}
**Type de projet :** ${p.type}

**Contexte.** ${p.contexte}

**Objectif.** ${p.objectif}

**Approche créative.** ${p.approche.map(a => a[1]).join(' ')}

**Livrables.** ${p.docs.map(d => `${d[2]} (${d[3]}${d[4] > 1 ? `, ${d[4]} pages` : ''})`).join(' ; ')}.

**Images.** ${p.images}

**${MENTION}**
`)
console.log('textes Behance écrits')
