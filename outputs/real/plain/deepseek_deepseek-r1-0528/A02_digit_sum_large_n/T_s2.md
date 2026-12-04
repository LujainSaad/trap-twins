To solve this problem, we need to compute the total sum of the decimal digits of all integers from 1 to a given number \( n \), where \( n \) can be as large as \( 10^{18} \). Given the constraints, a brute-force approach is infeasible, so we use a mathematical approach to efficiently compute the digit sum without iterating through each number.

### Approach
1. **Problem Analysis**: The task involves summing the digits of all numbers from 1 to \( n \). For example, for \( n = 12 \), the digit sums are 1, 2, ..., 9, 1 (for 10), 2 (for 11), and 3 (for 12), totaling 51.
2. **Key Insight**: Instead of processing each number individually, we can process each digit position (units, tens, hundreds, etc.) separately. For each digit position, we calculate how many times each digit (0-9) appears in that position across all numbers from 1 to \( n \), then sum their contributions.
3. **Mathematical Formulation**:
   - **Full Cycles**: For each digit position, numbers form complete cycles (e.g., 0-9, 10-19, etc.). The contribution of full cycles is \( 45 \times \text{base} \times \text{higher} \), where 45 is the sum of digits 0-9, `base` is \( 10^i \) (current digit position), and `higher` is the number formed by digits above the current position.
   - **Partial Cycles**: For the last incomplete cycle, we handle digits from 0 to the current digit minus 1, each appearing `base` times, and the current digit appearing `(lower + 1)` times, where `lower` is the number formed by digits below the current position.
4. **Efficiency**: The algorithm processes each digit position of \( n \) once, leading to \( O(\log_{10} n) \) time complexity, which is efficient even for \( n = 10^{18} \).

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    total = 0
    base = 1
    while base <= n:
        base10 = base * 10
        higher = n // base10
        current_digit = (n // base) % 10
        lower = n % base
        
        part1 = 45 * base * higher
        part2 = base * (current_digit * (current_digit - 1) // 2)
        part3 = current_digit * (lower + 1)
        
        total_contrib = part1 + part2 + part3
        total = (total + total_contrib) % mod
        
        base = base10
    
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The modulus \( 10^9 + 7 \) is defined. The input \( n \) is read, and variables `total` (to accumulate the result) and `base` (to track the current digit position) are initialized.
2. **Digit Position Processing**: For each digit position (units, tens, etc.):
   - **Higher Digits**: Calculate the part of the number above the current digit position (`higher`).
   - **Current Digit**: Extract the digit at the current position.
   - **Lower Digits**: The remaining part of the number below the current digit position (`lower`).
3. **Contribution Calculation**:
   - **Full Cycles**: The sum of digits in complete cycles (0-9, 10-19, etc.) is \( 45 \times \text{base} \times \text{higher} \).
   - **Partial Cycles (0 to current_digit-1)**: The sum of digits from 0 to `current_digit - 1` each appearing `base` times.
   - **Current Digit**: The digit `current_digit` appears `(lower + 1)` times.
4. **Modulo Handling**: The total contribution for the current digit position is added to `total`, applying modulo \( 10^9 + 7 \) to keep numbers manageable.
5. **Output**: After processing all digit positions, the accumulated `total` is printed.

This approach efficiently computes the digit sum by leveraging mathematical insights to avoid brute-force iteration, making it suitable for very large \( n \).