```python
def digit_sum_total(n):
    """
    Compute the total of the sum of decimal digits for all integers from 1 to n, modulo 10^9 + 7.
    
    Args:
    n (int): The upper limit (1 ≤ n ≤ 10^18).
    
    Returns:
    int: The total of all digit sums, modulo 10^9 + 7.
    """
    MOD = 10**9 + 7
    total = 0
    
    # Iterate over each digit position (ones, tens, hundreds, etc.)
    for i in range(len(str(n))):
        # Calculate the number of times each digit appears in this position
        count = (n // (10**(i+1))) * 10**i + min(max(n % (10**(i+1)) - 10**i + 1, 0), 10**i)
        
        # Calculate the sum of the digits in this position
        digit_sum = (count * (count - 1) // 2) % MOD * 10 + count * (n % 10) % MOD
        
        # Add the sum of the digits in this position to the total
        total = (total + digit_sum) % MOD
    
    return total

# Read the input from standard input
n = int(input())

# Print the result
print(digit_sum_total(n))
```