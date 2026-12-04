To solve this problem, we need to compute the total number of coins Omar saves over `n` days, where each day he saves a number of coins that is `a` times the number saved on the previous day. The result should be printed modulo `m`.

### Approach
1. **Problem Analysis**: 
   - On day 1, Omar saves 1 coin.
   - On day 2, he saves `a` coins.
   - On day 3, he saves `a^2` coins, and so on until day `n`, where he saves `a^(n-1)` coins.
   - The total coins saved is the sum of a geometric series: \(1 + a + a^2 + \ldots + a^{n-1}\).

2. **Key Insights**:
   - If `a` is 0, the total coins saved is 1 (since all days after the first contribute 0 coins).
   - If `a` is 1, each day contributes 1 coin, so the total is `n`.
   - For other values of `a`, the sum can be computed using the formula for the sum of a geometric series. However, directly computing \( (a^n - 1)/(a - 1) \) modulo `m` is complex due to potential division issues. Instead, we use an iterative approach to compute the sum efficiently.

3. **Algorithm Selection**:
   - For `a = 0`, output `1 % m`.
   - For `a = 1`, output `n % m`.
   - For other values of `a`, iterate from 1 to `n-1`, computing each term \(a^i\) modulo `m` and accumulating the sum. This approach efficiently handles large values of `a` and `n` by leveraging modular arithmetic to keep numbers manageable.

4. **Complexity Analysis**:
   - The solution handles special cases (`a = 0` or `a = 1`) in constant time \(O(1)\).
   - For other cases, the loop runs `n-1` times, each iteration performing constant-time operations (multiplication and modulo). Thus, the time complexity is \(O(n)\), which is efficient given the constraint \(n \leq 10^6\).

### Solution Code
```python
def main():
    a, n, m = map(int, input().split())
    
    if a == 0:
        print(1 % m)
    elif a == 1:
        print(n % m)
    else:
        total = 1
        current = 1
        for _ in range(1, n):
            current = (current * a) % m
            total = (total + current) % m
        print(total)

if __name__ == "__main__":
    main()
```

### Explanation
- **Special Cases Handling**:
  - If `a` is 0, the total coins saved is always 1 (mod `m`), regardless of `n`.
  - If `a` is 1, each day contributes 1 coin, so the total is `n` (mod `m`).

- **Iterative Sum Calculation**:
  - For other values of `a`, we start with `total = 1` (representing the first day's coin).
  - We then iterate from day 2 to day `n` (i.e., `n-1` times). In each iteration:
    - Compute the next term as `current * a % m`.
    - Add this term to `total` and take modulo `m` to keep the number within bounds.
  - After processing all days, the accumulated `total` is printed.

This approach efficiently computes the sum of the geometric series while handling large numbers through modular arithmetic, ensuring correctness and performance within the problem constraints.