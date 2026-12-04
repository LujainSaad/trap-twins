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

However, this approach may not work for large inputs due to memory constraints. A more efficient approach would be to use a segmented sieve or a prime-counting function like the Meissel-Mertens function.

Here's an alternative approach using a segmented sieve:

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

def segmented_sieve(L, R):
    """Create a sieve for the range [L, R]."""
    limit = int(math.sqrt(R)) + 1
    primes = sieve_of_eratosthenes(limit)
    sieve = [True] * (R - L + 1)
    
    for prime in range(2, limit):
        if primes[prime]:
            start = max(2, (L + prime - 1) // prime) * prime - L
            for multiple in range(start, R - L + 1, prime):
                sieve[multiple] = False
    return sieve

def count_primes_in_range(L, R):
    """Count the prime numbers in the range [L, R]."""
    # Create a sieve for the range [L, R]
    sieve = segmented_sieve(L, R)
    
    # Count the prime numbers in the range [L, R]
    count = 0
    for num in range(R - L + 1):
        if sieve[num] and num + L > 1:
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

This approach is more memory-efficient and can handle larger inputs.