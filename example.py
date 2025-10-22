#!/usr/bin/env python3
"""
Example script demonstrating both GP calculators
"""

from gp_calculator import GeometricProgression
from gp_sum_calculator import GPSumCalculator


def demo_standard_calculator():
    """Demonstrate the standard GP calculator."""
    print("=" * 60)
    print("STANDARD GP CALCULATOR DEMO")
    print("Input: a1=2, r=3, n=5")
    print("=" * 60)
    
    gp = GeometricProgression(a1=2, r=3, n=5)
    
    print(f"\nSequence: {gp.get_sequence()}")
    print(f"Last term: {gp.get_nth_term()}")
    print(f"Sum: {gp.get_sum()}")
    print(f"Product: {gp.get_product():.2e}")
    print()


def demo_alternative_calculator():
    """Demonstrate the alternative sum calculator."""
    print("=" * 60)
    print("ALTERNATIVE SUM CALCULATOR DEMO")
    print("Input: a1=2, an=162, r=3")
    print("=" * 60)
    
    calc = GPSumCalculator(a1=2, an=162, r=3)
    
    print(f"\nSum (alternative formula): {calc.calculate_sum()}")
    print(f"Number of terms: {calc.calculate_n()}")
    print(f"Sequence: {calc.get_sequence()}")
    
    # Show verification
    verification = calc.verify_sum()
    print(f"\nVerification:")
    print(f"  Alternative formula: {verification['alternative_formula_sum']}")
    print(f"  Standard formula: {verification['standard_formula_sum']}")
    print(f"  Match: {verification['verified']}")
    print()


def demo_comparison():
    """Compare both methods with the same GP."""
    print("=" * 60)
    print("COMPARISON: Both methods should give the same sum")
    print("=" * 60)
    
    # Method 1: Using a1, r, n
    gp = GeometricProgression(a1=1, r=-3, n=7)
    sum1 = gp.get_sum()
    last_term = gp.get_nth_term()
    
    # Method 2: Using a1, an, r
    calc = GPSumCalculator(a1=1, an=last_term, r=-3)
    sum2 = calc.calculate_sum()
    
    print(f"\nGeometric Progression: 1, -3, 9, -27, 81, -243, 729")
    print(f"\nMethod 1 (a1, r, n): Sum = {sum1}")
    print(f"Method 2 (a1, an, r): Sum = {sum2}")
    print(f"Difference: {abs(sum1 - sum2):.2e}")
    print(f"Results match: {abs(sum1 - sum2) < 1e-10}")
    print()


def main():
    """Run all demonstrations."""
    demo_standard_calculator()
    demo_alternative_calculator()
    demo_comparison()
    
    print("=" * 60)
    print("DEMO COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
