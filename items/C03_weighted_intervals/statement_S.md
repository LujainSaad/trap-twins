# Busy Satellite

A satellite camera can take only one photo job at a time. There are n jobs; job i needs the camera from moment si until moment ei (the interval [si, ei)). A job that ends at moment t and a job that starts at moment t can both be done.

What is the largest number of jobs the camera can complete?

## Input
The first line contains n (1 ≤ n ≤ 2·10^5).
Each of the next n lines contains si and ei (0 ≤ si < ei ≤ 10^9).

## Output
Print the maximum number of jobs.

## Example
Input:
```
4
1 3
2 5
4 6
6 8
```
Output:
```
3
```
