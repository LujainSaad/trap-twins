The problem is a classic example of counting prime numbers in a given range [L, R], which is efficiently solved using the Segmented Sieve algorithm. This approach is particularly suitable when the range [L, R] is large (up to \(10^{12}\)) but the difference \(R - L\) is constrained (up to \(10^6\)).

### Approach
1. **Problem Analysis**: The task involves counting primes in a range [L, R] where \(1 \leq L \leq R \leq 10^{12}\) and \(R - L \leq 10^6\). Directly checking each number for primality is infeasible due to the large upper bound. Instead, we use the Segmented Sieve method.
2. **Segmented Sieve**:
   - **Base Primes Generation**: Generate all primes up to \(\sqrt{R}\) using the Sieve of Eratosthenes. These primes are used to mark non-prime numbers in the segment [L, R].
   - **Segment Processing**: Create a boolean array `is_prime` of size \(R - L + 1\), initialized to `True`. For each prime `p` in the base primes, mark all multiples of `p` within [L, R] as non-prime. The starting point for marking is the smallest multiple of `p\) that is within the segment, which is either \(p^2\) or the first multiple of \(p\) greater than or equal to \(L\).
3. **Edge Cases**: Handle the case where \(L = 1\) by marking 1 as non-prime.
4. **Efficiency**: The segmented sieve efficiently processes the segment [L, R] using base primes. The time complexity is \(O((R - L) \log \log R)\), feasible given \(R - L \leq 10^6\).

### Solution Code
```python
import math

def main():
    L, R = map(int, input().split())
    n = R - L + 1
    if n <= 0:
        print(0)
        return
    is_prime = [True] * n

    if L == 1:
        is_prime[0] = False

    limit = math.isqrt(R)
    base_primes = []
    if limit >= 2:
        base_sieve = [True] * (limit + 1)
        base_sieve[0] = False
        base_sieve[1] = False
        for i in range(2, limit + 1):
            if base_sieve[i]:
                base_primes.append(i)
                start_val = i * i
                if start_val > limit:
                    continue
                for j in range(start_val, limit + 1, i):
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

    count = sum(is_prime)
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers \(L\) and \(R\), representing the range [L, R].
2. **Initialization**: A boolean list `is_prime` of size \(R - L + 1\) is initialized to `True`, indicating all numbers in the range are initially considered prime.
3. **Handling 1**: If \(L = 1\), the first element (1) is marked as non-prime.
4. **Base Primes Generation**: Using the Sieve of Eratosthenes, all primes up to \(\sqrt{R}\) are generated and stored in `base_primes`.
5. **Marking Non-Primes**: For each prime \(p\) in `base_primes`, the smallest multiple of \(p\) within [L, R] is calculated. Starting from this value, all multiples of \(p\) in the segment are marked as non-prime.
6. **Counting Primes**: The number of `True` values in `is_prime` gives the count of primes in [L, R], which is printed as the result.

This approach efficiently counts primes in large ranges by leveraging the segmented sieve method, ensuring optimal performance even for the upper constraint limits.