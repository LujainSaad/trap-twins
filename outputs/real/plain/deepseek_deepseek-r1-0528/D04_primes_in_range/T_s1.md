To solve this problem, we need to count the number of prime numbers within a given range [L, R] where L and R can be as large as 10^12, but the difference R - L is at most 10^6. Given the constraints, a standard sieve of Eratosthenes is infeasible for the entire range. Instead, we use a segmented sieve approach that leverages a base sieve for primes up to the square root of R and then marks non-prime numbers in the segment [L, R].

### Approach
1. **Problem Analysis**: The problem requires counting primes in a large range [L, R] where R can be up to 10^12, but the segment size (R - L + 1) is limited to 10^6. This makes a segmented sieve feasible.
2. **Base Prime Generation**: Generate all primes up to the square root of R using the Sieve of Eratosthenes. These primes will be used to mark their multiples in the segment [L, R].
3. **Segmented Sieve**: 
   - Initialize a boolean array `is_prime` of size (R - L + 1) with all values set to `True`.
   - If the segment includes 1, mark it as non-prime.
   - For each prime `p` in the base primes:
     - Find the smallest multiple of `p` within [L, R] that is at least `p*p` (since smaller multiples would have been marked by smaller primes).
     - Mark all multiples of `p` starting from this value as non-prime.
4. **Count Primes**: After processing all base primes, count the remaining `True` values in the `is_prime` array, which represent primes in [L, R].

### Solution Code
```python
import math

def main():
    L, R = map(int, input().split())
    n = R - L + 1
    is_prime = [True] * n

    if L == 1 and n > 0:
        is_prime[0] = False

    base_primes = []
    if R >= 2:
        limit = int(math.sqrt(R))
        if limit >= 2:
            sieve = [True] * (limit + 1)
            sieve[0] = False
            sieve[1] = False
            for i in range(2, limit + 1):
                if sieve[i]:
                    base_primes.append(i)
                    if i * i <= limit:
                        for j in range(i * i, limit + 1, i):
                            sieve[j] = False

    for p in base_primes:
        if p * p > R:
            continue
        low = max(L, p * p)
        start = low + (-low % p)
        if start > R:
            continue
        j = start
        while j <= R:
            is_prime[j - L] = False
            j += p

    count = sum(is_prime)
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers L and R, representing the range [L, R].
2. **Initialization**: A boolean array `is_prime` of size (R - L + 1) is initialized to `True`, indicating all numbers in the range are initially considered prime.
3. **Handling 1**: If the range includes 1, it is marked as non-prime since 1 is not a prime number.
4. **Base Prime Generation**: Using the Sieve of Eratosthenes, all primes up to the square root of R are generated. This is efficient because the square root of R (up to 10^6) is manageable.
5. **Marking Non-Primes**: For each prime `p` in the base primes:
   - The smallest multiple of `p` within [L, R] that is at least `p*p` is calculated. This avoids redundant marking (smaller multiples are handled by smaller primes).
   - Multiples of `p` starting from this value are marked as non-prime in the `is_prime` array.
6. **Counting Primes**: The number of `True` values remaining in `is_prime` gives the count of primes in [L, R], which is printed as the result.

This approach efficiently counts primes in large ranges by leveraging the segmented sieve method, ensuring optimal performance even for the upper constraint limits.