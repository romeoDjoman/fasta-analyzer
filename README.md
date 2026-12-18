# FASTA Analyzer

Projet personnel conçu et développé par **Roméo DJOMAN** pour explorer des fichiers FASTA contenant des séquences d’ADN. Il lit des fichiers multi-séquences, vérifie l’alphabet nucléotidique utilisé et produit des statistiques simples pour faciliter une première vérification du contenu.

Ce dépôt fait partie de mon portfolio bioinformatique. Il illustre une approche de code lisible et modulaire appliquée à un format courant en bioinformatique.

## Ce que fait l’outil

- lit des séquences FASTA, y compris lorsque les séquences sont écrites sur plusieurs lignes ;
- normalise les séquences en majuscules ;
- signale les caractères situés hors de l’alphabet `ATCGN` ;
- calcule, pour chaque séquence, sa longueur et son pourcentage GC ;
- affiche des statistiques globales : nombre de séquences, longueurs minimale, maximale et moyenne, GC% moyen.

## Utilisation

```bash
git clone https://github.com/romeoDjoman/fasta-analyzer.git
cd fasta-analyzer
python fasta_analyzer.py sequences.fasta
```

Aucune dépendance externe n’est nécessaire : le script utilise la bibliothèque standard de Python.

## Fichiers à consulter

- [`fasta_analyzer.py`](./fasta_analyzer.py) : lecture du FASTA, validation, calculs et génération du rapport ;
- [`sequences.fasta`](./sequences.fasta) : jeu de données d’exemple.

## Compétences illustrées

- manipulation de fichiers texte et de données de séquences en Python ;
- découpage d’un traitement en fonctions testables ;
- gestion d’erreurs et messages de ligne de commande ;
- production d’un rapport de terminal lisible.

## Limites actuelles

L’outil est conçu pour des séquences d’ADN utilisant l’alphabet `ATCGN`. Il ne réalise ni annotation biologique, ni alignement, ni contrôle qualité de données de séquençage. La présence d’un caractère hors alphabet signale un format inattendu, mais ne permet pas d’identifier une contamination biologique.

## Technologies

Python · FASTA · ligne de commande

## Auteur

[Roméo DJOMAN](https://github.com/romeoDjoman) · [LinkedIn](https://www.linkedin.com/in/romeodjoman)
