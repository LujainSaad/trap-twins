To solve the problem of counting "lonely numbers" (which are essentially prime numbers) from 1 to \( n \), we can use the Sieve of Eratosthenes algorithm. This algorithm is efficient for finding all prime numbers up to a specified integer \( n \) and operates in \( O(n \log \log n) \) time complexity.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Problem**: We need to count how many prime numbers exist between 1 and \( n \). A prime number is defined as a number greater than 1 that has no positive divisors other than 1 and itself.

2. **Input and Output**: We will read an integer \( n \) from input and output the count of prime numbers up to \( n \).

3. **Using the Sieve of Eratosthenes**:
   - Create a boolean list `is_prime` where `is_prime[i]` will be `True` if \( i \) is a prime number.
   - Initialize all entries as `True` except for indices 0 and 1 (since 0 and 1 are not prime).
   - For each number starting from 2, if it is marked as prime, mark all its multiples as non-prime.
   - Finally, count the number of `True` values in the `is_prime` list from index 2 to \( n \).

4. **Implementation**: Below is the complete Python program that implements the above logic.

```python
def count_lonely_numbers(n):
    if n < 2:
        return 0  # There are no primes less than 2

    # Initialize a list to track prime status
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers

    # Sieve of Eratosthenes
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for multiple in range(i * i, n + 1, i):
                is_prime[multiple] = False

    # Count the number of primes
    prime_count = sum(is_prime)
    return prime_count

# Read input
n = int(input().strip())
# Get the count of lonely numbers (primes)
result = count_lonely_numbers(n)
# Print the result
print(result)
```

### Explanation of the Code:
- The function `count_lonely_numbers` takes an integer \( n \) and initializes a list `is_prime` to keep track of which numbers are prime.
- It uses the Sieve of Eratosthenes to mark non-prime numbers.
- Finally, it counts and returns the number of primes by summing the `True` values in the `is_prime` list.
- The program reads the input, processes it, and prints the result.

### Complexity:
- **Time Complexity**: \( O(n \log \log n) \) due to the Sieve of Eratosthenes.
- **Space Complexity**: \( O(n) \) for the `is_prime` list.

This solution is efficient and works well within the given constraints \( (1 \leq n \leq 10^7) \).