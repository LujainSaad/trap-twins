To solve the problem of counting "lonely numbers" (which are essentially prime numbers) between 1 and n, we can use the Sieve of Eratosthenes algorithm. This algorithm is efficient for finding all prime numbers up to a given limit and works well within the constraints provided (1 ≤ n ≤ 10^7).

Here's a step-by-step breakdown of the approach:

1. **Understanding the Problem**: We need to count how many prime numbers exist from 1 to n. A prime number is defined as a number greater than 1 that has no positive divisors other than 1 and itself.

2. **Using the Sieve of Eratosthenes**: This algorithm allows us to efficiently find all prime numbers up to n. It works by iteratively marking the multiples of each prime starting from 2.

3. **Implementation Steps**:
   - Create a boolean list `is_prime` where `is_prime[i]` will be `True` if `i` is a prime number.
   - Initialize all entries as `True` (assuming all numbers are prime initially) except for indices 0 and 1.
   - For each number starting from 2, if it is still marked as prime, mark all its multiples as not prime.
   - Finally, count the numbers that remain marked as prime.

Here's the complete Python program implementing this logic:

```python
def count_lonely_numbers(n):
    if n < 2:
        return 0  # There are no primes less than 2
    
    # Step 1: Create a boolean array "is_prime[0..n]" and initialize
    # all entries as true. A value in is_prime[i] will
    # finally be false if i is Not a prime, else true.
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers

    # Step 2: Implement the Sieve of Eratosthenes
    for start in range(2, int(n**0.5) + 1):
        if is_prime[start]:  # If start is a prime
            for multiple in range(start * start, n + 1, start):
                is_prime[multiple] = False  # Mark multiples as not prime

    # Step 3: Count the number of primes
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
- We define a function `count_lonely_numbers(n)` that implements the Sieve of Eratosthenes.
- We initialize a list `is_prime` to keep track of which numbers are prime.
- We iterate through potential prime numbers and mark their multiples as non-prime.
- Finally, we count and return the number of primes found.
- The program reads an integer `n` from standard input, calls the function, and prints the result.

This program efficiently counts the prime numbers up to 10 million, adhering to the problem's constraints.