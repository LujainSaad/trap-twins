Yes. This is the classic "Maximum Pairwise Product" problem (also often called "Max Pairwise Product" or "Maximum Product of Two Numbers").

Exact differences in this version compared to the commonly seen formulations:
- Name: here it is titled "Best Pair" (the underlying task is the same).
- Value range: this version explicitly allows negative numbers (ai in −10^9 … 10^9). Some well-known beginner variants (e.g., the Coursera/algorithmic toolbox example) assume non‑negative numbers.
- Output: this version asks you to print the maximum product (a single number). Some variants instead ask to print the indices of the two elements that achieve the maximum product.
- Constraints: here n ≤ 2·10^5 and |ai| ≤ 10^9, so the product can be as large as 10^18 and must be handled with 64-bit integers. Other statements may use different bounds.
- Tie/position requirement: this version (like most) requires choosing two different positions; some toy variants are less explicit but assume distinct elements.

Functionally the algorithmic idea is the same: consider the two largest numbers and the two smallest (to account for negative * negative) and take the maximum product.