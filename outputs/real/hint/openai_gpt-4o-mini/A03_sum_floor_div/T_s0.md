To solve the problem of calculating the sum of the floor values of `n/i` for `i` from `1` to `n`, we need to consider the constraints, especially since `n` can be as large as \(10^{12}\). A direct approach that iterates through all values from `1` to `n` would be inefficient and infeasible due to time complexity.

Instead, we can leverage the properties of the floor function and the fact that many values of `floor(n/i)` will be the same for consecutive values of `i`. This allows us to group calculations and significantly reduce the number of iterations.

Here's a breakdown of the approach:
1. For each integer `k` from `1` to `n`, compute how many integers `i` yield the same value of `floor(n/i)`.
2. For a given value `v = floor(n/i)`, we can determine the range of `i` values that yield this `v`.
3. Specifically, if `v = floor(n/i)`, then `i` must satisfy:
   - \( \frac{n}{v+1} < i \leq \frac{n}{v} \)
4. This means we can calculate the contribution to the sum from all `i` in this range in one go.

The following Python program implements this approach:

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        # Calculate the value of floor(n / i)
        v = n // i
        
        # Find the maximum `j` such that floor(n / j) is still `v`
        # This is done by solving n // j = v, which gives j = n // v
        j = n // v
        
        # The number of terms from i to j is (j - i + 1)
        # Each of these terms contributes `v` to the sum
        total_sum += v * (j - i + 1)
        
        # Move to the next segment
        i = j + 1
    
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(floor_sum(n))
```

### Explanation of the Code:
1. **Function Definition**: The `floor_sum` function computes the required sum.
2. **Looping through `i`**: We start from `i = 1` and continue until `i` exceeds `n`.
3. **Calculating `v`**: For each `i`, we calculate `v = n // i`.
4. **Finding `j`**: We find the maximum `j` such that `floor(n/j)` remains equal to `v`.
5. **Updating the Sum**: We calculate how many times `v` contributes to the sum from `i` to `j` and update `total_sum`.
6. **Moving to the Next Segment**: We set `i` to `j + 1` to process the next segment of `i` values.

This approach efficiently computes the result in \(O(\sqrt{n})\) time, which is feasible for \(n\) up to \(10^{12}\).