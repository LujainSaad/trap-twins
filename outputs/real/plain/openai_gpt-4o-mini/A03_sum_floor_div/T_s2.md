Here's a complete Python program that solves the problem of calculating the sum of the floor values of `n/i` for `i` from `1` to `n`. Given the constraints, we need to ensure that our solution is efficient, especially since `n` can be as large as \(10^{12}\).

The key observation is that the value of `floor(n/i)` remains constant for ranges of `i`. This allows us to compute the sum in a more efficient manner by grouping these ranges together.

Here's the complete program:

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        # Calculate the value of floor(n / i)
        value = n // i
        
        # Find the maximum `j` such that floor(n / j) == value
        # This happens until j = n // value
        max_j = n // value
        
        # Count how many times this value contributes
        count = max_j - i + 1
        
        # Add the contribution of this value to the total sum
        total_sum += value * count
        
        # Move to the next range
        i = max_j + 1
    
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = floor_sum(n)
    print(result)
```

### Explanation of the Code:
1. **Function Definition**: The `floor_sum(n)` function computes the required sum.
2. **Loop through `i`**: We start with `i = 1` and continue until `i` exceeds `n`.
3. **Calculate `value`**: For each `i`, we compute `value = n // i`, which is the floor division of `n` by `i`.
4. **Determine Range**: We find the maximum `j` such that `floor(n / j)` remains equal to `value`. This is done using `max_j = n // value`.
5. **Count Contributions**: The number of integers `j` that yield the same `value` is `count = max_j - i + 1`.
6. **Update Total Sum**: We add the contribution of this range to `total_sum`.
7. **Advance `i`**: We set `i` to `max_j + 1` to move to the next range.
8. **Input Handling**: The program reads input from standard input and prints the result.

This approach efficiently computes the sum in \(O(\sqrt{n})\) time complexity, making it feasible for large values of `n` up to \(10^{12}\).