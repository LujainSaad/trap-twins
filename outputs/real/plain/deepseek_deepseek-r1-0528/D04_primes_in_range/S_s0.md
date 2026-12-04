To solve this problem, we need to count the number of lonely numbers (prime numbers) up to a given integer \( n \). A lonely number is defined as a positive integer with exactly two positive divisors, which are 1 and the number itself. The solution involves efficiently identifying all prime numbers up to \( n \) using the Sieve of Eratosthenes algorithm, which is optimal for large values of \( n \) (up to \( 10^7 \)).

### Approach
1. **Problem Analysis**: The task reduces to counting all prime numbers in the range from 1 to \( n \). Since 1 is not a prime number, we start counting from 2 onwards.
2. **Algorithm Selection**: The Sieve of Eratosthenes is chosen for its efficiency in identifying prime numbers up to a large \( n \). The algorithm works by iteratively marking the multiples of each prime starting from 2, which allows us to sieve out non-prime numbers.
3. **Optimization**: 
   - **Memory Efficiency**: Use a bytearray to represent the sieve, which significantly reduces memory usage (each element uses 1 byte instead of larger data types).
   - **Loop Optimization**: The outer loop runs only up to \( \sqrt{n} \) because any composite number \( m \) must have a prime factor \( \leq \sqrt{m} \). This reduces the number of iterations needed.
4. **Complexity**: The Sieve of Eratosthenes has a time complexity of \( O(n \log \log n) \), which is efficient for \( n = 10^7 \).

### Solution Code
```python
def main():
    n = int(input().strip())
    if n < 2:
        print(0)
    else:
        sieve = bytearray([1]) * (n + 1)
        sieve[0] = 0
        sieve[1] = 0
        end = int(n ** 0.5) + 1
        for i in range(2, end + 1):
            if sieve[i]:
                for j in range(i * i, n + 1, i):
                    sieve[j] = 0
        print(sum(sieve))

if __name__ == '__main__':
    main()
```

### Explanation
1. **Input Handling**: The program reads an integer \( n \) from standard input.
2. **Edge Case Handling**: If \( n \) is less than 2, it immediately outputs 0 since there are no prime numbers below 2.
3. **Sieve Initialization**: A bytearray `sieve` of size \( n+1 \) is initialized with all elements set to 1 (indicating potential primes). The first two elements (0 and 1) are set to 0 (non-primes).
4. **Marking Non-Primes**: The outer loop runs from 2 to \( \sqrt{n} \). For each prime number \( i \) found, the inner loop marks all multiples of \( i \) starting from \( i^2 \) as non-primes (0).
5. **Counting Primes**: The sum of the bytearray gives the count of primes (since each prime is represented as 1 and non-primes as 0).
6. **Output**: The total count of primes (lonely numbers) is printed.

This approach efficiently counts primes up to \( n \) using minimal memory and optimized loops, making it suitable for large values of \( n \).