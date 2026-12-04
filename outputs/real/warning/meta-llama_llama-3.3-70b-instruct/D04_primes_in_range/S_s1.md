```python
import math

def sieve_of_eratosthenes(n):
    """Generate all prime numbers up to n."""
    sieve = [True] * (n + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers
    for current_prime in range(2, int(math.sqrt(n)) + 1):
        if sieve[current_prime]:
            for multiple in range(current_prime * current_prime, n + 1, current_prime):
                sieve[multiple] = False
    return [num for num, is_prime in enumerate(sieve) if is_prime]

def count_lonely_numbers(n):
    """Count the number of lonely numbers up to n."""
    primes = sieve_of_eratosthenes(n)
    return len(primes)

def main():
    n = int(input())
    print(count_lonely_numbers(n))

if __name__ == "__main__":
    main()
```