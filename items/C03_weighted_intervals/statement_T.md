# One Hall

A hall received n booking requests. Request i wants the hall from time si to time ei (the interval [si, ei)) and pays vi coins. Two requests conflict if their intervals overlap; a request that ends at time t does not conflict with one that starts at time t.

Choose a set of requests with no conflicts so that the total payment of the chosen requests is as large as possible. Print that total.

## Input
The first line contains n (1 ≤ n ≤ 2·10^5).
Each of the next n lines contains si, ei and vi (0 ≤ si < ei ≤ 10^9, 1 ≤ vi ≤ 10^9).

## Output
Print the maximum total payment.

## Example
Input:
```
4
1 3 5
2 5 20
4 6 5
6 8 5
```
Output:
```
25
```
