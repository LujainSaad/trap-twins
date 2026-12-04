# Maze Runner

A maze is a grid of h rows and w columns. You start in the top-left cell and want to reach the bottom-right cell. In one move you go to a free cell that shares a side or a corner with your cell; a diagonal move is allowed even when both cells beside it are walls. Find the minimum number of moves.

## Input
The first line contains h and w (1 ≤ h, w ≤ 1000).
Each of the next h lines contains w characters, each . (free) or # (wall). The top-left and bottom-right cells are free.

## Output
Print the minimum number of moves, or −1 if the bottom-right cell cannot be reached.

## Example
Input:
```
3 3
.#.
#.#
.#.
```
Output:
```
2
```
