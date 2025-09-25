#!/usr/bin/env python3
"""
Main entry point for the Caesar Cipher Tool application.
"""

import tkinter as tk
from gui import CaesarCipherApp

def main():
    """Initialize and run the application."""
    root = tk.Tk()
    app = CaesarCipherApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()