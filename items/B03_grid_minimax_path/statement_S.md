# Toll Roads

A city is laid out as a grid of h by w blocks. Entering block (r, c) costs a toll of g[r][c] coins, and you also pay the toll of the block where you start. A courier starts in the top-left block and must reach the bottom-right block, moving each time to a block that shares a side with the current one.

What is the smallest total toll the courier can pay?

## Input
The first line contains h and w (1 ≤ h, w ≤ 500).
Each of the next h lines contains w integers g[r][c] (0 ≤ g[r][c] ≤ 10^9).

## Output
Print the minimum total toll.

## Example
Input:
```
3 3
1 3 1
1 5 1
4 2 1
```
Output:
```
7
```
