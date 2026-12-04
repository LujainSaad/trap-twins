```python
def sieve_of_eratosthenes(n):
    """Return a list of all primes less than or equal to n."""
    sieve = [True] * (n + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers
    for current_prime in range(2, int(n**0.5) + 1):
        if sieve[current_prime]:
            for multiple in range(current_prime*2, n + 1, current_prime):
                sieve[multiple] = False
    return sum(1 for is_prime in sieve if is_prime)

def main():
    """Read an integer from standard input and print the number of primes not greater than it."""
    n = int(input())
    print(sieve_of_eratosthenes(n))

if __name__ == "__main__":
    main()
```