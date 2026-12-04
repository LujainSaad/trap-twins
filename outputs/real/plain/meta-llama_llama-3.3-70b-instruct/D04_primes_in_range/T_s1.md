```python
import math

def sieve_of_eratosthenes(n):
    """Create a sieve of Eratosthenes up to n."""
    sieve = [True] * (n + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers
    for current_prime in range(2, int(math.sqrt(n)) + 1):
        if sieve[current_prime]:
            for multiple in range(current_prime * current_prime, n + 1, current_prime):
                sieve[multiple] = False
    return sieve

def count_primes_in_range(L, R):
    """Count the prime numbers in the range [L, R]."""
    # Create a sieve up to R
    sieve = sieve_of_eratosthenes(R)
    
    # Count the prime numbers in the range [L, R]
    count = 0
    for num in range(L, R + 1):
        if sieve[num]:
            count += 1
    return count

def main():
    # Read the input
    L, R = map(int, input().split())
    
    # Count the prime numbers in the range [L, R]
    count = count_primes_in_range(L, R)
    
    # Print the result
    print(count)

if __name__ == "__main__":
    main()
```

However, the above solution may not work for large inputs because it tries to create a sieve up to `R`, which can be very large. 

A more efficient solution would be to use a segmented sieve, which only creates a sieve up to the square root of `R` and then uses this sieve to find the prime numbers in the range `[L, R]`.

Here is a more efficient solution:

```python
import math

def sieve_of_eratosthenes(n):
    """Create a sieve of Eratosthenes up to n."""
    sieve = [True] * (n + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers
    for current_prime in range(2, int(math.sqrt(n)) + 1):
        if sieve[current_prime]:
            for multiple in range(current_prime * current_prime, n + 1, current_prime):
                sieve[multiple] = False
    return sieve

def count_primes_in_range(L, R):
    """Count the prime numbers in the range [L, R]."""
    # Create a sieve up to the square root of R
    sqrt_R = int(math.sqrt(R)) + 1
    sieve = sieve_of_eratosthenes(sqrt_R)
    
    # Create a boolean array, prime, of size R - L + 1
    prime = [True] * (R - L + 1)
    
    # Iterate over the primes in the sieve
    for p in range(2, sqrt_R):
        if sieve[p]:
            # Find the first multiple of p in the range [L, R]
            first_multiple = max(2, (L + p - 1) // p) * p
            # Mark the multiples of p as not prime
            for i in range(first_multiple, R + 1, p):
                prime[i - L] = False
    
    # Count the prime numbers in the range [L, R]
    count = 0
    for i in range(R - L + 1):
        if prime[i] and L + i > 1:
            count += 1
    return count

def main():
    # Read the input
    L, R = map(int, input().split())
    
    # Count the prime numbers in the range [L, R]
    count = count_primes_in_range(L, R)
    
    # Print the result
    print(count)

if __name__ == "__main__":
    main()
```