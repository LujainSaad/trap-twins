To solve this problem, we need to count the number of prime numbers less than or equal to a given integer \( n \). The solution should efficiently handle the constraint where \( n \) can be as large as \( 10^7 \). The Sieve of Eratosthenes algorithm is chosen for its efficiency in generating all primes up to \( n \) in \( O(n \log \log n) \) time complexity, which is optimal for this problem size.

### Approach
1. **Problem Analysis**: The task is to count primes up to \( n \). Given the constraints (1 ≤ \( n \) ≤ \( 10^7 \)), an efficient algorithm is necessary.
2. **Algorithm Selection**: The Sieve of Eratosthenes is used due to its efficiency in marking non-prime numbers in a boolean array. The algorithm starts with the smallest prime number (2) and marks all its multiples as non-prime. This process repeats for subsequent primes.
3. **Optimization**: 
   - **Even Numbers Handling**: After processing the prime number 2, all even numbers greater than 2 are marked as non-prime. This reduces the number of iterations needed for subsequent primes.
   - **Square Root Limit**: The outer loop runs only up to \( \sqrt{n} \) because any composite number \( m \) must have a prime factor less than or equal to \( \sqrt{m} \).
   - **Bytearray for Memory Efficiency**: A bytearray is used to minimize memory usage, where each element represents whether the corresponding index is prime (1) or not (0).
4. **Counting Primes**: After processing, the sum of the bytearray gives the count of primes, as each prime is represented by 1 and non-primes by 0.

### Solution Code
```python
import sys

def main():
    n = int(sys.stdin.readline())
    if n < 2:
        print(0)
        return

    is_prime = bytearray([1]) * (n + 1)
    is_prime[0] = 0
    is_prime[1] = 0

    i = 2
    while i * i <= n:
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = 0
        if i == 2:
            i = 3
        else:
            i += 2

    print(sum(is_prime))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input integer \( n \) is read from standard input.
2. **Edge Case Handling**: If \( n \) is less than 2, the output is 0 since there are no primes less than 2.
3. **Initialization**: A bytearray `is_prime` of size \( n+1 \) is initialized with all elements set to 1 (True). Positions 0 and 1 are set to 0 (False) as they are not primes.
4. **Sieve Processing**:
   - Start with the first prime (2) and mark all its multiples starting from \( 4 \) (i.e., 4, 6, 8, etc.) as non-prime.
   - Proceed to the next prime (3) and mark its multiples starting from \( 9 \) (i.e., 9, 15, 21, etc.) as non-prime. This pattern continues for subsequent primes.
   - The loop runs while \( i \times i \leq n \), ensuring efficiency by leveraging the square root limit.
5. **Counting Primes**: The sum of the bytearray elements gives the total count of primes, as each prime is represented by 1 and non-primes by 0.
6. **Output**: The total count of primes is printed.

This approach efficiently counts primes up to \( n \) using optimized memory and processing techniques, making it suitable for large input sizes.