
def parse_fasta(fasta_text):
    """
    Parse and validate a single FASTA record

    Args:
        fasta_text (str): Raw FASTA input

    Returns:
        dict: A dictionary containing the ID and cleaned DNA sequence
    """

    if not isinstance(fasta_text, str):
        raise TypeError("FASTA input must be a string")
    

    if not fasta_text.strip():
        raise ValueError("FASTA input cannot be empty")
    

    lines = fasta_text.strip().splitlines()
    

    if not lines[0].startswith(">"):
        raise ValueError("Invalid FASTA input")


    if any(line.startswith(">") for line in lines[1:]):
        raise ValueError("Only one FASTA record is allowed")


    sequence_id = lines[0][1:].strip()


    if not sequence_id:
        raise ValueError("FASTA ID cannot be empty")


    raw_sequence = "".join(lines[1:])
    raw_sequence = "".join(raw_sequence.split()).upper()


    sequence = "".join(base for base in raw_sequence if base in "ATCG")


    if not sequence:
        raise ValueError("DNA sequence cannot be empty")

    return {
        "id": sequence_id,
        "sequence": sequence
    }
