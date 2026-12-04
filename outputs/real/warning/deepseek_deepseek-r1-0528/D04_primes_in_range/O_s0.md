To solve this problem, we need to count the number of prime numbers less than or equal to a given integer \( n \). Given the constraints \( 1 \leq n \leq 10^7 \), we need an efficient algorithm. The Sieve of Eratosthenes is chosen for its efficiency in marking non-prime numbers up to \( n \).

### Approach
1. **Initialization**: Create a bytearray `sieve` of size \( n+1 \) initialized to 1 (indicating all numbers are initially considered prime). Mark positions 0 and 1 as 0 (non-prime).
2. **Mark Even Numbers**: For \( n \geq 4 \), mark all even numbers greater than 2 as non-prime by iterating from 4 to \( n \) in steps of 2.
3. **Sieve for Odd Primes**: Iterate over odd numbers starting from 3 up to \( \sqrt{n} \). For each prime number \( i \) (where `sieve[i]` is still 1), mark all multiples of \( i \) starting from \( i^2 \) as non-prime. The step size is \( 2i \) to skip even multiples.
4. **Count Primes**: Sum the `sieve` array to count the number of primes (positions marked as 1).

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    if n < 2:
        print(0)
        return

    sieve = bytearray([1] * (n+1))
    sieve[0] = 0
    sieve[1] = 0

    if n >= 4:
        for j in range(4, n+1, 2):
            sieve[j] = 0

    sqrt_n = int(n**0.5) + 1
    for i in range(3, sqrt_n, 2):
        if sieve[i]:
            start = i * i
            if start > n:
                continue
            step = 2 * i
            for j in range(start, n+1, step):
                sieve[j] = 0

    count = sum(sieve)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The `sieve` array is initialized to 1s, with indices 0 and 1 set to 0 (non-prime).
2. **Marking Even Numbers**: For \( n \geq 4 \), all even numbers (starting from 4) are marked as non-prime by setting their positions in the sieve to 0.
3. **Sieve Processing**: For each odd number \( i \) from 3 to \( \sqrt{n} \), if \( i \) is still marked as prime, all its multiples starting from \( i^2 \) are marked as non-prime. The step size \( 2i \) ensures only odd multiples are considered (since even multiples are already marked).
4. **Counting Primes**: The sum of the `sieve` array gives the count of primes, as each prime number is marked with 1.

This approach efficiently marks non-prime numbers using the Sieve of Eratosthenes, optimized by skipping even numbers and reducing the number of iterations, making it suitable for large \( n \) up to \( 10^7 \). The complexity is \( O(n \log \log n) \), which is efficient for the given constraints.