To solve the problem of counting the prime numbers less than or equal to a given integer \( n \) (where \( 1 \leq n \leq 10^7 \)), we can efficiently use the Sieve of Eratosthenes algorithm. This algorithm allows us to find all prime numbers up to \( n \) in \( O(n \log \log n) \) time, which is suitable given the constraints.

Here’s a complete Python program that implements this approach:

```python
def count_primes(n):
    if n < 2:
        return 0
    
    # Create a boolean array "is_prime[0..n]" and initialize
    # all entries as true. A value in is_prime[i] will
    # finally be false if i is Not a prime, else true.
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers
    
    # Implementing the Sieve of Eratosthenes
    for start in range(2, int(n**0.5) + 1):
        if is_prime[start]:
            for multiple in range(start * start, n + 1, start):
                is_prime[multiple] = False
    
    # Count the number of primes
    prime_count = sum(is_prime)
    return prime_count

# Read input
n = int(input().strip())
# Get the count of primes and print the result
print(count_primes(n))
```

### Explanation of the Code:

1. **Input Handling**: We read an integer \( n \) from standard input.
2. **Sieve Initialization**: We create a list `is_prime` of size \( n + 1 \) initialized to `True`. The indices of this list represent numbers from 0 to \( n \), and we set `is_prime[0]` and `is_prime[1]` to `False` since 0 and 1 are not prime.
3. **Sieve of Eratosthenes**:
   - We iterate over each number starting from 2 up to the square root of \( n \).
   - For each prime number found, we mark all of its multiples as `False` (not prime).
4. **Counting Primes**: Finally, we sum up the `True` values in the `is_prime` list, which gives us the count of prime numbers up to \( n \).
5. **Output**: We print the count of prime numbers.

This implementation is efficient and works well within the provided constraints.