
def parse_fasta(fasta_text):
    """
    Parse and validate a single FASTA record.

    Args:
        fasta_text (str): Raw FASTA input

    Returns:
        dict: A dictionary containing the ID and cleaned DNA sequence
    """

    if not isinstance(fasta_text, str):
        raise TypeError("FASTA input must be a string")

    if not fasta_text.strip():
        return None

    lines = fasta_text.strip().splitlines()

    if not lines[0].strip().startswith(">"):
        return None

    sequence_id = lines[0].strip()[1:].strip()

    if not sequence_id:
        return None

    if any(line.strip().startswith(">") for line in lines[1:]):
        return None

    raw_sequence = "".join(lines[1:])
    raw_sequence = "".join(raw_sequence.split()).upper()

    sequence = raw_sequence.replace("N", "")

    if not sequence:
        return None

    if any(base not in "ATCG" for base in sequence):
        return None

    return {
        "id": sequence_id,
        "sequence": sequence
    }
