# RNA codon to amino acid (one-letter code)
CODON_MAP = {
    'UUU': 'F', 'UUC': 'F', 'UUA': 'L', 'UUG': 'L',
    'UCU': 'S', 'UCC': 'S', 'UCA': 'S', 'UCG': 'S',
    'UAU': 'Y', 'UAC': 'Y', 'UAA': 'STOP', 'UAG': 'STOP',
    'UGU': 'C', 'UGC': 'C', 'UGA': 'STOP', 'UGG': 'W',
    'CUU': 'L', 'CUC': 'L', 'CUA': 'L', 'CUG': 'L',
    'CCU': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P',
    'CAU': 'H', 'CAC': 'H', 'CAA': 'Q', 'CAG': 'Q',
    'CGU': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R',
    'AUU': 'I', 'AUC': 'I', 'AUA': 'I', 'AUG': 'M',
    'ACU': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T',
    'AAU': 'N', 'AAC': 'N', 'AAA': 'K', 'AAG': 'K',
    'AGU': 'S', 'AGC': 'S', 'AGA': 'R', 'AGG': 'R',
    'GUU': 'V', 'GUC': 'V', 'GUA': 'V', 'GUG': 'V',
    'GCU': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',
    'GAU': 'D', 'GAC': 'D', 'GAA': 'E', 'GAG': 'E',
    'GGU': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G',
}


def orf_finder_and_translator(dna_strands, CODON_MAP):
    result = list()

    for strand, sequence in dna_strands.items():
        # Convert DNA to RNA
        rna = sequence.replace('T', 'U')

        # Reading 3 frames
        for index_of_frames in range(3):
            # Check codons
            i = index_of_frames
            while i <= len(rna) - 3:
                codon = rna[i:i + 3]

                # Finding start codon
                if codon != 'AUG':
                    i += 3
                    continue
                start_pos = i

                # Finding stop codon and then translate codons before stop
                protein_sequence = ''
                for j in range(i, len(rna) - 2, 3):
                    codon = rna[j:j + 3]
                    
                    if codon in {'UAA', 'UAG', 'UGA'}:
                        i = j + 3
                        break
                    protein_sequence += CODON_MAP[codon]
                else:
                    break

                # Add sequence, strand and start position to result list
                result.append({'sequence': protein_sequence, 'strand': strand, 'start_pos': start_pos})

    return result
