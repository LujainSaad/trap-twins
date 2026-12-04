To solve this problem, we need to count the number of prime numbers within a given range [L, R], where L and R can be as large as 10^12, but the difference R - L is at most 10^6. Given the constraints, a traditional sieve (like the Sieve of Eratosthenes) is infeasible for the entire range. Instead, we use a segmented sieve approach, which efficiently handles large ranges by leveraging the fact that any composite number must have a prime factor less than or equal to its square root.

### Approach
1. **Generate Small Primes**: First, we generate all primes up to the square root of R using the Sieve of Eratosthenes. This is feasible because the square root of R (up to 10^12) is at most 10^6.
2. **Segmented Sieve**: We then create a boolean array (segment sieve) representing the range [L, R]. Initially, all elements in this array are marked as potential primes.
3. **Mark Non-Primes**: For each prime number found in the first step, we mark its multiples within the segment [L, R] as non-prime. The starting point for marking multiples is the smallest multiple of the prime that is within the segment and at least the square of the prime (to avoid re-marking smaller composites).
4. **Handle Edge Cases**: Special handling is required if the range includes the number 1, which is not a prime.
5. **Count Primes**: Finally, we count the number of elements in the segment sieve that remain marked as primes after processing all relevant primes.

### Solution Code
```python
import math

def main():
    L, R = map(int, input().split())
    n = R - L + 1

    if R < 2:
        print(0)
        return

    limit = math.isqrt(R)
    
    if limit < 2:
        primes = []
    else:
        sieve = [True] * (limit + 1)
        sieve[0] = False
        if limit >= 1:
            sieve[1] = False
        
        sqrt_limit = math.isqrt(limit)
        for i in range(2, sqrt_limit + 1):
            if sieve[i]:
                for j in range(i * i, limit + 1, i):
                    sieve[j] = False
        primes = [i for i, flag in enumerate(sieve) if flag]
    
    seg_sieve = [True] * n
    
    if L == 1:
        if n > 0:
            seg_sieve[0] = False
    
    for p in primes:
        start = ((L + p - 1) // p) * p
        if start < p * p:
            start = p * p
        if start > R:
            continue
        start_index = start - L
        for j in range(start_index, n, p):
            seg_sieve[j] = False
    
    count = sum(seg_sieve)
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Input Handling**: The program reads the input values L and R, representing the range endpoints.
2. **Edge Case Handling**: If R is less than 2, there are no primes in the range, so the output is 0.
3. **Generating Small Primes**: Using the Sieve of Eratosthenes, the program generates all primes up to the integer square root of R. This step ensures we have all necessary primes to sieve the segment [L, R].
4. **Segmented Sieve Initialization**: A boolean array `seg_sieve` is initialized to True, indicating all numbers in [L, R] are initially considered potential primes.
5. **Marking Non-Primes in Segment**: For each prime number `p`, the program calculates the first multiple of `p` within [L, R] that is at least `p*p`. It then marks all multiples of `p` starting from this point as non-prime in the segment sieve.
6. **Special Case for 1**: If the range includes 1, it is explicitly marked as non-prime.
7. **Counting Primes**: The program counts the remaining True values in `seg_sieve`, which correspond to prime numbers in the range [L, R], and prints the count.

This approach efficiently handles the large range by leveraging the segmented sieve method, ensuring optimal performance even for the upper constraint limits.