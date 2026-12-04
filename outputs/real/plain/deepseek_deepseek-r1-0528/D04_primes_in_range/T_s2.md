To solve this problem, we need to count the number of prime numbers within a given range [L, R], where L and R can be as large as \(10^{12}\) but the difference \(R - L\) is at most \(10^6\). Given the constraints, a standard sieve of Eratosthenes is not feasible for the entire range. Instead, we use a segmented sieve approach that leverages the fact that any composite number in the range [L, R] must have a prime factor less than or equal to \(\sqrt{R}\).

### Approach
1. **Problem Analysis**: The problem requires counting primes in a large range [L, R] where \(R - L \leq 10^6\). Directly checking each number for primality is inefficient for large R. Instead, we use the segmented sieve method.
2. **Segmented Sieve**: 
   - **Base Primes Generation**: First, generate all primes up to \(\sqrt{R}\) using the sieve of Eratosthenes. These primes will be used to mark non-prime numbers in the segment [L, R].
   - **Segment Processing**: Create a boolean array `is_prime` of size \(R - L + 1\), initialized to `True`. For each prime `p` in the base primes, mark all multiples of `p` within [L, R] as non-prime. The starting point for marking is the smallest multiple of `p` that is within the segment, which is either \(p^2\) or the first multiple of `p` greater than or equal to L.
3. **Edge Cases**: Handle the case where L is 1 by marking 1 as non-prime.
4. **Efficiency**: The segmented sieve efficiently processes the segment [L, R] by leveraging the base primes. The time complexity is \(O((R - L) \log \log R)\), which is feasible given \(R - L \leq 10^6\).

### Solution Code
```python
import math

def main():
    L, R = map(int, input().split())
    n = R - L + 1
    is_prime = [True] * n

    if L == 1 and n > 0:
        is_prime[0] = False

    if n == 0:
        print(0)
        return

    limit = int(math.isqrt(R))
    base_primes = []
    if limit >= 2:
        base_sieve = [True] * (limit + 1)
        base_sieve[0] = base_sieve[1] = False
        for i in range(2, limit + 1):
            if base_sieve[i]:
                base_primes.append(i)
                start = i * i
                if start > limit:
                    continue
                for j in range(start, limit + 1, i):
                    base_sieve[j] = False

    for p in base_primes:
        start_val = p * p
        if start_val < L:
            start_val = ((L + p - 1) // p) * p
        if start_val > R:
            continue
        start_index = start_val - L
        for j in range(start_index, n, p):
            is_prime[j] = False

    count = sum(1 for flag in is_prime if flag)
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers L and R, representing the range [L, R].
2. **Initialization**: A boolean list `is_prime` of size \(R - L + 1\) is initialized to `True`, indicating all numbers in the range are initially considered prime.
3. **Handling 1**: If L is 1, the first element (1) is marked as non-prime.
4. **Base Primes Generation**: Using the sieve of Eratosthenes, all primes up to \(\sqrt{R}\) are generated. These primes are stored in `base_primes`.
5. **Marking Non-Primes**: For each prime `p` in `base_primes`, the smallest multiple of `p` within [L, R] is calculated. Starting from this value, all multiples of `p` in the segment are marked as non-prime.
6. **Counting Primes**: The number of `True` values in `is_prime` gives the count of primes in [L, R], which is printed as the result.

This approach efficiently counts primes in large ranges by leveraging the segmented sieve method, ensuring optimal performance even for the upper constraint limits.