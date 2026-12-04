To solve the problem of counting "lonely numbers" (which are essentially prime numbers) in the range from 1 to n, we can use the Sieve of Eratosthenes algorithm. This algorithm is efficient for finding all prime numbers up to a given limit and works well within the constraints provided (1 ≤ n ≤ 10^7).

Here's a complete Python program that implements this approach:

```python
def count_lonely_numbers(n):
    if n < 2:
        return 0  # There are no prime numbers less than 2

    # Initialize a list to track prime status of numbers from 0 to n
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers

    # Implementing the Sieve of Eratosthenes
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False

    # Count the number of prime numbers
    prime_count = sum(is_prime)
    return prime_count

# Read input
n = int(input().strip())
# Get the count of lonely numbers (prime numbers)
result = count_lonely_numbers(n)
# Print the result
print(result)
```

### Explanation of the Code:

1. **Input Handling**: The program reads an integer `n` from standard input.

2. **Sieve of Eratosthenes**:
   - We create a list `is_prime` where each index represents whether that number is prime.
   - We initialize the first two indices (0 and 1) to `False` since neither are prime.
   - For each integer `i` starting from 2 up to the square root of `n`, if `i` is marked as prime, we mark all its multiples (starting from `i*i`) as non-prime.

3. **Counting Primes**: After marking non-prime numbers, we count the `True` values in the `is_prime` list, which gives us the total number of prime numbers (lonely numbers) up to `n`.

4. **Output**: Finally, we print the count of lonely numbers.

### Complexity:
- The time complexity of the Sieve of Eratosthenes is O(n log log n), which is efficient enough for n up to 10 million.
- The space complexity is O(n) due to the storage of the `is_prime` list.

This program will efficiently compute the number of lonely numbers for any valid input within the specified range.