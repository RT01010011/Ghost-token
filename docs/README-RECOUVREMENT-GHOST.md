# GHOST sur Base — ce qu’il reste à récupérer (guide détaillé)

Ce document décrit **où** se trouvent encore des GHOST **sur contrat**, **combien** (ordre de grandeur et lecture chaîne), **quand** et **comment** les récupérer, et **qui** peut signer les transactions.

> **Source de vérité on-chain** : les montants exacts évoluent (vesting linéaire, temps qui passe).  
> Commande recommandée pour un instantané à jour :  
> `npm run ghost:recovery:status`  
> (script : `scripts/onchain-ghost-recovery-status.cjs`, lecture seule, RPC Base).

Les adresses **mainnet Base (8453)** ci-dessous correspondent au fichier **`deployed-addresses-ghost-ecosystem.json`** de ton déploiement ; si tu redéploies, mets ce JSON à jour.

---

## Table des matières

1. [Synthèse ultra-rapide](#1-synthèse-ultra-rapide)  
2. [Montants encore sur contrat (~18 M GHOST)](#2-montants-encore-sur-contrat-18-m-ghost)  
3. [Contrats et adresses (référence)](#3-contrats-et-adresses-référence)  
4. [GhostTimelock récompenses — tout en une fois](#4-ghosttimelock-récompenses--tout-en-une-fois)  
5. [GhostVesting équipe — cliff puis linéaire](#5-ghostvesting-équipe--cliff-puis-linéaire)  
6. [GhostVesting trésorerie — linéaire sans cliff](#6-ghostvesting-trésorerie--linéaire-sans-cliff)  
7. [Prévente GhostPresale](#7-prévente-ghostpresale)  
8. [Ce qui n’est plus “à récupérer” depuis un contrat](#8-ce-qui-nest-plus-à-récupérer-depuis-un-contrat)  
9. [Formules et débits théoriques](#9-formules-et-débits-théoriques)  
10. [Scripts npm / commandes](#10-scripts-npm--commandes)  
11. [Fréquence recommandée](#11-fréquence-recommandée)  
12. [Chronologie (schéma)](#12-chronologie-schéma)

---

## 1. Synthèse ultra-rapide

| Mécanisme | Contrat | Montant nominal (tokenomics) | Qui récupère | Type |
|-----------|---------|------------------------------|--------------|------|
| **Récompenses** | `GhostTimelockRewards` | **6 600 000 GHOST** | Wallet **récompenses** | **Timelock** : 0 jusqu’à une date, puis **tout** en un `release()` |
| **Équipe** | `GhostVestingTeam` | **5 610 000 GHOST** | Wallet **équipe** (bénéficiaire vesting) | **Vesting** : 0 pendant le **cliff**, puis **libération continue** (linéaire) |
| **Trésorerie** | `GhostVestingTreasury` | **5 940 000 GHOST** | Wallet **trésorerie** (bénéficiaire vesting) | **Vesting** : **libération continue** dès le `start` (pas de cliff côté script déploiement) |

Les **vestings ne se “vident” pas d’un coup** : tant que la durée totale n’est pas finie, une partie des jetons reste **sur le contrat** mais **pas encore “vestée”** (donc pas `releasable`). Seul le **timelock récompenses** se comporte comme un **gros bloc** à une date.

---

## 2. Montants encore sur contrat (~18 M GHOST)

Repère utilisé pour une **dernière vérification interne** : tout ce qui **n’est pas encore** sur les wallets d’exploitation, mais **encore sur les contrats** (vestings + timelock).

Les chiffres ci-dessous sont des **ordres de grandeur** ; le vesting **trésorerie** **baisse** à chaque `release()` réussi. **Valeur à jour** : `npm run ghost:recovery:status` ou solde `GHOST` sur Basescan pour chaque contrat.

### 2.1 Les ~18,08 M GHOST au total (trois contrats)

| Contrat | Tranche | GHOST (ordre de grandeur) | Rôle |
|---------|---------|---------------------------|------|
| `GhostVestingTeam` | Équipe | **≈ 5 610 000** | Tranche nominale **entière** encore sur le contrat tant que le calendrier n’est pas terminé (0 `releasable` avant fin de cliff) |
| `GhostVestingTreasury` | Trésorerie | **≈ 5,7–5,9 M** (variable) | Nominal tokenomics **5 940 000** ; le solde **sur contrat** diminue à mesure des `release()` vers le wallet trésorerie |
| `GhostTimelockRewards` | Récompenses | **6 600 000** | **Hors** équipe / trésorerie : une seule date de déblocage puis `release()` |
| **Total** | | **≈ 18,0–18,1 M** | Somme indicative des trois soldes sur contrat (ex. ~18,08 M lors d’un contrôle) |

### 2.2 Trésorerie + équipe seulement (les deux vestings)

Ce sont **uniquement** `GhostVestingTreasury` et `GhostVestingTeam` :

- **Nominaux tokenomics à faire transiter par ces vestings** : **5 940 000** (trésorerie) **+ 5 610 000** (équipe) = **11 550 000 GHOST** sur la durée du calendrier.
- **Encore sur les deux contrats vesting à un instant donné** : souvent **~11,2–11,5 M GHOST** (ex. **~11,48 M**) **avant** la fin des courbes — en **baisse** côté trésorerie après chaque `release()`.

### 2.3 À ne pas confondre

- Les **~18 M** = vesting équipe **+** vesting trésorerie **+** timelock récompenses (**6,6 M**).  
- Le **6,6 M** du timelock **ne compte pas** comme « trésorerie entreprise » ni « équipe » : il est destiné au **wallet récompenses** après `releaseTime`.

---

## 3. Contrats et adresses (référence)

| Élément | Adresse (exemple déploiement Base) |
|---------|-----------------------------------|
| **GhostToken** | `0x06e30818b8cCAd79d85e24876cdA525b4F41abbe` |
| **GhostVesting équipe** | `0xf6EA7ac51AbF563883Ba64B1E998b5e53d8CE861` |
| **GhostVesting trésorerie** | `0x11311f1Bc273387476eD5FE67823F64b4a6790aE` |
| **GhostTimelock récompenses** | `0xDA34b145684fdF5d1FE57FE7250bd21310180D4B` |
| **GhostPresale** | `0x9E5B75E5bf82aD2ed250E473A394B557688C6522` |

**Bénéficiaires (wallets qui reçoivent les transferts)** — voir `walletsUsed` dans le JSON :

- **Trésorerie (vesting)** : `0xaB37b96A7653bE7Cb8Fb5DaCDcDda0EfC42EbcA4`  
- **Équipe (vesting)** : `0xed7c344bAF2950Ba217CAb2279c400a830e6dD50`  
- **Récompenses (timelock)** : `0x425F84c4adC84ce62A459610BD87A051A96c3c56`  

Explorateur : [BaseScan](https://basescan.org/).

---

## 4. GhostTimelock récompenses — tout en une fois

### Rôle tokenomics

- **6 600 000 GHOST** (20 % du supply), tranche **récompenses**, verrouillés jusqu’à une date.

### Comportement du contrat (`GhostTimelock.sol`)

- **Avant** `releaseTime` : **aucun** `release()` possible (revert si trop tôt).
- **Après** `releaseTime` : le **bénéficiaire** seul peut appeler `release()` ; **tout** le solde GHOST du contrat part vers ce wallet en **une** transaction.

### Quand revenir ?

- Lire **`releaseTime()`** ou `status()` sur le contrat (secondes Unix).  
- Au déploiement, la durée de lock est pilotée par **`GHOST_REWARDS_LOCK_SECONDS`** (défaut dans le script : **31536000** s ≈ **365 jours** depuis le bloc de déploiement).  
- **À vérifier sur la chaîne** : la date exacte dépend du timestamp du bloc de déploiement.

### Combien de jetons ?

- **Jusqu’à la libération** : en principe **6 600 000 GHOST** sur le timelock (plus aucun autre dépôt prévu par la tokenomics).  
- **Solde réel** : `GhostToken.balanceOf(GhostTimelockRewards)`.

### Comment récupérer ?

1. Attendre `block.timestamp >= releaseTime`.  
2. Connecter le wallet **bénéficiaire récompenses** (celui qui correspond à la clé).  
3. Exécuter `release()` (Basescan → **Contract** → **Write**, ou script Hardhat).

Script projet : `npm run ghost:timelock:rewards:release:base` avec `GHOST_EXECUTE=1` et **`PRIVATE_KEY` = clé du bénéficiaire** (obligatoire — pas le déployeur si ce n’est pas le même wallet).

### Gas

- Le wallet **bénéficiaire** doit avoir un peu d’**ETH sur Base** pour payer le gas.

---

## 5. GhostVesting équipe — cliff puis linéaire

### Rôle tokenomics

- **5 610 000 GHOST** (17 %), vesting **équipe**.

### Paramètres figés dans `scripts/deploy-ghost-ecosystem.ts`

- **Cliff** : `VESTING_TEAM_CLIFF = 6 * 30 * 24 * 3600` secondes (**≈ 180 jours**, mois calendaires 30 j).  
- **Durée totale de vesting** : `VESTING_TEAM_DURATION = 3 * 365 * 24 * 3600` (**3 × 365 j** en secondes).

Dans `GhostVesting`, la variable publique **`cliff`** vaut **`start + cliffDuration`** (timestamp de **fin de cliff**).

### Comportement (`GhostVesting.sol`)

- **`timestamp < cliff`** : `vestedAmount` = **0** → **`releasable` = 0** : **rien à récupérer**.  
- **`timestamp ≥ cliff`** et **`timestamp < start + duration`** :  
  `vestedAmount = totalAmount * (timestamp - start) / duration`  
  (droite **linéaire** dans le temps, comptée depuis **`start`**, pas depuis la fin du cliff).  
- **`timestamp ≥ start + duration`** : `vestedAmount` = **`totalAmount`** (100 % vesté).

### Qui appelle `release()` ?

- **N’importe quelle adresse** peut appeler `release()` ; les jetons vont **toujours** au **`beneficiary`** du contrat (wallet équipe).

### Quand revenir ?

1. **Avant la fin du cliff** : inutile pour l’équipe (sauf vérification) — **0 GHOST** libérables.  
2. **Après le cliff** : dès que `releasable() > 0`, tu peux envoyer `release()`.  
3. **Ensuite** : la courbe continue ; de **nouveaux** montants deviennent `releasable` **en continu** (chaque seconde un peu plus). En pratique on revient **par intervalles** (quotidien / hebdo / mensuel) avec un script de **sweep** (voir §10–11).

### Combien reste-t-il “sur le contrat” ?

- **`GhostToken.balanceOf(GhostVestingTeam)`** = tout ce qui **n’a pas encore** été transféré au bénéficiaire (vesté ou non).  
- **`releasable()`** = partie **vestée mais pas encore** `release()`.  
- **`locked`** (via `status()`) = `totalAmount - released - releasable` (encore non vesté ou pas encore libéré selon la formule).

---

## 6. GhostVesting trésorerie — linéaire sans cliff

### Rôle tokenomics

- **5 940 000 GHOST** (18 %), vesting **trésorerie**.

### Paramètres dans `deploy-ghost-ecosystem.ts`

- **Cliff** : `VESTING_TREASURY_CLIFF = 0` → fin de cliff = **`start`**.  
- **Durée** : `VESTING_TREASURY_DURATION = 2 * 365 * 24 * 3600` (**2 × 365 j** en secondes).

### Comportement

- Dès **`timestamp ≥ start`** (et `< start + duration`), la partie vestée augmente **linéairement** jusqu’à **`totalAmount`**.

### Qui / comment ?

- Comme l’équipe : **`release()`** ; bénéficiaire = wallet **trésorerie** du JSON.

### Quand revenir ?

- **Souvent** au début (beaucoup de GHOST deviennent vestés chaque jour).  
- Tant que `releasable() > 0`, tu peux **enchaîner** les `release()` (script **sweep**).

---

## 7. Prévente GhostPresale

### État typique après finalisation + `recoverUnsoldTokens` + split

- **Solde GHOST sur `GhostPresale`** : **0** (tout a été retiré du contrat vers l’admin puis réparti selon ton flux).

### Cas particulier : acheteurs / tests

- Si une adresse avait une **allocation** (`tokenAllocation`) mais **n’a pas** fait `claim` / `claimGhost` **avant** le sweep admin, le contrat peut n’avoir **plus** les tokens : un `claim` peut **échouer** faute de solde.  
- S’il reste des micro-montants et du solde sur le contrat, chaque acheteur récupère **avec son propre wallet** via **`claim()`** ou **`claimGhost()`** (selon le mode d’achat), **après** `finalized == true`.

### Vérification

- `GhostToken.balanceOf(GhostPresale)` et `finalized()` sur le contrat.

---

## 8. Ce qui n’est plus “à récupérer” depuis un contrat

Ces jetons sont déjà sur des **wallets** (hors vesting / timelock / prévente), selon le déploiement :

- **Airdrop** (ex. **6 600 000** + éventuelle part issue du split de la prévente non vendue).  
- **Liquidité** (ex. **3 300 000** + part split).  
- **Parts déjà `release()`** des vestings (sur les wallets trésorerie / équipe).  

La répartition fixe initiale est dans **`docs/TOKENOMICS.md`**.

---

## 9. Formules et débits théoriques

### Vesting — `releasable`

\[
\texttt{releasable} = \texttt{vestedAmount}(\texttt{now}) - \texttt{released}
\]

avec `vestedAmount` défini dans `GhostVesting.sol` (voir §5–6).

### Débit moyen (ordre de grandeur, **après** que le vesting soit “actif”)

En notant \(T\) = `totalAmount` (en GHOST nominaux), \(D\) = `duration` en secondes :

\[
\text{débit moyen (GHOST/jour)} \approx T \times \frac{86400}{D}
\]

**Équipe** (\(T = 5\,610\,000\), \(D = 3 \times 365 \times 24 \times 3600\) d’après le script) :

- \(86400 / D \approx 1/1095\) par jour “calendaire” type année 365j → **~5 1xx GHOST/jour** une fois la partie concernée en train de vestir (après cliff, la courbe suit toujours `(now - start) / duration`).

**Trésorerie** (\(T = 5\,940\,000\), \(D = 2 \times 365 \times 24 \times 3600\)) :

- **~8 1xx GHOST/jour** en moyenne sur la période de 2 ans (linéaire).

> Ces chiffres sont des **moyennes** sur la durée totale ; le contrat travaille en **secondes** et en **wei**.

### Timelock

- **Pas** de débit progressif : **0** puis **100 %** du solde après la date.

---

## 9. Scripts npm / commandes

| Objectif | Commande |
|----------|----------|
| **État lecture seule** (vestings, timelock, prévente) | `npm run ghost:recovery:status` |
| **Un passage** `release()` équipe + trésorerie si `releasable > 0` | `GHOST_EXECUTE=1` + `npm run ghost:vesting:release:base` |
| **Balayage** : enchaîner les `release()` tant qu’il reste du `releasable` | `GHOST_EXECUTE=1` + `npm run ghost:vesting:sweep:base` |
| **Timelock récompenses** `release()` | `GHOST_EXECUTE=1` + `npm run ghost:timelock:rewards:release:base` (clé **bénéficiaire**) |

Variables d’environnement (voir `.env.example`) :

- **`PRIVATE_KEY`** : souvent le **déployeur** pour payer le gas des vestings (n’importe qui peut appeler `release()`).  
- **`GHOST_PRESALE_ADMIN_KEY`** : admin prévente (finalize, recover, split) — **pas** requise pour les vestings.  
- **`BASE_RPC_URL`** : recommandé si le RPC public est saturé (rate limit).

---

## 11. Fréquence recommandée

| Contrat | Quand revenir ? |
|---------|------------------|
| **Trésorerie (vesting)** | **Souvent** (ex. **1× / semaine** ou **1× / mois** minimum) + script **sweep** pour éviter la poussière. |
| **Équipe (vesting)** | **Rien** avant la **fin du cliff** ; ensuite même logique que la trésorerie (intervalle au choix). |
| **Timelock récompenses** | **Une fois**, **après** la date de unlock (vérifiable on-chain). |

---

## 12. Chronologie (schéma)

```mermaid
timeline
    title GHOST — déblocages (logique contrats)
    section Vesting trésorerie
        Dès start : Libération linéaire sur ~2 ans (365j×2)
    section Vesting équipe
        Fin cliff (~6×30j) : Rien avant
        Après cliff : Linéaire jusqu’à fin durée (~3×365j depuis start)
    section Timelock récompenses
        Date releaseTime : Tout le solde récupérable en un release()
```

*(Les dates exactes dépendent du `start` et du bloc de déploiement : utilise `npm run ghost:recovery:status` ou Basescan → **Read contract**.)*

---

## Rappels de sécurité

- Ne **partage** jamais tes clés ; `.env` ne doit pas être versionné.  
- Vérifie **l’adresse du contrat** et le **chainId 8453 (Base)** avant toute transaction.  
- Après une opération sensible, tu peux **archiver le hash de transaction** (Basescan) avec la date.

---

## Voir aussi

- [`TOKENOMICS.md`](./TOKENOMICS.md) — répartition fixe des 33M GHOST.  
- [`STRUCTURE-ET-DEPLOIEMENT.md`](./STRUCTURE-ET-DEPLOIEMENT.md) — déploiement et fichiers du dépôt.  
- Contrats : `contrat tokken/GhostVesting.sol`, `GhostTimelock.sol`, `GhostPresale.sol`.

---

*Document généré pour le dépôt Ghost Protocol / token ; alignez toute communication externe avec le bytecode déployé et les lectures on-chain.*
