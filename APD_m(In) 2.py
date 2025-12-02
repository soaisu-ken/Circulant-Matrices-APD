#!/usr/bin/env python3
"""
Alternating Power Differences (APD) for the Identity Matrix I_n

APD_m(n) = Σ_{σ ∈ S_n} sgn(σ) · fix(σ)^m

Author: Kenichi Takemura
"""

from itertools import permutations
from typing import List, Tuple


def sign_of_permutation(perm: Tuple[int, ...]) -> int:
    """Compute sign(σ) via inversion count."""
    inv = 0
    n = len(perm)
    for i in range(n):
        for j in range(i + 1, n):
            if perm[i] > perm[j]:
                inv += 1
    return 1 if inv % 2 == 0 else -1


def fixed_points(perm: Tuple[int, ...]) -> int:
    """Number of fixed points of permutation σ."""
    return sum(1 for i, x in enumerate(perm) if i == x)


def apd(n: int, max_m: int = 20) -> List[int]:
    """
    Compute the *non-normalized* APD sequence:
        APD_m(n) = Σ_{σ ∈ S_n} sgn(σ) · fix(σ)^m

    Parameters
    ----------
    n : int
        Order of S_n.
    max_m : int
        Number of powers m = 1,2,... to compute.

    Returns
    -------
    List[int]
        The APD values for m = 1..max_m.
    """
    if n <= 0:
        raise ValueError("n must be positive")

    perms = list(permutations(range(n)))

    result = []
    for m in range(1, max_m + 1):
        total = sum(sign_of_permutation(σ) * (fixed_points(σ) ** m) 
                    for σ in perms)
        result.append(total)
    return result


def print_table(start_n=2, end_n=8, terms=10):
    """Clean printout for inspection."""
    print("Non-normalized APD_m(n) table")
    print("=" * 60)
    print(f"{'n':>3} | {'first nonzero m':>14} | APD_{'{'}n-1{'}'} | sequence")
    print("-" * 60)

    for n in range(start_n, end_n + 1):
        seq = apd(n, max_m=terms+5)
        # find first non-zero
        first_m = next((m for m, v in enumerate(seq, 1) if v != 0), None)
        val_at_n1 = seq[n-2] if n >= 2 else None

        disp = ", ".join(map(str, seq[:terms]))
        ok = "✓" if first_m == n-1 else "✗"

        print(f"{n:3} | {first_m:>5} (=?{n-1}) {ok:>3} | {val_at_n1:>8} | {disp}")
    print("=" * 60)


def main():
    print("Computing non-normalized APD for I_n...")
    print_table(start_n=2, end_n=10, terms=12)
    print("Done.")


if __name__ == "__main__":
    main()
