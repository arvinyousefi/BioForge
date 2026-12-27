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
   
   