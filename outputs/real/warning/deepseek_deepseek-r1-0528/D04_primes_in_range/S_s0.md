To solve this problem, we need to count the number of lonely numbers (prime numbers) from 1 to \( n \). A lonely number is defined as a positive integer with exactly two positive divisors, which are 1 and the number itself. This characteristic is unique to prime numbers. Therefore, the problem reduces to counting the number of prime numbers up to \( n \).

### Approach
1. **Problem Analysis**: The task is to count all prime numbers in the range \([1, n]\). Since 1 is not a prime number, we start counting from 2 onwards.
2. **Sieve of Eratosthenes**: This algorithm efficiently marks non-prime numbers up to \( n \). The key idea is to iterate through numbers starting from 2, marking all multiples of each prime as non-prime.
3. **Optimizations**:
   - **Even Numbers Handling**: All even numbers greater than 2 are marked as non-prime immediately after processing the number 2.
   - **Step Optimization**: For odd primes, we mark their multiples starting from \( i^2 \) with a step of \( 2i \) (since even multiples are already marked by the initial even number handling).
   - **Slice Assignment**: Instead of using nested loops to mark non-prime numbers, we use slice assignments in Python to set blocks of memory to zero efficiently.
4. **Complexity**: The Sieve of Eratosthenes runs in \( O(n \log \log n) \) time, which is efficient for \( n \) up to \( 10^7 \). The space complexity is \( O(n) \) for the sieve array.

### Solution Code
```python
import math

def main():
    n = int(input().strip())
    if n < 2:
        print(0)
        return

    sieve = bytearray([1] * (n + 1))
    sieve[0] = 0
    sieve[1] = 0

    end = math.isqrt(n) + 1

    for i in range(2, end + 1):
        if not sieve[i]:
            continue
            
        if