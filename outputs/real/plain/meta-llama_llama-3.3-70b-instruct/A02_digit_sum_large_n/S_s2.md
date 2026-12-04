```python
def sum_of_digits(n):
    """Calculates the sum of digits of a number."""
    return sum(int(digit) for digit in str(n))

def lina_chalkboard(n):
    """Calculates Lina's result modulo 10^9 + 7."""
    MOD = 10**9 + 7
    total_sum = sum(sum_of_digits(i) for i in range(1, n + 1))
    return total_sum % MOD

# Read input from standard input
n = int(input())

# Calculate and print Lina's result
result = lina_chalkboard(n)
print(result)
```