To solve this problem, we need to count the number of prime numbers within a given range [L, R], where L and R can be as large as 10^12, but the difference R - L is at most 10^6. Given the constraints, a standard sieve of Eratosthenes is infeasible for the entire range due to memory limitations. Instead, we use a segmented sieve approach, which efficiently handles large ranges by breaking the problem into manageable segments.

### Approach
1. **Generate Primes up to sqrt(R):** 
   - The largest prime factor of any number in [L, R] is at most sqrt(R). We generate all primes up to sqrt(R) using the sieve of Eratosthenes. This step is feasible because sqrt(R) is at most 10^6.

2. **Segmented Sieve:**
   - Create a boolean array `seg_sieve` of size (R - L + 1) initialized to True. This array will mark primes in the range [L, R].
   - If the range includes 1, mark it as non-prime since 1 is not a prime number.
   - For each prime `p` found in the first step, mark all multiples of `p` within [L, R] as non-prime. The starting point for marking is the smallest multiple of `p` that is within the range and at least `p*p` (to avoid marking `p` itself if it falls within the range).

3. **Count Primes:**
   - Traverse the `seg_sieve` array and count all positions that remain marked as True, indicating primes.

### Solution Code
```python
import math

def main():
    low, high = map(int, input().split())
    n = high - low + 1

    sqrt_high = math.isqrt(high)
    sieve_size = sqrt_high + 1

    sieve = [True] * (sieve_size + 1)
    if sieve_size >= 1:
        sieve[0] = False
    if sieve_size >= 2:
        sieve[1] = False

    i = 2
    while i * i <= sieve_size:
        if sieve[i]:
            j = i * i
            while j <= sieve_size:
                sieve[j] = False
                j += i
        i += 1

    primes = [i for i in range(2, sieve_size + 1) if sieve[i]]

    seg_sieve = [True] * n

    if low == 1 and n > 0:
        seg_sieve[0] = False

    for p in primes:
        start0 = (low + p - 1) // p * p
        start = max(start0, p * p)
        if start > high:
            continue
        idx = start - low
        while idx < n:
            seg_sieve[idx] = False
            idx += p

    count = sum(seg_sieve)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Prime Generation:**
   - We first generate all primes up to the square root of the upper bound R using the sieve of Eratosthenes. This step identifies all primes necessary to sieve the range [L, R].

2. **Segmented Sieve Initialization:**
   - Initialize a boolean array `seg_sieve` for the range [L, R], where each entry initially indicates the number might be prime. If the range includes 1, it is immediately marked as non-prime.

3. **Marking Non-Primes:**
   - For each prime `p`, compute the smallest multiple of `p` within [L, R] that is at least `p*p`. This ensures we do not mark `p` itself as non-prime if it lies within the range. We then mark all multiples of `p` in the range as non-prime.

4. **Counting Primes:**
   - After processing all primes, the remaining True values in `seg_sieve` correspond to prime numbers in [L, R]. The sum of these True values gives the count of primes in the range.

This approach efficiently handles the large range by leveraging the segmented sieve technique, ensuring optimal performance and memory usage given the problem constraints.