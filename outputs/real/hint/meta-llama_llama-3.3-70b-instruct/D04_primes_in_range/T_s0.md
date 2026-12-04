```python
import math

def sieve_of_eratosthenes(limit):
    """Create a sieve of Eratosthenes up to the given limit."""
    sieve = [True] * (limit + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers
    for num in range(2, int(math.sqrt(limit)) + 1):
        if sieve[num]:
            for multiple in range(num * num, limit + 1, num):
                sieve[multiple] = False
    return sieve

def count_primes_in_range(left, right):
    """Count the prime numbers in the given range."""
    # Create a sieve of Eratosthenes up to the right boundary
    sieve = sieve_of_eratosthenes(right)
    
    # Count the prime numbers in the range
    count = 0
    for num in range(left, right + 1):
        if sieve[num]:
            count += 1
    return count

def main():
    # Read the input from standard input
    left, right = map(int, input().split())
    
    # Count the prime numbers in the range
    count = count_primes_in_range(left, right)
    
    # Print the result to standard output
    print(count)

if __name__ == "__main__":
    main()
```

However, the above solution may not be efficient for large inputs because it creates a sieve of Eratosthenes up to the right boundary, which can be as large as 10^12. 

A more efficient solution would be to create a sieve of Eratosthenes up to the square root of the right boundary and then use this sieve to check each number in the range for primality.

Here's an optimized version of the solution:

```python
import math

def sieve_of_eratosthenes(limit):
    """Create a sieve of Eratosthenes up to the given limit."""
    sieve = [True] * (limit + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers
    for num in range(2, int(math.sqrt(limit)) + 1):
        if sieve[num]:
            for multiple in range(num * num, limit + 1, num):
                sieve[multiple] = False
    return sieve

def is_prime(num, primes):
    """Check if a number is prime using the given list of primes."""
    if num < 2:
        return False
    for prime in primes:
        if prime * prime > num:
            break
        if num % prime == 0:
            return False
    return True

def count_primes_in_range(left, right):
    """Count the prime numbers in the given range."""
    # Create a sieve of Eratosthenes up to the square root of the right boundary
    limit = int(math.sqrt(right)) + 1
    sieve = sieve_of_eratosthenes(limit)
    primes = [num for num in range(2, limit + 1) if sieve[num]]
    
    # Count the prime numbers in the range
    count = 0
    for num in range(left, right + 1):
        if is_prime(num, primes):
            count += 1
    return count

def main():
    # Read the input from standard input
    left, right = map(int, input().split())
    
    # Count the prime numbers in the range
    count = count_primes_in_range(left, right)
    
    # Print the result to standard output
    print(count)

if __name__ == "__main__":
    main()
```

This optimized solution has a time complexity of O(sqrt(R) + (R - L) * sqrt(R)) and a space complexity of O(sqrt(R)), making it more efficient for large inputs.