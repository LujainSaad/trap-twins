Here's a complete Python program that solves the "Last One Standing" problem using an efficient approach. The program reads an integer `n` from standard input, simulates the elimination process, and outputs the number of the last person remaining in the circle.

```python
def last_one_standing(n):
    # Using the Josephus problem solution for k=2
    if n == 1:
        return 1
    else:
        # Josephus position for k=2 can be calculated using the formula:
        # J(n) = (J(n-1) + 2) % n for n > 1
        # where J(1) = 0 (0-indexed)
        # We need to convert it to 1-indexed by adding 1 at the end.
        last_position = 0  # J(1) = 0 in 0-indexed
        for i in range(2, n + 1):
            last_position = (last_position + 2) % i
        return last_position + 1  # Convert to 1-indexed

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation:
1. **Josephus Problem**: This problem is a classic example of the Josephus problem where every second person is eliminated. The solution can be derived using a recursive relation or an iterative approach.
2. **Base Case**: For `n = 1`, the last person standing is obviously person 1.
3. **Iterative Calculation**: For each number of people from 2 to `n`, we calculate the position of the last person standing using the formula derived from the Josephus problem.
4. **Output**: Finally, we convert the 0-indexed result to a 1-indexed result by adding 1 before printing.

This program efficiently handles the maximum constraint of `n` up to `10^6` due to its linear time complexity.