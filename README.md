# Geometric Progression Calculator

A Python-based calculator for computing properties of geometric progressions (GP). This tool calculates various properties including individual terms, sum, product, and generates the complete sequence.

## Features

- Calculate the nth term of a geometric progression
- Compute the sum of all terms (two methods available)
- Calculate the product of all terms
- Generate the complete sequence
- **Solve for unknown variables**: Given any 3 parameters, find the 4th
  - Solve for n (given a1, r, S_n)
  - Solve for a1 (given r, n, S_n)
- Interactive CLI mode
- Command-line arguments support
- **Flexible input formats**: Fractions (1/2, 3/4), decimals (0.5, 0.75), integers
- Input validation and error handling
- Support for infinite series (when |r| < 1)
- Alternative sum calculator using first term, last term, and ratio

## Mathematical Formulas

A geometric progression is a sequence where each term after the first is found by multiplying the previous term by a fixed, non-zero number called the common ratio.

### Key Formulas:
- **nth term**: `a_n = a1 × r^(n-1)`
- **Sum of n terms (Standard)**: 
  - If r ≠ 1: `S_n = a1 × (r^n - 1) / (r - 1)`
  - If r = 1: `S_n = n × a1`
- **Sum of n terms (Alternative)**: 
  - If r ≠ 1: `S_n = (a_n × r - a1) / (r - 1)`
  - This formula uses first term, last term, and ratio
- **Infinite Series Sum (n = ∞)**:
  - **Only converges when |r| < 1**: `S_∞ = a1 / (1 - r)`
  - For |r| ≥ 1, the series diverges
- **Product of n terms**: `P = (a1)^n × r^(n(n-1)/2)`

Where:
- `a1` = first term
- `a_n` = last (nth) term
- `r` = common ratio
- `n` = number of terms (or ∞ for infinite series)

## Installation

No external dependencies are required. The project uses only Python standard library.

```bash
cd geometric-progression
```

## Input Formats

The calculator supports multiple input formats for maximum flexibility:

### Fractions
```
1/2    → 0.5
3/4    → 0.75
-1/3   → -0.333...
2/5    → 0.4
```

### Decimals
```
0.5    → 0.5
0.75   → 0.75
-0.333 → -0.333
```

### Integers
```
1      → 1.0
2      → 2.0
-3     → -3.0
```

All inputs are automatically converted to floating-point numbers for calculation.

## Usage

### Interactive Mode

Run the calculator without arguments for an interactive experience:

```bash
python main.py
```

You'll be prompted to enter:
1. First term (a1)
2. Common ratio (r)
3. Number of terms (n)

The program will display:
- All input parameters
- Last term
- Sum of all terms
- Product of all terms
- Complete sequence (or abbreviated if more than 15 terms)

After viewing results, you can:
- Calculate a specific term
- Start a new calculation
- Exit the program

### Command-Line Mode

For quick calculations, pass arguments directly:

```bash
python main.py <a1> <r> <n>
```

**Examples:**

```bash
# Calculate GP with a1=2, r=3, n=5
python main.py 2 3 5
# Output: 2, 6, 18, 54, 162

# Calculate GP with a1=1, r=2, n=10
python main.py 1 2 10
# Output: 1, 2, 4, 8, 16, 32, 64, 128, 256, 512

# Calculate GP with a1=5, r=0.5, n=6
python main.py 5 0.5 6
# Output: 5, 2.5, 1.25, 0.625, 0.3125, 0.15625

# Calculate GP with a1=100, r=1.1, n=12 (compound interest)
python main.py 100 1.1 12

# Calculate infinite series with a1=1, r=0.5
python main.py 1 0.5 inf
# Output: Sum = 2.0 (converges because |r| < 1)

# Calculate infinite series with a1=4, r=0.25
python main.py 4 0.25 inf
# Output: Sum = 5.333333

# Calculate infinite oscillating series with a1=1, r=-0.5
python main.py 1 -0.5 inf
# Output: Sum = 0.666667

# Using fractions as input
python main.py 1 1/2 5
# Output: GP with r=0.5, same as above

python main.py 3/4 2/3 6
# Output: GP starting at 0.75 with ratio 0.6667

python main.py 1 -1/3 inf
# Output: Infinite series with oscillating terms, Sum = 0.75
```

## Alternative Sum Calculator

When you know the **first term (a1)**, **last term (a_n)**, and **common ratio (r)** but don't know the number of terms, use the alternative sum calculator:

### Interactive Mode

```bash
python sum_main.py
```

### Command-Line Mode

```bash
python sum_main.py <a1> <an> <r>
```

**Examples:**

```bash
# Calculate sum with a1=2, an=162, r=3
python sum_main.py 2 162 3
# Calculates: Sum = 242, n = 5

# Calculate sum with a1=1, an=729, r=-3
python sum_main.py 1 729 -3
# Calculates: Sum = 547, n = 7

# Calculate sum with a1=100, an=3.125, r=0.5
python sum_main.py 100 3.125 0.5
# Calculates: Sum = 196.875, n = 6

# Using fractions
python sum_main.py 1 1/32 1/2
# Calculates: Sum = 1.96875, n = 6
```

**Features:**
- Automatically calculates the number of terms (n)
- Verifies the result using both alternative and standard formulas
- Displays the complete sequence
- Handles negative and fractional ratios

## GP Solver (Solve for Unknown Variables)

When you know 3 of the 4 main GP parameters (a1, r, n, S_n), use the solver to find the missing one:

### Solve for n (Number of Terms)

Given: a1, r, S_n → Find: n

```bash
python solver_main.py n <a1> <r> <sum>
```

**Examples:**

```bash
# Given a1=2, r=3, sum=242, find n
python solver_main.py n 2 3 242
# Output: n = 5

# Using fractions: a1=1, r=1/2, sum=1.9375
python solver_main.py n 1 1/2 1.9375
# Output: n = 5

# Special case r=1: a1=5, r=1, sum=50
python solver_main.py n 5 1 50
# Output: n = 10
```

### Solve for a1 (First Term)

Given: r, n, S_n → Find: a1

```bash
python solver_main.py a1 <r> <n> <sum>
```

**Examples:**

```bash
# Given r=3, n=5, sum=242, find a1
python solver_main.py a1 3 5 242
# Output: a1 = 2.0

# Using fractions: r=1/2, n=6, sum=1.96875
python solver_main.py a1 1/2 6 1.96875
# Output: a1 = 1.0
```

### Interactive Solver Mode

```bash
python solver_main.py
```

Provides an interactive menu to:
- Solve for n (given a1, r, S_n)
- Solve for a1 (given r, n, S_n)
- Automatic verification of solutions

## Project Structure

```
geometric-progression/
│
├── main.py                 # Standard GP calculator CLI
├── gp_calculator.py        # Core GP calculation module (uses a1, r, n)
├── sum_main.py             # Alternative sum calculator CLI
├── gp_sum_calculator.py    # Alternative sum module (uses a1, a_n, r)
├── solver_main.py          # GP solver CLI (solve for unknowns)
├── gp_solver.py            # GP solver module (solve for n, a1, etc.)
├── README.md               # Documentation
├── requirements.txt        # Dependencies (none required)
├── .gitignore              # Git ignore file
├── example.py              # Example demonstrating both calculators
├── test_infinite.py        # Tests for infinite series
└── test_fractions.py       # Tests for fraction inputs
```

## Module Usage

You can also import the modules in your own Python scripts:

### Standard GP Calculator

```python
from gp_calculator import GeometricProgression

# Create a finite geometric progression
gp = GeometricProgression(a1=2, r=3, n=5)

# Get the nth term
print(gp.get_nth_term())  # Last term: 162

# Get sum of all terms
print(gp.get_sum())  # Sum: 242

# Get the complete sequence
print(gp.get_sequence())  # [2, 6, 18, 54, 162]

# Get all information
info = gp.get_info()
print(info)

# Create an infinite geometric series
gp_infinite = GeometricProgression(a1=1, r=0.5, n=float('inf'))

# Get sum of infinite series
print(gp_infinite.get_sum())  # Sum: 2.0

# Get first 10 terms
print(gp_infinite.get_sequence(max_terms=10))
```

### Alternative Sum Calculator

```python
from gp_sum_calculator import GPSumCalculator

# Create calculator with first term, last term, and ratio
calc = GPSumCalculator(a1=2, an=162, r=3)

# Calculate sum using alternative formula
print(calc.calculate_sum())  # Sum: 242

# Get number of terms
print(calc.calculate_n())  # n: 5

# Get complete information with verification
info = calc.get_info()
print(info)
```

### GP Solver

```python
from gp_solver import solve_gp_for_n, solve_gp_for_a1

# Solve for n given a1, r, and sum
result = solve_gp_for_n(a1=2, r=3, sum_n=242)
print(f"n = {result['n']}")  # n = 5.0
print(f"Is integer: {result['is_integer']}")  # True

# Solve for a1 given r, n, and sum
result = solve_gp_for_a1(r=3, n=5, sum_n=242)
print(f"a1 = {result['a1']}")  # a1 = 2.0

# Both functions return verification data
print(result['verification'])
```

## Examples

### Example 1: Basic Geometric Progression
```
Input:
  a1 = 2
  r = 3
  n = 5

Output:
  Sequence: 2, 6, 18, 54, 162
  Sum: 242
  Product: 3,538,944
```

### Example 2: Decreasing Geometric Progression
```
Input:
  a1 = 100
  r = 0.5
  n = 8

Output:
  Sequence: 100, 50, 25, 12.5, 6.25, 3.125, 1.5625, 0.78125
  Sum: 199.21875
  Product: 23,841.86
```

### Example 3: Constant Sequence (r = 1)
```
Input:
  a1 = 7
  r = 1
  n = 10

Output:
  Sequence: 7, 7, 7, 7, 7, 7, 7, 7, 7, 7
  Sum: 70
  Product: 2.82475e+08
```

### Example 4: Infinite Converging Series
```
Input:
  a1 = 1
  r = 0.5
  n = ∞

Output:
  Sequence: 1, 0.5, 0.25, 0.125, 0.0625, ... (converging to 0)
  Sum (S_∞): 2.0
  Formula: S_∞ = a1 / (1 - r) = 1 / (1 - 0.5) = 2
  
Note: Only works when |r| < 1
```

## Applications

Geometric progressions are used in various real-world scenarios:
- **Finance**: Compound interest calculations
- **Biology**: Population growth models
- **Physics**: Radioactive decay
- **Computer Science**: Algorithm complexity analysis
- **Economics**: Investment returns
- **Mathematics**: Series and sequences

## Error Handling

The calculator includes comprehensive error handling:
- Validates that n is a positive integer or infinity
- **Validates convergence for infinite series**: Rejects |r| ≥ 1 for n = ∞
- Handles division by zero when r = 1
- Provides clear error messages for invalid inputs
- Graceful handling of keyboard interrupts (Ctrl+C)

## Requirements

- Python 3.6 or higher
- No external dependencies

## License

This project is open source and available for educational and commercial use.

## Author

Created for educational purposes to demonstrate geometric progression calculations.
