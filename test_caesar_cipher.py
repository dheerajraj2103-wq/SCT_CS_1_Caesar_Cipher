"""
=============================================================================
Unit Tests — Caesar Cipher Encryption & Decryption Tool
=============================================================================
Run with:  python -m pytest test_caesar_cipher.py -v
           python test_caesar_cipher.py          (built-in runner)
=============================================================================
"""

import unittest
from caesar_cipher import caesar_encrypt, caesar_decrypt, brute_force_decrypt


class TestCaesarEncrypt(unittest.TestCase):
    """Test suite for the caesar_encrypt() function."""

    def test_basic_lowercase(self):
        """Lowercase letters shift correctly."""
        self.assertEqual(caesar_encrypt("abc", 1), "bcd")

    def test_basic_uppercase(self):
        """Uppercase letters shift correctly."""
        self.assertEqual(caesar_encrypt("ABC", 1), "BCD")

    def test_wrap_around_lowercase(self):
        """Lowercase letters wrap correctly at 'z'."""
        self.assertEqual(caesar_encrypt("xyz", 3), "abc")

    def test_wrap_around_uppercase(self):
        """Uppercase letters wrap correctly at 'Z'."""
        self.assertEqual(caesar_encrypt("XYZ", 3), "ABC")

    def test_classic_example(self):
        """Classic Caesar Cipher example: shift 3."""
        self.assertEqual(caesar_encrypt("Hello, World!", 3), "Khoor, Zruog!")

    def test_preserves_spaces(self):
        """Spaces are not altered."""
        result = caesar_encrypt("a b c", 1)
        self.assertEqual(result, "b c d")

    def test_preserves_numbers(self):
        """Digits are not altered."""
        result = caesar_encrypt("abc123", 1)
        self.assertEqual(result, "bcd123")

    def test_preserves_special_characters(self):
        """Special characters are not altered."""
        result = caesar_encrypt("Hello! How are you?", 5)
        self.assertIn("!", result)
        self.assertIn("?", result)

    def test_full_alphabet_shift_13(self):
        """ROT-13 (shift 13): double application restores original."""
        original = "Hello World"
        rot13_once  = caesar_encrypt(original, 13)
        rot13_twice = caesar_encrypt(rot13_once, 13)
        self.assertEqual(rot13_twice, original)

    def test_mixed_case_preserved(self):
        """Each character's case is preserved after encryption."""
        result = caesar_encrypt("AbCdEf", 2)
        self.assertEqual(result, "CdEfGh")

    def test_single_character(self):
        """Single-character input is handled correctly."""
        self.assertEqual(caesar_encrypt("A", 1), "B")
        self.assertEqual(caesar_encrypt("z", 1), "a")

    def test_shift_25(self):
        """Maximum shift value (25) works correctly."""
        self.assertEqual(caesar_encrypt("B", 25), "A")

    def test_only_special_characters(self):
        """Input with no letters is returned unchanged."""
        special = "!@#$%^&*()_+ 123"
        self.assertEqual(caesar_encrypt(special, 5), special)


class TestCaesarDecrypt(unittest.TestCase):
    """Test suite for the caesar_decrypt() function."""

    def test_decrypt_reverses_encrypt(self):
        """Decrypting an encrypted string returns the original."""
        original = "Hello, World!"
        for shift in [1, 3, 13, 25]:
            encrypted = caesar_encrypt(original, shift)
            decrypted = caesar_decrypt(encrypted, shift)
            self.assertEqual(decrypted, original)

    def test_classic_example(self):
        """Classic example: decrypt shift-3 ciphertext."""
        self.assertEqual(caesar_decrypt("Khoor, Zruog!", 3), "Hello, World!")

    def test_preserves_spaces(self):
        """Spaces remain intact after decryption."""
        encrypted = caesar_encrypt("cyber security", 7)
        decrypted = caesar_decrypt(encrypted, 7)
        self.assertEqual(decrypted, "cyber security")

    def test_preserves_numbers_and_symbols(self):
        """Numbers and symbols survive the round-trip."""
        original  = "Task01: Internship #2026!"
        encrypted = caesar_encrypt(original, 10)
        decrypted = caesar_decrypt(encrypted, 10)
        self.assertEqual(decrypted, original)

    def test_all_shifts_round_trip(self):
        """Full round-trip (encrypt → decrypt) works for every valid shift."""
        original = "The quick brown fox jumps over the lazy dog."
        for shift in range(1, 26):
            encrypted = caesar_encrypt(original, shift)
            decrypted = caesar_decrypt(encrypted, shift)
            self.assertEqual(decrypted, original, f"Failed for shift={shift}")


class TestBruteForce(unittest.TestCase):
    """Test suite for the brute_force_decrypt() function."""

    def test_returns_25_results(self):
        """Brute-force returns exactly 25 (shift, text) pairs."""
        results = brute_force_decrypt("Khoor")
        self.assertEqual(len(results), 25)

    def test_shifts_are_1_to_25(self):
        """Brute-force covers shifts 1 through 25 inclusive."""
        results = brute_force_decrypt("Test")
        shifts  = [r[0] for r in results]
        self.assertEqual(shifts, list(range(1, 26)))

    def test_correct_shift_in_results(self):
        """The original plaintext appears in the brute-force output."""
        original  = "Hello"
        shift     = 7
        encrypted = caesar_encrypt(original, shift)
        results   = brute_force_decrypt(encrypted)

        # The entry whose shift == 7 should recover the original
        found = [text for s, text in results if s == shift]
        self.assertEqual(found[0], original)

    def test_results_are_tuples(self):
        """Each result item is a (int, str) tuple."""
        results = brute_force_decrypt("Abc")
        for item in results:
            self.assertIsInstance(item, tuple)
            self.assertEqual(len(item), 2)
            self.assertIsInstance(item[0], int)
            self.assertIsInstance(item[1], str)


# ─────────────────────────────────────────────────────────────────────────────
# BUILT-IN TEST RUNNER
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 68)
    print("  Caesar Cipher — Unit Test Suite")
    print("=" * 68)
    unittest.main(verbosity=2)
