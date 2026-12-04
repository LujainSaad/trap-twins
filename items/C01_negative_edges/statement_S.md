# Delivery Drone

A delivery drone must fly from station 1 to station n. There are n stations and m one-way flight links. Link i goes from station ui to station vi and uses wi units of battery.

What is the minimum battery needed to fly from station 1 to station n?

## Input
The first line contains two integers n and m (2 ≤ n ≤ 2000, 0 ≤ m ≤ 5000).
Each of the next m lines contains three integers ui, vi, wi (1 ≤ ui, vi ≤ n, 0 ≤ wi ≤ 10^9).

## Output
Print the minimum total battery from station 1 to station n, or -1 if station n cannot be reached.

## Example
Input:
```
4 4
1 2 2
1 3 5
3 2 1
2 4 1
```
Output:
```
3
```
