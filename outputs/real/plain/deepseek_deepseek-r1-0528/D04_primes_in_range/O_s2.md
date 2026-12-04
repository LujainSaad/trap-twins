To solve this problem, we need to count the number of prime numbers less than or equal to a given integer \( n \). The solution efficiently computes this count using the Sieve of Eratosthenes algorithm, optimized to reduce unnecessary computations and memory usage.

### Approach
1. **Problem Analysis**: The task is to count primes up to \( n \), which can be as large as \( 10^7 \). A brute-force approach checking each number for primality is infeasible for large \( n \). Instead, we use the Sieve of Eratosthenes, which marks non-prime numbers in a boolean array (sieve) up to \( n \).

2. **Optimizations**:
   - **Memory Efficiency**: Use a `bytearray` instead of a list of booleans to reduce memory overhead.
   - **Even Numbers Handling**: All even numbers greater than 2 are non-prime. We mark them first to skip further processing.
   - **Odd-Only Processing**: After handling 2, we only process odd numbers. For each odd prime \( i \), we start marking multiples from \( i^2 \) (since smaller multiples are already marked) and step by \( 2i \) (to skip even multiples).

3. **Complexity**: The algorithm runs in \( O(n \log \log n) \) time and \( O(n) \) space, which is efficient for \( n \) up to \( 10^7 \).

### Solution Code
```python
def main():
    n = int(input().strip())
    if n < 2:
        print(0)
        return

    sieve = bytearray([1] * (n + 1))
    sieve[0] = 0
    sieve[1] = 0

    if n >= 4:
        for j in range(4, n + 1, 2):
            sieve[j] = 0

    i = 3
    while i * i <= n:
        if sieve[i]:
            start = i * i
            step = i * 2
            for j in range(start, n + 1, step):
                sieve[j] = 0
        i += 2

    count = sieve.count(1)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The program reads the integer \( n \). If \( n \) is less than 2, it immediately outputs 0 since there are no primes below 2.
2. **Sieve Setup**: A `bytearray` sieve of size \( n + 1 \) is initialized with 1s (indicating potential primes). Positions 0 and 1 are set to 0 (non-prime).
3. **Marking Even Numbers**: For \( n \geq 4 \), all even numbers starting from 4 are marked as non-prime.
4. **Processing Odd Primes**: Starting from 3, the algorithm processes each odd number up to \( \sqrt{n} \). For each prime \( i \), it marks multiples of \( i \) starting from \( i^2 \) in steps of \( 2i \) (to skip even multiples).
5. **Counting Primes**: The count of remaining 1s in the sieve gives the number of primes up to \( n \), which is printed as the result.

This approach efficiently counts primes by leveraging the Sieve of Eratosthenes with optimizations to handle large \( n \) within feasible time and memory limits.