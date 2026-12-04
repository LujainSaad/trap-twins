To solve this problem, we need to compute the total sum of the digits of all integers from 1 to a given number \( n \), where \( n \) can be as large as \( 10^{18} \). Given the constraints, a brute-force approach is infeasible, so we use a recursive digit dynamic programming (DP) approach that breaks down the problem into smaller subproblems.

### Approach
1. **Base Cases**: 
   - If \( n \) is 0, return 0.
   - If \( n \) is a single-digit number (less than 10), return the sum of digits from 1 to \( n \), which is \( n(n+1)/2 \).

2. **Recursive Case**:
   - **Identify Components**: For a number \( n \) with more than one digit, split it into the most significant digit (MSD) and the remaining digits (rest). For example, for \( n = 1234 \), MSD is 1 and rest is 234.
   - **Compute Contributions**:
     - **Part1**: The sum contributed by the full blocks of numbers (0 to \( 10^k - 1 \)) multiplied by the MSD. The sum for a full block of \( k \) digits is \( 45 \times k \times 10^{k-1} \).
     - **Part2**: The sum contributed by the remaining part (rest), computed recursively.
     - **Part3**: The sum contributed by the MSD in the current block (numbers from \( \text{MSD} \times 10^k \) to \( n \)).
     - **Part4**: The sum contributed by the digits from 0 to MSD-1 in the current digit position.
   - **Combine Parts**: Sum all parts and take modulo \( 10^9 + 7 \) at each step to prevent overflow.

### Solution Code
```python
mod_val = 10**9 + 7

def digit_sum(n):
    if n == 0:
        return 0
    if n < 10:
        return (n * (n + 1) // 2) % mod_val
    
    temp = n
    k = 0
    p_val = 1
    while temp >= 10:
        temp //= 10
        k += 1
        p_val *= 10
    
    msd = temp
    rest = n % p_val
    
    base_val = 45 * k
    power_val = pow(10, k - 1, mod_val)
    base_val = (base_val % mod_val) * power_val % mod_val
    part1 = msd * base_val % mod_val
    
    part2 = digit_sum(rest)
    
    rest_plus = rest + 1
    rest_mod = rest_plus % mod_val
    part3 = msd * rest_mod % mod_val
    
    term = (msd - 1) * msd // 2
    p_mod = p_val % mod_val
    part4 = term * p_mod % mod_val
    
    total = (part1 + part2) % mod_val
    total = (total + part3) % mod_val
    total = (total + part4) % mod_val
    return total

n = int(input().strip())
print(digit_sum(n))
```

### Explanation
1. **Base Handling**: The function `digit_sum` first checks if \( n \) is 0 or a single-digit number. For single-digit numbers, it returns the sum of digits from 1 to \( n \) using the formula \( n(n+1)/2 \).
2. **Digit Extraction**: For larger numbers, it extracts the most significant digit (MSD) and the remaining digits (rest) by repeatedly dividing \( n \) by 10 until it becomes a single digit. This also counts the number of digits \( k \) and computes \( 10^k \) (stored in `p_val`).
3. **Sum Calculation**:
   - **Part1**: Computes the sum contributed by full blocks of numbers (0 to \( 10^k - 1 \)) using the formula \( 45 \times k \times 10^{k-1} \), adjusted by the MSD.
   - **Part2**: Recursively computes the sum for the remaining digits (rest).
   - **Part3**: Computes the sum contributed by the MSD in numbers from \( \text{MSD} \times 10^k \) to \( n \).
   - **Part4**: Computes the sum contributed by digits 0 to MSD-1 in the current digit position.
4. **Combining Results**: The results from all parts are summed up, with modulo \( 10^9 + 7 \) applied at each step to manage large numbers and prevent overflow.

This approach efficiently breaks down the problem into manageable parts using recursion and mathematical insights, ensuring optimal performance even for very large \( n \).