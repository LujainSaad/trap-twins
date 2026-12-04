To solve the problem of calculating the sum of the floor values of `n/i` for `i` ranging from `1` to `n`, we need to consider the constraints, especially since `n` can be as large as \(10^{12}\). A naive approach that iterates through all values from `1` to `n` would be inefficient and infeasible due to time complexity.

Instead, we can leverage the properties of the floor function and the fact that many values of `floor(n/i)` will be the same for ranges of `i`. This allows us to compute the sum more efficiently by grouping these ranges.

Here's the step-by-step breakdown of the approach:

1. **Identify Ranges**: For a given value of `k = floor(n/i)`, we can find the range of `i` values that yield the same `k`. Specifically, if `k = floor(n/i)`, then:
   - `i` can range from `n/(k+1) + 1` to `n/k`.
   
2. **Calculate Contributions**: For each unique value of `k`, calculate how many `i` values correspond to that `k` and multiply by `k` to get the contribution to the sum.

3. **Iterate Over Unique Values**: Instead of iterating through all `i`, we can iterate over the unique values of `k` and compute the contributions directly.

Here is the complete Python program implementing this logic:

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        # Calculate the value of k for the current i
        k = n // i
        
        # Find the maximum i that gives the same k
        max_i = n // k
        
        # Count how many integers i are there from current i to max_i
        count = max_i - i + 1
        
        # Add the contribution of this k to the total sum
        total_sum += k * count
        
        # Move to the next range
        i = max_i + 1
    
    return total_sum

# Read input
n = int(input().strip())
# Calculate and print the result
print(floor_sum(n))
```

### Explanation of the Code:
- The function `floor_sum(n)` computes the required sum.
- We initialize `total_sum` to accumulate the results and start with `i = 1`.
- In a loop, we calculate `k` as `n // i` and determine the maximum `i` (`max_i`) that gives the same `k`.
- We calculate the count of integers from `i` to `max_i` and update `total_sum` with the contribution from this range.
- Finally, we update `i` to `max_i + 1` to continue to the next range.
- The program reads an integer `n` from standard input and prints the computed sum.

This approach is efficient and runs in approximately \(O(\sqrt{n})\) time, making it suitable for the input limits provided.