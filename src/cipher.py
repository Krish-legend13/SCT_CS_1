"""
Caesar Cipher implementation with additional features.
"""

class CaesarCipher:
    def __init__(self):
        self.alphabets = {
            'english': 'abcdefghijklmnopqrstuvwxyz',
            'russian': 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя',
            'german': 'abcdefghijklmnopqrstuvwxyzäöüß',
            'french': 'abcdefghijklmnopqrstuvwxyzàâæçéèêëîïôœùûüÿ'
        }
        self.current_alphabet = 'english'
    
    def set_alphabet(self, alphabet_name):
        """Set the alphabet to use for encryption/decryption."""
        if alphabet_name in self.alphabets:
            self.current_alphabet = alphabet_name
            return True
        return False
    
    def get_available_alphabets(self):
        """Return list of available alphabets."""
        return list(self.alphabets.keys())
    
    def encrypt(self, text, shift, preserve_case=True, preserve_non_alpha=True):
        """
        Encrypt text using Caesar Cipher.
        
        Args:
            text (str): Text to encrypt
            shift (int): Number of positions to shift
            preserve_case (bool): Whether to preserve letter case
            preserve_non_alpha (bool): Whether to preserve non-alphabetic characters
            
        Returns:
            str: Encrypted text
        """
        return self._transform(text, shift, preserve_case, preserve_non_alpha)
    
    def decrypt(self, text, shift, preserve_case=True, preserve_non_alpha=True):
        """
        Decrypt text using Caesar Cipher.
        
        Args:
            text (str): Text to decrypt
            shift (int): Number of positions to shift back
            preserve_case (bool): Whether to preserve letter case
            preserve_non_alpha (bool): Whether to preserve non-alphabetic characters
            
        Returns:
            str: Decrypted text
        """
        return self._transform(text, -shift, preserve_case, preserve_non_alpha)
    
    def _transform(self, text, shift, preserve_case, preserve_non_alpha):
        """Internal method for encryption and decryption."""
        alphabet = self.alphabets[self.current_alphabet]
        result = []
        
        for char in text:
            if char.lower() in alphabet:
                # Find position in alphabet
                idx = alphabet.index(char.lower())
                # Apply shift with wrap-around
                new_idx = (idx + shift) % len(alphabet)
                # Get new character
                new_char = alphabet[new_idx]
                
                # Preserve case if needed
                if preserve_case and char.isupper():
                    new_char = new_char.upper()
                
                result.append(new_char)
            else:
                # Non-alphabetic character
                if preserve_non_alpha:
                    result.append(char)
                else:
                    # Skip or replace based on settings
                    result.append('')
        
        return ''.join(result)
    
    def brute_force_decrypt(self, text, max_shift=26):
        """
        Try all possible shifts to decrypt text.
        
        Args:
            text (str): Encrypted text
            max_shift (int): Maximum shift to try
            
        Returns:
            dict: Dictionary of shift values and decrypted texts
        """
        results = {}
        for shift in range(1, max_shift + 1):
            results[shift] = self.decrypt(text, shift)
        return results