To solve the problem of counting prime numbers in a given range [L, R], where L and R can be as large as 10^12 but the difference R - L is at most 10^6, we can use the Segmented Sieve algorithm. This approach allows us to efficiently find all prime numbers in the specified range without generating all primes up to R.

Here's the complete Python program that implements this solution:

```python
import sys
import math

def simple_sieve(limit):
    """ Returns a list of all primes up to the limit using the Sieve of Eratosthenes. """
    is_prime = [True] * (limit + 1)
    p = 2
    while (p * p <= limit):
        if (is_prime[p]):
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False
        p += 1
    return [p for p in range(2, limit + 1) if is_prime[p]]

def count_primes_in_range(L, R):
    """ Counts the number of prime numbers in the range [L, R]. """
    if L < 2:
        L = 2  # The smallest prime number is 2

    range_size = R - L + 1
    is_prime_range = [True] * range_size

    # Get all primes up to sqrt(R)
    limit = int(math.sqrt(R)) + 1
    primes = simple_sieve(limit)

    # Use the primes to mark non-primes in the range [L, R]
    for prime in primes:
        # Find the minimum number in the [L, R] range that is a multiple of prime
        start = max(prime * prime, L + (prime - L % prime) % prime)
        
        for j in range(start, R + 1, prime):
            is_prime_range[j - L] = False

    # Count the number of primes in the range
    prime_count = sum(is_prime_range)
    return prime_count

def main():
    input_line = sys.stdin.read().strip()
    L, R = map(int, input_line.split())
    result = count_primes_in_range(L, R)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Simple Sieve Function**: The `simple_sieve` function generates all prime numbers up to a given limit using the Sieve of Eratosthenes. This is used to find small primes that will help in marking non-primes in the larger range.

2. **Count Primes in Range**: The `count_primes_in_range` function initializes a boolean list to track which numbers in the range [L, R] are prime. It then uses the small primes obtained from the `simple_sieve` function to mark non-prime numbers in the specified range.

3. **Main Function**: The `main` function reads input values for L and R, calls the counting function, and prints the result.

### Usage:
To run this program, you would typically provide input through standard input. For example, you can run it in a terminal and provide input like `1 10`, and it will output `4`, which is the count of prime numbers (2, 3, 5, 7) in that range.