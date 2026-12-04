To solve this problem, we need to count the number of prime numbers less than or equal to a given integer \( n \). Given the constraints \( 1 \leq n \leq 10^7 \), we need an efficient algorithm to handle large values of \( n \). The Sieve of Eratosthenes is chosen for its efficiency in counting primes up to a large number.

### Approach
1. **Problem Analysis**: The task is to count all prime numbers \( p \) such that \( p \leq n \). The straightforward approach of checking each number for primality is too slow for \( n \) up to \( 10^7 \). Instead, we use the Sieve of Eratosthenes algorithm, which efficiently marks non-prime numbers in a range.
2. **Optimization Insight**: 
   - **Handling Even Numbers**: Except for 2, all even numbers are non-prime. Thus, we treat 2 separately and only consider odd numbers for the sieve.
   - **Sieve Initialization**: We initialize a sieve (bytearray) to mark primes among odd numbers. The sieve size is \( \frac{n+1}{2} \), where index \( i \) represents the number \( 2i + 1 \).
   - **Marking Non-Primes**: For each prime number \( p \) (starting from 3), we mark all multiples of \( p \) starting from \( p^2 \) as non-prime. This is done by setting the corresponding indices in the sieve to 0.
   - **Early Termination**: The loop runs for primes \( p \) where \( p^2 \leq n \). Larger primes do not need to mark multiples since their squares exceed \( n \).
3. **Counting Primes**: The count starts with 1 (accounting for the prime number 2) plus the sum of the sieve, which counts the remaining odd primes.

### Solution Code
```python
import sys

def main():
    n = int(sys.stdin.readline())
    if n < 2:
        print(0)
        return
    
    size = (n + 1) // 2
    sieve = bytearray([1]) * size
    sieve[0] = 0  # 1 is not prime
    
    for i in range(1, size):
        if sieve[i]:
            p = 2 * i + 1
            if p * p > n:
                break
            start_index = (p * p - 1) // 2
            for j in range(start_index, size, p):
                sieve[j] = 0
    
    count = 1 + sum(sieve)
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input integer \( n \) is read from standard input.
2. **Edge Case Handling**: If \( n \) is less than 2, the output is 0 since there are no primes below 2.
3. **Sieve Initialization**: 
   - The sieve size is set to \( \frac{n+1}{2} \) to represent only odd numbers (since 2 is handled separately).
   - The sieve is initialized with all elements as 1 (indicating potential primes), except the first element (representing 1) which is set to 0.
4. **Marking Non-Primes**:
   - For each index \( i \) in the sieve, if the corresponding number \( p = 2i + 1 \) is marked as prime, its multiples starting from \( p^2 \) are marked as non-prime.
   - The loop breaks early if \( p^2 \) exceeds \( n \), as further marking is unnecessary.
5. **Counting Primes**: The total count of primes is 1 (for the prime 2) plus the sum of the sieve (which counts the odd primes marked as 1 in the sieve).
6. **Output**: The total count of primes is printed.

This approach efficiently counts primes up to \( 10^7 \) using the Sieve of Eratosthenes with optimizations for memory and speed.