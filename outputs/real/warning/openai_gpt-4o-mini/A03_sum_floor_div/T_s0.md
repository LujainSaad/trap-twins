To solve the problem of calculating the sum of the floor values of `n/i` for `i` from `1` to `n`, we need to consider the constraints, especially since `n` can be as large as \(10^{12}\). A direct approach that iterates through all integers from `1` to `n` would be inefficient and infeasible due to time complexity.

Instead, we can leverage the properties of the floor function and the fact that many values of `floor(n/i)` will be the same for consecutive values of `i`. This allows us to group calculations and reduce the number of iterations significantly.

### Key Observations:
1. The value of `floor(n/i)` decreases as `i` increases.
2. For a given value `k = floor(n/i)`, we can determine the range of `i` values that yield the same `k`.
3. Specifically, if `k = floor(n/i)`, then:
   - `i` must be in the range `[n/(k+1), n/k]`.
   - This means that for each `k`, we can calculate how many `i` values correspond to that `k` and multiply `k` by the count of those `i` values.

### Implementation Steps:
1. Start with `i = 1` and calculate `floor(n/i)`.
2. Determine the maximum `i` for which `floor(n/i)` remains the same.
3. Sum the contributions of all such ranges until `i` exceeds `n`.

Here is the complete Python program implementing this approach:

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        # Calculate the current floor value
        current_floor_value = n // i
        
        # Find the maximum `i` for which `floor(n/i)` is the same
        max_i = n // current_floor_value
        
        # Count how many `i` values yield the same floor value
        count = max_i - i + 1
        
        # Add the contribution of this range to the total sum
        total_sum += current_floor_value * count
        
        # Move to the next range
        i = max_i + 1
    
    return total_sum

# Read input
n = int(input().strip())
# Compute and print the result
print(floor_sum(n))
```

### Explanation of the Code:
- We define a function `floor_sum(n)` that computes the desired sum.
- We initialize `total_sum` to accumulate the result and start iterating from `i = 1`.
- For each `i`, we compute `current_floor_value` as `n // i`.
- We then find `max_i`, which is the largest `i` for which `floor(n/i)` remains `current_floor_value`.
- We calculate how many integers `i` fall within this range and multiply the `current_floor_value` by this count to get the contribution to the total sum.
- Finally, we update `i` to `max_i + 1` to continue the process until `i` exceeds `n`.

This approach is efficient and runs in \(O(\sqrt{n})\) time complexity, making it suitable for the upper limit of \(n = 10^{12}\).