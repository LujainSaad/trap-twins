# Parking Meter

A street has n parking spots, numbered 1 to n, and each spot's meter starts at 0 coins. The city logs q events of two kinds:
- "1 p x": x coins are added to the meter of spot p (x may be negative for a refund).
- "2 l r": an auditor asks for the total in the meters of spots l to r.

## Input
The first line contains n and q (1 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5).
Each of the next q lines is an event "1 p x" (1 ≤ p ≤ n, −10^9 ≤ x ≤ 10^9) or "2 l r" (1 ≤ l ≤ r ≤ n). There is at least one event of the second kind.

## Output
For each event of the second kind, print the total on its own line.

## Example
Input:
```
5 4
1 2 5
2 1 3
1 5 2
2 2 5
```
Output:
```
5
7
```
