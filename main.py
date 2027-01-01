import sys

from modules.parse_validate import parse_fasta
from modules.strands import generate_strands
from modules.orf_finder import orf_finder_and_translator
from modules.weight import analyze_proteins
from modules.m_filter import filter_and_annotate
from modules.report import show_report
from attachments.codon_map import CODON_MAP


def run_pipeline(fasta):
    record = parse_fasta(fasta)

    if record is None:
        return "Invalid FASTA input."

    sequence = record["sequence"]

    strands = generate_strands(sequence)

    orfs = orf_finder_and_translator(strands, CODON_MAP)

    proteins = analyze_proteins(orfs)

    filtered_proteins = filter_and_annotate(proteins)

    return show_report(filtered_proteins)


def main():
    fasta = sys.stdin.read()
    report = run_pipeline(fasta)
    print(report)


if __name__ == "__main__":
    main()