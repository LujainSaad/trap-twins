To solve this problem, we need to count the number of prime numbers within a given range [L, R], where L and R can be as large as 10^12, but the difference R - L is at most 10^6. The challenge lies in efficiently identifying primes within such a large range without resorting to a standard sieve up to R, which would be computationally infeasible.

### Approach
1. **Problem Analysis**: The problem requires counting primes in a range [L, R] where R can be very large (up to 10^12), but the range length (R - L + 1) is manageable (up to 10^6). Traditional sieves (like the Sieve of Eratosthenes) up to R are impractical due to the large value of R. Instead, we use a segmented sieve approach:
   - **Segmented Sieve**: We first generate all primes up to the square root of R (which is up to 10^6). These primes are sufficient to mark all composite numbers in the range [L, R].
   - **Marking Composites**: For each prime found, we compute the smallest multiple of the prime within the range [L, R] and mark all its multiples as composite. The starting point for marking is the maximum of the prime's square and the smallest multiple of the prime within the range.
   - **Handling Edge Cases**: Special attention is given to the number 1, which is not a prime. If 1 is within the range [L, R], it is explicitly marked as non-prime.

### Solution Code
```python
def main():
    L, R = map(int, input().split())
    n = R - L + 1
    is_prime = [True] * n

    if L <= 1 <= R:
        is_prime[1 - L] = False

    M = int(R**0.5)
    primes = []
    if M >= 2:
        sieve = [True] * (M + 1)
        sieve[0] = False
        if M >= 1:
            sieve[1] = False
        for i in range(2, M + 1):
            if sieve[i]:
                primes.append(i)
                j = i * i
                while j <= M:
                    sieve[j] = False
                    j += i

    for p in primes:
        start0 = p * ((L + p - 1) // p)
        start = max(start0, p * p)
        if start > R:
            continue
        j = start
        while j <= R:
            is_prime[j - L] = False
            j += p

    count = sum(is_prime)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers, L and R, defining the range [L, R].
2. **Initialization**: An array `is_prime` of size `n = R - L + 1` is initialized to `True`, indicating all numbers in the range are initially considered prime.
3. **Marking 1 as Non-Prime**: If the range includes 1, it is explicitly marked as non-prime.
4. **Generating Small Primes**: Using the Sieve of Eratosthenes, we generate all primes up to the integer square root of R. These primes are stored in the list `primes`.
5. **Marking Composites in Range**: For each prime `p` in `primes`, we compute the smallest multiple of `p` within [L, R]. The starting point for marking composites is the maximum of this smallest multiple and `p*p`. We then mark all multiples of `p` starting from this point as non-prime.
6. **Counting Primes**: After processing all primes, the count of remaining `True` values in `is_prime` gives the number of primes in the range [L, R], which is printed as the result.

This approach efficiently leverages the segmented sieve technique to handle large ranges by focusing on manageable segments and using precomputed primes up to the square root of R to mark composites within the target range. The solution optimally balances computational complexity and memory usage.