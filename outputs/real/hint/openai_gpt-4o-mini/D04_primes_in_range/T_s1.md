To solve the problem of counting prime numbers in a given range [L, R], where L and R can be very large (up to 10^12) but the difference (R - L) is at most 10^6, we can utilize the Segmented Sieve algorithm. This approach is efficient for finding primes in a specific range, especially when the upper limit is large.

Here's the complete Python program that implements this solution:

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
        L = 2  # The smallest prime number is 2

    range_size = R - L + 1
    is_prime_range = [True] * range_size

    # Get all primes up to sqrt(R)
    limit = int(R**0.5) + 1
    primes = sieve_of_eratosthenes(limit)

    # Mark non-primes in the range [L, R]
    for prime in primes:
        # Find the minimum number in the [L, R] range that is a multiple of prime
        start = max(prime*prime, L + (prime - L % prime) % prime)
        for j in range(start, R + 1, prime):
            is_prime_range[j - L] = False

    # Count the primes in the range
    prime_count = sum(is_prime_range)
    return prime_count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    L, R = map(int, input().strip().split())
    result = count_primes_in_range(L, R)
    print(result)
```

### Explanation of the Code:
1. **Sieve of Eratosthenes**: The function `sieve_of_eratosthenes(max_num)` generates all prime numbers up to `max_num`. This is used to find small primes that will help mark non-prime numbers in the larger range.

2. **Count Primes in Range**: The function `count_primes_in_range(L, R)` initializes a boolean list `is_prime_range` to track which numbers in the range [L, R] are prime. It uses the small primes obtained from the sieve to mark non-prime numbers in this range.

3. **Marking Non-Primes**: For each prime, it calculates the starting point in the range [L, R] where multiples of that prime begin and marks those indices as non-prime.

4. **Counting Primes**: Finally, it counts the number of `True` values in `is_prime_range`, which indicates the count of prime numbers in the specified range.

5. **Input/Output Handling**: The program reads input directly from standard input and prints the result.

This approach is efficient and works well within the constraints provided, allowing us to handle large values of L and R effectively.