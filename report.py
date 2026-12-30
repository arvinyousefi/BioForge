def show_report(filtered_proteins):
    # Check if filtered proteins list is empty.
    if not filtered_proteins:
        return 'No valid proteins found.'

    # Sort filtered proteins by molecular weight
    filtered_proteins = sorted(filtered_proteins, key=lambda protein: protein['mw'], reverse=True)

    # Create report list
    report = []
    report.append("======= BioForge Analysis Report =======")
    report.append("ID | Length | MW (kDa) | Strand")
    for protein in filtered_proteins:
        protein_id = protein['protein_id']
        length = protein['length']
        mw = protein['mw'] / 1000
        strand = protein['strand']

        report.append(f'{protein_id} | {length} | {mw:.2f} | {strand}')

    return '\n'.join(report)
