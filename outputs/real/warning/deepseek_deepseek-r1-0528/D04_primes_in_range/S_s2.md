
To solve this problem, we need to count the number of lonely numbers among the integers from 1 to n. A lonely number is defined as a positive integer that has exactly two positive divisors. This definition directly corresponds to prime numbers, which are only divisible by 1 and themselves. Therefore, the problem reduces to counting the number of prime numbers up to n.

### Approach
1. **Problem Analysis**: The task is to count all prime numbers between 1 and n. The number 1 is not considered a prime number, so we start counting from 2.
2. **Sieve of Eratosthenes**: We use an optimized version of the Sieve of Eratosthenes algorithm to efficiently mark non-prime numbers up to n. This algorithm works by iteratively marking the multiples of each prime starting from the first prime number, 2.
3. **Optimizations**:
   - **Even Numbers Handling**: All even numbers greater than 2 are marked as composite (non-prime) in a single step.
   - **Odd Numbers Handling**: For odd primes, we start marking their multiples from the square of the prime, stepping by twice the prime value to skip even multiples (which are already marked).
4. **Counting Primes**: After processing, we simply sum the boolean array where each `True` value indicates a prime number.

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
        
    sieve = [True] * (n + 1)
    sieve[0] = False
    sieve[1] = False
    
    for j in range(4, n + 1, 2):
        sieve[j] = False
        
    i = 3
    while i * i <= n:
        if sieve[i]:
            step = 2 * i
            j = i * i
            while j <= n:
                sieve[j] = False
                j += step
        i += 2
        
    count = sum(sieve)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which is a single integer n.
2. **Edge Case Handling**: If n is less than 2, the output is 0 because there are no prime numbers below 2.
3. **Sieve Initialization**: A boolean list `sieve` of size n+1 is initialized to `True`, with indices 0 and 1 set to `False` (since 0 and 1 are not primes).
4. **Marking Even Numbers**: All even numbers greater than 2 are marked as `False` (non-prime) in a single loop.
5. **Marking Odd Multiples**: For each odd number starting from 3 up to the square root of n, if the number is prime (still `True`), its multiples starting from its square are marked as `False`. The step size is twice the current number to skip even multiples.
6. **Counting Primes**: The sum of `True` values in the sieve list gives the count of prime numbers up to n, which is printed as the result.

This approach efficiently counts primes using the Sieve of Eratosthenes with optimizations to handle even numbers separately and reduce redundant checks, making it suitable for large values of n up to 10^7.