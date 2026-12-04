# Office Party

A company has n employees. Their reporting lines form a tree: there are n − 1 pairs (ui, vi) where one of the two is the direct manager of the other, and the whole company is connected. Employee i adds fun fi to a party. The organizer will not invite an employee together with his or her direct manager. What is the maximum total fun of the invited employees?

## Input
The first line contains n (1 ≤ n ≤ 2·10^5).
The second line contains f1, ..., fn (1 ≤ fi ≤ 10^9).
Each of the next n − 1 lines contains ui and vi, a manager pair.

## Output
Print the maximum total fun.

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
