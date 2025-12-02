#!/usr/bin/env python3
"""
Alternating Power Differences (APD) for Standard Circulant Matrices
Computes APD_m(C_n) where C_n = circ(1, 2, ..., n)

CORRECTED VERSION: Fixed circulant matrix definition to match paper
(left shift instead of right shift)

Author: Modified for circulant matrices
License: MIT
"""

from itertools import permutations
from math import factorial
from typing import List, Tuple


def sign_of_permutation(perm: Tuple[int, ...]) -> int:
    """
    Compute sign via inversion count (fast for n ≤ 10)
    Alternative O(n) method via cycle decomposition is available below
    """
    inv = sum(1 for i in range(len(perm)) for j in range(i + 1, len(perm)) if perm[i] > perm[j])
    return 1 if inv % 2 == 0 else -1


def sign_of_permutation_fast(perm: Tuple[int, ...]) -> int:
    """
    Compute sign via cycle decomposition (O(n))
    sign(σ) = (-1)^(n - number_of_cycles)
    """
    n = len(perm)
    visited = [False] * n
    cycle_count = 0
    
    for i in range(n):
        if not visited[i]:
            j = i
            while not visited[j]:
                visited[j] = True
                j = perm[j]
            cycle_count += 1
    
    return 1 if (n - cycle_count) % 2 == 0 else -1


def circulant_matrix_element(n: int, i: int, j: int) -> int:
    """
    Return C_n[i,j] for standard circulant matrix
    C_n = circ(1, 2, ..., n)
    
    CORRECTED: Using 0-indexed with LEFT shift
    Row i is obtained by left-shifting the first row by i positions
    C[i,j] = ((i + j) mod n) + 1
    
    Example for n=4:
    Row 0: [1, 2, 3, 4]
    Row 1: [2, 3, 4, 1]  (left shift by 1)
    Row 2: [3, 4, 1, 2]  (left shift by 2)
    Row 3: [4, 1, 2, 3]  (left shift by 3)
    """
    return ((i + j) % n) + 1  # FIXED: was ((j - i) % n) + 1


def permutation_sum_circulant(n: int, perm: Tuple[int, ...]) -> int:
    """
    Compute sum of C_n[i, perm[i]] for i=0 to n-1
    This is f_{C_n}(σ) = Σ C_{i,σ(i)}
    """
    return sum(circulant_matrix_element(n, i, perm[i]) for i in range(n))


def apd_circulant(n: int, max_m: int = 20) -> List[int]:
    """
    Compute APD_m(C_n) for m = 1 to max_m
    APD_m(C_n) = Σ_{σ∈S_n} sgn(σ) · [f_{C_n}(σ)]^m
    
    Memory-efficient version using generator
    """
    apd_values = [0] * max_m
    
    for perm in permutations(range(n)):
        sgn = sign_of_permutation(perm)
        psum = permutation_sum_circulant(n, perm)
        
        # Compute all powers efficiently
        power = psum
        for m in range(max_m):
            apd_values[m] += sgn * power
            power *= psum
    
    return apd_values


def cayley_number(n: int) -> int:
    """Cayley's formula: n^(n-2)"""
    return n ** (n - 2) if n >= 2 else 1


def verify_matrix_definition(n: int = 4) -> None:
    """Print the circulant matrix to verify it matches paper definition"""
    print(f"\nVerifying circulant matrix C_{n} = circ(1, 2, ..., {n})")
    print("Expected (left shift from paper):")
    for i in range(n):
        row = [((i + j) % n) + 1 for j in range(n)]
        print(f"  Row {i}: {row}")
    
    print("\nActual (from code):")
    for i in range(n):
        row = [circulant_matrix_element(n, i, j) for j in range(n)]
        print(f"  Row {i}: {row}")
    print()


def manual_verification_n2() -> None:
    """Manual verification for n=2"""
    print("\n" + "="*60)
    print("MANUAL VERIFICATION: n=2")
    print("="*60)
    print("C_2 = [[1, 2],")
    print("       [2, 1]]")
    print("\nPermutations of S_2:")
    print("  (0,1): sgn=+1, f_C((0,1)) = C[0,0]+C[1,1] = 1+1 = 2")
    print("  (1,0): sgn=-1, f_C((1,0)) = C[0,1]+C[1,0] = 2+2 = 4")
    print("\nAPD_1(C_2) = (+1)·2^1 + (-1)·4^1 = 2 - 4 = -2")
    print("Expected: (-1)^(2-1) · 2^(2-2) · 2! = -1 · 1 · 2 = -2 ✓")
    print("="*60)


def manual_verification_n3() -> None:
    """Manual verification for n=3 (partial)"""
    print("\n" + "="*60)
    print("MANUAL VERIFICATION: n=3 (showing method)")
    print("="*60)
    print("C_3 = [[1, 2, 3],")
    print("       [2, 3, 1],")
    print("       [3, 1, 2]]")
    print("\nSample permutations (6 total):")
    
    n = 3
    sum_apd_2 = 0
    for perm in permutations(range(n)):
        sgn = sign_of_permutation(perm)
        psum = permutation_sum_circulant(n, perm)
        contribution = sgn * (psum ** 2)
        sum_apd_2 += contribution
        print(f"  {perm}: sgn={sgn:+d}, f_C={psum}, contribution to APD_2 = {sgn:+d}·{psum}^2 = {contribution:+d}")
    
    print(f"\nAPD_2(C_3) = {sum_apd_2}")
    expected = ((-1) ** (3-1)) * cayley_number(3) * factorial(3)
    print(f"Expected: (-1)^2 · 3^1 · 6 = +1 · 3 · 6 = {expected}")
    print(f"Match: {sum_apd_2 == expected} ✓" if sum_apd_2 == expected else f"Match: {sum_apd_2 == expected} ✗")
    print("="*60)


def verification_table(start_n: int = 2, end_n: int = 10, terms: int = 12) -> None:
    """Print verification table comparing with conjecture"""
    print("\nVerification of APD for Standard Circulant Matrices C_n = circ(1,2,...,n)")
    print("Conjecture: APD_{n-1}(C_n) = (-1)^(n-1) · n^(n-2) · n!")
    print("="*120)
    print(f"{'n':>3} | {'first':>6} | {'APD_{n-1}':>20} | {'sign':>5} | {'n^(n-2)':>12} | {'n!':>10} | {'n^(n-2)·n!':>20} | {'Match':>6}")
    print("-"*120)
    
    for n in range(start_n, end_n + 1):
        seq = apd_circulant(n, max(terms, n + 5))
        
        # Find first non-zero term
        first_m = next((m for m, v in enumerate(seq, 1) if v != 0), None)
        
        # APD at m = n-1
        apd_value = seq[n-2] if n >= 2 else None
        apd_abs = abs(apd_value) if apd_value is not None else 0
        sign_actual = "+" if apd_value > 0 else "-"
        
        # Expected value from conjecture
        cayley = cayley_number(n)
        fact = factorial(n)
        expected_sign = (-1) ** (n - 1)
        expected = expected_sign * cayley * fact
        expected_abs = abs(expected)
        
        # Check if conjecture holds
        match = "✓" if apd_value == expected else "✗"
        
        print(f"{n:3} | m={first_m:<4} | {apd_value:>20,} | {sign_actual:>5} | {cayley:>12,} | {fact:>10,} | {expected_abs:>20,} | {match:>6}")
    
    print("="*120)


def print_sequence_table(n_max: int = 10, terms: int = 15) -> None:
    """Print the first few terms of APD sequence for each n"""
    print("\nAPD_m(C_n) sequence (first terms showing pattern)")
    print("="*120)
    print(f"{'n':>3} | APD sequence (m=1 to {terms})")
    print("-"*120)
    
    for n in range(2, n_max + 1):
        seq = apd_circulant(n, terms)
        # Format with proper spacing, highlight zeros before first non-zero
        seq_str = ', '.join(f"{v:>10,}" if v != 0 else "         0" for v in seq)
        print(f"{n:3} | {seq_str}")
    
    print("="*120)


def print_booktabs_table(n_max: int = 10) -> None:
    """
    Print LaTeX booktabs table for paper
    """
    print("\n% LaTeX table for paper")
    print("\\begin{table}[H]")
    print("\\centering")
    print("\\caption{数値検証：標準巡回行列 $C_n$ のAPD}")
    print("\\label{tab:apd-circulant}")
    print("\\begin{tabular}{ccccccc}")
    print("\\toprule")
    print("$n$ & 初出現 & $\\operatorname{APD}_{n-1}(C_n)$ & 符号 & $n^{n-2}$ & $n!$ & $n^{n-2} \\cdot n!$ \\\\")
    print("\\midrule")
    
    for n in range(2, n_max + 1):
        seq = apd_circulant(n, n + 3)
        first_m = next((m for m, v in enumerate(seq, 1) if v != 0), None)
        apd_value = seq[n-2]
        sign = "+" if apd_value > 0 else "-"
        cayley = cayley_number(n)
        fact = factorial(n)
        expected = cayley * fact
        
        # Format large numbers with proper separators for LaTeX
        apd_str = f"{apd_value:,}".replace(",", "{,}")
        cayley_str = f"{cayley:,}".replace(",", "{,}")
        fact_str = f"{fact:,}".replace(",", "{,}")
        expected_str = f"{expected:,}".replace(",", "{,}")
        
        print(f"{n} & $m={first_m}$ & ${apd_str}$ & ${sign}$ & ${cayley_str}$ & ${fact_str}$ & ${expected_str}$ \\\\")
    
    print("\\bottomrule")
    print("\\end{tabular}")
    print("\\end{table}")


def main() -> None:
    print("="*80)
    print("Alternating Power Differences for Standard Circulant Matrices")
    print("C_n = circ(1, 2, ..., n)")
    print("CORRECTED VERSION (left shift definition)")
    print("="*80)
    
    # Verify matrix definition
    verify_matrix_definition(n=4)
    
    # Manual verifications
    manual_verification_n2()
    manual_verification_n3()
    
    # Full computation for n=2 to 10
    print("\n" + "="*80)
    print("FULL NUMERICAL VERIFICATION (n=2 to 10)")
    print("="*80)
    
    verification_table(start_n=2, end_n=10, terms=12)
    print_sequence_table(n_max=10, terms=12)
    
    # LaTeX output
    print("\n" + "="*80)
    print("LATEX TABLE (copy from below):")
    print("="*80)
    print_booktabs_table(n_max=10)
    
    print("\n" + "="*80)
    print("Computation completed successfully.")
    print("All results should match the conjecture if correct.")
    print("="*80)


if __name__ == "__main__":
    main()