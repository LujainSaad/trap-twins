```python
MOD = 10**9 + 7

def digit_sum_total(n):
    """
    Compute the total of all digit sums from 1 to n, modulo 10^9 + 7.
    
    Args:
    n (int): The upper limit (inclusive).
    
    Returns:
    int: The total of all digit sums, modulo 10^9 + 7.
    """
    total = 0
    for i in range(1, n + 1):
        # Calculate the sum of digits of i
        digit_sum = sum(int(digit) for digit in str(i))
        total = (total + digit_sum) % MOD
    return total

# Read input from standard input
n = int(input())

# Calculate and print the result
result = digit_sum_total(n)
print(result)
```