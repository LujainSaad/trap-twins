To solve the problem of counting prime numbers in a given range [L, R], where L and R can be as large as 10^12 and the difference R - L can be at most 10^6, we can use a technique called the "Segmented Sieve". This approach is efficient for large ranges and allows us to find primes in a specific interval without generating all primes up to R.

Here's a step-by-step breakdown of the approach:

1. **Sieve of Eratosthenes**: First, we will generate all prime numbers up to the square root of R. This is because any non-prime number in the range [L, R] must have at least one prime factor less than or equal to √R.

2. **Segmented Sieve**: Using the primes obtained from the first step, we will mark non-prime numbers in the range [L, R]. We will create a boolean array that represents whether each number in the range is prime.

3. **Count the Primes**: Finally, we will count the numbers that remain marked as prime in our boolean array.

Here is the complete Python program implementing this approach:

```python
import sys
import math

def sieve_of_eratosthenes(max_num):
    is_prime = [True] * (max_num + 1)
    p = 2
    while (p * p <= max_num):
        if (is_prime[p]):
            for i in range(p * p, max_num + 1, p):
                is_prime[i] = False
        p += 1
    return [p for p in range(2, max_num + 1) if is_prime[p]]

def count_primes_in_range(L, R):
    if L < 2:
        L = 2  # The smallest prime is 2

    range_size = R - L + 1
    is_prime_range = [True] * range_size

    # Get all primes up to sqrt(R)
    limit = int(math.sqrt(R)) + 1
    primes = sieve_of_eratosthenes(limit)

    # Mark non-primes in the range [L, R]
    for prime in primes:
        # Find the minimum number in the [L, R] range that is a multiple of prime
        start = max(prime * prime, L + (prime - L % prime) % prime)

        for j in range(start, R + 1, prime):
            is_prime_range[j - L] = False

    # Count the primes in the range
    prime_count = sum(is_prime_range)
    return prime_count

# Read input
input_line = sys.stdin.read().strip()
L, R = map(int, input_line.split())

# Get the count of primes in the range [L, R]
result = count_primes_in_range(L, R)

# Print the result
print(result)
```

### Explanation of the Code:
- The `sieve_of_eratosthenes` function generates all primes up to a specified maximum using the Sieve of Eratosthenes.
- The `count_primes_in_range` function initializes a boolean array for the range [L, R] and marks non-prime numbers based on the primes found.
- The program reads input values for L and R, processes them to count the primes in the specified range, and prints the result.

This solution is efficient and works well within the given constraints.