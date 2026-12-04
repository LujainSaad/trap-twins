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

However, this approach is not efficient for large inputs because it creates a sieve up to R, which can be very large. A more efficient approach is to use a segmented sieve, which only creates a sieve up to the square root of R and then uses this sieve to count the prime numbers in the range [L, R].

Here is a more efficient version of the program:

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
    sieve = sieve_of_eratosthenes(int(math.sqrt(R)) + 1)
    
    # Create a boolean array for the range [L, R]
    is_prime = [True] * (R - L + 1)
    
    # Mark the multiples of each prime number in the range [L, R]
    for prime in range(2, len(sieve)):
        if sieve[prime]:
            # Calculate the first multiple of prime that is greater than or equal to L
            first_multiple = max(2, (L + prime - 1) // prime) * prime
            # Mark the multiples of prime in the range [L, R]
            for multiple in range(first_multiple, R + 1, prime):
                is_prime[multiple - L] = False
    
    # Count the prime numbers in the range [L, R]
    count = 0
    for i in range(R - L + 1):
        if is_prime[i] and L + i > 1:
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

This version of the program is more efficient because it only creates a sieve up to the square root of R, which is much smaller than R. It then uses this sieve to count the prime numbers in the range [L, R].