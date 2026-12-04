To solve this problem, we need to compute the sum of the digit sums of all integers from 1 to n. The digit sum of a number is the sum of its individual digits. For example, the digit sum of 12 is 1 + 2 = 3. The challenge is to efficiently compute the total sum of these digit sums for all numbers from 1 to n, especially since n can be as large as 1,000,000.

### Approach
1. **Problem Analysis**: The straightforward approach would involve iterating through each number from 1 to n, computing the digit sum for each number, and accumulating the results. However, this approach has a time complexity of O(n * d), where d is the average number of digits, which might be acceptable for n up to 1,000,000 but can be optimized using a mathematical approach.

2. **Mathematical Insight**: Instead of processing each number individually, we can consider each digit position (units, tens, hundreds, etc.) separately. For each digit position, we calculate how many times each digit (0-9) appears in that position across all numbers from 1 to n. The sum of contributions from each digit position gives the total digit sum.

3. **Digit Contribution Calculation**:
   - **Full Cycles**: For each digit position, numbers from 0 to n can be divided into complete cycles of 10^(i+1) numbers, where i is the digit position (starting from 0 for units). In each complete cycle, each digit (0-9) appears exactly 10^i times. The sum of digits 0 through 9 is 45, so the contribution from full cycles is `high * 45 * base`, where `high` is the number of complete cycles, and `base` is 10^i.
   - **Partial Cycle**: For the incomplete cycle (if any), we calculate the contribution of each digit from 0 to the current digit in that position. The digits from 0 to (current digit - 1) each appear `base` times, and the current digit appears `(low + 1)` times, where `low` is the remaining part of the number after the current digit position.

4. **Efficiency**: This approach processes each digit position of n independently, leading to a time complexity of O(log10 n), which is efficient even for the upper constraint of n = 1,000,000.

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    base = 1
    total = 0
    while base <= n:
        base10 = base * 10
        high = n // base10
        digit = (n // base) % 10
        low = n % base
        
        full_contrib = high * (45 * base)
        sum_first_d_minus_one = digit * (digit - 1) // 2
        current_contrib = sum_first_d_minus_one * base + digit * (low + 1)
        
        total += full_contrib + current_contrib
        base *= 10
        
    total %= mod
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The modulo value `10^9 + 7` is defined. The input `n` is read, and variables `base` (to track the current digit position) and `total` (to accumulate the result) are initialized.
2. **Digit Position Processing**: For each digit position (starting from units), the algorithm:
   - Computes `base10` (the next higher digit position).
   - Extracts `high` (the part of the number before the current digit position), `digit` (the current digit), and `low` (the part of the number after the current digit position).
3. **Full Cycles Contribution**: Calculates the contribution from complete cycles of digits (0-9) in the current position, which is `high * 45 * base`.
4. **Partial Cycle Contribution**: Computes the contribution from the incomplete cycle by summing the digits from 0 to `digit - 1` (each appearing `base` times) and the current digit (appearing `low + 1` times).
5. **Result Accumulation**: Adds the contributions from full and partial cycles to `total`.
6. **Modulo Operation**: After processing all digit positions, the result is taken modulo `10^9 + 7` and printed.

This approach efficiently breaks down the problem by digit positions, leveraging mathematical insights to avoid brute-force computation, and handles large numbers gracefully.