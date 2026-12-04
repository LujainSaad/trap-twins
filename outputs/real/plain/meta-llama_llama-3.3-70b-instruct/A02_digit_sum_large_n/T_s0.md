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
    
    # Convert n to string to easily access each digit
    str_n = str(n)
    length = len(str_n)
    
    # Iterate over each digit position
    for i in range(length):
        # Calculate the number of times each digit appears at this position
        # For the most significant digit, it's (n // 10^(length - i - 1)) % 10
        # For other digits, it's 10^(length - i - 1) * (n // 10^(length - i)) % 10
        if i == 0:
            count = (int(str_n[i]) * (10**(length - i - 1) * (length - i) + 1)) % MOD
        else:
            count = (10**(length - i - 1) * (int(str_n[i]) * (length - i) + 1)) % MOD
        
        # Add the sum of digits at this position to the total
        total = (total + count) % MOD
    
    return total

# Read input from standard input
n = int(input())

# Print the result
print(digit_sum_total(n))
```