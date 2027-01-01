def filter_and_annotate(list_of_proteins):
    accepted_proteins = [
        protein
        for protein in list_of_proteins
        if protein['length'] >= 4 and 500 <= protein['mw'] <= 200_000
    ]

    filtered_proteins = []
    for protein in accepted_proteins:
        protein_id = len(filtered_proteins) + 1
        protein['protein_id'] = f'BFG_{protein_id:03d}'
        filtered_proteins.append(protein)

    return filtered_proteins
