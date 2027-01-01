<<<<<<< HEAD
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
=======
"""
Module 4 sequence filtering.

Input contract:
    The function expects the output of Module 4: a list of dictionaries,
    for example:
        [
            {'sequence': 'MKAFG', 'length': 5, 'mw': 552.69},
            {'sequence': 'MFFF', 'length': 4, 'mw': 590.735},
        ]

Accepted dictionaries are copied unchanged, so every original field
(sequence, length, mw and any other identifier fields) is preserved.
"""

from __future__ import annotations

from typing import Any


def calculate_gc_content(sequence: Any) -> float:
    """Return the GC percentage (%) of a DNA sequence.

    Non-string and empty inputs return 0.0. Surrounding whitespace is
    ignored before counting and before calculating the length.
    """
    if not isinstance(sequence, str):
        return 0.0

    cleaned = sequence.strip().upper()
    if not cleaned:
        return 0.0

    gc_count = cleaned.count("G") + cleaned.count("C")
    return (gc_count / len(cleaned)) * 100


def filter_sequence(
    sequence: Any,
    min_length: int = 4,
    min_gc: float = 0,
    max_gc: float = 100,
) -> bool:
    """Return True only if a sequence passes the length and GC filters.

    The length check compares the length of the actual cleaned sequence
    with min_length. It does not trust a "length" field stored inside a
    dictionary, because that field could disagree with the sequence.
    """
    if not isinstance(sequence, str):
        return False

    cleaned = sequence.strip().upper()

    # Length check: short sequences are rejected immediately.
    if len(cleaned) < min_length:
        return False

    gc_content = calculate_gc_content(cleaned)
    return min_gc <= gc_content <= max_gc


def filter_sequences(
    sequences: Any,
    min_length: int = 4,
    min_gc: float = 0,
    max_gc: float = 100,
) -> list[dict[str, Any]]:
    """Filter a list of Module-4 dictionaries.

    Only dictionaries whose "sequence" value passes filter_sequence()
    are kept. Kept dictionaries are copied, preserving all their fields.

    Note: Module-4 input is peptide data, not DNA. With the default
    GC range (0 to 100), the GC filter is neutral for these inputs and
    the effective decision is based on the cleaned sequence length.
    """
    if not isinstance(sequences, list):
        raise TypeError(
            "Input must be a list of dictionaries, as produced by Module 4."
        )

    filtered: list[dict[str, Any]] = []

    for item in sequences:
        if not isinstance(item, dict):
            continue

        sequence = item.get("sequence")

        if filter_sequence(
            sequence,
            min_length=min_length,
            min_gc=min_gc,
            max_gc=max_gc,
        ):
            filtered.append(item.copy())

    return filtered


if __name__ == "__main__":
    # Exact input given in the project/review example.
    input_sequences = [
        {'sequence': 'MK', 'length': 2, 'mw': 277.385},
        {'sequence': 'MKAFG', 'length': 5, 'mw': 552.69},
        {'sequence': 'MFFF', 'length': 4, 'mw': 590.735},
    ]

    expected = [
        {'sequence': 'MKAFG', 'length': 5, 'mw': 552.69},
        {'sequence': 'MFFF', 'length': 4, 'mw': 590.735},
    ]

    result = filter_sequences(input_sequences)
    assert result == expected, result
    print(result)
>>>>>>> 909e4977a47671a81f59d9eba9c329a9baa66fe1
