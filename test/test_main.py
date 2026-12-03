#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import io
import os
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.shannon import classify, count_bytes, shannon


class TestEntropy(unittest.TestCase):

    def test_empty_input_is_zero(self):
        self.assertEqual(shannon(Counter()), 0.0)

    def test_single_value_is_zero(self):
        self.assertEqual(shannon(Counter(b"aaaaaaaa")), 0.0)

    def test_two_equal_values_is_one_bit(self):
        self.assertAlmostEqual(shannon(Counter(b"abababab")), 1.0)

    def test_four_equal_values_is_two_bits(self):
        self.assertAlmostEqual(shannon(Counter(b"abcd" * 10)), 2.0)

    def test_all_byte_values_is_eight_bits(self):
        self.assertAlmostEqual(shannon(Counter(bytes(range(256)))), 8.0)

    def test_random_data_is_near_eight(self):
        counts = count_bytes(io.BytesIO(os.urandom(100_000)))
        self.assertGreater(shannon(counts), 7.9)

    def test_count_bytes(self):
        counts = count_bytes(io.BytesIO(b"aab"))
        self.assertEqual(counts[ord("a")], 2)
        self.assertEqual(counts[ord("b")], 1)
        self.assertEqual(sum(counts.values()), 3)

    def test_classify_bands(self):
        self.assertEqual(classify(0.0), "repetitive")
        self.assertEqual(classify(4.5), "text-like")
        self.assertEqual(classify(6.8), "binary")
        self.assertEqual(classify(7.99), "compressed or encrypted")
        self.assertEqual(classify(8.0), "compressed or encrypted")


if __name__ == "__main__":
    unittest.main()
