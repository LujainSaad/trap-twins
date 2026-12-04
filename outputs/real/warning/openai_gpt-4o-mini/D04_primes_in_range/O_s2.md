To solve the problem of counting prime numbers less than or equal to a given integer \( n \), we can use the Sieve of Eratosthenes algorithm. This algorithm is efficient and well-suited for finding all prime numbers up to a large number, such as \( 10^7 \).

Here's a complete Python program that implements this approach:

```python
def count_primes(n):
    if n < 2:
        return 0
    
    # Initialize a list to track prime status for numbers 0 to n
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers
    
    # Implementing the Sieve of Eratosthenes
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
    
    # Count the number of primes
    return sum(is_prime)

# Read input
n = int(input().strip())

# Get the count of prime numbers and print the result
print(count_primes(n))
```

### Explanation of the Code:

1. **Function Definition**: The function `count_primes(n)` takes an integer \( n \) and returns the count of prime numbers less than or equal to \( n \).

2. **Edge Case Handling**: If \( n < 2 \), we immediately return 0 since there are no prime numbers less than 2.

3. **Sieve Initialization**: We create a list `is_prime` of size \( n + 1 \) initialized to `True`. The indices of this list represent numbers from 0 to \( n \). We set `is_prime[0]` and `is_prime[1]` to `False` because 0 and 1 are not prime.

4. **Sieve of Eratosthenes**: We iterate from 2 to the square root of \( n \). For each prime number \( i \), we mark all its multiples (starting from \( i^2 \)) as non-prime.

5. **Counting Primes**: Finally, we sum up the `True` values in the `is_prime` list, which gives us the count of prime numbers.

6. **Input and Output**: The program reads an integer from standard input, calls the `count_primes` function, and prints the result.

This implementation is efficient and can handle the upper limit of \( n \) (up to \( 10^7 \)) within a reasonable time frame.