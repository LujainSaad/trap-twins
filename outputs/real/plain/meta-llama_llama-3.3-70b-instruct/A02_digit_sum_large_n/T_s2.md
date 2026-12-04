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
    
    # Iterate over each digit position (ones, tens, hundreds, etc.)
    for i in range(len(str(n))):
        # Calculate the number of times each digit appears in this position
        for digit in range(10):
            # Calculate the number of times this digit appears in the current position
            count = (n // (10**(i+1))) * (10**i) + min(max(n % (10**(i+1)) - digit * (10**i), 0), 10**i)
            # Add the contribution of this digit to the total sum
            total = (total + digit * count) % MOD
    
    return total

# Read the input from standard input
n = int(input())

# Compute and print the result
print(digit_sum_total(n))
```