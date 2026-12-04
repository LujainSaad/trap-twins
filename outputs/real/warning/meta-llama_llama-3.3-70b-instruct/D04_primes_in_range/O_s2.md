```python
def count_primes(n):
    """
    Count the prime numbers p with p ≤ n.

    Args:
    n (int): The upper limit.

    Returns:
    int: The number of primes not greater than n.
    """
    sieve = [True] * (n + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers

    # Iterate from 2 to sqrt(n)
    for current_prime in range(2, int(n**0.5) + 1):
        # If current_prime is prime, mark as composite all the multiples of current_prime
        if sieve[current_prime]:
            for multiple in range(current_prime * current_prime, n + 1, current_prime):
                sieve[multiple] = False

    # Count all prime numbers in the list
    return sum(1 for is_prime in sieve if is_prime)


if __name__ == "__main__":
    n = int(input())
    print(count_primes(n))
```