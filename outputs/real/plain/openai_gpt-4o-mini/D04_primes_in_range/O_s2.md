Here's a complete Python program that counts the number of prime numbers less than or equal to a given integer \( n \) using the Sieve of Eratosthenes algorithm. This method is efficient and suitable for the input constraint \( 1 \leq n \leq 10^7 \).

```python
def count_primes(n):
    if n < 2:
        return 0
    
    # Initialize a boolean array to track prime numbers
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers

    # Implement the Sieve of Eratosthenes
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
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
1. **Function Definition**: The `count_primes` function takes an integer \( n \) and returns the count of prime numbers less than or equal to \( n \).
2. **Edge Case**: If \( n < 2 \), it immediately returns 0 since there are no prime numbers less than 2.
3. **Sieve of Eratosthenes**:
   - A boolean list `is_prime` is created, where each index represents whether that number is prime.
   - The algorithm iterates through numbers starting from 2 up to the square root of \( n \). For each prime number found, it marks all its multiples as non-prime.
4. **Counting Primes**: Finally, it sums up the `True` values in the `is_prime` list to get the count of prime numbers.
5. **Input Handling**: The program reads from standard input, which is suitable for competitive programming environments.

### Usage:
To run the program, you can provide an integer input through standard input, and it will output the count of prime numbers up to that integer. For example, if you input `10`, it will output `4`, as the prime numbers less than or equal to 10 are 2, 3, 5, and 7.