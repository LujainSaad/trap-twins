```python
import math

def sieve_of_eratosthenes(n):
    """Create a sieve of Eratosthenes up to n."""
    sieve = [True] * (n + 1)
    sieve[0:2] = [False, False]  # 0 and 1 are not prime numbers
    for current_prime in range(2, int(math.sqrt(n)) + 1):
        if sieve[current_prime]:
            for multiple in range(current_prime * current_prime, n + 1, current_prime):
                sieve[multiple] = False
    return sieve

def count_primes_in_range(L, R):
    """Count the prime numbers in the range [L, R]."""
    # Create a sieve up to R
    sieve = sieve_of_eratosthenes(R)
    
    # Count the prime numbers in the range [L, R]
    count = 0
    for num in range(L, R + 1):
        if sieve[num]:
            count += 1
    return count

def main():
    # Read the input
    L, R = map(int, input().split())
    
    # If R - L is less than or equal to 10^6, we can use the sieve of Eratosthenes
    if R - L <= 10**6:
        print(count_primes_in_range(L, R))
    else:
        # For larger ranges, we would need a more efficient algorithm, such as the Sieve of Atkin or the Sieve of Sundaram
        # However, for this problem, we can use a simple trial division method
        def is_prime(n):
            if n < 2:
                return False
            for i in range(2, int(math.sqrt(n)) + 1):
                if n % i == 0:
                    return False
            return True
        
        count = 0
        for num in range(L, R + 1):
            if is_prime(num):
                count += 1
        print(count)

if __name__ == "__main__":
    main()
```