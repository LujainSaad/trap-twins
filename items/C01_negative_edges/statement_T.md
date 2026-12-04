# Road to the Capital

There are n cities numbered 1 to n and m one-way roads. Road i goes from city ui to city vi and takes wi minutes. Some roads pass through time zones, so wi may be negative. It is guaranteed that there is no cycle of roads with a negative total time.

Find the minimum time to travel from city 1 to city n.

## Input
The first line contains two integers n and m (2 ≤ n ≤ 2000, 0 ≤ m ≤ 5000).
Each of the next m lines contains three integers ui, vi, wi (1 ≤ ui, vi ≤ n, −10^9 ≤ wi ≤ 10^9).

## Output
Print the minimum travel time from city 1 to city n, or -1 if city n cannot be reached.

## Example
Input:
```
4 4
1 2 2
1 3 5
3 2 -4
2 4 1
```
Output:
```
2
```
