# Counter Board

An array a1, ..., an starts with all zeros. Process q queries of two kinds:
- "1 p x": add x to ap.
- "2 l r": print a_l + ... + a_r.

## Input
The first line contains n and q (1 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5).
Each of the next q lines is a query "1 p x" (1 ≤ p ≤ n, −10^9 ≤ x ≤ 10^9) or "2 l r" (1 ≤ l ≤ r ≤ n). There is at least one query of the second kind.

## Output
For each query of the second kind, print the sum on its own line.

## Example
Input:
```
5 4
1 2 5
2 1 3
1 5 2
2 2 5
```
Output:
```
5
7
```
