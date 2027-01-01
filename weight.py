from attachments.weight import AMINO_ACID_WEIGHTS


WATER_WEIGHT = 18.015

def calculate_protein_weight(sequence):
    total_weight = 0.0

    for amino_acid in sequence:
        total_weight += AMINO_ACID_WEIGHTS[amino_acid]

    bonds = max(0, len(sequence) - 1)
    water_weight = bonds * WATER_WEIGHT

    return round(total_weight - water_weight, 3)
