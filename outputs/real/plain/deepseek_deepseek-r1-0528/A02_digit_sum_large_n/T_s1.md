To solve this problem, we need to compute the total sum of the decimal digits of all integers from 1 to n, where n can be as large as \(10^{18}\). Given the constraints, a brute-force approach is infeasible. Instead, we use a mathematical approach that processes each digit position (units, tens, hundreds, etc.) separately, leveraging the properties of numbers and digit contributions.

### Approach
1. **Digit Position Processing**: For each digit position (from units to the highest digit in n), we calculate the contribution of each digit (0-9) at that position across all numbers from 1 to n.
2. **Full Cycles Contribution**: For each digit position, numbers can be divided into full cycles where each digit (0-9) appears an equal number of times. The contribution of these full cycles is \(45 \times q \times \text{base}\), where \(q\) is the number of full cycles and base is \(10^{\text{position}}\).
3. **Incomplete Cycles Contribution**: For the current digit position, if the digit in n (current_digit) is greater than 0, digits from 0 to current_digit-1 each appear in an incomplete cycle. The sum of these digits is \(\frac{\text{current\_digit} \times (\text{current\_digit} - 1)}{2} \times \text{base}\).
4. **Remaining Numbers Contribution**: The remaining numbers after incomplete cycles have the current digit equal to current_digit. The contribution of these numbers is \(\text{current\_digit} \times (\text{suffix} + 1)\), where suffix is the part of the number below the current digit position.
5. **Modulo Operation**: Since the result can be very large, we take modulo \(10^9 + 7\) at the end.

### Solution Code
```python
MOD = 10**9 + 7

def main():
    n = int(input().strip())
    total = 0
    base = 1
    while base <= n:
        divisor = base * 10
        q = n // divisor
        r = n % divisor
        current_digit = (n // base) % 10
        suffix = r - current_digit * base
        
        total += 45 * q * base
        total += ((current_digit - 1) * current_digit // 2) * base
        total += current_digit * (suffix + 1)
        
        base *= 10
    
    total %= MOD
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The integer \(n\) is read from standard input.
2. **Initialization**: `total` accumulates the digit sum, and `base` starts at 1 (representing the units place).
3. **Processing Each Digit Position**:
   - **Divisor Calculation**: The divisor is \(10 \times \text{base}\) to isolate the current digit position.
   - **Quotient and Remainder**: `q` is the quotient of \(n\) divided by the divisor, representing full cycles. `r` is the remainder.
   - **Current Digit**: The digit at the current position in \(n\) is extracted.
   - **Suffix Calculation**: The part of the number below the current digit position is computed as \(r - \text{current\_digit} \times \text{base}\).
4. **Contributions**:
   - **Full Cycles**: Each digit (0-9) appears \(q \times \text{base}\) times, contributing \(45 \times q \times \text{base}\) to the total.
   - **Incomplete Cycles**: Digits from 0 to \(\text{current\_digit} - 1\) each appear \(\text{base}\) times, contributing \(\frac{\text{current\_digit} \times (\text{current\_digit} - 1)}{2} \times \text{base}\).
   - **Remaining Numbers**: The digit \(\text{current\_digit}\) appears \(\text{suffix} + 1\) times, contributing \(\text{current\_digit} \times (\text{suffix} + 1)\).
5. **Next Position**: `base` is multiplied by 10 to move to the next digit position (tens, hundreds, etc.).
6. **Modulo Operation**: The final result is computed modulo \(10^9 + 7\) and printed.

This approach efficiently computes the digit sum by leveraging mathematical insights and digit position processing, handling very large \(n\) values without brute-force iteration.