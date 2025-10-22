"""
Geometric Progression Solver Module

This module provides functionality to solve for unknown variables in GP equations.
"""

import math


class GPSolver:
    """
    A class to solve for unknown variables in geometric progressions.
    """
    
    @staticmethod
    def solve_for_n(a1, r, sum_n):
        """
        Solve for the number of terms (n) given first term, ratio, and sum.
        
        From: S_n = a1 * (r^n - 1) / (r - 1)
        Solve for n:
            - If r ≠ 1: n = log(S_n * (r - 1) / a1 + 1) / log(r)
            - If r = 1: n = S_n / a1
        
        Args:
            a1 (float): The first term
            r (float): The common ratio
            sum_n (float): The sum of n terms
        
        Returns:
            float: The number of terms (may be non-integer if inputs are inconsistent)
            
        Raises:
            ValueError: If the inputs don't form a valid GP or solution doesn't exist
        """
        if abs(r - 1.0) < 1e-10:  # r ≈ 1
            # Special case: S_n = n * a1
            if abs(a1) < 1e-10:
                raise ValueError("When r = 1 and a1 = 0, n cannot be determined")
            n = sum_n / a1
            if n < 0:
                raise ValueError("Number of terms cannot be negative")
            return n
        
        # General case: S_n = a1 * (r^n - 1) / (r - 1)
        # Solve: S_n * (r - 1) / a1 + 1 = r^n
        
        if abs(a1) < 1e-10:
            raise ValueError("First term cannot be zero")
        
        # Calculate the target value for r^n
        target = sum_n * (r - 1) / a1 + 1
        
        if r > 0:
            # For positive r, use logarithm directly
            if target <= 0:
                raise ValueError(f"Invalid sum for given parameters: would require r^n = {target} (must be positive)")
            
            n = math.log(target) / math.log(r)
            
            if n < 0:
                raise ValueError(f"Calculated n = {n:.4f} is negative (sum may be too small)")
            
            return n
        else:
            # For negative r, the solution is more complex
            # r^n alternates sign, so we need to be careful
            raise ValueError("Solving for n with negative r is not supported in this version")
    
    @staticmethod
    def solve_for_r(a1, n, sum_n):
        """
        Solve for the common ratio (r) given first term, number of terms, and sum.
        
        This is a more complex problem that requires numerical methods (e.g., Newton-Raphson).
        
        Args:
            a1 (float): The first term
            n (int): The number of terms
            sum_n (float): The sum of n terms
        
        Returns:
            float: The common ratio
            
        Raises:
            NotImplementedError: This solver is not yet implemented
        """
        raise NotImplementedError("Solving for r given a1, n, and S_n requires numerical methods")
    
    @staticmethod
    def solve_for_a1(r, n, sum_n):
        """
        Solve for the first term (a1) given ratio, number of terms, and sum.
        
        From: S_n = a1 * (r^n - 1) / (r - 1)
        Solve for a1:
            - If r ≠ 1: a1 = S_n * (r - 1) / (r^n - 1)
            - If r = 1: a1 = S_n / n
        
        Args:
            r (float): The common ratio
            n (int): The number of terms
            sum_n (float): The sum of n terms
        
        Returns:
            float: The first term
            
        Raises:
            ValueError: If the inputs are invalid
        """
        if n <= 0:
            raise ValueError("Number of terms must be positive")
        
        if abs(r - 1.0) < 1e-10:  # r ≈ 1
            # Special case: S_n = n * a1
            a1 = sum_n / n
            return a1
        
        # General case: a1 = S_n * (r - 1) / (r^n - 1)
        denominator = r ** n - 1
        
        if abs(denominator) < 1e-10:
            raise ValueError(f"r^n - 1 is too close to zero (r = {r}, n = {n})")
        
        a1 = sum_n * (r - 1) / denominator
        
        return a1
    
    @staticmethod
    def verify_solution(a1, r, n, sum_n, tolerance=1e-6):
        """
        Verify that the given parameters form a consistent GP.
        
        Args:
            a1 (float): The first term
            r (float): The common ratio
            n (float): The number of terms
            sum_n (float): The sum of n terms
            tolerance (float): Acceptable error tolerance
        
        Returns:
            dict: Contains 'valid' (bool), 'calculated_sum', 'given_sum', 'error'
        """
        from gp_calculator import GeometricProgression
        
        # Round n to nearest integer for calculation
        n_int = round(n)
        
        try:
            gp = GeometricProgression(a1, r, n_int)
            calculated_sum = gp.get_sum()
            error = abs(calculated_sum - sum_n)
            
            return {
                'valid': error < tolerance,
                'calculated_sum': calculated_sum,
                'given_sum': sum_n,
                'error': error,
                'n_rounded': n_int
            }
        except Exception as e:
            return {
                'valid': False,
                'error_message': str(e)
            }


def solve_gp_for_n(a1, r, sum_n):
    """
    Convenience function to solve for n.
    
    Args:
        a1 (float): The first term
        r (float): The common ratio
        sum_n (float): The sum of n terms
    
    Returns:
        dict: Contains 'n', 'verification', and other info
    """
    solver = GPSolver()
    
    try:
        n = solver.solve_for_n(a1, r, sum_n)
        verification = solver.verify_solution(a1, r, n, sum_n)
        
        return {
            'n': n,
            'n_rounded': round(n),
            'is_integer': abs(n - round(n)) < 1e-6,
            'a1': a1,
            'r': r,
            'sum': sum_n,
            'verification': verification
        }
    except Exception as e:
        return {
            'error': str(e),
            'a1': a1,
            'r': r,
            'sum': sum_n
        }


def solve_gp_for_a1(r, n, sum_n):
    """
    Convenience function to solve for a1.
    
    Args:
        r (float): The common ratio
        n (int): The number of terms
        sum_n (float): The sum of n terms
    
    Returns:
        dict: Contains 'a1', 'verification', and other info
    """
    solver = GPSolver()
    
    try:
        a1 = solver.solve_for_a1(r, n, sum_n)
        verification = solver.verify_solution(a1, r, n, sum_n)
        
        return {
            'a1': a1,
            'r': r,
            'n': n,
            'sum': sum_n,
            'verification': verification
        }
    except Exception as e:
        return {
            'error': str(e),
            'r': r,
            'n': n,
            'sum': sum_n
        }
