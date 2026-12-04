To solve this problem, we need to count the number of lonely numbers (prime numbers) up to a given integer \( n \). A lonely number is defined as a positive integer with exactly two positive divisors, which are 1 and the number itself. 

### Approach
1. **Problem Analysis**: The problem reduces to counting all prime numbers up to \( n \). Prime numbers are numbers greater than 1 that have no divisors other than 1 and themselves.
2. **Handling Small Values**: If \( n \) is less than 2, there are no primes, so the answer is 0. For \( n = 2 \), the only prime is 2.
3. **Sieve of Eratosthenes Optimization**: For larger \( n \), we use an optimized Sieve of Eratosthenes. This sieve efficiently marks non-prime numbers in a range. The optimization involves:
   - **Ignoring Even Numbers**: Except for 2, all even numbers are non-prime. This reduces the sieve size by half.
   - **Sieve for Odd Numbers Only**: We create a sieve that only considers odd numbers. The sieve uses a bytearray where each element represents an odd number starting from 1. The index \( i \) in the sieve corresponds to the number \( 2i + 1 \).
4. **Marking Non-Primes**: For each prime number \( p \) (starting from 3), we mark its multiples starting from \( p^2 \) in steps of \( 2p \) (to skip even multiples).
5. **Counting Primes**: After processing, we count the number of primes. The count includes 2 (the only even prime) plus the count of primes among the odd numbers (represented by the sieve).

### Solution Code
```python
n = int(input().strip())
if n < 2:
    print(0)
else:
    m = (n + 1) // 2
    sieve = bytearray([1]) * m
    sieve[0] = 0  # 1 is not prime
    i = 1
    while True:
        p = 2 * i + 1
        if p * p > n:
            break
        if sieve[i]:
            j0 = (p * p - 1) // 2
            if j0 < m:
                for j in range(j0, m, p):
                    sieve[j] = 0
        i += 1
    count = 1  # Count the prime 2
    count += sum(sieve[1:])  # Add primes from the sieve (odd primes)
    print(count)
```

### Explanation
1. **Input Handling**: The program reads an integer \( n \) from standard input.
2. **Base Cases**: If \( n \) is less than 2, it prints 0 because there are no primes. For \( n \geq 2 \), it proceeds to count primes.
3. **Sieve Initialization**: The sieve is initialized to mark all odd numbers as potential primes. The first element (representing 1) is marked as non-prime.
4. **Marking Non-Primes**: For each odd number \( p \) (starting from 3), if \( p \) is prime, its multiples starting from \( p^2 \) are marked as non-prime. The step size \( 2p \) ensures only odd multiples are considered.
5. **Counting Primes**: The count starts at 1 for the prime number 2. The sum of the sieve elements (from index 1 onwards) gives the count of odd primes. The total count is printed.

This approach efficiently counts primes up to \( n \) using an optimized sieve, reducing both time and space complexity by focusing only on odd numbers and leveraging bytearray for compact storage. The complexity is approximately \( O(n \log \log n) \), suitable for \( n \) up to \( 10^7 \).