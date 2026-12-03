#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

"""Shannon entropy of byte streams, in bits per byte."""

import math
from collections import Counter
from typing import BinaryIO

BLOCK = 65536

# Upper bound (bits per byte) and the label for everything below it.
BANDS = (
    (2.0, "repetitive"),
    (6.0, "text-like"),
    (7.5, "binary"),
    (8.1, "compressed or encrypted"),
)


def count_bytes(stream: BinaryIO) -> Counter:
    """Count how often each byte value appears in a stream."""
    counts: Counter = Counter()
    for block in iter(lambda: stream.read(BLOCK), b""):
        counts.update(block)
    return counts


def shannon(counts: Counter) -> float:
    """Entropy in bits per byte: 0.0 (one value) up to 8.0 (uniform)."""
    total = sum(counts.values())
    if total == 0:
        return 0.0
    entropy = 0.0
    for count in counts.values():
        probability = count / total
        entropy -= probability * math.log2(probability)
    return entropy


def classify(bits: float) -> str:
    """A rough hint of what data with this entropy usually is."""
    for limit, label in BANDS:
        if bits < limit:
            return label
    return BANDS[-1][1]
