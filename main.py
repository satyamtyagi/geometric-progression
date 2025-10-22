#!/usr/bin/env python3
"""
Geometric Progression Calculator - Main CLI Interface

A command-line tool for calculating properties of geometric progressions.
"""

import sys
from fractions import Fraction
from gp_calculator import GeometricProgression


def print_separator(char='=', length=60):
    """Print a separator line."""
    print(char * length)


def display_results(gp):
    """
    Display comprehensive results of the geometric progression.
    
    Args:
        gp (GeometricProgression): The geometric progression object
    """
    print_separator()
    print("GEOMETRIC PROGRESSION RESULTS")
    print_separator()
    
    info = gp.get_info()
    
    print(f"\nInput Parameters:")
    print(f"  First Term (a1)    : {info['first_term']}")
    print(f"  Common Ratio (r)   : {info['common_ratio']}")
    print(f"  Number of Terms (n): {info['number_of_terms']}")
    
    if info.get('is_infinite'):
        print(f"\n*** INFINITE GEOMETRIC SERIES ***")
        print(f"  Series Type        : Converging (|r| < 1)")
        print(f"  Formula            : S = a1 / (1 - r)")
    
    print(f"\nCalculated Properties:")
    if info.get('is_infinite'):
        print(f"  Limit (as n→∞)     : {info['last_term']:.6f}")
        print(f"  Sum (S_∞)          : {info['sum']:.6f}")
        print(f"  Product            : Not defined for infinite series")
    else:
        print(f"  Last Term (a_n)    : {info['last_term']:.6f}")
        print(f"  Sum of Terms (S_n) : {info['sum']:.6f}")
        if info['product'] is not None:
            print(f"  Product of Terms   : {info['product']:.6e}")
    
    print(f"\nSequence:")
    sequence = info['sequence']
    if info.get('is_infinite'):
        print(f"  (Showing first {len(sequence)} terms...)")
    
    if len(sequence) <= 15:
        for i, term in enumerate(sequence, 1):
            print(f"  a_{i} = {term:.6f}")
        if info.get('is_infinite'):
            print(f"  ...")
    else:
        for i in range(5):
            print(f"  a_{i+1} = {sequence[i]:.6f}")
        print(f"  ...")
        for i in range(len(sequence) - 5, len(sequence)):
            print(f"  a_{i+1} = {sequence[i]:.6f}")
        if info.get('is_infinite'):
            print(f"  ...")
    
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


def get_int_input(prompt, min_value=1):
    """
    Get a validated integer input from the user.
    
    Args:
        prompt (str): The prompt to display
        min_value (int): Minimum allowed value
    
    Returns:
        int: The validated input
    """
    while True:
        try:
            value = int(input(prompt))
            if value < min_value:
                print(f"Error: Value must be at least {min_value}. Please try again.")
                continue
            return value
        except ValueError:
            print("Error: Please enter a valid integer.")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)


def get_n_input(prompt):
    """
    Get a validated input for number of terms (can be integer or 'inf').
    
    Args:
        prompt (str): The prompt to display
    
    Returns:
        int or float: The validated input (float('inf') for infinite series)
    """
    while True:
        try:
            value_str = input(prompt).strip().lower()
            if value_str in ['inf', 'infinity', '∞']:
                return float('inf')
            value = int(value_str)
            if value < 1:
                print("Error: Value must be at least 1. Please try again.")
                continue
            return value
        except ValueError:
            print("Error: Please enter a valid integer or 'inf' for infinite series.")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)


def interactive_mode():
    """Run the calculator in interactive mode."""
    print_separator('=', 60)
    print("GEOMETRIC PROGRESSION CALCULATOR")
    print_separator('=', 60)
    print("\nThis calculator computes properties of a geometric progression.")
    print("Formula: a_n = a1 * r^(n-1)")
    print("\nInput Support:")
    print("  - Fractions: 1/2, 3/4, -1/3")
    print("  - Decimals: 0.5, 0.75, -0.333")
    print("  - Integers: 1, 2, 3")
    print("\nFor infinite series (n = ∞), enter 'inf' when prompted for n.")
    print("Note: Infinite series only converges when |r| < 1.")
    print()
    
    try:
        # Get inputs
        a1 = get_float_input("Enter the first term (a1): ")
        r = get_float_input("Enter the common ratio (r): ")
        n = get_n_input("Enter the number of terms (n or 'inf'): ")
        
        # Create GP and display results
        gp = GeometricProgression(a1, r, n)
        print()
        display_results(gp)
        
        # Additional queries
        while True:
            print("\nOptions:")
            print("  1. Calculate a specific term")
            print("  2. Start new calculation")
            print("  3. Exit")
            
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == '1':
                term_num = get_int_input(f"Enter term number (1-{n}): ", min_value=1)
                if term_num > n:
                    print(f"Error: Term number must be between 1 and {n}")
                    continue
                term_value = gp.get_nth_term(term_num)
                print(f"\na_{term_num} = {term_value:.6f}")
            elif choice == '2':
                print("\n")
                interactive_mode()
                return
            elif choice == '3':
                print("\nThank you for using the Geometric Progression Calculator!")
                sys.exit(0)
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
    
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


def command_line_mode(a1, r, n):
    """
    Run the calculator with command-line arguments.
    
    Args:
        a1 (float): First term
        r (float): Common ratio
        n (int or str): Number of terms (or 'inf' for infinite)
    """
    try:
        # Handle infinity input
        if isinstance(n, str) and n.lower() in ['inf', 'infinity']:
            n = float('inf')
        gp = GeometricProgression(a1, r, n)
        display_results(gp)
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
            # Parse a1 and r (support fractions)
            a1 = parse_number(sys.argv[1])
            r = parse_number(sys.argv[2])
            n_str = sys.argv[3]
            
            # Handle infinity
            if n_str.lower() in ['inf', 'infinity']:
                n = float('inf')
            else:
                n = int(n_str)
            
            command_line_mode(a1, r, n)
        except ValueError as e:
            print(f"Error: Invalid arguments. Expected: a1 (float) r (float) n (int or 'inf')", 
                  file=sys.stderr)
            print(f"Details: {e}", file=sys.stderr)
            print("\nUsage:", file=sys.stderr)
            print("  Interactive mode: python main.py", file=sys.stderr)
            print("  Command-line mode: python main.py <a1> <r> <n>", file=sys.stderr)
            sys.exit(1)
    else:
        print("Error: Invalid number of arguments", file=sys.stderr)
        print("\nUsage:", file=sys.stderr)
        print("  Interactive mode: python main.py", file=sys.stderr)
        print("  Command-line mode: python main.py <a1> <r> <n>", file=sys.stderr)
        print("\nExamples:", file=sys.stderr)
        print("  python main.py", file=sys.stderr)
        print("  python main.py 2 3 5", file=sys.stderr)
        print("  python main.py 1 1/2 inf      # Using fractions", file=sys.stderr)
        print("  python main.py 1 0.5 inf      # Using decimals", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
