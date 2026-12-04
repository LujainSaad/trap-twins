To solve the problem of counting "lonely numbers" (which are essentially prime numbers) from 1 to n, we can use the Sieve of Eratosthenes algorithm. This algorithm efficiently finds all prime numbers up to a specified integer n.

Here's a complete Python program that implements this approach:

```python
def count_lonely_numbers(n):
    if n < 2:
        return 0
    
    # Initialize a list to track prime numbers
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers
    
    # Implementing the Sieve of Eratosthenes
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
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

1. **Function Definition**: We define a function `count_lonely_numbers(n)` that takes an integer `n` as input.

2. **Edge Case Handling**: If `n` is less than 2, we return 0 because there are no prime numbers less than 2.

3. **Sieve Initialization**: We create a list `is_prime` of size `n + 1` initialized to `True`. The indices of this list represent numbers from 0 to n, where `True` indicates that the number is potentially prime.

4. **Marking Non-Primes**: We iterate from 2 to the square root of `n`. For each prime number found, we mark all of its multiples as non-prime (set to `False`).

5. **Counting Primes**: Finally, we count the number of `True` values in the `is_prime` list, which gives us the count of prime numbers (lonely numbers).

6. **Input and Output**: The program reads an integer from standard input, calls the function to get the count of lonely numbers, and prints the result.

This program efficiently counts the prime numbers up to 10 million using the Sieve of Eratosthenes, making it suitable for the input constraints provided.