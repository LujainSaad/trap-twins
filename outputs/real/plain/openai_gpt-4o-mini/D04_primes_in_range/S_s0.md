To solve the problem of counting "lonely numbers" (which are essentially prime numbers) from 1 to n, we can use the Sieve of Eratosthenes algorithm. This algorithm efficiently finds all prime numbers up to a given limit, which in this case is n.

Here's a complete Python program that implements this approach:

```python
def count_lonely_numbers(n):
    if n < 2:
        return 0
    
    # Create a boolean array "is_prime[0..n]" and initialize
    # all entries as true. A value in is_prime[i] will
    # finally be false if i is Not a prime, else true.
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers

    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            # Mark all multiples of i as false
            for j in range(i * i, n + 1, i):
                is_prime[j] = False

    # Count the number of prime numbers
    return sum(is_prime)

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
   - We initialize the first two indices (0 and 1) to `False` since they are not prime.
   - We iterate from 2 to the square root of `n`. For each prime number found, we mark all of its multiples as non-prime.
3. **Counting Primes**: Finally, we sum up the `True` values in the `is_prime` list to get the count of prime numbers, which corresponds to the count of lonely numbers.
4. **Output**: The result is printed to standard output.

This approach is efficient and works well within the constraints provided (up to \(10^7\)). The Sieve of Eratosthenes runs in \(O(n \log \log n)\) time, making it suitable for this problem size.