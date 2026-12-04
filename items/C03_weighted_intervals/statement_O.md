# One Hall

A hall received n booking requests. Request i wants the hall from time si to time ei (the interval [si, ei)). Two requests conflict if their intervals overlap; a request that ends at time t does not conflict with one that starts at time t.

Choose a set of requests with no conflicts so that the number of chosen requests is as large as possible. Print that number.

## Input
The first line contains n (1 ≤ n ≤ 2·10^5).
Each of the next n lines contains si and ei (0 ≤ si < ei ≤ 10^9).

## Output
Print the maximum number of requests.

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
