To solve the problem of calculating the sum of the floor values of `n/i` for `i` ranging from `1` to `n`, we need to consider the constraints, especially since `n` can be as large as \(10^{12}\). A naive approach that iterates through all values from `1` to `n` would be inefficient and infeasible due to time complexity.

Instead, we can utilize the properties of the floor function and the fact that the value of `floor(n/i)` remains constant for ranges of `i`. Specifically, for a given value of `k = floor(n/i)`, we can determine the range of `i` values that yield the same `k`. 

### Key Observations:
1. For a specific value of `k`, the range of `i` can be determined:
   - If `k = floor(n/i)`, then `i` must satisfy \( \frac{n}{k+1} < i \leq \frac{n}{k} \).
   - This means that for each `k`, we can find a range of `i` values that contribute the same `k` to the sum.

2. The maximum value of `k` is `n`, which occurs when `i = 1`, and the minimum value of `k` is `1`, which occurs when `i = n`.

### Efficient Calculation:
Using the above observations, we can iterate over possible values of `k` and calculate the contribution to the sum for each range of `i` values that yield that `k`.

Here’s the complete Python program implementing this logic:

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        # Calculate the value of k for the current i
        k = n // i
        
        # Find the maximum value of j such that floor(n/j) == k
        # This happens when j is in the range (n/(k+1), n/k]
        j = n // k
        
        # The number of integers from i to j is (j - i + 1)
        total_sum += k * (j - i + 1)
        
        # Move to the next segment
        i = j + 1
    
    return total_sum

# Read input
n = int(input().strip())
# Calculate and print the result
print(floor_sum(n))
```

### Explanation of the Code:
1. We initialize `total_sum` to accumulate the results and start with `i = 1`.
2. We enter a loop that continues until `i` exceeds `n`.
3. For each `i`, we compute `k = n // i`, which gives us the current floor value.
4. We then compute `j = n // k`, which tells us the maximum `i` that still gives the same `k`.
5. We calculate the contribution of all `i` values from the current `i` to `j` as `k * (j - i + 1)` and add it to `total_sum`.
6. Finally, we update `i` to `j + 1` to continue the process.

This approach efficiently computes the result in \(O(\sqrt{n})\) time, making it feasible for large values of `n` up to \(10^{12}\).