To solve this problem, we need to compute the total sum of the decimal digits of all integers from 1 to n, inclusive, and then return the result modulo \(10^9 + 7\). Given that n can be as large as \(10^{18}\), a brute-force approach is infeasible. Instead, we use a mathematical approach to efficiently compute the digit sum by considering each digit position (units, tens, hundreds, etc.) separately.

### Approach
1. **Problem Analysis**: The task involves summing the digits of all numbers from 1 to n. For large n (up to \(10^{18}\)), we need an efficient method to avoid iterating through each number individually.
2. **Digit Position Contribution**: For each digit position (e.g., units, tens, hundreds), calculate how many times each digit (0-9) appears at that position across all numbers from 1 to n.
3. **Mathematical Formulation**:
   - **Full Cycles**: For each digit position, numbers form complete cycles of \(10^{i+1}\) where \(i\) is the digit position. In each full cycle, each digit (0-9) appears \(10^i\) times. The sum of digits 0 to 9 is 45, so the contribution per full cycle is \(45 \times 10^i\).
   - **Partial Cycles**: For the incomplete cycle (if any), calculate the contribution of digits from 0 to the current digit in the number n at that position. This involves:
     - Summing digits from 0 to \(d-1\) (where \(d\) is the digit at the current position in n), each appearing \(10^i\) times.
     - The digit \(d\) appears \((n \mod 10^i) + 1\) times.
4. **Modulo Handling**: Since the result can be very large, all intermediate results are taken modulo \(10^9 + 7\) to prevent overflow and meet the problem requirements.

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    base = 1
    total = 0
    while base <= n:
        next_base = base * 10
        cycles = n // next_base
        d = (n // base) % 10
        
        term1 = cycles * base * 45
        term2 = (base * d * (d - 1)) // 2
        term3 = d * ((n % base) + 1)
        
        total_place = term1 + term2 + term3
        total = (total + total_place) % mod
        
        base = next_base
    
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The modulo value \(10^9 + 7\) is defined. The input \(n\) is read, and variables `base` (current digit position) and `total` (accumulated digit sum) are initialized.
2. **Digit Position Processing**: For each digit position (starting from units, then tens, etc.):
   - **Cycle Calculation**: Determine the number of complete cycles (`cycles`) of \(10^{i+1}\) in \(n\), where \(i\) is the current digit position.
   - **Current Digit**: Extract the digit \(d\) at the current position in \(n\).
   - **Term Contributions**:
     - **Term1**: Sum of digits from full cycles (\(45 \times \text{base} \times \text{cycles}\)).
     - **Term2**: Sum of digits from 0 to \(d-1\) at the current position (\(\text{base} \times d \times (d-1) // 2\)).
     - **Term3**: Sum of the digit \(d\) appearing in the partial cycle (\(d \times ((\text{n} \mod \text{base}) + 1)\)).
3. **Modulo Handling**: The total digit sum for the current position is added to `total` modulo \(10^9 + 7\).
4. **Output**: After processing all digit positions, the final result stored in `total` is printed.

This approach efficiently computes the digit sum by leveraging mathematical insights about digit positions and cycles, handling large numbers through modulo operations, and avoiding brute-force iteration.