# Alternating Power Differences (APD) Numerical Verification

This repository contains the Python code used to generate the numerical evidence for the paper: **"Determinants and Alternating Power Differences in Circulant Matrices: A Conjecture on Unification via Cayley Numbers."**

The code calculates the **Alternating Power Difference (APD)**, a new invariant in linear algebra, and verifies the conjectured explicit formulas for the **Standard Circulant Matrix** $C_n = \text{circ}(1, 2, \dots, n)$ and the **Identity Matrix** $I_n$.

<div align="center">
  <img src="https://img.shields.io/badge/Language-Python%203-blue?style=for-the-badge&logo=python" alt="Python 3">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License: MIT">
</div>

---

## 📁 File Structure

| File Name | Description | Paper Reference |
| :--- | :--- | :--- |
| `circulant_apd.py` | Program A: Computes the APD for the standard circulant matrix $C_n$. | Theorem 2.2, Conjecture 3.2 (Primary Numerical Verification) |
| `identity_apd.py` | Program B: Computes the APD for the identity matrix $I_n$. | Section 4 (Comparison with the Identity Matrix) |
| `README.md` | This document. | - |

---

## ✨ Program A: `circulant_apd.py` (Standard Circulant Matrix)

This program calculates the Alternating Power Difference $\text{APD}_m(C_n)$ for the standard circulant matrix $C_n$ and verifies the key conjecture.

### 🔢 Verified Conjecture

The primary conjecture verified by this program is:

$$\text{APD}_{n-1}(C_n) = (-1)^{T_n} \cdot n^{n-2} \cdot n!$$

where $T_n = n(n+1)/2$ is the $n$-th triangular number.

### 🚀 How to Run

```bash
python3 circulant_apd.py
````

### 📋 Output

The execution outputs several verification checks, including the matrix definition, manual checks for small $n$, and a LaTeX-formatted verification table matching the data presented in the paper (Table 3.1).

-----

## ✨ Program B: `identity_apd.py` (Identity Matrix)

This program calculates the APD for the identity matrix $I_n$. Since the permutation sum for $I_n$ is equal to the number of fixed points $\text{fix}(\sigma)$, this APD calculates the alternating sum of powers of fixed points.

### 🔢 Verified Conjecture

The conjecture verified by this program is:

$$\text{APD}_{n-1}(I_n) = n!$$

### 🚀 How to Run

```bash
python3 identity_apd.py
```

### 📋 Output

The execution outputs the APD sequence based on fixed points and verifies the value $n!$ at the first non-zero order ($m=n-1$).

-----

## ⚠️ Important Note on Performance

The calculation relies on brute-force enumeration over all permutations of $S_n$, resulting in a time complexity proportional to $O(n!)$. The computational time increases exponentially with $n$.

| $n$ | $n!$ (Number of Permutations) | Recommended Environment |
| :--- | :--- | :--- |
| $\le 10$ | $3,628,800$ | Standard PC (a few seconds) |
| $\le 11$ | $39,916,800$ | Standard PC (tens of seconds) |
| $\ge 12$ | $479,001,600 \dots$ | HPC or long-running computation required |

**Numerical verification is strongly recommended for $n \le 10$.**

-----

## 🛠️ Requirements and Environment

  * **Language:** Python 3.x
  * **Dependencies:** Standard Python libraries only (`itertools`, `math`, `typing`).

-----

## 📜 License

This project is released under the **MIT License**. Please refer to the `LICENSE` file (if provided) for details.

```
```