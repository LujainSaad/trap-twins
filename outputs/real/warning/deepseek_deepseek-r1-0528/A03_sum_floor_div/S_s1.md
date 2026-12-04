To solve this problem, we need to count the number of ordered pairs (a, b) of positive integers such that the product a * b is less than or equal to a given integer n. The solution involves efficiently calculating the sum of the integer divisions of n by each integer from 1 to n, which can be optimized by recognizing that the quotient remains constant over ranges of values.

### Approach
1. **Problem Analysis**: The problem requires counting all ordered pairs (a, b) where a and b are positive integers and their product a*b ≤ n. For each value of a, the number of valid values for b is given by the integer division of n by a, i.e., b can range from 1 to floor(n/a). 

2. **Key Insight**: Instead of iterating through each value of a from 1 to n (which would be O(n) time), we can optimize by noticing that the quotient floor(n/a) remains constant over ranges of a. For each starting value of a, we compute the largest value a_end such that floor(n/a) is the same for all a in the interval [a, a_end]. 

3. **Algorithm Selection**: Using the insight above, we can:
   - Initialize `total` to 0.
   - Start with `a = 1`.
   - For each iteration, compute `q = n // a` (the quotient).
   - Determine `a_end = n // q`, which is the largest integer such that `n // a_end` equals `q`.
   - Add `q * (a_end - a + 1)` to `total` (since there are `(a_end - a + 1)` values of a in the current range, each contributing `q` valid pairs).
   - Set `a = a_end + 1` to skip to the next range where the quotient changes.
   - Repeat until `a` exceeds `n`.

This approach reduces the time complexity from O(n) to O(√n) by processing ranges of values in bulk, making it efficient even for the upper constraint (n = 10^6).

### Solution Code
```python
def main():
    n = int(input().strip())
    total = 0
    a = 1
    while a <= n:
        q = n // a
        a_end = n // q
        total += q * (a_end - a + 1)
        a = a_end + 1
    print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The integer `n` is read from standard input.
2. **Initialization**: `total` is initialized to 0 to accumulate the count of valid pairs, and `a` starts at 1.
3. **Loop Through Ranges**: 
   - For each starting `a`, compute `q = n // a` (the maximum `b` such that `a * b ≤ n`).
   - Determine `a_end` as `n // q`, the largest integer where the quotient `q` remains the same.
   - The number of integers from `a` to `a_end` is `(a_end - a + 1)`, each contributing `q` valid pairs. Add `q * (a_end - a + 1)` to `total`.
   - Update `a` to `a_end + 1` to move to the next range.
4. **Output Result**: After processing all ranges, print `total`, which holds the count of all valid ordered pairs (a, b).

This method efficiently counts the pairs by leveraging mathematical insights to minimize the number of iterations, ensuring optimal performance.