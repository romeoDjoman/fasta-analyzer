# FASTA Analyzer

J’ai développé ce projet dans le cadre de la constitution de mon portfolio bioinformatique. L’objectif est d’explorer un fichier FASTA d’ADN avec un script Python simple, lisible et réutilisable : lecture des séquences, vérification de l’alphabet, calcul de longueur et de contenu GC.

Le projet ne cherche pas à remplacer un logiciel d’analyse génomique. Il montre ma manière de structurer un traitement de données biologiques élémentaire, de contrôler les entrées et de restituer des résultats compréhensibles.

## Jeu d’essai et résultat visible

Le jeu d’essai contient quatre séquences, dont une comporte volontairement des caractères hors de l’alphabet `ATCGN`. Le rapport ci-dessous est généré à partir de [`sequences.fasta`](./sequences.fasta).

![Rapport généré par FASTA Analyzer](./assets/fasta-report.svg)

| Séquence | Longueur | GC% | Vérification |
| --- | ---: | ---: | --- |
| `seq1_human_BRCA1` | 90 bp | 47,78 % | alphabet `ATCGN` |
| `seq2_bacteria` | 30 bp | 53,33 % | alphabet `ATCGN` |
| `seq3_invalid` | 11 bp | 36,36 % | caractères `X, Y, Z` signalés |
| `seq4_high_gc` | 18 bp | 100,00 % | alphabet `ATCGN` |

## Utilisation

Prérequis : Python 3. Aucune dépendance externe n’est requise.

```bash
git clone https://github.com/romeoDjoman/fasta-analyzer.git
cd fasta-analyzer
python fasta_analyzer.py sequences.fasta
```

## Méthode employée

Le traitement suit quatre étapes :

1. lecture des en-têtes et séquences FASTA, y compris lorsque celles-ci occupent plusieurs lignes ;
2. normalisation des séquences en majuscules ;
3. vérification de l’alphabet `ATCGN` ;
4. calcul de statistiques par séquence et pour l’ensemble du fichier.

## Script d’analyse

<details open>
<summary><strong>Afficher le script Python utilisé</strong></summary>

```python
#!/usr/bin/env python3
"""Analyse de fichiers FASTA ADN : longueur, GC% et alphabet ATCGN."""

import sys


def parse_fasta(filepath):
    sequences = {}
    header = None
    sequence = []

    try:
        with open(filepath, encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                if line.startswith(">"):
                    if header is not None:
                        sequences[header] = "".join(sequence)
                    header = line[1:]
                    sequence = []
                else:
                    sequence.append(line)
    except FileNotFoundError:
        print(f"Fichier introuvable : {filepath}", file=sys.stderr)
        return {}

    if header is not None:
        sequences[header] = "".join(sequence)

    return sequences


def validate_sequence(sequence):
    invalid = sorted(set(sequence.upper()) - set("ATCGN"))
    return not invalid, invalid


def calculate_stats(sequences):
    stats = {}

    for header, sequence in sequences.items():
        length = len(sequence)
        gc_percent = 0 if length == 0 else round(
            100 * (sequence.upper().count("G") + sequence.upper().count("C")) / length,
            2,
        )
        valid, invalid = validate_sequence(sequence)
        stats[header] = {
            "length": length,
            "gc_percent": gc_percent,
            "valid": valid,
            "invalid": invalid,
        }

    return stats
```

[Voir le script complet dans le dépôt](./fasta_analyzer.py)

</details>

## Ce que ce projet illustre

- manipulation de fichiers texte et de données de séquences en Python ;
- découpage d’un traitement en fonctions testables ;
- contrôle d’un format d’entrée et gestion d’erreurs ;
- production d’un rapport de terminal lisible.

## Limites actuelles

L’outil est conçu pour des séquences d’ADN utilisant l’alphabet `ATCGN`. Il ne réalise ni annotation biologique, ni alignement, ni contrôle qualité de données de séquençage. Un caractère hors alphabet signale un format inattendu, sans permettre d’identifier une contamination biologique.

## Technologies

Python · FASTA · ligne de commande

## Auteur

[Roméo DJOMAN](https://github.com/romeoDjoman) · [LinkedIn](https://www.linkedin.com/in/romeodjoman)
