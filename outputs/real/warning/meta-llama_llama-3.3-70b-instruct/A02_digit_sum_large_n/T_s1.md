```python
def digit_sum_total(n):
    """
    Compute the total sum of decimal digits for all integers from 1 to n.
    
    Args:
    n (int): The upper limit (inclusive).
    
    Returns:
    int: The total sum of decimal digits modulo 10^9 + 7.
    """
    MOD = 10**9 + 7
    total = 0
    
    # Loop through each power of 10 (1, 10, 100, ...), which represents the place value
    for power in range(10):
        # Calculate the number of times each digit appears in the current place value
        count = (n // (10 ** (power + 1))) * (10 ** power) * (power + 1)
        
        # Calculate the remaining numbers that are not yet accounted for
        remaining = max(0, n % (10 ** (power + 1)) - (10 ** power))
        
        # Add the contribution of the current place value to the total
        total += (count + remaining) % MOD
    
    # Return the total sum modulo 10^9 + 7
    return total % MOD

# Read the input from standard input
n = int(input())

# Compute and print the result
result = digit_sum_total(n)
print(result)
```