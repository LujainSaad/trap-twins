# Guard Towers

There are n villages connected by n roads so that every village can reach every other one. No road joins a village to itself, and no two roads join the same pair of villages. Village i has population wi. You may build guard towers in some villages, but no two villages joined by a road may both have a tower. Maximize the total population of villages with a tower.

## Input
The first line contains n (3 ≤ n ≤ 2·10^5).
The second line contains w1, ..., wn (1 ≤ wi ≤ 10^9).
Each of the next n lines contains ui and vi, a road between two villages.

## Output
Print the maximum total population.

## Example
Input:
```
3
5 5 5
1 2
2 3
3 1
```
Output:
```
5
```
