To solve this problem, we need to compute the sum of the digit sums of all integers from 1 to n. The digit sum of a number is the sum of its individual digits. For example, the digit sum of 12 is 1 + 2 = 3. The challenge is to compute this sum efficiently for large values of n (up to 10^6) without iterating through each number individually, which would be computationally expensive.

### Approach
1. **Problem Analysis**: The problem requires summing the digit sums of all numbers from 1 to n. Directly computing the digit sum for each number up to n would result in a time complexity of O(n log n), which might be acceptable for smaller n but becomes inefficient for n up to 10^6. Instead, we use a mathematical approach to compute the sum more efficiently by considering each digit's contribution separately.

2. **Mathematical Insight**: For each digit position (units, tens, hundreds, etc.), we calculate how many times each digit (0-9) appears at that position across all numbers from 1 to n. The sum of digits 0 through 9 is 45. Using this, we can break down the problem into:
   - **Full Cycles**: Complete sets of digits (0-9) appearing at each position. The contribution of each full cycle is 45 multiplied by the number of complete cycles and the positional value (1 for units, 10 for tens, etc.).
   - **Partial Cycles**: The remaining digits that do not form a complete cycle. Here, we calculate the sum of digits from 0 up to the current digit minus 1, multiplied by the positional value, plus the contribution of the current digit multiplied by the remaining numbers.

3. **Algorithm**:
   - Iterate over each digit position (starting from units, then tens, hundreds, etc.) until the positional value exceeds n.
   - For each position, compute:
     - **left**: The number formed by digits to the left of the current position.
     - **digit**: The current digit at the position.
     - **right**: The number formed by digits to the right of the current position.
   - Calculate contributions from full cycles, partial cycles, and the current digit's occurrences.
   - Sum these contributions for all positions to get the total digit sum.

4. **Complexity Analysis**: The loop runs for each digit position in n, which is O(log n) times. Each iteration involves constant-time arithmetic operations, making the overall complexity O(log n), which is efficient even for n up to 10^6.

### Solution Code
```python
MOD = 10**9 + 7

def main():
    n = int(input().strip())
    base = 1
    total = 0
    while base <= n:
        divisor = base * 10
        left = n // divisor
        digit = (n // base) % 10
        right = n % base
        
        full_cycles = left * base * 45
        partial_cycle1 = (digit * (digit - 1)) // 2 * base
        partial_cycle2 = digit * (right + 1)
        
        total += full_cycles + partial_cycle1 + partial_cycle2
        base *= 10
        
    print(total % MOD)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The modulus value `MOD` is set to \(10^9 + 7\) as specified. The input `n` is read, and variables `base` (to track the current digit position) and `total` (to accumulate the sum) are initialized.
2. **Loop Through Digit Positions**: The loop continues as long as `base` (which starts at 1 and multiplies by 10 each iteration) is less than or equal to `n`. This ensures all digit positions are covered.
3. **Extract Components**:
   - **divisor**: The next higher digit position (e.g., for units, divisor is 10).
   - **left**: The part of the number left of the current digit position.
   - **digit**: The current digit being processed.
   - **right**: The part of the number right of the current digit position.
4. **Calculate Contributions**:
   - **full_cycles**: Sum from complete cycles of digits 0-9 at the current position.
   - **partial_cycle1**: Sum from partial cycles (digits 0 to `digit-1`).
   - **partial_cycle2**: Sum from the current digit (`digit`) in the remaining numbers.
5. **Update Total**: The contributions for the current digit position are added to `total`.
6. **Output**: The final result is printed modulo \(10^9 + 7\).

This approach efficiently computes the sum by leveraging digit position analysis, avoiding the need for brute-force iteration, and significantly optimizing performance.