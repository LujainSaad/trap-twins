To solve this problem, we need to count the number of prime numbers within a given range [L, R], where L and R can be as large as \(10^{12}\), but the difference \(R - L\) is at most \(10^6\). Given the constraints, a standard sieve of Eratosthenes would be infeasible for such large numbers. Instead, we use a segmented sieve approach, which efficiently handles large ranges by leveraging a precomputed list of primes up to the square root of R.

### Approach
1. **Precompute Base Primes**: Generate all primes up to \(\sqrt{R}\) using the sieve of Eratosthenes. This is feasible because \(\sqrt{R}\) is at most \(10^6\) when R is \(10^{12}\).
2. **Segmented Sieve**: Create a boolean array representing the segment [L, R], initialized to True. This array will indicate whether each number in the segment is prime.
3. **Mark Non-Primes**: For each prime in the base primes list, mark all its multiples within the segment [L, R] as non-prime. The starting point for marking is the maximum of \(p^2\) and the smallest multiple of \(p\) that is greater than or equal to L.
4. **Handle Edge Case**: If the segment includes 1, mark it as non-prime since 1 is not a prime number.
5. **Count Primes**: After processing all primes, count the remaining True values in the segment array, which represent the primes in the range [L, R].

### Solution Code
```python
import math

def main():
    L, R = map(int, input().split())
    
    n_max = int(math.sqrt(R))
    
    base_primes = []
    if n_max >= 2:
        sieve = [True] * (n_max + 1)
        sieve[0] = False
        sieve[1] = False
        for i in range(2, n_max + 1):
            if sieve[i]:
                base_primes.append(i)
                if i * i <= n_max:
                    for j in range(i * i, n_max + 1, i):
                        sieve[j] = False
    
    n_seg = R - L + 1
    seg = [True] * n_seg
    
    if L == 1 and n_seg > 0:
        seg[0] = False
    
    for p in base_primes:
        low = ((L + p - 1) // p) * p
        start_val = max(low, p * p)
        if start_val > R:
            continue
        start_index = start_val - L
        for j in range(start_index, n_seg, p):
            seg[j] = False
    
    count = sum(seg)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers, L and R, representing the range [L, R].
2. **Base Primes Calculation**: We compute all primes up to \(\sqrt{R}\) using the sieve of Eratosthenes. This involves initializing a boolean array, marking non-primes, and collecting the primes.
3. **Segment Initialization**: A boolean array `seg` of size \(R - L + 1\) is initialized to True, indicating all numbers in [L, R] are initially considered prime.
4. **Marking Non-Primes**: For each prime \(p\) in the base primes list:
   - Calculate the smallest multiple of \(p\) that is \(\geq L\).
   - Determine the starting value for marking composites as the maximum of \(p^2\) and the smallest multiple of \(p\) in the segment.
   - Mark all multiples of \(p\) starting from this value within the segment as non-prime.
5. **Edge Case Handling**: If L is 1, mark the first element (1) as non-prime.
6. **Counting Primes**: The number of primes in [L, R] is the count of True values remaining in the segment array after marking composites.
7. **Output**: The count of primes is printed.

This approach efficiently handles the large range by leveraging the segmented sieve method, ensuring optimal performance even for the upper constraint limits.