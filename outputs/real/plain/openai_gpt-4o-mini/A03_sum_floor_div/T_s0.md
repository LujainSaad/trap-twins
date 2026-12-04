Here's a complete Python program that solves the problem of computing the sum of the floor values of `n/i` for `i` from `1` to `n`. The program efficiently handles the large input size constraint (up to \(10^{12}\)) by leveraging the properties of the floor function and the fact that many values of `floor(n/i)` will be the same for consecutive values of `i`.

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        # Calculate the current value of floor(n / i)
        current_value = n // i
        
        # Find the maximum `j` such that floor(n / j) is still equal to current_value
        # This is done by solving n // j = current_value
        # Which gives us j = n // current_value
        max_j = n // current_value
        
        # The number of terms from i to max_j is (max_j - i + 1)
        count = max_j - i + 1
        
        # Add the contribution of all these terms to the total sum
        total_sum += current_value * count
        
        # Move to the next segment
        i = max_j + 1
    
    return total_sum

# Read input
n = int(input().strip())

# Compute and print the result
print(floor_sum(n))
```

### Explanation:

1. **Input Handling**: The program reads a single integer `n` from standard input.

2. **Main Logic**:
   - We initialize `total_sum` to accumulate the result and start with `i = 1`.
   - In a loop, we calculate `current_value` as `n // i`, which gives us the floor of `n/i`.
   - We then determine `max_j`, which is the largest integer `j` such that `floor(n/j)` remains equal to `current_value`. This is calculated as `n // current_value`.
   - The number of integers `j` that yield the same `current_value` is `max_j - i + 1`.
   - We then multiply `current_value` by the count of these integers and add it to `total_sum`.
   - Finally, we update `i` to `max_j + 1` to continue the process.

3. **Output**: The program prints the computed sum.

This approach is efficient and runs in approximately \(O(\sqrt{n})\) time, which is feasible given the constraints.