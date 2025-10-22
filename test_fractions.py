#!/usr/bin/env python3
"""
Test script demonstrating fraction input functionality
"""

from fractions import Fraction
from gp_calculator import GeometricProgression


def test_fraction_inputs():
    """Test various fraction inputs."""
    print("=" * 60)
    print("TESTING FRACTION INPUT SUPPORT")
    print("=" * 60)
    print()
    
    test_cases = [
        (1, Fraction(1, 2), 5, "Simple fraction: r = 1/2"),
        (Fraction(3, 4), Fraction(2, 3), 6, "Multiple fractions: a1 = 3/4, r = 2/3"),
        (1, Fraction(-1, 3), 7, "Negative fraction: r = -1/3"),
        (Fraction(5, 2), Fraction(3, 5), 4, "Complex fractions: a1 = 5/2, r = 3/5"),
    ]
    
    for a1, r, n, description in test_cases:
        print(f"Test: {description}")
        print(f"Input: a1 = {a1}, r = {r}, n = {n}")
        
        # Convert to float for calculation
        a1_float = float(a1)
        r_float = float(r)
        
        gp = GeometricProgression(a1_float, r_float, n)
        
        print(f"First term: {a1_float}")
        print(f"Ratio: {r_float}")
        print(f"Sum: {gp.get_sum():.6f}")
        print(f"Last term: {gp.get_nth_term():.6f}")
        print()


def test_infinite_with_fractions():
    """Test infinite series with fraction inputs."""
    print("=" * 60)
    print("INFINITE SERIES WITH FRACTIONS")
    print("=" * 60)
    print()
    
    # Test case: a1 = 1, r = 1/2, n = infinity
    r_frac = Fraction(1, 2)
    r_float = float(r_frac)
    
    print(f"Fraction input: r = {r_frac}")
    print(f"Decimal value: r = {r_float}")
    print()
    
    gp = GeometricProgression(1, r_float, float('inf'))
    
    print(f"Infinite series sum: {gp.get_sum():.6f}")
    print(f"Expected (a1 / (1 - r)): {1 / (1 - r_float):.6f}")
    print()
    
    # Test case: a1 = 2, r = -1/3, n = infinity
    r_frac = Fraction(-1, 3)
    r_float = float(r_frac)
    
    print(f"Fraction input: r = {r_frac}")
    print(f"Decimal value: r = {r_float}")
    print()
    
    gp = GeometricProgression(2, r_float, float('inf'))
    
    print(f"Infinite series sum: {gp.get_sum():.6f}")
    print(f"Expected (a1 / (1 - r)): {2 / (1 - r_float):.6f}")
    print()


def test_common_fractions():
    """Test with commonly used fractions."""
    print("=" * 60)
    print("COMMON FRACTIONS IN MATHEMATICS")
    print("=" * 60)
    print()
    
    common_fractions = [
        ("Half", Fraction(1, 2)),
        ("Third", Fraction(1, 3)),
        ("Quarter", Fraction(1, 4)),
        ("Fifth", Fraction(1, 5)),
        ("Two-thirds", Fraction(2, 3)),
        ("Three-quarters", Fraction(3, 4)),
    ]
    
    a1 = 1
    n = 5
    
    print(f"GP with a1 = {a1}, n = {n}, varying r:\n")
    
    for name, r_frac in common_fractions:
        r_float = float(r_frac)
        gp = GeometricProgression(a1, r_float, n)
        
        print(f"{name:15s} (r = {str(r_frac):5s} = {r_float:.4f}): Sum = {gp.get_sum():.6f}")
    
    print()


def main():
    """Run all tests."""
    test_fraction_inputs()
    test_infinite_with_fractions()
    test_common_fractions()
    
    print("=" * 60)
    print("ALL FRACTION TESTS COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
