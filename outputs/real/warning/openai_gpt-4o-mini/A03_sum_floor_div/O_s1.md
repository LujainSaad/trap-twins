To solve the problem of calculating the sum of the floor values of `n/i` for `i` ranging from `1` to `n`, we can leverage the properties of integer division and the fact that the values of `floor(n/i)` will repeat for certain ranges of `i`. This allows us to optimize our approach significantly.

### Key Observations:
1. The value of `floor(n/i)` decreases as `i` increases.
2. For a given value `k = floor(n/i)`, there exists a range of `i` values that will yield the same `k`. Specifically, if `k = floor(n/i)`, then:
   - `i` can take values from `n/(k+1) + 1` to `n/k`.
3. This means we can compute the contribution of all `i` values that yield the same `floor(n/i)` in one go, rather than calculating each individually.

### Steps:
1. Iterate through possible values of `k` starting from `1` up to `n`.
2. For each `k`, determine the range of `i` values that yield this `k`.
3. Calculate the contribution of this range to the total sum.
4. Continue until `k` exceeds `n`.

### Implementation:
Here's the complete Python program that implements the above logic:

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        k = n // i  # This is floor(n/i)
        # The maximum value of j such that floor(n/j) == k
        j = n // k  # This is the largest j for which floor(n/j) == k
        
        # Count how many integers i are in the range [i, j]
        count = j - i + 1
        
        # Add the contribution of this range to the total sum
        total_sum += k * count
        
        # Move to the next range
        i = j + 1
    
    return total_sum

# Read input
n = int(input().strip())
# Calculate and print the result
print(floor_sum(n))
```

### Explanation of the Code:
- The function `floor_sum(n)` computes the desired sum.
- We initialize `total_sum` to accumulate the results and start iterating from `i = 1`.
- For each `i`, we calculate `k` as `floor(n/i)`.
- We then determine `j`, which is the largest index such that `floor(n/j)` equals `k`.
- The number of integers from `i` to `j` is `count`, and we multiply `k` by this count to get the contribution to the total sum.
- Finally, we update `i` to `j + 1` to continue the process until we exceed `n`.

### Complexity:
This approach runs in O(√n) time because the number of unique values of `k` is significantly less than `n`, making it efficient even for the upper limit of `n = 10^6`.