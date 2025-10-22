#!/usr/bin/env python3
"""
Test script demonstrating GP solver functionality
"""

from gp_solver import solve_gp_for_n, solve_gp_for_a1, GPSolver


def test_solve_for_n():
    """Test solving for n given a1, r, and sum."""
    print("=" * 60)
    print("TEST: SOLVE FOR n")
    print("=" * 60)
    print()
    
    test_cases = [
        (2, 3, 242, 5, "Basic example"),
        (1, 0.5, 1.9375, 5, "Decreasing GP"),
        (5, 1, 50, 10, "Constant sequence (r=1)"),
        (1, -0.5, 0.6875, 5, "Alternating signs"),
    ]
    
    for a1, r, sum_n, expected_n, description in test_cases:
        print(f"Test: {description}")
        print(f"Given: a1={a1}, r={r}, S_n={sum_n}")
        
        result = solve_gp_for_n(a1, r, sum_n)
        
        if 'error' in result:
            print(f"ERROR: {result['error']}")
        else:
            print(f"Solution: n = {result['n']:.6f}")
            print(f"Expected: n = {expected_n}")
            print(f"Match: {abs(result['n'] - expected_n) < 1e-6}")
            print(f"Is integer: {result['is_integer']}")
            
            if result['verification']['valid']:
                print("Verification: ✓ PASSED")
            else:
                print("Verification: ✗ FAILED")
        
        print()


def test_solve_for_a1():
    """Test solving for a1 given r, n, and sum."""
    print("=" * 60)
    print("TEST: SOLVE FOR a1")
    print("=" * 60)
    print()
    
    test_cases = [
        (3, 5, 242, 2, "Basic example"),
        (0.5, 5, 1.9375, 1, "Decreasing GP"),
        (1, 10, 50, 5, "Constant sequence (r=1)"),
        (2, 4, 30, 2, "Increasing GP"),
    ]
    
    for r, n, sum_n, expected_a1, description in test_cases:
        print(f"Test: {description}")
        print(f"Given: r={r}, n={n}, S_n={sum_n}")
        
        result = solve_gp_for_a1(r, n, sum_n)
        
        if 'error' in result:
            print(f"ERROR: {result['error']}")
        else:
            print(f"Solution: a1 = {result['a1']:.6f}")
            print(f"Expected: a1 = {expected_a1}")
            print(f"Match: {abs(result['a1'] - expected_a1) < 1e-6}")
            
            if result['verification']['valid']:
                print("Verification: ✓ PASSED")
            else:
                print("Verification: ✗ FAILED")
        
        print()


def test_round_trip():
    """Test that solving and calculating are consistent."""
    print("=" * 60)
    print("TEST: ROUND TRIP CONSISTENCY")
    print("=" * 60)
    print()
    
    from gp_calculator import GeometricProgression
    
    # Start with known GP
    a1_original = 3
    r_original = 2
    n_original = 6
    
    gp = GeometricProgression(a1_original, r_original, n_original)
    sum_calculated = gp.get_sum()
    
    print(f"Original GP: a1={a1_original}, r={r_original}, n={n_original}")
    print(f"Calculated sum: {sum_calculated}")
    print()
    
    # Solve for n
    print("Test 1: Solve for n")
    result_n = solve_gp_for_n(a1_original, r_original, sum_calculated)
    n_solved = result_n['n']
    print(f"  Given a1 and r, solved n = {n_solved:.6f}")
    print(f"  Original n = {n_original}")
    print(f"  Match: {abs(n_solved - n_original) < 1e-6}")
    print()
    
    # Solve for a1
    print("Test 2: Solve for a1")
    result_a1 = solve_gp_for_a1(r_original, n_original, sum_calculated)
    a1_solved = result_a1['a1']
    print(f"  Given r and n, solved a1 = {a1_solved:.6f}")
    print(f"  Original a1 = {a1_original}")
    print(f"  Match: {abs(a1_solved - a1_original) < 1e-6}")
    print()


def test_fraction_inputs():
    """Test solver with fraction inputs."""
    print("=" * 60)
    print("TEST: FRACTION INPUTS")
    print("=" * 60)
    print()
    
    from fractions import Fraction
    
    # Test with r = 1/2
    r_frac = Fraction(1, 2)
    r_float = float(r_frac)
    
    print(f"Test: a1=1, r=1/2 ({r_float}), sum=1.9375")
    result = solve_gp_for_n(1, r_float, 1.9375)
    print(f"Solution: n = {result['n']:.6f}")
    print(f"Expected: n = 5")
    print(f"Match: {abs(result['n'] - 5) < 1e-6}")
    print()
    
    # Test solving for a1 with fraction r
    print(f"Test: r=1/2 ({r_float}), n=6, sum=1.96875")
    result = solve_gp_for_a1(r_float, 6, 1.96875)
    print(f"Solution: a1 = {result['a1']:.6f}")
    print(f"Expected: a1 = 1.0")
    print(f"Match: {abs(result['a1'] - 1) < 1e-6}")
    print()


def test_edge_cases():
    """Test edge cases and error handling."""
    print("=" * 60)
    print("TEST: EDGE CASES")
    print("=" * 60)
    print()
    
    # Test with r very close to 1
    print("Test 1: r very close to 1 (r=0.9999)")
    result = solve_gp_for_n(5, 0.9999, 49.995)
    print(f"  n ≈ {result['n']:.2f} (should be close to 10)")
    print()
    
    # Test with very small sum
    print("Test 2: Small positive sum")
    result = solve_gp_for_n(0.1, 0.5, 0.19375)
    print(f"  n = {result['n']:.6f} (should be 5)")
    print()
    
    # Test error: sum too large
    print("Test 3: Impossible sum (error expected)")
    result = solve_gp_for_n(1, 0.5, 3)  # Max sum for r<1 is 2
    if 'error' in result:
        print(f"  ✓ Correctly detected error: {result['error']}")
    else:
        print(f"  ✗ Should have failed but got n = {result['n']}")
    print()


def main():
    """Run all tests."""
    test_solve_for_n()
    test_solve_for_a1()
    test_round_trip()
    test_fraction_inputs()
    test_edge_cases()
    
    print("=" * 60)
    print("ALL SOLVER TESTS COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
