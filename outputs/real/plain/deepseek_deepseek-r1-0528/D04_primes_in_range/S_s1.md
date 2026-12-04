To solve this problem, we need to count the number of lonely numbers (prime numbers) up to a given integer \( n \). A lonely number is defined as a positive integer with exactly two positive divisors, which inherently means it must be a prime number. The solution involves efficiently counting all prime numbers from 1 to \( n \) using the Sieve of Eratosthenes algorithm optimized for memory and performance.

### Approach
1. **Problem Analysis**: The problem reduces to counting the number of prime numbers up to \( n \). The key insight is recognizing that primes are numbers greater than 1 with no divisors other than 1 and themselves.
2. **Algorithm Selection**: The Sieve of Eratosthenes is chosen for its efficiency in marking non-prime numbers up to \( n \). To optimize:
   - **Memory Optimization**: Only odd numbers are considered after handling the prime number 2 separately. This reduces the sieve size by half.
   - **Performance Optimization**: The sieve marks multiples of each prime starting from the square of the prime, stepping by twice the prime (to skip even multiples).
3. **Complexity Analysis**: The algorithm runs in \( O(n \log \log n) \) time, which is efficient for \( n \) up to \( 10^7 \). The space complexity is \( O(n) \), optimized by considering only odd numbers.

### Solution Code
```python
def main():
    n = int(input().strip())
    if n < 2:
        print(0)
    elif n == 2:
        print(1)
    else:
        count = 1  # Account for the prime number 2
        size = (n - 1) // 2  # Number of odd numbers from 3 to n
        sieve = [True] * size  # Sieve for odd numbers: 3, 5, 7, ...
        
        for k in range(size):
            p = 2 * k + 3  # Current odd number
            if p * p > n:
                break
            if sieve[k]:
                start_index = (p * p - 3) // 2  # Starting index for marking multiples
                if start_index < size:
                    for j in range(start_index, size, p):
                        sieve[j] = False
        
        count += sum(sieve)  # Add primes from the sieve
        print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Input Handling**: The program reads an integer \( n \) from standard input.
2. **Edge Cases**: 
   - If \( n < 2 \), there are no primes, so output 0.
   - If \( n = 2 \), the only prime is 2, so output 1.
3. **Sieve Initialization**: 
   - Initialize a sieve array for odd numbers starting from 3 up to \( n \). The size of this array is \( (n - 1) // 2 \).
4. **Marking Non-Primes**:
   - For each odd number \( p \) (starting from 3), if \( p^2 \) exceeds \( n \), break the loop as all remaining numbers are primes.
   - If \( p \) is marked as prime, mark all its multiples starting from \( p^2 \) (stepping by \( 2p \) to skip even multiples) as non-prime.
5. **Count Primes**: The count starts at 1 (for the prime 2). The sum of `True` values in the sieve gives the count of odd primes, which is added to the initial count.
6. **Output**: The total count of primes (lonely numbers) is printed.

This approach efficiently counts primes using optimized memory and processing, making it suitable for large \( n \) values up to \( 10^7 \).