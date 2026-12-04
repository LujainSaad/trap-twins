Here's a complete Python 3 program that solves the problem of computing the power sum \( (a^0 + a^1 + a^2 + ... + a^{n-1}) \mod m \):

```python
def power_sum(a, n, m):
    if a == 0:
        # If a is 0, the only term is a^0 which is 1
        return 1 % m
    
    total_sum = 0
    current_power = 1  # This will hold a^i for i from 0 to n-1
    
    for i in range(n):
        total_sum = (total_sum + current_power) % m
        current_power = (current_power * a) % m  # Update to a^(i+1)
    
    return total_sum

if __name__ == "__main__":
    import sys
    input_data = sys.stdin.read().strip()
    a, n, m = map(int, input_data.split())
    result = power_sum(a, n, m)
    print(result)
```

### Explanation:
1. **Function Definition**: The function `power_sum(a, n, m)` computes the sum of powers of `a` from `0` to `n-1`, modulo `m`.
2. **Handling Special Case**: If `a` is `0`, the only term in the sum is \( a^0 \) which equals `1`. Thus, we return `1 % m`.
3. **Loop for Power Calculation**: We initialize `total_sum` to `0` and `current_power` to `1` (which represents \( a^0 \)). We then loop from `0` to `n-1`, adding `current_power` to `total_sum` and updating `current_power` to the next power of `a` modulo `m`.
4. **Input Handling**: The program reads input directly from standard input, splits it into integers, and calls the `power_sum` function.
5. **Output**: Finally, it prints the result.

### Complexity:
- The time complexity of this solution is \( O(n) \), which is efficient given the constraints. Each power is computed in constant time due to the modulo operation.