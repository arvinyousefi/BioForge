from parse_validate import parse_fasta
from strands import generate_strands
from orf_finder import orf_finder_and_translator
from weight import analyze_proteins
from m_filter import filter_and_annotate
from report import show_report
import sys

if __name__=="__main__":
    fasta= sys.stdin.read()
    records=parse_fasta(fasta)
    all_proteins=[]
    for record in records:
        sequence=record["sequence"]
        strands=generate_strands(sequence)
        forward=strands["forward"]
        reverse_complement=strands["reverse_complement"]
        orfs= orf_finder_and_translator(forward,reverse_complement)
        proteins=analyze_proteins(orfs)
        all_proteins.extend(proteins)
    filtered_proteins=filter_and_annotate(all_proteins)
    show_report(filtered_proteins)