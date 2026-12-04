```python
import sys

def sieve_of_eratosthenes(n):
    """Create a sieve of Eratosthenes up to n."""
    sieve = [True] * (n + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers
    for current_prime in range(2, int(n**0.5) + 1):
        if sieve[current_prime]:
            for multiple in range(current_prime*2, n + 1, current_prime):
                sieve[multiple] = False
    return sieve

def count_primes_in_range(L, R):
    """Count the prime numbers in the range [L, R]."""
    # Create a sieve up to R - L + 1
    sieve = sieve_of_eratosthenes(R - L + 1)
    
    # Count the prime numbers in the range [L, R]
    count = 0
    for i in range(L - (L - 1) % 2, R + 1, 2):
        if i >= L and sieve[i - L + 1]:
            count += 1
    if L % 2 == 0 and L <= 2 and 2 <= R:
        count += 1
    return count

def main():
    """Read input from standard input and write to standard output."""
    L, R = map(int, sys.stdin.readline().split())
    print(count_primes_in_range(L, R))

if __name__ == "__main__":
    main()
```