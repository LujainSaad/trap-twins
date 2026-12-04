# Islands

A map is a grid of h rows and w columns. Each cell is land (#) or water (.). The map is drawn on the surface of a donut: the left edge is glued to the right edge, and the top edge is glued to the bottom edge. So cell (r, 1) shares a side with cell (r, w), and cell (1, c) shares a side with cell (h, c). Two land cells belong to the same island if you can walk from one to the other through land cells, each step going to a cell that shares a side with the current one. Count the islands.

## Input
The first line contains h and w (1 ≤ h, w ≤ 1000).
Each of the next h lines contains a string of w characters, each # or .

## Output
Print the number of islands.

## Example
Input:
```
4 5
##..#
#...#
.....
#.##.
```
Output:
```
2
```
