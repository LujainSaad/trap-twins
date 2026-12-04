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
    for i in range(18):  # 18 is the maximum number of digits in a 10^18 number
        # Calculate the number of times each digit appears in this position
        count = (n // (10**(i+1))) * (10**i) + max(0, min(10**i - 1, n % (10**(i+1)) - (10**i - 1)))
        
        # Calculate the sum of digits in this position
        digit_sum = (count * (count + 1) // 2) % MOD * (10**i) % MOD
        
        # Add the sum of digits in this position to the total
        total = (total + digit_sum) % MOD
    
    return total

# Read input from standard input
n = int(input())

# Compute and print the total sum of decimal digits
print(digit_sum_total(n))
```