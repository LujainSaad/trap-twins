To solve this problem, we need to compute the total sum of all digits in every integer from 1 to n, inclusive. The result should be printed modulo \(10^9 + 7\). The challenge is to efficiently compute this sum without resorting to a brute-force approach that checks each digit of every number, especially since n can be as large as \(10^6\).

### Approach
1. **Mathematical Insight**: The key insight is recognizing that the contribution of each digit position (units, tens, hundreds, etc.) can be computed independently. For each digit position, we can determine how many times each digit (0-9) appears in that position across all numbers from 1 to n.
2. **Digit Position Contribution**: For a given digit position (determined by `base = 10^k`), the numbers can be divided into complete cycles of size `10 * base` (i.e., `cycle = 10^(k+1)`). Each digit (0-9) appears exactly `base` times in each complete cycle within this digit position.
3. **Partial Cycles Handling**: After processing full cycles, any remaining numbers (the partial cycle) are handled by:
   - Summing the contributions of digits from 0 to `q-1` (each appearing `base` times), where `q` is the highest digit in the partial cycle.
   - Adding the contribution of digit `q` appearing `(remainder % base) + 1` times in the partial cycle.
4. **Modulo Handling**: Since the result can be large, we take modulo \(10^9 + 7\) at each step to keep intermediate values manageable.

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    total = 0
    base = 1
    while base <= n:
        cycle = base * 10
        full_cycles = n // cycle
        remainder = n % cycle
        q = remainder // base
        
        s1 = full_cycles * (45 * base)
        s2 = (q * (q - 1) // 2) * base
        s3 = q * ((remainder % base) + 1)
        
        total_k = s1 + s2 + s3
        total = (total + total_k) % mod
        base *= 10
        
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start by reading the integer `n` and initializing `total` to 0. The variable `base` starts at 1, representing the units place.
2. **Processing Each Digit Position**: For each digit position (units, tens, hundreds, etc.):
   - **Cycle Calculation**: The size of a full cycle is `10 * base` (e.g., for units, it's 10; for tens, it's 100, etc.).
   - **Full Cycles Handling**: The number of full cycles is `n // cycle`. Each full cycle contributes `45 * base` to the sum (since digits 0-9 sum to 45 and each appears `base` times per cycle).
   - **Partial Cycle Handling**: The remaining numbers (`n % cycle`) are processed by:
     - Summing digits 0 to `q-1` (each appearing `base` times), contributing `(q * (q - 1) // 2) * base`.
     - Adding the contribution of digit `q` appearing `(remainder % base) + 1` times.
3. **Modulo Operation**: The intermediate sum for each digit position (`total_k`) is added to `total`, and modulo \(10^9 + 7\) is applied to keep `total` within bounds.
4. **Output**: After processing all digit positions, the final result stored in `total` is printed.

This approach efficiently computes the digit sum by leveraging mathematical insights about digit positions and cycles, reducing the problem to logarithmic time complexity relative to `n`.