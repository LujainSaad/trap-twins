To solve the problem of counting prime numbers in a given range [L, R], we can use the Sieve of Eratosthenes algorithm, which is efficient for generating a list of prime numbers. Given the constraints (with R up to 10^12 and R - L up to 10^6), we will implement a segmented sieve approach.

Here's the complete Python program that accomplishes this:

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
        L = 2
    
    range_size = R - L + 1
    is_prime_range = [True] * range_size
    
    # Get all primes up to sqrt(R)
    limit = int(math.sqrt(R)) + 1
    primes = sieve_of_eratosthenes(limit)
    
    for prime in primes:
        # Find the minimum number in the [L, R] range that is a multiple of prime
        start = max(prime * prime, L + (prime - L % prime) % prime)
        
        for j in range(start, R + 1, prime):
            is_prime_range[j - L] = False
    
    return sum(is_prime_range)

if __name__ == "__main__":
    input_line = sys.stdin.read().strip()
    L, R = map(int, input_line.split())
    result = count_primes_in_range(L, R)
    print(result)
```

### Explanation of the Code:

1. **Sieve of Eratosthenes**: The function `sieve_of_eratosthenes(max_num)` generates all prime numbers up to `max_num`. This is used to find small primes that will help in marking non-prime numbers in the specified range.

2. **Count Primes in Range**: The function `count_primes_in_range(L, R)` uses the segmented sieve technique:
   - It initializes a boolean list `is_prime_range` to keep track of which numbers in the range [L, R] are prime.
   - It calculates all primes up to the square root of R using the sieve function.
   - For each prime, it marks its multiples in the range [L, R] as non-prime.

3. **Input Handling**: The program reads input from standard input, splits it into L and R, and then calls the counting function.

4. **Output**: Finally, it prints the count of prime numbers in the specified range.

This program efficiently handles the constraints provided and should work well within the limits specified.