# 🧬 Analyseur de Fichiers FASTA

> Outil Python professionnel pour l'analyse de séquences biologiques

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## Description

Script bioinformatique professionnel permettant l'analyse automatisée de fichiers FASTA. Conçu pour les environnements R&D et les pipelines d'analyse génomique.

## Fonctionnalités

- ✅ **Parsing FASTA** : Lecture et structuration de fichiers multi-séquences
- ✅ **Validation** : Détection de caractères non nucléotidiques (ATCGN)
- ✅ **Statistiques biologiques** : Calcul automatique de :
  - Longueur des séquences
  - Pourcentage GC (contenu en Guanine/Cytosine)
  - Statistiques globales (min, max, moyenne)
- ✅ **Gestion d'erreurs** : Robustesse face aux fichiers corrompus
- ✅ **Rapports formatés** : Sortie lisible pour analyses

## Installation

```bash
# Cloner le dépôt
git clone https://github.com/romeoDjoman/fasta-analyzer.git
cd fasta-analyzer

# Aucune dépendance externe requise (Python standard library uniquement)
```

## Utilisation

### Commande de base

```bash
python fasta_analyzer.py sequences.fasta
```

### Exemple de sortie

```
==================================================
       ANALYSEUR DE FICHIERS FASTA
==================================================

📂 Fichier analysé : sequences.fasta

Nombre de séquences analysées : 4

==================================================
Séquence : seq1_human_BRCA1
==================================================
Longueur : 90 bp
GC%      : 52.22%
Statut   : ✅ Valide

==================================================
Séquence : seq3_invalid
==================================================
Longueur : 11 bp
GC%      : 36.36%
Statut   : ❌ Invalide
Caractères non autorisés : X, Y, Z

==================================================
STATISTIQUES GLOBALES
==================================================
Longueur totale  : 149 bp
Longueur moyenne : 37.25 bp
GC% moyen        : 56.78%
Séquences valides: 3/4

✅ Analyse terminée avec succès !
```

## Cas d'usage

### En environnement R&D

- Contrôle qualité de séquences avant alignement
- Détection de contaminations (caractères invalides)
- Calcul rapide de métriques biologiques

### En pipeline bioinformatique

```bash
# Intégration dans un workflow
python fasta_analyzer.py raw_sequences.fasta > quality_report.txt
```

## Détails techniques

### Architecture

```
fasta_analyzer.py
├── parse_fasta()        → Lecture et parsing
├── validate_sequence()  → Validation ATCGN
├── calculate_stats()    → Calcul des métriques
└── print_report()       → Génération du rapport
```

### Format d'entrée attendu

```fasta
>header_sequence_1
ATCGATCGATCG
>header_sequence_2
GCTAGCTAGCTA
GCTAGCTAGCTA
```

### Gestion des cas limites

- ✅ Séquences multi-lignes
- ✅ Lignes vides ignorées
- ✅ Conversion majuscules automatique
- ✅ Headers avec métadonnées

## Tests

### Fichier de test fourni

```bash
python fasta_analyzer.py sequences.fasta
```

### Créer vos propres tests

```python
# Validation unitaire
from fasta_analyzer import validate_sequence

valide, invalides = validate_sequence("ATCGXYZ")
print(valide)     # False
print(invalides)  # ['X', 'Y', 'Z']
```

## Compétences démontrées

**Python avancé** :
- Gestion de fichiers et I/O
- Structures de données (dict, set, tuple)
- Gestion d'exceptions
- Docstrings et documentation

**Bioinformatique** :
- Formats standards (FASTA)
- Métriques biologiques (GC%)
- Validation de séquences
- Parsing de données génomiques

**Ingénierie logicielle** :
- Code modulaire et réutilisable
- Conventions professionnelles
- Gestion d'erreurs robuste
- Interface CLI

## Améliorations futures

- [ ] Export des résultats en CSV/JSON
- [ ] Détection de séquences répétées
- [ ] Calcul de la complexité des séquences
- [ ] Support FASTQ (avec scores qualité)
- [ ] Parallélisation pour gros fichiers


## 🙏 Remerciements

Projet développé dans le cadre de mon apprentissage en bioinformatique appliquée.

