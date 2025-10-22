"""
Geometric Progression Calculator Module

This module provides functionality to calculate various properties of a geometric progression.
"""


class GeometricProgression:
    """
    A class to represent and calculate properties of a geometric progression.
    
    Attributes:
        a1 (float): The first term of the geometric progression
        r (float): The common ratio between consecutive terms
        n (int): The number of terms in the progression
    """
    
    def __init__(self, a1, r, n):
        """
        Initialize a geometric progression.
        
        Args:
            a1 (float): The first term
            r (float): The common ratio
            n (int or float): The number of terms (use float('inf') for infinite series)
            
        Raises:
            ValueError: If n is not a positive integer or infinity
            ValueError: If infinite series requested but |r| >= 1
        """
        import math
        
        self.a1 = float(a1)
        self.r = float(r)
        
        # Handle infinity
        if isinstance(n, float) and math.isinf(n):
            if abs(self.r) >= 1:
                raise ValueError("Infinite series only converges when |r| < 1")
            self.n = float('inf')
            self.is_infinite = True
        elif n <= 0:
            raise ValueError("Number of terms must be a positive integer or infinity")
        else:
            self.n = int(n)
            self.is_infinite = False
    
    def get_nth_term(self, term_number=None):
        """
        Calculate the nth term of the geometric progression.
        
        Formula: a_n = a1 * r^(n-1)
        
        Args:
            term_number (int, optional): Specific term number to calculate.
                                        If None, returns the last term.
        
        Returns:
            float: The value of the specified term, or 0 for infinite series (limit)
        """
        if self.is_infinite:
            if term_number is None:
                # For infinite series with |r| < 1, limit as n -> infinity is 0
                return 0.0
            else:
                return self.a1 * (self.r ** (term_number - 1))
        
        if term_number is None:
            term_number = self.n
        
        if term_number <= 0 or term_number > self.n:
            raise ValueError(f"Term number must be between 1 and {self.n}")
        
        return self.a1 * (self.r ** (term_number - 1))
    
    def get_sum(self):
        """
        Calculate the sum of the first n terms of the geometric progression.
        
        Formula:
            - If n = ∞ and |r| < 1: S = a1 / (1 - r)
            - If r ≠ 1: S_n = a1 * (r^n - 1) / (r - 1)
            - If r = 1: S_n = n * a1
        
        Returns:
            float: The sum of the first n terms (or infinite sum)
        """
        if self.is_infinite:
            # Infinite series: S = a1 / (1 - r) when |r| < 1
            return self.a1 / (1 - self.r)
        
        if abs(self.r - 1.0) < 1e-10:  # r ≈ 1
            return self.n * self.a1
        else:
            return self.a1 * (self.r ** self.n - 1) / (self.r - 1)
    
    def get_sequence(self, max_terms=100):
        """
        Generate the complete sequence of n terms.
        
        Args:
            max_terms (int): Maximum terms to generate for infinite series
        
        Returns:
            list: A list containing all n terms (or first max_terms for infinite series)
        """
        if self.is_infinite:
            # For infinite series, return first max_terms
            return [self.a1 * (self.r ** i) for i in range(max_terms)]
        return [self.a1 * (self.r ** i) for i in range(self.n)]
    
    def get_product(self):
        """
        Calculate the product of all n terms in the geometric progression.
        
        Formula: P = (a1)^n * r^(0+1+2+...+(n-1)) = (a1)^n * r^(n(n-1)/2)
        
        Returns:
            float: The product of all n terms, or None for infinite series
        """
        if self.is_infinite:
            # Product of infinite terms is not well-defined
            return None
        exponent_sum = (self.n * (self.n - 1)) // 2
        return (self.a1 ** self.n) * (self.r ** exponent_sum)
    
    def __str__(self):
        """String representation of the geometric progression."""
        if self.is_infinite:
            sequence = self.get_sequence(max_terms=10)
            seq_str = ", ".join(f"{term:.4f}" for term in sequence)
            return f"GP(a1={self.a1}, r={self.r}, n=∞): [{seq_str}, ...]"
        
        sequence = self.get_sequence()
        if len(sequence) <= 10:
            seq_str = ", ".join(f"{term:.4f}" for term in sequence)
        else:
            first_five = ", ".join(f"{term:.4f}" for term in sequence[:5])
            last_five = ", ".join(f"{term:.4f}" for term in sequence[-5:])
            seq_str = f"{first_five}, ..., {last_five}"
        
        return f"GP(a1={self.a1}, r={self.r}, n={self.n}): [{seq_str}]"
    
    def get_info(self):
        """
        Get comprehensive information about the geometric progression.
        
        Returns:
            dict: Dictionary containing all calculated properties
        """
        info = {
            'first_term': self.a1,
            'common_ratio': self.r,
            'number_of_terms': self.n if not self.is_infinite else 'infinity',
            'is_infinite': self.is_infinite,
            'sum': self.get_sum(),
        }
        
        if self.is_infinite:
            info['last_term'] = 0.0  # limit as n -> infinity
            info['product'] = None
            info['sequence'] = self.get_sequence(max_terms=20)
            info['note'] = 'Sequence shows first 20 terms only'
        else:
            info['last_term'] = self.get_nth_term()
            info['product'] = self.get_product()
            info['sequence'] = self.get_sequence()
        
        return info


def calculate_gp(a1, r, n):
    """
    Convenience function to create a GP and return its information.
    
    Args:
        a1 (float): The first term
        r (float): The common ratio
        n (int): The number of terms
    
    Returns:
        dict: Dictionary containing all calculated properties
    """
    gp = GeometricProgression(a1, r, n)
    return gp.get_info()
