"""
Unit tests for the Caesar Cipher implementation.
"""

import unittest
from src.cipher import CaesarCipher

class TestCaesarCipher(unittest.TestCase):
    def setUp(self):
        self.cipher = CaesarCipher()
    
    def test_encrypt_decrypt_english(self):
        """Test encryption and decryption with English alphabet."""
        text = "Hello, World!"
        shift = 3
        
        encrypted = self.cipher.encrypt(text, shift)
        decrypted = self.cipher.decrypt(encrypted, shift)
        
        self.assertEqual(decrypted, text)
    
    def test_preserve_case(self):
        """Test case preservation."""
        text = "Hello World"
        shift = 3
        
        encrypted = self.cipher.encrypt(text, shift, preserve_case=True)
        self.assertNotEqual(encrypted, encrypted.lower())
        
        encrypted_no_case = self.cipher.encrypt(text, shift, preserve_case=False)
        self.assertEqual(encrypted_no_case, encrypted_no_case.lower())
    
    def test_preserve_non_alpha(self):
        """Test non-alphabetic character preservation."""
        text = "Hello, World! 123"
        shift = 3
        
        encrypted = self.cipher.encrypt(text, shift, preserve_non_alpha=True)
        self.assertIn(",", encrypted)
        self.assertIn("!", encrypted)
        self.assertIn("1", encrypted)
        
        encrypted_no_preserve = self.cipher.encrypt(text, shift, preserve_non_alpha=False)
        self.assertNotIn(",", encrypted_no_preserve)
        self.assertNotIn("!", encrypted_no_preserve)
        self.assertNotIn("1", encrypted_no_preserve)
    
    def test_brute_force(self):
        """Test brute force decryption."""
        text = "Hello, World!"
        shift = 5
        
        encrypted = self.cipher.encrypt(text, shift)
        results = self.cipher.brute_force_decrypt(encrypted, 10)
        
        self.assertIn(shift, results)
        self.assertEqual(results[shift], text)

if __name__ == '__main__':
    unittest.main()