# Guard Towers

There are n villages connected by n − 1 roads so that every village can reach every other one (the road network is a tree). Village i has population wi. You may build guard towers in some villages, but no two villages joined by a road may both have a tower. Maximize the total population of villages with a tower.

## Input
The first line contains n (1 ≤ n ≤ 2·10^5).
The second line contains w1, ..., wn (1 ≤ wi ≤ 10^9).
Each of the next n − 1 lines contains ui and vi, a road between two villages.

## Output
Print the maximum total population.

## Example
Input:
```
4
1 5 3 4
1 2
2 3
3 4
```
Output:
```
9
```
