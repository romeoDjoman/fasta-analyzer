# FASTA Analyzer

Outil Python d’exploration de fichiers FASTA contenant des séquences d’ADN. Il lit des fichiers multi-séquences, vérifie l’alphabet nucléotidique utilisé et produit des statistiques simples pour faciliter une première vérification du contenu.

Ce dépôt est un projet de portfolio : il illustre une approche de code lisible et modulaire appliquée à un format courant en bioinformatique.

## Ce que fait l’outil

- lit des séquences FASTA, y compris lorsque les séquences sont écrites sur plusieurs lignes ;
- normalise les séquences en majuscules ;
- signale les caractères situés hors de l’alphabet `ATCGN` ;
- calcule, pour chaque séquence, sa longueur et son pourcentage GC ;
- affiche des statistiques globales : nombre de séquences, longueurs minimale, maximale et moyenne, GC% moyen.

## Exemple d’utilisation

```bash
git clone https://github.com/romeoDjoman/fasta-analyzer.git
cd fasta-analyzer
python fasta_analyzer.py sequences.fasta
```

Aucune dépendance externe n’est nécessaire : le script utilise la bibliothèque standard de Python.

## Organisation

- [`fasta_analyzer.py`](./fasta_analyzer.py) : lecture du FASTA, validation, calculs et génération du rapport ;
- [`sequences.fasta`](./sequences.fasta) : jeu de données d’exemple.

## Ce que ce projet démontre

- manipulation de fichiers texte et de données de séquences en Python ;
- découpage du traitement en fonctions documentées ;
- gestion des entrées absentes ou vides ;
- production d’un rapport de terminal directement exploitable.

## Limites actuelles

L’outil est conçu pour des séquences d’ADN utilisant l’alphabet `ATCGN`. Il ne réalise ni annotation biologique, ni alignement, ni contrôle qualité de données de séquençage. La présence d’un caractère hors alphabet signale un format inattendu, mais ne permet pas d’identifier une contamination biologique.

## Pistes d’évolution

- export des résultats au format CSV ou JSON ;
- prise en charge d’autres codes IUPAC ;
- ajout de tests unitaires ;
- traitement de fichiers FASTQ dans un outil distinct.

## Technologies

Python · FASTA · ligne de commande
