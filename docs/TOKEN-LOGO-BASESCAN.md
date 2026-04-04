# Logo du jeton GHOST sur Base (BaseScan & wallets)

Le logo **n’est pas** stocké dans le contrat ERC-20. Il faut le déclarer sur **BaseScan** (et éventuellement d’autres listes) avec un fichier image public.

## Fichiers dans ce dépôt

| Fichier | Rôle |
|---------|------|
| `assets/ghost_logo.ico` | Logo source (**ICO**, ~500×500, RGBA) — **version publiée sur GitHub** ; utilisé aussi par l’app Electron (`main.js`). |
| `assets/ghost-token-logo-64x64.png` | Export **64×64** pour wallets / affichages ; régénérer après chaque changement du `.ico` (voir ci-dessous). |
| `assets/ghost-token-logo-32x32.svg` | **SVG 32×32** pour BaseScan. Généré via `scripts/png_to_svg32.py` : PNG **32×32** embarqué en **data URI** dans `<image>`. Sur **`raw.githubusercontent.com`**, Chrome/Edge affichent souvent une **icône cassée** dans l’onglet (CSP / sécurité) : c’est **normal**. Pour **voir** le logo dans le navigateur, déploie le même fichier sur **`https://ghost.ia-optimisation.org/`** (Netlify Drop) et utilise cette URL dans le formulaire BaseScan. |

Copie de travail possible : `docs/assets/` (même fichiers) pour génération locale ; la **référence pour le dépôt [Ghost-token](https://github.com/RT01010011/Ghost-token)** est le dossier racine **`assets/`**.

### Régénérer le PNG **64×64** à partir du `.ico`

BaseScan demande un **PNG 64×64** (ou SVG 32×32). Depuis la racine du dépôt :

```bash
python -c "from PIL import Image; i=Image.open('assets/ghost_logo.ico').convert('RGBA'); i.resize((64,64), Image.Resampling.LANCZOS).save('assets/ghost-token-logo-64x64.png')"
```

*(Nécessite `pip install pillow` si besoin.)*

### Générer le SVG **32×32** (formulaire BaseScan)

Depuis la racine du dépôt :

```bash
python scripts/png_to_svg32.py
```

*(Même prérequis Pillow.)*

### URL à coller dans le formulaire BaseScan (après `git push` sur `main`)

Dépôt public : **[github.com/RT01010011/Ghost-token](https://github.com/RT01010011/Ghost-token)**.

**SVG 32×32** — URL **recommandée** (s’affiche correctement dans le navigateur après déploiement) :

**`https://ghost.ia-optimisation.org/ghost-token-logo-32x32.svg`**

*(Même fichier que dans le dépôt : copie `assets/ghost-token-logo-32x32.svg` à la **racine** du dossier que tu glisses sur Netlify, avec `index.html`.)*

**Alternative** (GitHub raw — OK pour téléchargement / robots, souvent **cassé** à l’affichage dans Chrome) :

**`https://raw.githubusercontent.com/RT01010011/Ghost-token/main/assets/ghost-token-logo-32x32.svg`**

**PNG 64×64** (si un autre champ ou une autre liste accepte le PNG) :

**`https://raw.githubusercontent.com/RT01010011/Ghost-token/main/assets/ghost-token-logo-64x64.png`**

Ces fichiers doivent exister sur la branche **`main`** après commit + push.

> **Note** : un envoi d’image dans le chat peut parfois s’afficher comme un carré noir alors que le fichier local est correct — la source de vérité est le fichier sur disque / GitHub.

## Contrat GHOST (Base mainnet)

- **Adresse** : `0x06e30818b8cCAd79d85e24876cdA525b4F41abbe`  
- **Symbole** : `GHOST`  
- **Page token** : [basescan.org/token/0x06e30818b8cCAd79d85e24876cdA525b4F41abbe](https://basescan.org/token/0x06e30818b8cCAd79d85e24876cdA525b4F41abbe)

## Étapes BaseScan

1. **Contrat vérifié** sur BaseScan + **vérification de propriété** de l’adresse du contrat.  
   - [Vérifier le code](https://basescan.org/verifyContract)  
   - [Vérifier la propriété](https://info.basescan.org/verifyaddress/)

2. Formulaire officiel **uniquement** : [basescan.org/tokenupdate](https://basescan.org/tokenupdate/)

3. **Logo** : PNG **64×64** ou SVG **32×32**, lien de téléchargement **public**.  
   Détails : [Token Info Submission Guidelines](https://info.basescan.org/how-to-update-token-info/)

4. Renseigner site, email (@domaine du site de préférence), description neutre, liens sociaux complets.

Délai de traitement : souvent plusieurs jours (gratuit) ; option payante pour urgence.

## Attention visibilité

- Vérifier le rendu du **64×64** sur fond clair **et** foncé (certaines apps utilisent un thème sombre).  
- Le logo actuel (fantôme vert) est **lisible** ; si besoin, ajouter une **légère bordure** ou fond dans le fichier source avant export.

---

*Aligner nom, symbole et visuels avec ce qui est déployé on-chain et avec ta communication officielle.*
