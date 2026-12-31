def generate_strands(sequence):
    """
    Generate the forward and reverse complement DNA strands
    
    """
    if not isinstance(sequence, str):
        raise TypeError("DNA sequence must be a string")
    
    if not sequence:
        raise ValueError("DNA sequence cannot be empty")
    

    if any(base not in "ATCG" for base in sequence):
       raise ValueError("DNA sequence contains invalid characters")
   
   
    complement_map = {
            "A": "T",
            "T": "A",
            "C": "G",
            "G": "C"
        }
    complement_bases = []


    for base in sequence:
        complement_bases.append(complement_map[base])
        
    complement = "".join(complement_bases)
        
    reverse_complement = complement[::-1]

    return {
        "forward": sequence,
        "reverse_complement": reverse_complement
    }
