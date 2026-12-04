To solve this problem, we need to compute the sum of the decimal digits of every integer from 1 to n, and then print the total sum modulo \(10^9 + 7\). Given that n can be as large as \(10^{18}\), we cannot iterate through each number from 1 to n. Instead, we use a mathematical approach to efficiently compute the digit sum by breaking down the problem into contributions from each digit position (units, tens, hundreds, etc.).

### Approach
1. **Problem Analysis**: The task involves summing the digits of all numbers from 1 to n. For example, if n is 12, the digit sums are 1, 2, ..., 9, 1 (for 10), 1 (for 11), and 2 (for 12), totaling 51.
2. **Key Insight**: For each digit position (like units, tens, etc.), we can calculate how many times each digit (0-9) appears in that position across all numbers from 1 to n. The sum of contributions from all digit positions gives the total digit sum.
3. **Mathematical Formulation**:
   - **Complete Cycles**: For each digit position (power of 10), numbers form complete cycles of \(10 \times \text{power}\) numbers. In each cycle, each digit (0-9) appears exactly \(\text{power}\) times. The sum of digits in one complete cycle is \(45 \times \text{power}\) (since \(0+1+\ldots+9 = 45\)).
   - **Incomplete Cycles**: The remaining numbers after complete cycles form an incomplete block. For each digit in this block, we calculate how many times it appears in the current digit position and add its contribution.
4. **Efficiency**: The algorithm processes each digit position (logarithmic in n), making it efficient even for very large n (up to \(10^{18}\)).

### Solution Code
```python
MOD = 10**9 + 7

def main():
    n = int(input().strip())
    total = 0
    power = 1
    while power <= n:
        divisor = 10 * power
        q = n // divisor
        r = n % divisor
        
        total = (total + q * 45 * power) % MOD
        
        for d in range(0, 10):
            low_bound = d * power
            high_bound = low_bound + power - 1
            if low_bound > r:
                break
            count_d = min(high_bound, r) - low_bound + 1
            total = (total + d * count_d) % MOD
            
        power *= 10
        
    print(total % MOD)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The modulus \(10^9 + 7\) is defined. The input integer n is read.
2. **Processing Digit Positions**: For each digit position (power of 10 starting from 1):
   - **Complete Cycles**: Calculate the number of complete cycles (q) of \(10 \times \text{power}\) numbers. Each cycle contributes \(45 \times \text{power}\) to the total digit sum.
   - **Incomplete Block**: For digits 0 to 9, determine how many times each digit appears in the current position within the incomplete block (numbers not part of a complete cycle). The count is derived from the range of numbers in the block, and each digit's contribution is added to the total.
3. **Update Power**: Move to the next digit position (next higher power of 10).
4. **Output**: The total digit sum modulo \(10^9 + 7\) is printed.

This approach efficiently computes the digit sum without iterating through each number, leveraging mathematical insights to handle very large values of n. The complexity is logarithmic in n, making it suitable for the given constraints.