def calculate_gc_content(sequence):
    """Calculate GC percentage of a DNA sequence."""

    if not sequence:
        return 0.0

    gc_count = sequence.count("G") + sequence.count("C")

    return (gc_count / len(sequence)) * 100


def filter_sequence(sequence, min_length=3, min_gc=0, max_gc=100):
    """Filter DNA sequence based on length and GC content."""

    if len(sequence) < min_length:
        return False

    gc_content = calculate_gc_content(sequence)

    if not min_gc <= gc_content <= max_gc:
        return False

    return True


def filter_sequences(sequences, min_length=3):
    """Return valid sequences that pass filtering."""

    filtered = []

    for sequence in sequences:
        if filter_sequence(sequence, min_length):
            filtered.append(sequence)

    return filtered