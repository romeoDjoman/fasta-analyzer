#!/usr/bin/env python3
"""
Analyseur de fichiers FASTA
============================
Script professionnel d'analyse de séquences biologiques.

Fonctionnalités :
- Parsing de fichiers FASTA
- Validation des séquences (nucléotides ATCGN)
- Calcul de statistiques (longueur, GC%)
- Génération de rapports

Auteur : Romeo Djoman
Date : Novembre 2025
"""

import sys


def parse_fasta(filepath):
    """
    Parse un fichier FASTA et retourne un dictionnaire de séquences.

    Args:
        filepath (str): Chemin vers le fichier FASTA

    Returns:
        dict: {header: sequence}

    Raises:
        FileNotFoundError: Si le fichier n'existe pas
    """
    sequences = {}
    header_actuel = None
    sequence_actuelle = ""

    try:
        with open(filepath, "r") as fichier:
            for ligne in fichier:
                ligne = ligne.strip()

                # Ignorer les lignes vides
                if not ligne:
                    continue

                if ligne.startswith(">"):
                    # Sauvegarder la séquence précédente
                    if header_actuel is not None:
                        sequences[header_actuel] = sequence_actuelle

                    # Nouveau header
                    header_actuel = ligne[1:]
                    sequence_actuelle = ""
                else:
                    # Accumuler la séquence
                    sequence_actuelle += ligne

            # Sauvegarder la dernière séquence
            if header_actuel is not None:
                sequences[header_actuel] = sequence_actuelle

    except FileNotFoundError:
        print(f"❌ Erreur : Le fichier '{filepath}' n'existe pas.")
        return {}

    return sequences


def validate_sequence(sequence):
    """
    Vérifie qu'une séquence ne contient que des nucléotides valides (ATCGN).

    Args:
        sequence (str): Séquence ADN à valider

    Returns:
        tuple: (est_valide, liste_caractères_invalides)

    Exemples:
        >>> validate_sequence("ATCG")
        (True, [])
        >>> validate_sequence("ATCGXYZ")
        (False, ['X', 'Y', 'Z'])
    """
    nucleotides_valides = "ATCGN"
    caracteres_invalides = set()
    sequence = sequence.upper()  # Conversion en majuscules

    for char in sequence:
        if char not in nucleotides_valides:
            caracteres_invalides.add(char)

    if len(caracteres_invalides) == 0:
        return (True, [])
    else:
        return (False, sorted(list(caracteres_invalides)))


def calculate_stats(sequences):
    """
    Calcule des statistiques biologiques sur les séquences.

    Args:
        sequences (dict): {header: sequence}

    Returns:
        dict: Statistiques par séquence
    """
    stats = {}

    for header, sequence in sequences.items():
        # Longueur
        longueur = len(sequence)

        # Pourcentage GC
        gc_count = sequence.count('G') + sequence.count('C')
        gc_percent = (gc_count / longueur * 100) if longueur > 0 else 0

        # Validation
        valide, invalides = validate_sequence(sequence)

        stats[header] = {
            "longueur": longueur,
            "gc_percent": round(gc_percent, 2),
            "valide": valide,
            "invalides": invalides
        }

    return stats


def print_report(sequences, stats):
    """
    Affiche un rapport formaté des analyses.

    Args:
        sequences (dict): Dictionnaire des séquences
        stats (dict): Dictionnaire des statistiques
    """
    print(f"Nombre de séquences analysées : {len(sequences)}\n")

    for header in sequences:
        stat = stats[header]

        print(f"{'='*50}")
        print(f"Séquence : {header}")
        print(f"{'='*50}")
        print(f"Longueur : {stat['longueur']} bp")
        print(f"GC%      : {stat['gc_percent']:.2f}%")

        if stat['valide']:
            print("Statut   : ✅ Valide")
        else:
            invalides_str = ", ".join(stat['invalides'])
            print(f"Statut   : ❌ Invalide")
            print(f"Caractères non autorisés : {invalides_str}")

        print()


def calculate_global_stats(sequences, stats):
    """
    Calcule les statistiques globales sur toutes les séquences.

    Args:
        sequences (dict): Dictionnaire des séquences
        stats (dict): Dictionnaire des statistiques
    """
    if not sequences:
        return

    longueurs = [stat['longueur'] for stat in stats.values()]
    gc_percents = [stat['gc_percent'] for stat in stats.values()]
    nb_valides = sum(1 for stat in stats.values() if stat['valide'])

    print(f"{'='*50}")
    print("STATISTIQUES GLOBALES")
    print(f"{'='*50}")
    print(f"Longueur totale  : {sum(longueurs)} bp")
    print(f"Longueur moyenne : {sum(longueurs) / len(longueurs):.2f} bp")
    print(f"Longueur min     : {min(longueurs)} bp")
    print(f"Longueur max     : {max(longueurs)} bp")
    print(f"GC% moyen        : {sum(gc_percents) / len(gc_percents):.2f}%")
    print(f"Séquences valides: {nb_valides}/{len(sequences)}")
    print()


def main():
    """Point d'entrée principal du programme"""
    print("\n" + "="*50)
    print("       ANALYSEUR DE FICHIERS FASTA")
    print("="*50 + "\n")

    # Vérifier les arguments
    if len(sys.argv) < 2:
        filepath = "sequences.fasta"
        print(f"⚠️  Aucun fichier spécifié. Utilisation par défaut : {filepath}")
    else:
        filepath = sys.argv[1]

    print(f"📂 Fichier analysé : {filepath}\n")

    # 1. Parser le fichier
    sequences = parse_fasta(filepath)

    if not sequences:
        print("❌ Aucune séquence trouvée ou fichier invalide.")
        return

    # 2. Calculer les statistiques
    stats = calculate_stats(sequences)

    # 3. Afficher le rapport
    print_report(sequences, stats)

    # 4. Statistiques globales
    calculate_global_stats(sequences, stats)

    print("✅ Analyse terminée avec succès !")


if __name__ == "__main__":
    main()
