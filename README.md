# TP5 — Système de Recherche d'Information (SRI)

## Structure du projet

```
TP5_MINI_PROJET/
├── indexation/
│   ├── extracteur.py     # Extraction texte PDF, TXT, HTML, DOCX
│   ├── preprocesseur.py  # Tokenisation, suppression stopwords
│   └── indexeur.py       # Calcul TF-IDF, index inversé
├── modeles/
│   └── modeles.py        # Tous les modèles de recherche
├── interface/
│   └── app.py            # Interface graphique Tkinter
├── collections/          # Vos documents (PDF, TXT, HTML, DOCX)
├── moteur.py             # Moteur de recherche
├── main.py               # Point d'entrée
└── README.md
```

## Installation des dépendances

```bash
pip install PyPDF2 python-docx nltk
```

## Lancement

```bash
# Copier vos documents dans collections/ OU
# Copier TP2-Indexation-main/pdfs-main ici

python main.py
```

## Modèles de recherche implémentés

| Catégorie        | Modèle            | Description                         |
|------------------|-------------------|-------------------------------------|
| Booléen classique| Booléen classique | ET strict (tous les termes présents)|
| Booléen étendu   | Booléen étendu    | p-norm avec p=2                     |
| Flou             | Lukasiewicz       | Produit/somme probabiliste          |
| Flou             | Kraft             | Min/Max (min-max flou)              |
| Vectoriel        | Cosinus           | Similarité cosinus TF-IDF           |
| Vectoriel        | Dice              | Coefficient de Dice                 |
| Vectoriel        | Jaccard           | Coefficient de Jaccard              |
| Vectoriel        | Overlap           | Taux de recouvrement                |
| Vectoriel        | Euclidienne       | Distance euclidienne inversée       |
| Vectoriel        | Produit scalaire  | Dot product normalisé               |

## Fonctionnalités

- Indexation multi-format : PDF, TXT, HTML, DOCX
- 10 modèles de recherche sélectionnables via boutons radio
- Résultats triés par score décroissant
- **Bonus : Surlignage des termes** dans les extraits de contenu
- Filtre par type de document (PDF / TXT / HTML / DOCX)
- Ouverture directe du document depuis l'interface
- Barre de pertinence visuelle pour chaque résultat

## Architecture

Le système suit une architecture modulaire en 3 couches :
1. **Indexation** : extraction → prétraitement → calcul TF-IDF
2. **Modèles** : calcul du score pour chaque (document, requête)
3. **Interface** : affichage interactif avec Tkinter
