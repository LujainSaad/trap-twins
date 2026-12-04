To solve the problem of counting prime numbers up to a given integer \( n \), we can use the Sieve of Eratosthenes algorithm. This algorithm is efficient for generating all prime numbers up to a specified integer and works well within the constraints provided (1 ≤ n ≤ 10^7).

Here's how the Sieve of Eratosthenes works:
1. Create a boolean array `is_prime` of size \( n + 1 \) initialized to `True`. This array will help us track which numbers are prime.
2. Set the indices 0 and 1 to `False` since 0 and 1 are not prime numbers.
3. For each integer \( p \) starting from 2, if \( p \) is still marked as prime, mark all multiples of \( p \) (starting from \( p^2 \)) as not prime.
4. Finally, count the numbers that remain marked as prime.

Here's the complete Python program implementing this approach:

```python
def count_primes(n):
    if n < 2:
        return 0
    
    # Initialize a list to track prime status
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers
    
    # Implementing the Sieve of Eratosthenes
    for p in range(2, int(n**0.5) + 1):
        if is_prime[p]:
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False
    
    # Count the number of primes
    prime_count = sum(is_prime)
    return prime_count

# Read input
n = int(input().strip())
# Get the count of prime numbers up to n
result = count_primes(n)
# Print the result
print(result)
```

### Explanation of the Code:
- The function `count_primes(n)` implements the Sieve of Eratosthenes.
- It initializes a boolean list `is_prime` to keep track of prime numbers.
- It iterates through potential prime candidates and marks their multiples as non-prime.
- Finally, it counts the number of `True` values in the `is_prime` list, which corresponds to the number of prime numbers up to \( n \).
- The program reads an integer \( n \) from standard input, calls the `count_primes` function, and prints the result.

### Performance:
This implementation is efficient and runs in \( O(n \log \log n) \) time, making it suitable for the upper limit of \( n = 10^7 \).