Here's a complete Python program that counts the number of prime numbers less than or equal to a given integer \( n \) using the Sieve of Eratosthenes algorithm. This method is efficient and suitable for the input constraints provided (up to \( 10^7 \)).

```python
def count_primes(n):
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

    # Count the number of primes
    return sum(is_prime)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(count_primes(n))
```

### Explanation:
1. **Input Handling**: The program reads an integer \( n \) from standard input.
2. **Sieve of Eratosthenes**:
   - We create a list `is_prime` where each index represents whether that number is prime.
   - We initialize the list to `True` for all numbers greater than 1.
   - We then iterate from 2 to the square root of \( n \). For each prime number found, we mark all of its multiples as non-prime.
3. **Counting Primes**: Finally, we sum up the `True` values in the `is_prime` list to get the count of prime numbers.
4. **Output**: The result is printed to standard output.

This program efficiently counts the number of primes up to \( n \) and works well within the constraints provided.