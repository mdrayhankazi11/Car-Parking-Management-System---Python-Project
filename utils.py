"""
Utility Module - Contains helper functions and validations.
"""

import os
import sys

def clear_screen():
    """Clear the console screen."""
    if sys.platform == 'win32':
        os.system('cls')
    else:
        os.system('clear')

def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"{title.center(60)}")
    print("=" * 60)

def validate_input(prompt, min_val, max_val):
    """
    Validate user input for menu selection.
    
    Args:
        prompt (str): Prompt message
        min_val (int): Minimum valid value
        max_val (int): Maximum valid value
        
    Returns:
        int: Validated user input
    """
    while True:
        try:
            choice = int(input(prompt))
            if min_val <= choice <= max_val:
                return choice
            else:
                print(f"❌ Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("❌ Invalid input! Please enter a number.")

def get_valid_plate_number():
    """
    Get and validate vehicle plate number.
    
    Returns:
        str: Validated plate number
    """
    while True:
        plate = input("Enter vehicle plate number: ").upper().strip()
        if len(plate) >= 3 and len(plate) <= 10:
            # Basic validation: ensure it has letters and numbers
            if any(c.isalpha() for c in plate) and any(c.isdigit() for c in plate):
                return plate
            else:
                print("❌ Plate number must contain both letters and numbers.")
        else:
            print("❌ Plate number must be between 3 and 10 characters.")

def get_valid_hours():
    """
    Get and validate parking hours.
    
    Returns:
        float: Validated hours
    """
    while True:
        try:
            hours = float(input("Enter parking duration (hours): "))
            if hours > 0 and hours <= 24:
                return hours
            else:
                print("❌ Please enter hours between 1 and 24.")
        except ValueError:
            print("❌ Invalid input! Please enter a number.")

def format_currency(amount):
    """
    Format amount as currency.
    
    Args:
        amount (float): Amount to format
        
    Returns:
        str: Formatted currency string
    """
    return f"RM {amount:.2f}"

def get_current_timestamp():
    """
    Get current timestamp string.
    
    Returns:
        str: Formatted timestamp
    """
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")