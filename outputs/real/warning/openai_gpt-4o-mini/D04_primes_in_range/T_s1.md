To solve the problem of counting prime numbers in a given range [L, R], where L and R can be as large as 10^12 and the difference R - L can be at most 10^6, we can use a method called the Segmented Sieve Algorithm. This approach is efficient for finding primes in a specific range, especially when the range is large but the width (R - L) is relatively small.

Here's a step-by-step breakdown of the approach:

1. **Sieve of Eratosthenes**: First, we will use the Sieve of Eratosthenes to find all prime numbers up to the square root of R. This is because any non-prime number in the range [L, R] must have at least one prime factor less than or equal to √R.

2. **Segmented Sieve**: We will then create a boolean array representing the primality of each number in the range [L, R]. Using the primes found in the first step, we will mark the non-prime numbers in this range.

3. **Count Primes**: Finally, we will count the numbers that remain marked as prime in our boolean array.

Here's the complete Python program implementing this approach:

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
    
    # Step 1: Find all primes up to √R
    limit = int(math.sqrt(R)) + 1
    primes = sieve_of_eratosthenes(limit)
    
    # Step 2: Mark non-primes in the range [L, R]
    for prime in primes:
        # Find the minimum number in the [L, R] range that is a multiple of prime
        start = max(prime * prime, L + (prime - L % prime) % prime)
        
        for j in range(start, R + 1, prime):
            is_prime_range[j - L] = False
    
    # Step 3: Count the primes in the range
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
- **sieve_of_eratosthenes(max_num)**: This function generates all prime numbers up to `max_num` using the Sieve of Eratosthenes algorithm.
- **count_primes_in_range(L, R)**: This function counts the number of primes in the range [L, R]. It first adjusts L if it's less than 2, then marks non-prime numbers in the specified range using the primes found earlier.
- **main()**: This function reads input, processes it, and prints the result.

### Complexity:
- The time complexity is efficient due to the Sieve of Eratosthenes and the segmented sieve approach, making it feasible to handle the upper limits of the problem constraints.