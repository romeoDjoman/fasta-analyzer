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


def print_report(sequences, stats):
    print(f"Nombre de séquences : {len(sequences)}\n")

    for header, sequence in sequences.items():
        stat = stats[header]
        print(header)
        print(f"  Longueur : {stat['length']} bp")
        print(f"  GC%      : {stat['gc_percent']:.2f}%")
        if stat["valid"]:
            print("  Alphabet : ATCGN")
        else:
            print(f"  Caractères hors ATCGN : {', '.join(stat['invalid'])}")
        print()


def print_global_stats(stats):
    lengths = [stat["length"] for stat in stats.values()]
    gc_values = [stat["gc_percent"] for stat in stats.values()]
    valid_count = sum(stat["valid"] for stat in stats.values())

    print("Statistiques globales")
    print(f"  Longueur totale : {sum(lengths)} bp")
    print(f"  Longueur moyenne : {sum(lengths) / len(lengths):.2f} bp")
    print(f"  Longueur min/max : {min(lengths)} / {max(lengths)} bp")
    print(f"  GC% moyen : {sum(gc_values) / len(gc_values):.2f}%")
    print(f"  Séquences avec alphabet ATCGN : {valid_count}/{len(stats)}")


def main():
    filepath = sys.argv[1] if len(sys.argv) > 1 else "sequences.fasta"
    sequences = parse_fasta(filepath)

    if not sequences:
        print("Aucune séquence analysable.", file=sys.stderr)
        return 1

    stats = calculate_stats(sequences)
    print_report(sequences, stats)
    print_global_stats(stats)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
