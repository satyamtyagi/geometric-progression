#!/usr/bin/env python3
"""
Geometric Progression Solver - CLI Interface

A command-line tool for solving for unknown variables in GP equations.
"""

import sys
from fractions import Fraction
from gp_solver import GPSolver, solve_gp_for_n, solve_gp_for_a1


def print_separator(char='=', length=60):
    """Print a separator line."""
    print(char * length)


def parse_number(value_str):
    """
    Parse a number that could be a fraction, decimal, or integer.
    
    Args:
        value_str (str): The string to parse
    
    Returns:
        float: The parsed number
    """
    value_str = value_str.strip()
    
    if '/' in value_str:
        frac = Fraction(value_str)
        return float(frac)
    else:
        return float(value_str)


def get_float_input(prompt):
    """Get a validated float input from the user."""
    while True:
        try:
            value_str = input(prompt)
            value = parse_number(value_str)
            return value
        except (ValueError, ZeroDivisionError):
            print(f"Error: Please enter a valid number or fraction (e.g., 1/2, 0.5, 2).")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)


def get_int_input(prompt, min_value=1):
    """Get a validated integer input from the user."""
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


def solve_for_n_interactive():
    """Solve for n given a1, r, and S_n."""
    print_separator()
    print("SOLVE FOR n (Number of Terms)")
    print_separator()
    print("\nGiven: a1 (first term), r (ratio), S_n (sum)")
    print("Find: n (number of terms)")
    print()
    
    try:
        a1 = get_float_input("Enter the first term (a1): ")
        r = get_float_input("Enter the common ratio (r): ")
        sum_n = get_float_input("Enter the sum (S_n): ")
        
        print()
        result = solve_gp_for_n(a1, r, sum_n)
        
        if 'error' in result:
            print(f"Error: {result['error']}")
            return
        
        print_separator()
        print("SOLUTION")
        print_separator()
        print(f"\nGiven:")
        print(f"  First term (a1) : {result['a1']}")
        print(f"  Common ratio (r): {result['r']}")
        print(f"  Sum (S_n)       : {result['sum']}")
        
        print(f"\nSolution:")
        print(f"  Number of terms (n): {result['n']:.6f}")
        
        if result['is_integer']:
            print(f"  Rounded to integer: {result['n_rounded']}")
            print(f"  ✓ Solution is an integer (exact match)")
        else:
            print(f"  Rounded to integer: {result['n_rounded']}")
            print(f"  ⚠ Solution is not an integer (inputs may be inconsistent)")
        
        # Show verification
        verification = result['verification']
        print(f"\nVerification:")
        print(f"  Calculated sum with n={verification['n_rounded']}: {verification['calculated_sum']:.6f}")
        print(f"  Given sum: {verification['given_sum']:.6f}")
        print(f"  Error: {verification['error']:.2e}")
        
        if verification['valid']:
            print(f"  Status: ✓ VERIFIED")
        else:
            print(f"  Status: ⚠ ERROR EXCEEDS TOLERANCE")
        
        print_separator()
        
    except Exception as e:
        print(f"\nError: {e}")


def solve_for_a1_interactive():
    """Solve for a1 given r, n, and S_n."""
    print_separator()
    print("SOLVE FOR a1 (First Term)")
    print_separator()
    print("\nGiven: r (ratio), n (number of terms), S_n (sum)")
    print("Find: a1 (first term)")
    print()
    
    try:
        r = get_float_input("Enter the common ratio (r): ")
        n = get_int_input("Enter the number of terms (n): ", min_value=1)
        sum_n = get_float_input("Enter the sum (S_n): ")
        
        print()
        result = solve_gp_for_a1(r, n, sum_n)
        
        if 'error' in result:
            print(f"Error: {result['error']}")
            return
        
        print_separator()
        print("SOLUTION")
        print_separator()
        print(f"\nGiven:")
        print(f"  Common ratio (r)    : {result['r']}")
        print(f"  Number of terms (n) : {result['n']}")
        print(f"  Sum (S_n)           : {result['sum']}")
        
        print(f"\nSolution:")
        print(f"  First term (a1): {result['a1']:.6f}")
        
        # Show verification
        verification = result['verification']
        print(f"\nVerification:")
        print(f"  Calculated sum: {verification['calculated_sum']:.6f}")
        print(f"  Given sum: {verification['given_sum']:.6f}")
        print(f"  Error: {verification['error']:.2e}")
        
        if verification['valid']:
            print(f"  Status: ✓ VERIFIED")
        else:
            print(f"  Status: ⚠ ERROR EXCEEDS TOLERANCE")
        
        print_separator()
        
    except Exception as e:
        print(f"\nError: {e}")


def interactive_mode():
    """Run the solver in interactive mode."""
    print_separator('=', 60)
    print("GEOMETRIC PROGRESSION SOLVER")
    print_separator('=', 60)
    print("\nSolve for unknown variables in GP equations.")
    print("\nInput Support:")
    print("  - Fractions: 1/2, 3/4, -1/3")
    print("  - Decimals: 0.5, 0.75, -0.333")
    print("  - Integers: 1, 2, 3")
    print()
    
    while True:
        print("\nWhat would you like to solve for?")
        print("  1. Solve for n (given a1, r, S_n)")
        print("  2. Solve for a1 (given r, n, S_n)")
        print("  3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        print()
        
        if choice == '1':
            solve_for_n_interactive()
        elif choice == '2':
            solve_for_a1_interactive()
        elif choice == '3':
            print("Thank you for using the GP Solver!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def command_line_mode(solve_for, *args):
    """Run the solver with command-line arguments."""
    try:
        if solve_for == 'n':
            if len(args) != 3:
                print("Error: Expected 3 arguments for solving n: a1 r sum", file=sys.stderr)
                sys.exit(1)
            
            a1 = parse_number(args[0])
            r = parse_number(args[1])
            sum_n = parse_number(args[2])
            
            result = solve_gp_for_n(a1, r, sum_n)
            
            if 'error' in result:
                print(f"Error: {result['error']}", file=sys.stderr)
                sys.exit(1)
            
            print(f"n = {result['n']:.6f}")
            if result['is_integer']:
                print(f"n (integer) = {result['n_rounded']}")
            
        elif solve_for == 'a1':
            if len(args) != 3:
                print("Error: Expected 3 arguments for solving a1: r n sum", file=sys.stderr)
                sys.exit(1)
            
            r = parse_number(args[0])
            n = int(args[1])
            sum_n = parse_number(args[2])
            
            result = solve_gp_for_a1(r, n, sum_n)
            
            if 'error' in result:
                print(f"Error: {result['error']}", file=sys.stderr)
                sys.exit(1)
            
            print(f"a1 = {result['a1']:.6f}")
        
        else:
            print(f"Error: Unknown solve target '{solve_for}'", file=sys.stderr)
            print("Valid options: n, a1", file=sys.stderr)
            sys.exit(1)
            
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main entry point of the program."""
    if len(sys.argv) == 1:
        # Interactive mode
        interactive_mode()
    elif len(sys.argv) >= 3:
        # Command-line mode
        solve_for = sys.argv[1].lower()
        args = sys.argv[2:]
        command_line_mode(solve_for, *args)
    else:
        print("Error: Invalid number of arguments", file=sys.stderr)
        print("\nUsage:", file=sys.stderr)
        print("  Interactive mode: python solver_main.py", file=sys.stderr)
        print("  Solve for n: python solver_main.py n <a1> <r> <sum>", file=sys.stderr)
        print("  Solve for a1: python solver_main.py a1 <r> <n> <sum>", file=sys.stderr)
        print("\nExamples:", file=sys.stderr)
        print("  python solver_main.py n 2 3 242", file=sys.stderr)
        print("  python solver_main.py n 1 1/2 1.9375", file=sys.stderr)
        print("  python solver_main.py a1 3 5 242", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
