def filter_and_annotate(list_of_proteins):
    accepted_proteins = [
        protein
        for protein in list_of_proteins
        if protein['length'] >= 4 and 500 <= protein['mw'] <= 200_000
    ]
    return accepted_proteins
