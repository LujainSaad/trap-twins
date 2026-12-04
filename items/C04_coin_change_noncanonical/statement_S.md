# Stamp Collector

A post office sells stamps of n different values s1 < s2 < ... < sn, with s1 = 1, and each value divides the next one. A letter needs stamps worth exactly X in total. What is the smallest number of stamps that does this? The office has unlimited stamps of each value.

## Input
The first line contains n and X (1 ≤ n ≤ 10, 1 ≤ X ≤ 10^5).
The second line contains s1, ..., sn (s1 = 1, si < s(i+1) ≤ 10^5).

## Output
Print the minimum number of stamps.

## Example
Input:
```
3 28
1 2 10
```
Output:
```
6
```
