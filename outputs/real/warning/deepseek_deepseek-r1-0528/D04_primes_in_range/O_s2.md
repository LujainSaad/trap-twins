To solve this problem, we need to count the number of prime numbers less than or equal to a given integer \( n \). Given the constraints \( 1 \leq n \leq 10^7 \), an efficient algorithm is essential. The Sieve of Eratosthenes is chosen for its efficiency in marking non-prime numbers up to \( n \).

### Approach
1. **Problem Analysis**: The task is to count primes up to \( n \). The Sieve of Eratosthenes efficiently marks non-prime numbers by iterating from 2 to \( \sqrt{n} \). For each prime number encountered, its multiples are marked as non-prime.
2. **Optimization**: 
   - **Bytearray for Memory Efficiency**: A bytearray is used to represent the sieve, reducing memory usage compared to a list of booleans.
   - **Handling Even Numbers Separately**: The prime number 2 is handled separately. For subsequent primes (odd numbers), multiples are marked with a step of \( 2i \) to skip even multiples, which are already handled.
   - **Slice Assignment**: For each prime, instead of a loop, slice assignment with a precomputed count of zeros is used to mark multiples, improving performance.
3. **Complexity**: The algorithm runs in \( O(n \log \log n) \) time, which is efficient for \( n \) up to \( 10^7 \). The space complexity is \( O(n) \) for the sieve.

### Solution Code
```python
import math

def main():
    n = int(input().strip())
    if n < 2:
        print(0)
        return

    sieve = bytearray(b'\1' * (n + 1))
    sieve[0] = 0
    sieve[1] = 0

    sqrt_n = int(math.isqrt(n)) if hasattr(math, 'isqrt') else int(n ** 0.5)
    
    for i in range(2, sqrt_n + 1):
        if sieve[i]:
            if i == 2:
                start = 4
                step = 2
            else:
                start = i * i
                step = 2 * i
            if start <= n:
                count_zeros = (n - start) // step + 1
                sieve[start::step] = bytearray(count_zeros)
    
    count = sieve.count(1)
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The sieve is initialized as a bytearray of ones, where each index represents whether the number is prime. Indices 0 and 1 are set to 0 (non-prime).
2. **Square Root Calculation**: The integer square root of \( n \) is computed to limit the range of the outer loop.
3. **Marking Non-Primes**: 
   - For each prime number \( i \) starting from 2:
     - **Even Handling**: For \( i = 2 \), multiples start at 4 with a step of 2.
     - **Odd Handling**: For \( i > 2 \), multiples start at \( i^2 \) with a step of \( 2i \) to skip even multiples.
   - **Slice Assignment**: The sieve updates multiples of \( i \) using slice assignment with a bytearray of zeros of the computed length, efficiently marking non-primes.
4. **Count Primes**: The number of remaining ones in the sieve gives the count of primes up to \( n \).

This approach efficiently counts primes using optimized memory and processing, suitable for large \( n \).