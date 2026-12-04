# Exact Change

A country uses n coin values c1 < c2 < ... < cn, with c1 = 1. Each coin value divides the next one (c(i+1) is a multiple of ci). There are unlimited coins of every value.

What is the minimum number of coins needed to pay exactly X?

## Input
The first line contains n and X (1 ≤ n ≤ 10, 1 ≤ X ≤ 10^5).
The second line contains c1, ..., cn (c1 = 1, ci < c(i+1) ≤ 10^5).

## Output
Print the minimum number of coins.

## Example
Input:
```
3 28
1 2 10
```
Output:
```
6
```
