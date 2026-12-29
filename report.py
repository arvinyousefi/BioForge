def show_report(filtered_proteins):
    # Check if filtered proteins list is empty.
    if not filtered_proteins:
        return 'No valid proteins found.'

    # Sort filtered proteins by molecular weight
    for i in range(len(filtered_proteins) - 1):
        for j in range(i + 1, len(filtered_proteins)):
            if filtered_proteins[i]['mw'] < filtered_proteins[j]['mw']:
                filtered_proteins[i], filtered_proteins[j] = filtered_proteins[j], filtered_proteins[i]
