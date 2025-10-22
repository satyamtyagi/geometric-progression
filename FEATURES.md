# Geometric Progression Calculator - Feature Summary

## Complete Feature Set

### 1. Standard GP Calculator (`main.py`)
Calculate all properties of a GP given **a1, r, n**:
- nth term
- Sum of all terms
- Product of all terms
- Complete sequence
- **Supports infinite series** (n = ∞) when |r| < 1

**Usage:**
```bash
python main.py 2 3 5           # Basic GP
python main.py 1 1/2 inf       # Infinite series with fraction
```

### 2. Alternative Sum Calculator (`sum_main.py`)
Calculate sum given **a1, a_n (last term), r**:
- Automatically determines n
- Verifies with both formulas
- Shows complete sequence

**Usage:**
```bash
python sum_main.py 2 162 3     # Finds n=5, sum=242
python sum_main.py 1 1/32 1/2  # Using fractions
```

### 3. GP Solver (`solver_main.py`) ⭐ NEW
Solve for unknown variables given any 3 parameters:

#### Solve for n
Given: **a1, r, S_n** → Find: **n**
```bash
python solver_main.py n 2 3 242
# Output: n = 5
```

#### Solve for a1
Given: **r, n, S_n** → Find: **a1**
```bash
python solver_main.py a1 3 5 242
# Output: a1 = 2.0
```

### 4. Input Format Support

All calculators support **three input formats**:

| Format | Example | Result |
|--------|---------|--------|
| **Fractions** | `1/2`, `3/4`, `-1/3` | Automatically converted |
| **Decimals** | `0.5`, `0.75`, `-0.333` | Used directly |
| **Integers** | `1`, `2`, `3` | Converted to float |

### 5. Special Features

#### Infinite Series (|r| < 1)
- Formula: `S_∞ = a1 / (1 - r)`
- Automatic convergence validation
- Shows first 20 terms
- Handles oscillating series (negative r)

```bash
python main.py 1 1/2 inf
# Sum = 2.0 (converges)

python main.py 1 2 inf
# Error: Series diverges
```

#### Fraction Support Throughout
```bash
# All three tools support fractions
python main.py 3/4 2/3 6
python sum_main.py 1 1/32 1/2
python solver_main.py n 1 1/2 1.9375
```

#### Verification & Validation
- All solvers verify solutions
- Automatic error checking
- Tolerance-based validation
- Clear error messages

## Quick Reference

### What do you have?
| Given | Want | Use |
|-------|------|-----|
| a1, r, n | Sum, terms, product | `main.py` |
| a1, a_n, r | Sum, n | `sum_main.py` |
| a1, r, S_n | n | `solver_main.py n` |
| r, n, S_n | a1 | `solver_main.py a1` |

### Interactive Modes

All tools support interactive mode without arguments:
```bash
python main.py        # GP Calculator
python sum_main.py    # Alternative Sum
python solver_main.py # Solver with menu
```

## Programmatic Usage

### Standard GP
```python
from gp_calculator import GeometricProgression

gp = GeometricProgression(a1=2, r=3, n=5)
print(gp.get_sum())  # 242
```

### Infinite GP
```python
gp_inf = GeometricProgression(a1=1, r=0.5, n=float('inf'))
print(gp_inf.get_sum())  # 2.0
```

### Solver
```python
from gp_solver import solve_gp_for_n, solve_gp_for_a1

result = solve_gp_for_n(a1=2, r=3, sum_n=242)
print(f"n = {result['n']}")  # 5.0

result = solve_gp_for_a1(r=3, n=5, sum_n=242)
print(f"a1 = {result['a1']}")  # 2.0
```

## Mathematical Formulas Implemented

1. **nth term**: `a_n = a1 × r^(n-1)`
2. **Sum (finite)**: `S_n = a1 × (r^n - 1) / (r - 1)`
3. **Sum (infinite)**: `S_∞ = a1 / (1 - r)` when |r| < 1
4. **Sum (alternative)**: `S_n = (a_n × r - a1) / (r - 1)`
5. **Solve for n**: `n = log(S_n × (r-1)/a1 + 1) / log(r)`
6. **Solve for a1**: `a1 = S_n × (r-1) / (r^n - 1)`

## Real-World Applications

- **Finance**: Compound interest, annuities
- **Physics**: Radioactive decay, damped oscillations
- **Computer Science**: Algorithm analysis, geometric series
- **Mathematics**: Zeno's paradox, infinite series
- **Biology**: Population growth models

## Error Handling

✓ Validates n is positive (or infinity)  
✓ Checks convergence for infinite series (|r| < 1)  
✓ Handles r = 1 special case  
✓ Division by zero protection  
✓ Detects impossible solutions  
✓ Graceful keyboard interrupt (Ctrl+C)  

## Testing

Comprehensive test suites included:
- `test_infinite.py` - Infinite series tests
- `test_fractions.py` - Fraction input tests
- `test_solver.py` - Solver verification tests
- `example.py` - Demo of both calculators
