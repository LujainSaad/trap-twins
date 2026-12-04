To solve this problem, we need to count the number of prime numbers less than or equal to a given integer \( n \). Given the constraints \( 1 \leq n \leq 10^7 \), we need an efficient algorithm to handle large values of \( n \). The Sieve of Eratosthenes is chosen for its efficiency in marking non-prime numbers up to \( n \).

### Approach
1. **Initialization**: Create a boolean array (or bytearray for memory efficiency) of size \( n+1 \) initialized to `True`, indicating that all numbers are initially considered prime.
2. **Base Cases**: Mark 0 and 1 as non-prime since they are not primes.
3. **Mark Even Numbers**: For \( n \geq 4 \), mark all even numbers greater than 2 as non-prime. This step reduces the number of iterations needed in the subsequent steps.
4. **Sieve for Odd Primes**: Iterate over odd numbers starting from 3 up to \( \sqrt{n} \). For each prime number \( i \) encountered, mark all its multiples starting from \( i^2 \) as non-prime. The step size is \( 2i \) to skip even multiples, optimizing the marking process.
5. **Count Primes**: Sum the bytearray (or boolean array) to count the number of primes. Each `1` in the array corresponds to a prime number.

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

    sieve = bytearray(b'\x01' * (n+1))
    sieve[0] = 0
    sieve[1] = 0

    if n >= 4:
        for j in range(4, n+1, 2):
            sieve[j] = 0

    i = 3
    while i * i <= n:
        if sieve[i]:
            start = i * i
            if start > n:
                i += 2
                continue
            step = 2 * i
            for j in range(start, n+1, step):
                sieve[j] = 0
        i += 2

    count = sum(sieve)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which is a single integer \( n \).
2. **Base Case Handling**: If \( n \) is less than 2, the output is 0 since there are no primes below 2.
3. **Sieve Initialization**: A bytearray `sieve` of size \( n+1 \) is created, initialized to `1` (True), indicating all numbers are initially considered prime.
4. **Mark Non-Primes**: Positions 0 and 1 are marked as non-prime (0). For \( n \geq 4 \), all even numbers greater than 2 are marked as non-prime.
5. **Sieve Execution**: Starting from 3, iterate over odd numbers up to \( \sqrt{n} \). For each prime number \( i \), mark its multiples starting from \( i^2 \) with a step size of \( 2i \) (to skip even multiples) as non-prime.
6. **Count Primes**: The sum of the bytearray gives the count of primes, as each `1` represents a prime number. The result is printed.

This approach efficiently marks non-prime numbers using the Sieve of Eratosthenes, optimized by skipping even numbers and reducing the step size for marking multiples, leading to an optimal solution for large \( n \).