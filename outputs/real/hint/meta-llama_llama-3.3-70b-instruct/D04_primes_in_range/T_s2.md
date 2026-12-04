```python
import sys

def sieve_of_eratosthenes(limit):
    """Create a sieve of Eratosthenes up to the given limit."""
    sieve = [True] * (limit + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers
    for num in range(2, int(limit**0.5) + 1):
        if sieve[num]:
            for multiple in range(num * num, limit + 1, num):
                sieve[multiple] = False
    return sieve

def count_primes_in_range(left, right):
    """Count the prime numbers in the given range."""
    limit = right - left + 1
    sieve = sieve_of_eratosthenes(limit)
    count = 0
    for i in range(max(2, left), right + 1):
        if sieve[i - left]:
            count += 1
    return count

def main():
    """Read input and print the result."""
    left, right = map(int, sys.stdin.readline().split())
    print(count_primes_in_range(left, right))

if __name__ == "__main__":
    main()
```

However, the above solution may not work for large inputs because it tries to create a sieve of size `right - left + 1`, which can be up to `10^6`. 

A more efficient solution would be to use a segmented sieve approach. The idea is to create a sieve of size `sqrt(R)` and then use this sieve to find the primes in the range `[L, R]`.

Here is the improved solution:

```python
import sys
import math

def sieve_of_eratosthenes(limit):
    """Create a sieve of Eratosthenes up to the given limit."""
    sieve = [True] * (limit + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers
    for num in range(2, int(limit**0.5) + 1):
        if sieve[num]:
            for multiple in range(num * num, limit + 1, num):
                sieve[multiple] = False
    return sieve

def count_primes_in_range(left, right):
    """Count the prime numbers in the given range."""
    limit = int(math.sqrt(right)) + 1
    sieve = sieve_of_eratosthenes(limit)
    primes = [num for num in range(2, limit) if sieve[num]]
    count = 0
    for num in range(left, right + 1):
        is_prime = True
        for prime in primes:
            if prime * prime > num:
                break
            if num % prime == 0:
                is_prime = False
                break
        if is_prime and num > 1:
            count += 1
    return count

def main():
    """Read input and print the result."""
    left, right = map(int, sys.stdin.readline().split())
    print(count_primes_in_range(left, right))

if __name__ == "__main__":
    main()
```

This solution first creates a sieve of size `sqrt(R)` to find all the primes up to `sqrt(R)`. Then it uses these primes to check if each number in the range `[L, R]` is prime. This approach is much more efficient than the previous one, especially for large inputs.