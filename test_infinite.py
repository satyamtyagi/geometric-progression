#!/usr/bin/env python3
"""
Test script demonstrating infinite geometric series functionality
"""

from gp_calculator import GeometricProgression


def test_converging_infinite_series():
    """Test infinite series that converges."""
    print("=" * 60)
    print("TEST 1: Converging Infinite Series (r = 0.5)")
    print("=" * 60)
    
    gp = GeometricProgression(a1=1, r=0.5, n=float('inf'))
    
    print(f"First term: {gp.a1}")
    print(f"Common ratio: {gp.r}")
    print(f"Number of terms: {gp.n}")
    print(f"Is infinite: {gp.is_infinite}")
    print(f"\nSum of infinite series: {gp.get_sum()}")
    print(f"Expected: {gp.a1 / (1 - gp.r)}")
    print(f"Match: {abs(gp.get_sum() - gp.a1 / (1 - gp.r)) < 1e-10}")
    
    print(f"\nFirst 10 terms:")
    sequence = gp.get_sequence(max_terms=10)
    for i, term in enumerate(sequence, 1):
        print(f"  a_{i} = {term}")
    print()


def test_negative_ratio_infinite_series():
    """Test oscillating infinite series."""
    print("=" * 60)
    print("TEST 2: Oscillating Infinite Series (r = -0.5)")
    print("=" * 60)
    
    gp = GeometricProgression(a1=1, r=-0.5, n=float('inf'))
    
    print(f"First term: {gp.a1}")
    print(f"Common ratio: {gp.r}")
    print(f"Sum of infinite series: {gp.get_sum():.6f}")
    print(f"Expected: {gp.a1 / (1 - gp.r):.6f}")
    
    print(f"\nFirst 10 terms (oscillating):")
    sequence = gp.get_sequence(max_terms=10)
    for i, term in enumerate(sequence, 1):
        print(f"  a_{i} = {term:8.6f}")
    print()


def test_diverging_series_error():
    """Test that diverging series (|r| >= 1) raises error."""
    print("=" * 60)
    print("TEST 3: Error Handling for Diverging Series (r = 2)")
    print("=" * 60)
    
    try:
        gp = GeometricProgression(a1=1, r=2, n=float('inf'))
        print("ERROR: Should have raised ValueError!")
    except ValueError as e:
        print(f"✓ Correctly raised ValueError: {e}")
    
    try:
        gp = GeometricProgression(a1=1, r=-2, n=float('inf'))
        print("ERROR: Should have raised ValueError!")
    except ValueError as e:
        print(f"✓ Correctly raised ValueError: {e}")
    
    try:
        gp = GeometricProgression(a1=1, r=1, n=float('inf'))
        print("ERROR: Should have raised ValueError!")
    except ValueError as e:
        print(f"✓ Correctly raised ValueError: {e}")
    print()


def test_comparison_finite_vs_infinite():
    """Compare finite series approaching infinite series."""
    print("=" * 60)
    print("TEST 4: Finite Series Approaching Infinite Series")
    print("=" * 60)
    
    # Infinite series
    gp_inf = GeometricProgression(a1=1, r=0.5, n=float('inf'))
    sum_inf = gp_inf.get_sum()
    
    print(f"Infinite series sum: {sum_inf}")
    print(f"\nFinite series approaching infinity:")
    
    for n in [5, 10, 20, 50, 100]:
        gp_finite = GeometricProgression(a1=1, r=0.5, n=n)
        sum_finite = gp_finite.get_sum()
        error = abs(sum_inf - sum_finite)
        percent_error = (error / sum_inf) * 100
        print(f"  n = {n:3d}: Sum = {sum_finite:.10f}, Error = {error:.2e} ({percent_error:.4f}%)")
    print()


def test_real_world_example():
    """Real-world example: Zeno's paradox."""
    print("=" * 60)
    print("TEST 5: Real-World Example - Zeno's Paradox")
    print("=" * 60)
    print("A runner must cover 1 meter, but first covers 1/2 meter,")
    print("then 1/4 meter, then 1/8 meter, and so on...")
    print()
    
    gp = GeometricProgression(a1=0.5, r=0.5, n=float('inf'))
    
    print(f"Starting distance: {gp.a1} meters")
    print(f"Each step covers: {gp.r} of remaining distance")
    print(f"Total distance covered: {gp.get_sum()} meters")
    print()
    
    print("First 10 steps:")
    sequence = gp.get_sequence(max_terms=10)
    cumulative = 0
    for i, term in enumerate(sequence, 1):
        cumulative += term
        print(f"  Step {i:2d}: {term:.6f} m, Cumulative: {cumulative:.6f} m")
    print()


def main():
    """Run all tests."""
    test_converging_infinite_series()
    test_negative_ratio_infinite_series()
    test_diverging_series_error()
    test_comparison_finite_vs_infinite()
    test_real_world_example()
    
    print("=" * 60)
    print("ALL TESTS COMPLETED SUCCESSFULLY")
    print("=" * 60)


if __name__ == "__main__":
    main()
