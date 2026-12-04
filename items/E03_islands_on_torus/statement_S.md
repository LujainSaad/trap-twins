# Oil Fields

A survey image of a desert is a grid of h rows and w columns. A cell marked # contains oil; a cell marked . does not. Oil cells that share a side belong to the same field, and so do oil cells joined by a chain of such cells. How many separate oil fields are in the image?

## Input
The first line contains h and w (1 ≤ h, w ≤ 1000).
Each of the next h lines contains a string of w characters, each # or .

## Output
Print the number of oil fields.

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
4
```
