"""
Caesar Cipher Tool Package

A comprehensive implementation of the Caesar Cipher algorithm with GUI interface.
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

# Import key classes for easier access
from .cipher import CaesarCipher
from .gui import CaesarCipherApp
from .utils import validate_shift, format_text

# Package initialization code can go here
print(f"Loading Caesar Cipher Tool v{__version__}")

# You can define what gets imported with "from src import *"
__all__ = ['CaesarCipher', 'CaesarCipherApp', 'validate_shift', 'format_text']