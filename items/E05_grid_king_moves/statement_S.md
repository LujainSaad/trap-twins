# Office Delivery

An office floor is a grid of h rows and w columns; some cells are walls. A robot starts at the top-left cell with a package for the bottom-right cell. Each move takes it to a free cell sharing a side with its current cell. What is the fewest moves it needs?

## Input
The first line contains h and w (1 ≤ h, w ≤ 1000).
Each of the next h lines contains w characters, each . (free) or # (wall). The top-left and bottom-right cells are free.

## Output
Print the minimum number of moves, or −1 if the bottom-right cell cannot be reached.

## Example
Input:
```
3 3
...
.#.
...
```
Output:
```
4
```
