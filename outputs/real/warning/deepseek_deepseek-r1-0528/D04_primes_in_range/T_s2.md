To solve this problem, we need to count the number of prime numbers within a given range [L, R], where L and R can be as large as \(10^{12}\), but the difference \(R - L\) is at most \(10^6\). Given the constraints, a standard sieve of Eratosthenes up to \(10^{12}\) is infeasible. Instead, we use a segmented sieve approach, which efficiently handles large ranges by leveraging the fact that any composite number in the range must have a prime factor not exceeding its square root.

### Approach
1. **Precompute Base Primes**: Generate all primes up to \(\sqrt{R}\) using the sieve of Eratosthenes. These primes will be used to mark composite numbers in the segment [L, R].
2. **Initialize Segment Sieve**: Create a boolean array `seg_sieve` of size \(R - L + 1\) initialized to `True`, indicating initially that all numbers in the segment are considered prime.
3. **Mark Non-Primes in Segment**: For each prime \(p\) in the base primes list:
   - Compute the first composite multiple of \(p\) within the segment [L, R]. This is the smallest number in the segment that is a multiple of \(p\) and at least \(p^2\).
   - Mark all multiples of \(p\) starting from this composite number as non-prime in the segment sieve.
4. **Handle Special Case**: If the segment includes 1, mark it as non-prime since 1 is not a prime number.
5. **Count Primes**: The number of primes in the segment [L, R] is the count of `True` values in the `seg_sieve` array.

### Solution Code
```python
import math

def main():
    L, R = map(int, input().split())
    n_seg = R - L + 1
    if n_seg <= 0:
        print(0)
        return

    sqrtR = math.isqrt(R)
    max_base = sqrtR + 1

    sieve_base = [True] * (max_base + 1)
    if max_base >= 1:
        sieve_base[0] = False
    if max_base >= 2:
        sieve_base[1] = False

    base_primes = []
    for num in range(2, max_base + 1):
        if sieve_base[num]:
            base_primes.append(num)
            start_multiple = num * num
            if start_multiple > max_base:
                continue
            for j in range(start_multiple, max_base + 1, num):
                sieve_base[j] = False

    seg_sieve = [True] * n_seg

    if L == 1:
        seg_sieve[0] = False

    for p in base_primes:
        start0 = (L + p - 1) // p * p
        start = max(p * p, start0)
        if start > R:
            continue
        idx = start - L
        while idx < n_seg:
            seg_sieve[idx] = False
            idx += p

    count = sum(seg_sieve)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers, L and R, representing the range [L, R].
2. **Initial Checks**: If the segment size \(R - L + 1\) is non-positive, output 0 immediately.
3. **Base Primes Calculation**: Using the sieve of Eratosthenes, generate all primes up to \(\sqrt{R}\). This is feasible because \(\sqrt{R}\) is at most \(10^6\).
4. **Segment Sieve Initialization**: A boolean array `seg_sieve` of size \(R - L + 1\) is initialized to `True`, indicating all numbers in [L, R] are initially considered prime.
5. **Marking Non-Primes**: For each prime \(p\) in the base primes:
   - **Compute Start Position**: The first composite multiple of \(p\) in [L, R] is calculated as the maximum of \(p^2\) and the smallest multiple of \(p\) that is \(\geq L\).
   - **Mark Multiples**: Starting from this composite number, mark every \(p\)-th number in the segment as non-prime.
6. **Special Case Handling**: If the segment includes 1, it is explicitly marked as non-prime.
7. **Count Primes**: The number of primes in [L, R] is the sum of `True` values in `seg_sieve`, which is printed as the result.

This approach efficiently counts primes in large ranges by leveraging the segmented sieve method, ensuring optimal performance even for the upper constraint limits.