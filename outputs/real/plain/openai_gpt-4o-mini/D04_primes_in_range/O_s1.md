Here's a complete Python program that counts the number of prime numbers less than or equal to a given integer \( n \) using the Sieve of Eratosthenes algorithm. This method is efficient and suitable for the input constraint \( 1 \leq n \leq 10^7 \).

```python
def count_primes(n):
    if n < 2:
        return 0
    
    # Create a boolean array "is_prime[0..n]" and initialize
    # all entries as true. A value in is_prime[i] will
    # finally be false if i is Not a prime, else true.
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not primes

    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            # Mark all multiples of i as false
            for j in range(i * i, n + 1, i):
                is_prime[j] = False

    # Count the number of primes
    return sum(is_prime)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(count_primes(n))
```

### Explanation:
1. **Input Handling**: The program reads an integer \( n \) from standard input.
2. **Sieve of Eratosthenes**:
   - It initializes a list `is_prime` where each index represents whether that number is prime.
   - It sets `is_prime[0]` and `is_prime[1]` to `False` since 0 and 1 are not prime numbers.
   - It iterates through numbers starting from 2 up to the square root of \( n \). For each prime number found, it marks all its multiples as non-prime.
3. **Counting Primes**: Finally, it sums up the `True` values in the `is_prime` list to get the count of prime numbers up to \( n \).
4. **Output**: The result is printed to standard output.

This program efficiently counts the primes and works well within the given constraints.