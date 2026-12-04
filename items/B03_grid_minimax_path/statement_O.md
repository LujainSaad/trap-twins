# Mountain Walk

A map is a grid with h rows and w columns. The cell in row r and column c has height g[r][c]. You start in the top-left cell and want to reach the bottom-right cell. In one step you move to a cell that shares a side with your current cell.

The cost of a walk is the sum of the heights of all cells on it, including the first and the last cell. Find the minimum possible cost.

## Input
The first line contains h and w (1 ≤ h, w ≤ 500).
Each of the next h lines contains w integers g[r][c] (0 ≤ g[r][c] ≤ 10^9).

## Output
Print the minimum cost.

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
