To solve the problem of calculating the sum of the floor values of `n/i` for `i` ranging from `1` to `n`, we need to consider the constraints carefully. Given that `n` can be as large as \(10^{12}\), a direct approach that iterates through all integers from `1` to `n` would be inefficient and infeasible due to time complexity.

Instead, we can take advantage of the properties of the floor function and the fact that many values of `floor(n/i)` will be the same for consecutive values of `i`. This allows us to group calculations and reduce the number of iterations significantly.

### Key Observations:
1. The value of `floor(n/i)` decreases as `i` increases.
2. For a given value `k = floor(n/i)`, we can determine the range of `i` values that yield the same `k`.
3. Specifically, if `k = floor(n/i)`, then:
   - The maximum `i` for which `floor(n/i) = k` is `n/k`.
   - The minimum `i` for which `floor(n/i) = k` is `n/(k+1) + 1`.

Using these observations, we can compute the sum in a more efficient manner by iterating over the possible values of `k` instead of `i`.

### Implementation:
Here's the complete Python program that implements this approach:

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        # Calculate the current value of k
        k = n // i
        
        # Calculate the maximum index j where floor(n/j) will still be k
        j = n // k
        
        # The number of times k contributes to the sum is (j - i + 1)
        total_sum += k * (j - i + 1)
        
        # Move to the next segment
        i = j + 1
    
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = floor_sum(n)
    print(result)
```

### Explanation of the Code:
1. **Function Definition**: We define a function `floor_sum(n)` that computes the desired sum.
2. **Loop**: We start with `i = 1` and continue until `i` exceeds `n`.
3. **Calculate `k`**: For each `i`, we calculate `k = n // i`.
4. **Determine Range**: We find `j = n // k`, which gives us the maximum `i` for which `floor(n/i)` equals `k`.
5. **Sum Contribution**: We add `k * (j - i + 1)` to the total sum, which accounts for all `i` values from `i` to `j` contributing the same `k`.
6. **Update `i`**: We set `i` to `j + 1` to continue to the next segment.
7. **Output**: Finally, we read the input, call the function, and print the result.

This approach efficiently computes the sum in \(O(\sqrt{n})\) time, making it feasible for large values of `n` up to \(10^{12}\).