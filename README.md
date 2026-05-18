# 🔨 Artisan Démo

> Générateur de sites vitrine pour artisans — 5 minutes du prospect au déploiement.

**[🌐 Page produit](https://atlasnexus.tech/artisan-demo/)** · **[📂 Portfolio](https://atlasnexus.tech/demos-web/)**

---

## ⚡ Usage

```bash
# Mode full auto — commit, push, card portfolio, article Dev.to
python3 genere-demo.py "E.D. Maçonnerie" \
  --secteur maconnerie \
  --ville "Estissac (10)" \
  --tel "06 00 00 00 00" \
  --email "contact@ed-maconnerie.fr" \
  --since "Depuis 2001" \
  --auto
```

**Ce que ça fait en une commande :**
1. Génère un `config.json` personnalisé basé sur le secteur
2. Copie le template PWA (Tailwind, responsive, installable)
3. Crée le dossier dans `atlasnexusops.github.io/{slug}/`
4. Insère la carte dans `/demos-web/`
5. Commit + push → en ligne sur atlasnexus.tech
6. Publie un article draft sur Dev.to

## 🎨 Secteurs supportés

| Secteur | Emoji | Couleurs |
|---------|-------|----------|
| `maconnerie` | 🧱 | Terre cuite |
| `peinture` | 🎨 | Orange chaud |
| `menuiserie` | 🪵 | Bois naturel |
| `metallerie` | 🔩 | Acier brut |
| `generique` | 🏠 | Bleu pro |

Chaque secteur embarque ses propres services types, arguments de vente, et palette de couleurs.

## 📦 Fichiers

| Fichier | Rôle |
|---------|------|
| `genere-demo.py` | Script principal — génère config.json + dossier + card + article |
| `publie-devto.py` | Publie un article sur Dev.to via l'API |

## 🔗 Dépendances

- Python 3
- Accès en écriture au repo `atlasnexusops.github.io`
- Clé API Dev.to (dans le script)

## 📋 Workflow complet

```
Prospect qualifié
      │
      ▼
python3 genere-demo.py "Nom" --secteur X --auto
      │
      ├──► /{slug}/ sur atlasnexus.tech
      ├──► Card sur /demos-web/
      └──► Draft Dev.to
      │
      ▼
Envoi email de prospection avec lien de la démo
      │
      ▼
Relance J+3 si pas de réponse
```

## 💰 Modèle économique

- **Forfait refonte : 50 €** par site
- **Maintenance : 10 €/mois** (hébergement, mises à jour, support)
- Objectif : volume — 10 clients = 500 € setup + 100 €/mois récurrent

---

*Projet AtlasNexus — Refonte web pour artisans.*
