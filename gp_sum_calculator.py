"""
Geometric Progression Sum Calculator (Alternative Formula)

This module calculates the sum of a GP using the first term, last term, and ratio.
Formula: S_n = (a_n * r - a1) / (r - 1)
"""

import math


class GPSumCalculator:
    """
    A class to calculate geometric progression sum using alternative formula.
    
    Attributes:
        a1 (float): The first term of the geometric progression
        an (float): The last (nth) term of the geometric progression
        r (float): The common ratio between consecutive terms
    """
    
    def __init__(self, a1, an, r):
        """
        Initialize a GP sum calculator.
        
        Args:
            a1 (float): The first term
            an (float): The last term
            r (float): The common ratio
            
        Raises:
            ValueError: If r = 1 or if inputs are inconsistent
        """
        if abs(r - 1.0) < 1e-10:
            raise ValueError("For r = 1, use S_n = n * a1. This calculator requires r ≠ 1")
        
        self.a1 = float(a1)
        self.an = float(an)
        self.r = float(r)
        
        # Validate that the terms are consistent
        if abs(a1) > 1e-10:  # Only check if a1 is not near zero
            calculated_n = self.calculate_n()
            if calculated_n is not None and calculated_n < 1:
                raise ValueError("Invalid GP: calculated number of terms is less than 1")
    
    def calculate_sum(self):
        """
        Calculate the sum of the geometric progression.
        
        Formula: S_n = (a_n * r - a1) / (r - 1)
        
        Returns:
            float: The sum of the geometric progression
        """
        return (self.an * self.r - self.a1) / (self.r - 1)
    
    def calculate_n(self):
        """
        Calculate the number of terms in the progression.
        
        From: a_n = a1 * r^(n-1)
        Solving for n: n = log(a_n / a1) / log(r) + 1
        
        Returns:
            int or None: The number of terms, or None if cannot be calculated
        """
        if abs(self.a1) < 1e-10 or abs(self.an) < 1e-10:
            return None
        
        if self.r <= 0:
            # For negative ratios, use the absolute value calculation
            if abs(self.r) > 1e-10:
                ratio = abs(self.an / self.a1)
                if ratio > 0:
                    n_float = math.log(ratio) / math.log(abs(self.r)) + 1
                    n = round(n_float)
                    # Verify the result
                    if abs(n_float - n) < 1e-6:
                        return n
            return None
        
        ratio = self.an / self.a1
        if ratio <= 0:
            return None
        
        n_float = math.log(ratio) / math.log(self.r) + 1
        n = round(n_float)
        
        # Verify the result is close to an integer
        if abs(n_float - n) < 1e-6:
            return n
        
        return None
    
    def get_sequence(self):
        """
        Generate the complete sequence if n can be determined.
        
        Returns:
            list or None: The sequence of terms, or None if n cannot be calculated
        """
        n = self.calculate_n()
        if n is None or n < 1:
            return None
        
        sequence = []
        for i in range(n):
            term = self.a1 * (self.r ** i)
            sequence.append(term)
        
        return sequence
    
    def verify_sum(self):
        """
        Verify the sum by comparing with the standard formula.
        
        Returns:
            dict: Contains 'alternative_formula_sum', 'standard_formula_sum', 
                  'difference', and 'verified' (boolean)
        """
        alt_sum = self.calculate_sum()
        
        n = self.calculate_n()
        if n is None:
            return {
                'alternative_formula_sum': alt_sum,
                'standard_formula_sum': None,
                'difference': None,
                'verified': False,
                'note': 'Cannot calculate n to verify with standard formula'
            }
        
        # Calculate using standard formula: S_n = a1 * (r^n - 1) / (r - 1)
        std_sum = self.a1 * (self.r ** n - 1) / (self.r - 1)
        
        difference = abs(alt_sum - std_sum)
        verified = difference < 1e-6
        
        return {
            'alternative_formula_sum': alt_sum,
            'standard_formula_sum': std_sum,
            'difference': difference,
            'verified': verified,
            'n': n
        }
    
    def get_info(self):
        """
        Get comprehensive information about the geometric progression.
        
        Returns:
            dict: Dictionary containing all calculated properties
        """
        info = {
            'first_term': self.a1,
            'last_term': self.an,
            'common_ratio': self.r,
            'sum': self.calculate_sum(),
            'number_of_terms': self.calculate_n(),
            'sequence': self.get_sequence()
        }
        
        # Add verification
        verification = self.verify_sum()
        info['verification'] = verification
        
        return info
    
    def __str__(self):
        """String representation of the GP sum calculation."""
        return f"GP(a1={self.a1}, a_n={self.an}, r={self.r}): Sum = {self.calculate_sum():.6f}"


def calculate_gp_sum(a1, an, r):
    """
    Convenience function to calculate GP sum.
    
    Args:
        a1 (float): The first term
        an (float): The last term
        r (float): The common ratio
    
    Returns:
        dict: Dictionary containing all calculated properties
    """
    calculator = GPSumCalculator(a1, an, r)
    return calculator.get_info()
