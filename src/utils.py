"""
Utility functions for the Caesar Cipher Tool.
"""

def validate_shift(shift):
    """
    Validate that shift value is an integer between 1 and 25.
    
    Args:
        shift: Value to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        shift_int = int(shift)
        return 1 <= shift_int <= 25
    except (ValueError, TypeError):
        return False

def format_text(text, line_length=80):
    """
    Format text by breaking into lines of specified length.
    
    Args:
        text (str): Text to format
        line_length (int): Maximum line length
        
    Returns:
        str: Formatted text
    """
    words = text.split()
    lines = []
    current_line = []
    
    for word in words:
        if len(' '.join(current_line + [word])) <= line_length:
            current_line.append(word)
        else:
            lines.append(' '.join(current_line))
            current_line = [word]
    
    if current_line:
        lines.append(' '.join(current_line))
    
    return '\n'.join(lines)