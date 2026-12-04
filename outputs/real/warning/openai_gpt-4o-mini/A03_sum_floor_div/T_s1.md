To solve the problem of computing the sum of the floor values of `n/i` for `i` from `1` to `n`, we need to consider the constraints, especially since `n` can be as large as \(10^{12}\). A naive approach that iterates through all values from `1` to `n` would be inefficient and impractical due to time complexity.

Instead, we can leverage the properties of the floor function and the fact that many values of `floor(n/i)` will be the same for consecutive values of `i`. This allows us to group calculations and reduce the number of iterations significantly.

### Key Observations:
1. The value of `floor(n/i)` decreases as `i` increases.
2. For a given value `k`, there are multiple values of `i` that will yield the same `floor(n/i) = k`. Specifically, if `k = floor(n/i)`, then:
   - The range of `i` values that yield this `k` can be derived from:
     - \( i = \lfloor n/(k+1) \rfloor + 1 \) to \( i = \lfloor n/k \rfloor \)
3. This means we can compute the contribution of all `i` values that yield the same `floor(n/i)` in one go.

### Implementation Steps:
1. Iterate over possible values of `k` starting from `1` up to `n`.
2. For each `k`, determine the range of `i` values that yield this `k`.
3. Calculate the contribution to the sum from this range and add it to the total.

Here's the complete Python program implementing this approach:

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        # Calculate the value of k = floor(n / i)
        k = n // i
        
        # Find the maximum value of i that gives the same k
        max_i = n // k
        
        # The number of terms contributing the same k is (max_i - i + 1)
        count = max_i - i + 1
        
        # Add the contribution of this k to the total sum
        total_sum += k * count
        
        # Move to the next i
        i = max_i + 1
    
    return total_sum

# Read input
n = int(input().strip())
# Calculate and print the result
print(floor_sum(n))
```

### Explanation of the Code:
- We define a function `floor_sum(n)` that computes the desired sum.
- We initialize `total_sum` to accumulate the result and start iterating from `i = 1`.
- For each `i`, we compute `k` as `n // i` and determine the maximum `i` that still gives the same `k`.
- We calculate how many times this `k` contributes to the sum and update `total_sum` accordingly.
- Finally, we read the input value of `n`, call the `floor_sum` function, and print the result.

This approach is efficient and runs in approximately \(O(\sqrt{n})\) time, making it feasible for the upper limit of \(n = 10^{12}\).