#!/usr/bin/env python3
"""
Geometric Progression Sum Calculator - Alternative Formula CLI

A command-line tool for calculating GP sum using first term, last term, and ratio.
Formula: S_n = (a_n * r - a1) / (r - 1)
"""

import sys
from fractions import Fraction
from gp_sum_calculator import GPSumCalculator


def print_separator(char='=', length=60):
    """Print a separator line."""
    print(char * length)


def display_results(calculator):
    """
    Display comprehensive results of the GP sum calculation.
    
    Args:
        calculator (GPSumCalculator): The GP sum calculator object
    """
    print_separator()
    print("GEOMETRIC PROGRESSION SUM CALCULATOR")
    print("Alternative Formula: S_n = (a_n * r - a1) / (r - 1)")
    print_separator()
    
    info = calculator.get_info()
    
    print(f"\nInput Parameters:")
    print(f"  First Term (a1)     : {info['first_term']}")
    print(f"  Last Term (a_n)     : {info['last_term']}")
    print(f"  Common Ratio (r)    : {info['common_ratio']}")
    
    print(f"\nCalculated Properties:")
    print(f"  Sum of Terms (S_n)  : {info['sum']:.6f}")
    
    if info['number_of_terms'] is not None:
        print(f"  Number of Terms (n) : {info['number_of_terms']}")
    else:
        print(f"  Number of Terms (n) : Cannot be determined (inconsistent GP)")
    
    # Display verification
    verification = info['verification']
    print(f"\nVerification:")
    print(f"  Alternative Formula : {verification['alternative_formula_sum']:.6f}")
    if verification['standard_formula_sum'] is not None:
        print(f"  Standard Formula    : {verification['standard_formula_sum']:.6f}")
        print(f"  Difference          : {verification['difference']:.2e}")
        if verification['verified']:
            print(f"  Status              : ✓ VERIFIED")
        else:
            print(f"  Status              : ✗ NOT VERIFIED (possible rounding error)")
    else:
        print(f"  Status              : Cannot verify (n cannot be determined)")
    
    # Display sequence if available
    if info['sequence'] is not None and len(info['sequence']) > 0:
        print(f"\nSequence:")
        sequence = info['sequence']
        if len(sequence) <= 15:
            for i, term in enumerate(sequence, 1):
                print(f"  a_{i} = {term:.6f}")
        else:
            for i in range(5):
                print(f"  a_{i+1} = {sequence[i]:.6f}")
            print(f"  ...")
            for i in range(len(sequence) - 5, len(sequence)):
                print(f"  a_{i+1} = {sequence[i]:.6f}")
    
    print_separator()


def parse_number(value_str):
    """
    Parse a number that could be a fraction, decimal, or integer.
    
    Args:
        value_str (str): The string to parse
    
    Returns:
        float: The parsed number
    
    Examples:
        "1/2" -> 0.5
        "0.5" -> 0.5
        "3/4" -> 0.75
        "2" -> 2.0
    """
    value_str = value_str.strip()
    
    # Try to parse as fraction first (supports "1/2", "3/4", etc.)
    if '/' in value_str:
        frac = Fraction(value_str)
        return float(frac)
    else:
        # Parse as regular float
        return float(value_str)


def get_float_input(prompt, allow_negative=True):
    """
    Get a validated float input from the user.
    Supports fractions (e.g., "1/2"), decimals (e.g., "0.5"), and integers.
    
    Args:
        prompt (str): The prompt to display
        allow_negative (bool): Whether to allow negative values
    
    Returns:
        float: The validated input
    """
    while True:
        try:
            value_str = input(prompt)
            value = parse_number(value_str)
            if not allow_negative and value < 0:
                print("Error: Value must be non-negative. Please try again.")
                continue
            return value
        except (ValueError, ZeroDivisionError) as e:
            print(f"Error: Please enter a valid number or fraction (e.g., 1/2, 0.5, 2).")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)


def interactive_mode():
    """Run the calculator in interactive mode."""
    print_separator('=', 60)
    print("GP SUM CALCULATOR - ALTERNATIVE FORMULA")
    print_separator('=', 60)
    print("\nThis calculator computes the sum using first term, last term, and ratio.")
    print("Formula: S_n = (a_n * r - a1) / (r - 1)")
    print("\nInput Support:")
    print("  - Fractions: 1/2, 3/4, -1/3")
    print("  - Decimals: 0.5, 0.75, -0.333")
    print("  - Integers: 1, 2, 3")
    print()
    
    try:
        # Get inputs
        a1 = get_float_input("Enter the first term (a1): ")
        an = get_float_input("Enter the last term (a_n): ")
        r = get_float_input("Enter the common ratio (r): ")
        
        # Special case for r = 1
        if abs(r - 1.0) < 1e-10:
            print("\nNote: For r = 1, all terms are equal to a1.")
            print("You need to know the number of terms (n) to calculate the sum.")
            print("For r = 1: S_n = n * a1")
            
            try:
                n = int(input("Enter the number of terms (n): "))
                if n > 0:
                    sum_result = n * a1
                    print(f"\nSum = {n} × {a1} = {sum_result}")
                else:
                    print("Error: Number of terms must be positive.")
            except ValueError:
                print("Error: Please enter a valid integer for n.")
            return
        
        # Create calculator and display results
        calculator = GPSumCalculator(a1, an, r)
        print()
        display_results(calculator)
        
        # Additional options
        while True:
            print("\nOptions:")
            print("  1. Start new calculation")
            print("  2. Exit")
            
            choice = input("\nEnter your choice (1-2): ").strip()
            
            if choice == '1':
                print("\n")
                interactive_mode()
                return
            elif choice == '2':
                print("\nThank you for using the GP Sum Calculator!")
                sys.exit(0)
            else:
                print("Invalid choice. Please enter 1 or 2.")
    
    except ValueError as e:
        print(f"\nError: {e}")
        print("Please ensure your inputs form a valid geometric progression.")
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


def command_line_mode(a1, an, r):
    """
    Run the calculator with command-line arguments.
    
    Args:
        a1 (float): First term
        an (float): Last term
        r (float): Common ratio
    """
    try:
        # Special case for r = 1
        if abs(r - 1.0) < 1e-10:
            print("Error: For r = 1, please provide the number of terms (n) instead.", 
                  file=sys.stderr)
            print("For r = 1: S_n = n * a1", file=sys.stderr)
            sys.exit(1)
        
        calculator = GPSumCalculator(a1, an, r)
        display_results(calculator)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main entry point of the program."""
    if len(sys.argv) == 1:
        # Interactive mode
        interactive_mode()
    elif len(sys.argv) == 4:
        # Command-line mode
        try:
            # Parse a1, an, and r (support fractions)
            a1 = parse_number(sys.argv[1])
            an = parse_number(sys.argv[2])
            r = parse_number(sys.argv[3])
            command_line_mode(a1, an, r)
        except ValueError:
            print("Error: Invalid arguments. Expected: a1 (float) an (float) r (float)", 
                  file=sys.stderr)
            print("\nUsage:", file=sys.stderr)
            print("  Interactive mode: python sum_main.py", file=sys.stderr)
            print("  Command-line mode: python sum_main.py <a1> <an> <r>", file=sys.stderr)
            sys.exit(1)
    else:
        print("Error: Invalid number of arguments", file=sys.stderr)
        print("\nUsage:", file=sys.stderr)
        print("  Interactive mode: python sum_main.py", file=sys.stderr)
        print("  Command-line mode: python sum_main.py <a1> <an> <r>", file=sys.stderr)
        print("\nExamples:", file=sys.stderr)
        print("  python sum_main.py", file=sys.stderr)
        print("  python sum_main.py 2 162 3", file=sys.stderr)
        print("  python sum_main.py 100 3.125 0.5", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
