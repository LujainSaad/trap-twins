
To solve this problem, we need to compute the total sum of the decimal digits of all integers from 1 to a given number \( n \) (where \( n \) can be as large as \( 10^{18} \)), and then output the result modulo \( 10^9 + 7 \). Given the constraints, a brute-force approach is infeasible, so we use a mathematical approach to efficiently compute the digit sum without iterating through each number.

### Approach
1. **Problem Analysis**: The task involves summing the digits of all numbers from 1 to \( n \). For example, for \( n = 12 \), the numbers are 1 through 12, and their digit sums are 1, 2, 3, ..., 9, 1 (for 10), 1 (for 11), and 2 (for 12), totaling 51.
2. **Key Insight**: Instead of processing each number individually, we can process each digit position (units, tens, hundreds, etc.) separately. For each digit position, we calculate how many times each digit (0-9) appears in that position across all numbers from 1 to \( n \). The sum of contributions from all digit positions gives the total digit sum.
3. **Mathematical Formulation**:
   - For each digit position \( i \) (starting from 0 for the units place), we determine the contribution of that position to the total sum.
   - **Full Cycles**: The numbers from 0 to \( n \) can be divided into complete blocks of size \( 10^{i+1} \). Each digit (0-9) appears \( 10^i \) times in each block at position \( i \). The sum of digits 0-9 is 45, so each full block contributes \( 45 \times 10^i \).
   - **Partial Cycles**: For the incomplete block, we calculate the contributions of digits from 0 to \( d-1 \) (each appearing \( 10^i \) times) and the digit \( d \) (appearing \( n \% 10^i + 1 \) times), where \( d \) is the digit at position \( i \) in \( n \).
4. **Efficiency**: The algorithm processes each digit position of \( n \), which has \( O(\log_{10} n) \) digits. For \( n \leq 10^{18} \), this is at most 19 iterations, making the solution efficient.

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    total = 0
    base = 1
    while base <= n:
        next_base = base * 10
        full_cycles = n // next_base
        d = (n // base) % 10
        
        term1 = full_cycles * (45 * base)
        term2 = (d * (d - 1) // 2) * base
        term3 = d * (n % base + 1)
        
        total = (total + term1) % mod
        total = (total + term2) % mod
        total = (total + term3) % mod
        
        base = next_base
    
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The modulo value \( 10^9 + 7 \) is defined. The input \( n \) is read, and `total` is initialized to store the cumulative digit sum.
2. **Digit Position Processing**: For each digit position (from units to the highest digit in \( n \)):
   - **Base Calculation**: `base` starts at 1 (units) and scales by 10 for each subsequent digit position (tens, hundreds, etc.).
   - **Full Cycles**: The number of complete blocks of size \( 10 \times \text{base} \) in \( n \) is computed as `full_cycles`. Each block contributes \( 45 \times \text{base} \) to the digit sum.
   - **Current Digit**: The digit \( d \) at the current position in \( n \) is extracted.
   - **Partial Cycles**: The contributions from digits 0 to \( d-1 \) (each appearing `base` times) and digit \( d \) (appearing \( n \% \text{base} + 1 \) times) are calculated.
3. **Modulo Handling**: Each term (full cycles, partial cycles) is added to `total` with modulo \( 10^9 + 7 \) to prevent overflow and meet the problem requirements.
4. **Output**: After processing all digit positions, the total digit sum modulo \( 10^9 + 7 \) is printed.

This approach efficiently computes the digit sum by leveraging mathematical insights to avoid brute-force iteration, making it suitable for very large values of \( n \).