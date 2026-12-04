```python
import math

def count_lonely_numbers(n):
    """
    Count the number of lonely numbers (prime numbers) up to n.
    
    Args:
    n (int): The upper limit.
    
    Returns:
    int: The number of lonely numbers.
    """
    # Initialize a boolean array, prime, of size n+1
    prime = [True] * (n + 1)
    prime[0] = prime[1] = False
    
    # Iterate from 2 to sqrt(n)
    for p in range(2, int(math.sqrt(n)) + 1):
        # If p is a prime, mark as composite all the multiples of p
        if prime[p]:
            for i in range(p * p, n + 1, p):
                prime[i] = False
    
    # Count all prime numbers in the list
    count = sum(1 for is_prime in prime if is_prime)
    
    return count

# Read input from standard input
n = int(input())

# Print the result to standard output
print(count_lonely_numbers(n))
```