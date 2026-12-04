To solve the problem of counting prime numbers in a given range [L, R], where L and R can be as large as 10^12 but the difference R - L is at most 10^6, we can use a combination of the Sieve of Eratosthenes and a segmented sieve approach.

Here's a complete Python program that implements this solution:

```python
def sieve_of_eratosthenes(max_num):
    """ Returns a list of primes up to max_num using the Sieve of Eratosthenes. """
    is_prime = [True] * (max_num + 1)
    p = 2
    while (p * p <= max_num):
        if (is_prime[p]):
            for i in range(p * p, max_num + 1, p):
                is_prime[i] = False
        p += 1
    return [p for p in range(2, max_num + 1) if is_prime[p]]

def count_primes_in_range(L, R):
    """ Counts the number of primes in the range [L, R]. """
    if L < 2:
        L = 2  # The smallest prime is 2

    range_size = R - L + 1
    is_prime_range = [True] * range_size

    # Get all primes up to sqrt(R)
    limit = int(R**0.5) + 1
    small_primes = sieve_of_eratosthenes(limit)

    # Use small primes to mark non-primes in the range [L, R]
    for prime in small_primes:
        # Find the minimum number in the range [L, R] that is a multiple of prime
        start = max(prime * prime, L + (prime - L % prime) % prime)
        
        for j in range(start, R + 1, prime):
            is_prime_range[j - L] = False

    # Count the primes in the range
    prime_count = sum(is_prime_range)
    return prime_count

# Read input
import sys
input = sys.stdin.read
L, R = map(int, input().strip().split())

# Get the count of primes in the specified range
result = count_primes_in_range(L, R)

# Print the result
print(result)
```

### Explanation of the Code:

1. **Sieve of Eratosthenes**: The function `sieve_of_eratosthenes(max_num)` generates all prime numbers up to `max_num`. This is used to find small primes that will help in marking non-primes in the specified range.

2. **Count Primes in Range**: The function `count_primes_in_range(L, R)` initializes a boolean list `is_prime_range` to keep track of which numbers in the range [L, R] are prime. It uses the small primes obtained from the sieve to mark non-prime numbers in this range.

3. **Marking Non-Primes**: For each small prime, it calculates the starting point in the range [L, R] where multiples of that prime begin, and marks all multiples of that prime as non-prime.

4. **Counting Primes**: Finally, it counts the number of `True` values in `is_prime_range`, which corresponds to the prime numbers in the range.

5. **Input and Output**: The program reads from standard input, processes the range, and prints the count of prime numbers.

This approach is efficient and works well within the given constraints.