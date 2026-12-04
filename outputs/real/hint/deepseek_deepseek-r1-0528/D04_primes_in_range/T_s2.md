To solve this problem, we need to count the number of prime numbers within a given range [L, R], where L and R can be as large as 10^12, but the difference R - L is at most 10^6. Given the constraints, a standard sieve of Eratosthenes up to R is infeasible. Instead, we use a segmented sieve approach, which efficiently marks non-prime numbers in the range [L, R] by leveraging primes up to the square root of R.

### Approach
1. **Problem Analysis**: The problem requires counting primes in a large range [L, R] where R can be up to 10^12, but the range size (R - L) is limited to 10^6. Traditional sieves are impractical for such large R, so we use a segmented sieve.
2. **Segmented Sieve**: 
   - **Base Primes**: Generate all primes up to the square root of R using the sieve of Eratosthenes. These primes will be used to mark their multiples in the segment [L, R].
   - **Segment Initialization**: Create a boolean array `seg` of size (R - L + 1) initialized to `True`, indicating initially all numbers in [L, R] are considered prime.
   - **Mark Non-Primes**: For each prime `p` in the base primes, find the smallest multiple of `p` within [L, R] (starting from `max(p*p, L)` to avoid marking the prime `p` itself if it's in the segment). Mark all multiples of `p` in the segment as non-prime.
   - **Special Case Handling**: Explicitly mark 1 as non-prime if it is within the segment.
3. **Count Primes**: After processing all base primes, count the remaining `True` values in the segment array, which correspond to primes in [L, R].

### Solution Code
```python
import math

def main():
    L, R = map(int, input().split())
    n = R - L + 1
    seg = [True] * n

    if L == 1 and n > 0:
        seg[0] = False

    if R < 4:
        base_primes = []
    else:
        max_base = int(math.sqrt(R))
        if max_base < 2:
            base_primes = []
        else:
            sieve = [True] * (max_base + 1)
            sieve[0] = False
            sieve[1] = False
            sqrt_max_base = int(math.sqrt(max_base))
            for i in range(2, sqrt_max_base + 1):
                if sieve[i]:
                    for j in range(i * i, max_base + 1, i):
                        sieve[j] = False
            base_primes = [i for i in range(2, max_base + 1) if sieve[i]]

    for p in base_primes:
        start = ((L + p - 1) // p) * p
        start = max(start, p * p)
        if start > R:
            continue
        start_index = start - L
        for j in range(start_index, n, p):
            seg[j] = False

    count = sum(seg)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers L and R, representing the range [L, R].
2. **Segment Array Initialization**: A boolean array `seg` of size (R - L + 1) is initialized to `True`, indicating all numbers in the range are initially considered prime.
3. **Handling 1**: If 1 is within the range, it is explicitly marked as non-prime.
4. **Generating Base Primes**: Using the sieve of Eratosthenes, all primes up to the square root of R are generated. This is efficient because the square root of R (up to 10^6) is manageable.
5. **Marking Non-Primes in Segment**: For each prime `p` in the base primes, the smallest multiple of `p` within [L, R] is calculated. Starting from `max(p*p, L)`, all multiples of `p` in the segment are marked as non-prime.
6. **Counting Primes**: The number of remaining `True` values in the segment array is counted and printed, representing the number of primes in [L, R].

This approach efficiently handles the large range by leveraging the segmented sieve technique, ensuring optimal performance even for the upper constraint limits.