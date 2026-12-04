Here's a complete Python 3 program that solves the problem of computing the power sum \( (a^0 + a^1 + a^2 + ... + a^{n-1}) \mod m \):

```python
def power_sum(a, n, m):
    if n == 0:
        return 0
    total_sum = 0
    current_power = 1  # This represents a^0 initially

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
1. **Function Definition**: The function `power_sum(a, n, m)` calculates the sum of powers of `a` from `0` to `n-1`, taking the result modulo `m`.
2. **Initial Conditions**: It initializes `total_sum` to `0` and `current_power` to `1` (which is \( a^0 \)).
3. **Loop**: It iterates from `0` to `n-1`, adding the current power to the total sum and then updating the current power to the next power of `a`, all while taking modulo `m` to prevent overflow.
4. **Input Handling**: The program reads input from standard input, splits it into integers `a`, `n`, and `m`, and calls the `power_sum` function.
5. **Output**: Finally, it prints the result.

### Usage:
To run this program, you can provide input in the specified format. For example, if you input `2 4 100`, it will output `15`, which is the correct result for the given example.