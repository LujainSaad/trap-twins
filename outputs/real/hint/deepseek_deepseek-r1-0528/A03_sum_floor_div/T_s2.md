To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by every integer from 1 to \( n \). Given the constraints where \( n \) can be as large as \( 10^{12} \), a brute-force approach is infeasible. Instead, we leverage mathematical insights to optimize the computation.

### Approach
1. **Problem Analysis**: The problem requires summing \( \text{floor}(n/i) \) for all \( i \) from 1 to \( n \). Directly iterating from 1 to \( n \) would be computationally expensive for large \( n \) (up to \( 10^{12} \)).
2. **Key Insight**: The values of \( \text{floor}(n/i) \) remain constant over ranges of \( i \). For example, \( \text{floor}(n/i) \) will be the same for all \( i \) in the interval \([i, j]\), where \( j = \text{floor}(n / \text{floor}(n/i)) + 1 \).
3. **Algorithm Selection**: Instead of processing each \( i \) individually, we process blocks of \( i \) where \( \text{floor}(n/i) \) is constant. For each block starting at \( i \), we compute the next index \( j \) where the value changes. The contribution of the block \([i, j-1]\) to the sum is \( \text{floor}(n/i) \times (j - i) \).
4. **Complexity Analysis**: The algorithm efficiently processes these blocks in \( O(\sqrt{n}) \) time because the number of distinct values of \( \text{floor}(n/i) \) is approximately \( 2\sqrt{n} \). This makes the solution feasible for \( n \) up to \( 10^{12} \).

### Solution Code
```python
def main():
    n = int(input().strip())
    total = 0
    i = 1
    while i <= n:
        j = n // (n // i) + 1
        total += (n // i) * (j - i)
        i = j
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: Read the integer \( n \) from input and initialize `total` to accumulate the sum.
2. **Block Processing**: Start with \( i = 1 \). For each \( i \):
   - **Compute Next Index \( j \)**: The next index \( j \) is calculated as \( \text{floor}(n / \text{floor}(n/i)) + 1 \). This identifies the start of the next block where \( \text{floor}(n/i) \) changes.
   - **Sum Contribution**: Multiply the current value of \( \text{floor}(n/i) \) by the number of terms in the current block \( (j - i) \) and add this to `total`.
   - **Update Index**: Set \( i \) to \( j \) to move to the next block.
3. **Termination**: The loop terminates when \( i \) exceeds \( n \). The accumulated sum in `total` is printed.

This approach efficiently processes large ranges of \( i \) with constant \( \text{floor}(n/i) \) values, reducing the time complexity from \( O(n) \) to \( O(\sqrt{n}) \), making it suitable for very large \( n \).