Here's a complete Python program that solves the problem of computing the sum of the floor values of `n/k` for `k` from `1` to `n`. The program efficiently handles the large input size constraint (up to \(10^{12}\)) by utilizing the properties of integer division and grouping terms.

```python
def floor_sum(n):
    total_sum = 0
    k = 1
    
    while k <= n:
        # Calculate the maximum value of k for which floor(n/k) is the same
        # This is when n // k is the same for a range of k values
        v = n // k
        # The maximum k for which floor(n/k) == v
        max_k = n // v
        
        # Add the contribution of all k from current k to max_k
        total_sum += v * (max_k - k + 1)
        
        # Move to the next k
        k = max_k + 1
    
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = floor_sum(n)
    print(result)
```

### Explanation:
1. **Function Definition**: The `floor_sum` function computes the required sum.
2. **Loop through k**: We start from `k = 1` and continue until `k` exceeds `n`.
3. **Calculate v**: For each `k`, we calculate `v = n // k`, which gives us the floor value.
4. **Determine Range**: We find the maximum `k` (`max_k`) for which `floor(n/k)` remains the same as `v`. This is done using `max_k = n // v`.
5. **Sum Contribution**: We add the contribution of all integers from `k` to `max_k` to the total sum. The contribution is `v * (max_k - k + 1)`.
6. **Update k**: We then update `k` to `max_k + 1` to continue the process.
7. **Input and Output**: The program reads an integer from standard input and prints the result.

This approach is efficient and runs in approximately \(O(\sqrt{n})\) time, making it suitable for the upper limit of \(n = 10^{12}\).