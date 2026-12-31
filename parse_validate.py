
def parse_fasta(fasta_text):
    """
    Parse and validate multiple FASTA records.

    Args:
        fasta_text (str): Raw FASTA input

    Returns:
        list: A list of dictionaries containing IDs and cleaned DNA sequences
    """

    if not isinstance(fasta_text, str):
        raise TypeError("FASTA input must be a string")


    if not fasta_text.strip():
        raise ValueError("FASTA input cannot be empty")

    lines = fasta_text.splitlines()

    records = []
    sequence_id = None
    raw_sequence = []


    for line in lines:


        line = line.strip()


        if not line:
            continue


        if line.startswith(">"):


            if sequence_id is not None:

                sequence = "".join(raw_sequence).upper()
                sequence = sequence.replace("N", "")

                if not sequence:
                    raise ValueError("DNA sequence cannot be empty")

                if any(base not in "ATCG" for base in sequence):
                    raise ValueError("Invalid DNA sequence")

                records.append({
                    "id": sequence_id,
                    "sequence": sequence
                })


            sequence_id = line[1:].strip()
            

            if not sequence_id:
                raise ValueError("FASTA ID cannot be empty")


            raw_sequence = []

        else:


            if sequence_id is None:
                raise ValueError("Invalid FASTA input: missing header")


            if ">" in line:
                raise ValueError("Invalid '>' inside DNA sequence")


            raw_sequence.append("".join(line.split()))


    if sequence_id is not None:

        sequence = "".join(raw_sequence).upper()
        sequence = sequence.replace("N", "")


        if not sequence:
            raise ValueError("DNA sequence cannot be empty")


        if any(base not in "ATCG" for base in sequence):
            raise ValueError("Invalid DNA sequence")


        records.append({
            "id": sequence_id,
            "sequence": sequence
        })


    if not records:
        raise ValueError("No valid FASTA records found")

    return records
