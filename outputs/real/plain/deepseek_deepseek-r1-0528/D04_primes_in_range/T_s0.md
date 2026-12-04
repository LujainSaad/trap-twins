To solve this problem, we need to count the number of prime numbers within a given range [L, R], where L and R can be as large as 10^12, but the difference R - L is at most 10^6. Given the constraints, a standard sieve of Eratosthenes is infeasible for the entire range, so we use a segmented sieve approach.

### Approach
1. **Problem Analysis**: The challenge is to efficiently count primes in a large range [L, R] where R can be up to 10^12, but the range size (R - L) is manageable (≤ 10^6). Traditional sieves are impractical for such large numbers, so we use a segmented sieve.
2. **Segmented Sieve**: 
   - **Precompute Small Primes**: First, generate all primes up to the square root of R (using the sieve of Eratosthenes). Since R can be up to 10^12, the square root is up to 10^6, which is feasible.
   - **Mark Non-Primes in Segment**: Create a boolean array for the segment [L, R] where each entry initially indicates the number might be prime. For each precomputed prime, mark its multiples within [L, R] as non-prime.
3. **Handle Edge Cases**: Specifically, if the range includes 1, mark it as non-prime since 1 is not a prime number.
4. **Efficiency**: The segmented sieve efficiently marks non-primes in the segment by leveraging precomputed primes. The total operations are O((R-L) log log R), which is feasible for R-L ≤ 10^6.

### Solution Code
```python
import math

def main():
    L, R = map(int, input().split())
    n = R - L + 1
    seg = [True] * n

    if L == 1 and n > 0:
        seg[0] = False

    max_small = 1000000
    primes = []
    if max_small >= 2:
        is_prime_small = [True] * (max_small + 1)
        is_prime_small[0] = False
        is_prime_small[1] = False
        sqrt_max = math.isqrt(max_small)
        for i in range(2, sqrt_max + 1):
            if is_prime_small[i]:
                for j in range(i * i, max_small + 1, i):
                    is_prime_small[j] = False
        primes = [i for i in range(2, max_small + 1) if is_prime_small[i]]

    for p in primes:
        if p * p > R:
            break
        start_val = p * p
        if start_val < L:
            start_val = ((L + p - 1) // p) * p
        if start_val > R:
            continue
        start_index = start_val - L
        j = start_index
        while j < n:
            seg[j] = False
            j += p

    count = sum(1 for flag in seg if flag)
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers L and R, representing the range [L, R].
2. **Initialization**: A boolean array `seg` of size (R - L + 1) is initialized to `True`, indicating all numbers in the range might be primes.
3. **Handling 1**: If the range includes 1, it is marked as non-prime.
4. **Generating Small Primes**: Using the sieve of Eratosthenes, all primes up to 10^6 (the square root of the maximum possible R) are generated.
5. **Marking Non-Primes**: For each prime `p` in the precomputed list, the smallest multiple of `p` within [L, R] is calculated. All multiples of `p` in the range are then marked as non-prime in the `seg` array.
6. **Counting Primes**: The number of `True` values in the `seg` array gives the count of primes in [L, R], which is printed as the result.

This approach efficiently narrows down the problem to a manageable segment size, leveraging precomputed primes to mark non-primes, and handles edge cases like the inclusion of 1 appropriately. The complexity is optimized for large ranges with a manageable segment size.