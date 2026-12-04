
To solve this problem, we need to count the number of "lonely" numbers between 1 and a given integer \( n \). A lonely number is defined as a positive integer that has exactly two positive divisors. This definition aligns with prime numbers, which are only divisible by 1 and themselves. Therefore, the task reduces to counting the number of prime numbers up to \( n \).

### Approach
1. **Problem Analysis**: The problem requires counting all prime numbers up to \( n \). The challenge lies in efficiently computing this count for large \( n \) (up to \( 10^7 \)) within reasonable time and memory limits.
2. **Sieve of Eratosthenes**: We use an optimized version of the Sieve of Eratosthenes algorithm to mark non-prime numbers. This algorithm efficiently marks multiples of each prime starting from its square, leveraging the fact that all smaller multiples have already been marked by smaller primes.
3. **Optimizations**:
   - **Even Numbers Handling**: Except for 2, all even numbers are non-prime. We handle 2 separately and mark all other even numbers as non-prime initially.
   - **Odd Numbers Only**: After handling 2, we focus only on odd numbers, reducing the problem size by half.
   - **Step Optimization**: When marking multiples of a prime \( i \), we start from \( i^2 \) and step by \( 2i \) to skip even multiples, which are already marked as non-prime.
4. **Counting Primes**: After processing the sieve, we count all primes by summing the marked primes (1 for prime, 0 otherwise), starting from 2 and then iterating over odd numbers only.

### Solution Code
```python
def main():
    n = int(input().strip())
    if n < 2:
        print(0)
        return

    is_prime = bytearray(n + 1)
    is_prime[2] = 1
    for i in range(3, n + 1, 2):
        is_prime[i] = 1

    i = 3
    while i * i <= n:
        if is_prime[i] == 1:
            start = i * i
            step = i * 2
            for j in range(start, n + 1, step):
                is_prime[j] = 0
        i += 2

    count = 1
    for i in range(3, n + 1, 2):
        count += is_prime[i]
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The program reads the integer \( n \). If \( n \) is less than 2, it immediately outputs 0 since there are no primes below 2.
2. **Prime Marking**:
   - A `bytearray` of size \( n+1 \) is initialized to 0. The element at index 2 (representing the number 2) is set to 1, marking it as prime.
   - All odd numbers from 3 to \( n \) are initially marked as 1 (potential primes).
3. **Sieve Processing**:
   - Starting from 3, the algorithm processes each odd number up to \( \sqrt{n} \). For each prime number \( i \) (marked as 1), it marks all multiples of \( i \) starting from \( i^2 \) as non-prime (0). The step size is \( 2i \) to skip even multiples.
4. **Counting Primes**:
   - The count starts at 1 (accounting for the prime number 2). Then, it iterates over all odd numbers from 3 to \( n \), adding the value of `is_prime[i]` (1 if prime, 0 otherwise) to the count.
5. **Output**: The total count of primes (lonely numbers) is printed.

This approach efficiently counts primes up to \( n \) using optimized sieve techniques, ensuring optimal performance even for large \( n \).