To solve this problem, we need to compute the total sum of the decimal digits of all integers from 1 to n, inclusive, and then print this total modulo \(10^9 + 7\). The challenge is to efficiently compute this sum without iterating through each number individually for large values of n (up to \(10^6\)).

### Approach
1. **Problem Analysis**: The task involves summing the digits of each number from 1 to n. For example, if n is 12, the digit sums are 1, 2, ..., 9, 1 (for 10), 2 (for 11), and 3 (for 12), totaling 51.
2. **Mathematical Insight**: Instead of processing each number separately, we can process each digit position (units, tens, hundreds, etc.) separately. For each digit position, we calculate how many times each digit (0-9) appears at that position across all numbers from 1 to n.
3. **Digit Position Processing**:
   - **Full Blocks**: For each digit position, numbers can be grouped into complete blocks of size \(10^{k+1}\) (where \(k\) is the digit position). In each full block, each digit (0-9) appears exactly \(10^k\) times. The sum of digits 0 through 9 is 45, so the contribution of each full block is \(45 \times 10^k\).
   - **Partial Blocks**: For the remaining numbers not forming a complete block, we calculate the digit contributions separately. The digits range from 0 to \(d_{\text{max}} - 1\) each appear \(10^k\) times, and the digit \(d_{\text{max}}\) appears \((r \mod 10^k) + 1\) times, where \(r\) is the remaining part of \(n\) after processing full blocks.
4. **Efficiency**: This approach processes each digit position in logarithmic time relative to \(n\), making it efficient with a complexity of \(O(\log_{10} n)\).

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    total = 0
    base = 1
    while base <= n:
        next_base = base * 10
        full_blocks = n // next_base
        remainder = n % next_base
        total += full_blocks * (45 * base)
        
        d_max = remainder // base
        total += base * (d_max * (d_max - 1) // 2)
        total += d_max * (remainder % base + 1)
        
        base = next_base
        
    print(total % mod)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The modulus \(10^9 + 7\) is defined. The input \(n\) is read.
2. **Digit Position Processing**: For each digit position (starting from units, then tens, etc.):
   - **Full Blocks Calculation**: Determine how many complete blocks of size \(10^{k+1}\) fit into \(n\). Each full block contributes \(45 \times 10^k\) to the total sum.
   - **Partial Block Handling**: For the remaining numbers not in a full block:
     - **Digits 0 to \(d_{\text{max}} - 1\)**: Each digit appears \(10^k\) times, contributing \(10^k \times \sum_{i=0}^{d_{\text{max}}-1} i\).
     - **Digit \(d_{\text{max}}\)**: Appears \((r \mod 10^k) + 1\) times, where \(r\) is the remainder after processing full blocks.
3. **Output**: The total digit sum modulo \(10^9 + 7\) is printed.

This approach efficiently computes the total digit sum by leveraging mathematical insights to avoid per-number processing, significantly optimizing performance for large \(n\).