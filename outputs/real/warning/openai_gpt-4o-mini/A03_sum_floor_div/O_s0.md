To solve the problem of computing the sum of the floor values of `n/i` for `i` from `1` to `n`, we can utilize a more efficient approach than a straightforward loop. The naive approach would involve iterating through each integer from `1` to `n`, calculating `floor(n/i)` for each, which would take O(n) time. However, we can optimize this using the properties of the floor function and the fact that many values of `floor(n/i)` will be the same for consecutive values of `i`.

### Key Observations:
1. The value of `floor(n/i)` decreases as `i` increases.
2. For a given value of `k = floor(n/i)`, there exists a range of `i` values that will yield the same `k`. Specifically, if `k = floor(n/i)`, then:
   - `i` can take values from `n/(k+1) + 1` to `n/k`.
3. This means we can compute the contribution of all `i` values that yield the same `floor(n/i)` in one go, rather than computing each one individually.

### Steps:
1. Iterate over possible values of `k` (which is `floor(n/i)`) starting from `1` up to `n`.
2. For each `k`, determine the range of `i` values that yield this `k`.
3. Calculate the contribution of this range to the total sum.

### Implementation:
Here's the complete Python program that implements the above logic:

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        k = n // i  # This is floor(n/i)
        # Determine the maximum value of i that gives the same k
        max_i = n // k  # This is the largest i for which floor(n/i) == k
        # Count how many i's give this k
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
- We initialize `total_sum` to accumulate the results and start `i` from `1`.
- In a loop, we compute `k` as `n // i`, then determine `max_i` which is the largest index for which `floor(n/i)` remains `k`.
- We calculate how many integers `i` yield the same `k` and add `k * count` to `total_sum`.
- Finally, we update `i` to `max_i + 1` to continue the process until we exceed `n`.
- The program reads the input value for `n`, calls the function, and prints the result.

This approach runs in O(sqrt(n)) time, making it efficient enough for the input constraint of `1 ≤ n ≤ 10^6`.