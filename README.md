<!--
# BioForge

Project Objective:
The goal of this project is to develop a bioinformatics application using Python that takes a DNA sequence as input, identifies potential proteins, analyzes their properties, and generates a final report containing valid proteins.

Project Workflow:
The program consists of six main modules:
1. Parse & Validate: Reads a FASTA file, checks its format and validity, and cleans the DNA sequence.
2. Strands: Generates the original DNA strand and its reverse complement.
3. ORF Finder & Translator: Examines all six reading frames, identifies Open Reading Frames (ORFs), and translates them into protein sequences.
4. Weight Calculator: Calculates the length and molecular weight of each protein.
5. Filter & Annotator: Removes proteins with fewer than 4 amino acids or a molecular weight outside the range of 500 – 200000 Da, then assigns a unique ID to each accepted protein.
6. Report Generator: Sorts the accepted proteins and generates the final analysis report.


هدف پروژه:
هدف پروژه، طراحی یک برنامه بیوانفورماتیکی با پایتون است که یک توالی DNA را دریافت کند، پروتئین‌های احتمالی حاصل از آن را شناسایی و بررسی کند و در نهایت یک گزارش از پروتئین‌های معتبر تولید کند.

روش اجرای پروژه:
برنامه در ۶ مرحله اجرا می‌شود:
1. Parse & Validate: دریافت فایل FASTA، بررسی اعتبار و پاک‌سازی توالی DNA.
2. Strands: تولید رشته اصلی و رشته مکمل معکوس DNA.
3. ORF Finder: بررسی ۶ چارچوب خوانش، شناسایی ORFها و ترجمه آن‌ها به پروتئین.
4. Weight Calculator: محاسبه طول و وزن مولکولی پروتئین‌ها.
5. Filter & Annotator: حذف پروتئین‌های با طول کمتر از ۴ یا وزن خارج از محدوده ۵۰۰ تا ۲۰۰٬۰۰۰ دالتون و اختصاص شناسه اختصاصی.
6. Report Generator: مرتب‌سازی پروتئین‌های پذیرفته‌شده و تولید گزارش نهایی.


Sample Input (FASTA Format):

>demo
AGCT NNN ATGAAA GCATTTGGGTAG GTC


Processed Output:

{
    'sequence': 'MKAFG',
    'length': 5,
    'mw': 552.69,
    'protein_id': 'BFG_001'
}


Sample Final Report:

======= BioForge Analysis Report =======
ID | Length | MW (kDa) | Strand
BFG_001 | 5 | 0.55 | forward
-->
