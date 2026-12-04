To solve this problem, we need to count the number of ordered pairs (a, b) of positive integers such that the product a * b is less than or equal to a given integer n. The solution involves efficiently calculating the sum of the integer divisions of n by each integer from 1 to n, which can be optimized using a mathematical insight to reduce the time complexity.

### Approach
1. **Problem Analysis**: The problem requires counting all ordered pairs (a, b) where a and b are positive integers and their product a*b ≤ n. Each distinct pair (a, b) is counted separately, meaning (a, b) and (b, a) are considered different if a ≠ b.
2. **Key Insight**: For each integer a, the number of valid integers b such that a*b ≤ n is given by the floor division of n by a, i.e., b ≤ n // a. Summing these values for all a from 1 to n gives the total count of pairs.
3. **Optimization**: Directly summing n // a for each a from 1 to n would result in O(n) time complexity, which is inefficient for large n (up to 10^6). Instead, we recognize that the values of n // a remain constant over ranges of a. By processing these ranges in bulk, we reduce the number of iterations to approximately O(√n), significantly improving efficiency.
4. **Algorithm Selection**: 
   - Initialize `total` to 0 and `a` to 1.
   - While `a` is less than or equal to n:
     - Compute `q = n // a` (the count of valid b for the current range).
     - Determine the next value of `a` where `n // a` changes, which is `n // q + 1`.
     - Add `q * (next_a - current_a)` to `total`, representing the contribution of all integers from the current `a` to `next_a - 1`.
     - Update `a` to `next_a` to skip the processed range.
5. **Complexity Analysis**: The algorithm efficiently processes ranges of values for `a`, reducing the number of iterations to O(√n), which is optimal for large n.

### Solution Code
```python
def main():
    n = int(input().strip())
    total = 0
    a = 1
    while a <= n:
        q = n // a
        a_next = n // q + 1
        total += q * (a_next - a)
        a = a_next
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The integer `n` is read from standard input.
2. **Initialization**: `total` is initialized to 0 to accumulate the count of pairs, and `a` starts at 1.
3. **Processing Ranges**:
   - For each starting `a`, compute `q = n // a`, which is the maximum value of `b` such that `a * b ≤ n`.
   - Calculate `a_next` as `n // q + 1`, the next value of `a` where the quotient `q` changes.
   - The number of integers from `a` to `a_next - 1` is `(a_next - a)`, each contributing `q` to the total count. Add `q * (a_next - a)` to `total`.
   - Update `a` to `a_next` to skip the processed range.
4. **Output Result**: After processing all ranges, print `total`, which holds the count of valid ordered pairs (a, b).

This approach efficiently computes the result by leveraging mathematical insights to minimize the number of iterations, making it suitable for large values of n up to 10^6.