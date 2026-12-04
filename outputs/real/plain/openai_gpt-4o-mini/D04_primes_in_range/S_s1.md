To solve the problem of counting "lonely numbers" (which are essentially prime numbers) between 1 and a given integer \( n \), we can use the Sieve of Eratosthenes algorithm. This algorithm efficiently finds all prime numbers up to a specified integer and is well-suited for our input constraints (up to \( 10^7 \)).

Here's the complete Python program that implements this approach:

```python
def count_lonely_numbers(n):
    if n < 2:
        return 0  # There are no prime numbers less than 2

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
    return sum(is_prime)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(count_lonely_numbers(n))
```

### Explanation of the Code:

1. **Input Handling**: The program reads an integer \( n \) from standard input.

2. **Sieve of Eratosthenes**:
   - We create a list `is_prime` where each index represents whether that number is prime.
   - We initialize the first two entries (0 and 1) to `False` since they are not prime.
   - For each number starting from 2 up to the square root of \( n \), if the number is still marked as prime, we mark all its multiples as not prime.

3. **Counting Primes**: After marking non-prime numbers, we simply sum up the `True` values in the `is_prime` list to get the count of prime numbers.

4. **Output**: Finally, the program prints the count of lonely numbers (primes) between 1 and \( n \).

### Complexity:
- The time complexity of the Sieve of Eratosthenes is \( O(n \log \log n) \), which is efficient enough for \( n \) up to \( 10^7 \).
- The space complexity is \( O(n) \) due to the storage of the `is_prime` list. 

This program will efficiently compute the number of prime numbers (lonely numbers) for any valid input within the specified range.