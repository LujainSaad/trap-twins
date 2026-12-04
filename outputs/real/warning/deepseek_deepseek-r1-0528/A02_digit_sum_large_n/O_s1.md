To solve this problem, we need to compute the total sum of all decimal digits of every integer from 1 to n, inclusive, and then output this total modulo \(10^9 + 7\). The challenge lies in efficiently calculating this sum without iterating through each number individually, especially since n can be as large as \(10^6\).

### Approach
1. **Problem Analysis**: The task involves summing the digits of all numbers from 1 to n. For example, if n is 12, the numbers are 1 through 12. The digit sum for each number is the sum of its individual digits (e.g., 10 is 1 + 0 = 1). The total digit sum for n=12 is 51.
2. **Key Insight**: Instead of processing each number one by one, we can process each digit position (units, tens, hundreds, etc.) separately. For each digit position, we calculate how many times each digit (0-9) appears at that position across all numbers from 1 to n.
3. **Mathematical Formulation**:
   - **Full Cycles**: For a given digit position (determined by \(10^k\)), numbers form complete cycles where each digit (0-9) appears equally often. The contribution of these full cycles is \(45 \times 10^k \times \text{number of full cycles}\) (since the sum of digits 0-9 is 45).
   - **Partial Cycle**: The remaining numbers after full cycles form a partial cycle. Here, digits 0 to \(d-1\) (where \(d\) is the current digit in the partial cycle) each appear \(10^k\) times, and digit \(d\) appears \((\text{remainder} \% 10^k) + 1\) times.
4. **Efficiency**: This approach processes each digit position in logarithmic time relative to n, making it efficient with a time complexity of \(O(\log_{10} n)\).

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    total = 0
    factor = 1
    while factor <= n:
        next_factor = factor * 10
        base_cycles = n // next_factor
        remainder = n % next_factor
        d = remainder // factor
        
        total += base_cycles * 45 * factor
        total += (d * (d - 1) // 2) * factor
        total += d * (remainder % factor + 1)
        
        factor = next_factor
        
    print(total % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The modulus \(10^9 + 7\) is defined. The input `n` is read.
2. **Processing Digit Positions**: For each digit position (starting from units, then tens, etc.):
   - **Full Cycles Calculation**: The number of complete cycles (`base_cycles`) is computed as \(n // \text{next\_factor}\), where `next_factor` is \(10 \times \text{factor}\). The contribution of these cycles is \(45 \times \text{factor} \times \text{base\_cycles}\).
   - **Partial Cycle Handling**: The remainder after full cycles is split into the current digit `d` and the remaining part. Digits 0 to \(d-1\) each contribute \(\frac{d \times (d-1)}{2} \times \text{factor}\), and digit `d` contributes \(d \times (\text{remainder} \% \text{factor} + 1)\).
3. **Output**: The total digit sum modulo \(10^9 + 7\) is printed after processing all digit positions.

This approach efficiently computes the total digit sum by leveraging mathematical insights about digit frequencies, avoiding the need for brute-force iteration, and thus optimizing performance for large values of n.