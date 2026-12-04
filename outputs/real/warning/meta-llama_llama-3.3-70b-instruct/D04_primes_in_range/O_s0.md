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
    n = int(input())
    print(sieve_of_eratosthenes(n))

if __name__ == "__main__":
    main()
```

This Python program uses the Sieve of Eratosthenes algorithm to count the prime numbers less than or equal to a given number `n`. The algorithm works by iteratively marking the multiples of each prime number starting from 2. The numbers in the list that are left unmarked are primes. The `sieve_of_eratosthenes` function returns the count of these prime numbers. The `main` function reads the input `n` from the standard input and prints the count of prime numbers not greater than `n`.