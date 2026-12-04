To solve the problem of counting prime numbers in a given range [L, R], we can utilize the Sieve of Eratosthenes algorithm to efficiently find all prime numbers up to the square root of R. We will then use this information to mark non-prime numbers in the range [L, R].

Here's a complete Python program that implements this approach:

```python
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
        L = 2
    
    range_size = R - L + 1
    is_prime_range = [True] * range_size
    
    # Find all primes up to sqrt(R)
    limit = int(R**0.5) + 1
    primes = sieve_of_eratosthenes(limit)
    
    # Mark non-primes in the range [L, R]
    for prime in primes:
        # Find the minimum number in the range [L, R] that is a multiple of prime
        start = max(prime*prime, L + (prime - L % prime) % prime)
        
        for j in range(start, R + 1, prime):
            is_prime_range[j - L] = False
    
    # Count the number of primes in the range
    return sum(is_prime_range)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    L, R = map(int, input().strip().split())
    result = count_primes_in_range(L, R)
    print(result)
```

### Explanation of the Code:

1. **Sieve of Eratosthenes Function**: This function generates all prime numbers up to a given maximum number (`max_num`). It initializes a list `is_prime` to keep track of prime status and iteratively marks non-prime numbers.

2. **Count Primes in Range Function**: This function counts the number of primes in the specified range [L, R].
   - It adjusts L to be at least 2 since 1 is not a prime number.
   - It creates a boolean list `is_prime_range` to represent the primality of each number in the range.
   - It computes all primes up to the square root of R using the sieve function.
   - For each prime, it marks its multiples in the range [L, R] as non-prime.

3. **Main Block**: This part reads the input values for L and R, calls the counting function, and prints the result.

### Complexity:
- The sieve runs in O(n log log n) for generating primes up to √R.
- The marking of non-primes in the range [L, R] is efficient due to the limited size of R - L (up to 10^6).

This program efficiently counts the number of primes in the specified range and handles the constraints provided in the problem statement.