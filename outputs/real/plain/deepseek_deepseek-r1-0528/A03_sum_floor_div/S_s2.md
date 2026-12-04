To solve this problem, we need to count the number of ordered pairs (a, b) of positive integers such that the product a * b is less than or equal to a given integer n. The solution involves efficiently calculating the sum of all valid pairs without resorting to a brute-force approach, which would be computationally expensive for large values of n (up to 10^6).

### Approach
1. **Problem Analysis**: The problem requires counting all pairs (a, b) where both a and b are positive integers and their product a*b ≤ n. A brute-force approach would iterate over all possible values of a and b, which is O(n^2) and infeasible for large n (e.g., n = 10^6).

2. **Key Insight**: For each value of a, the maximum value of b such that a*b ≤ n is b_max = floor(n / a). Thus, for each a, there are exactly b_max valid values of b. The total number of valid pairs is the sum of b_max for all a from 1 to n.

3. **Optimization**: Instead of iterating from 1 to n, we recognize that the value of b_max = floor(n / a) remains constant over ranges of a. We can compute these ranges and multiply b_max by the number of a values in each range, significantly reducing the number of iterations. This approach leverages mathematical properties of integer division to group values of a that yield the same b_max.

4. **Algorithm**:
   - Initialize `total` to 0 and `a` to 1.
   - While `a` is less than or equal to n:
     - Compute `k = n // a` (the maximum b for the current a).
     - Determine the next value of a where `k` changes: `a_next = n // k + 1`.
     - Add `k * (a_next - a)` to `total` (this accounts for all a values in the current range).
     - Set `a` to `a_next` to skip to the next range.
   - Print `total`.

This approach efficiently computes the result in O(√n) time, making it suitable for large n.

### Solution Code
```python
def main():
    n = int(input().strip())
    total = 0
    a = 1
    while a <= n:
        k = n // a
        a_next = n // k + 1
        total += k * (a_next - a)
        a = a_next
    print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads an integer `n` from standard input.
2. **Initialization**: `total` is initialized to 0 to accumulate the count of valid pairs, and `a` starts at 1.
3. **Loop Through Ranges**: 
   - For each starting `a`, compute `k = n // a`, which is the largest integer `b` such that `a * b ≤ n`.
   - Calculate `a_next` as `n // k + 1`, which is the next value of `a` where `k` changes.
   - The number of consecutive `a` values yielding the same `k` is `(a_next - a)`. Multiply this by `k` and add to `total`.
   - Update `a` to `a_next` to jump to the next range.
4. **Output Result**: After processing all ranges, print `total`, which holds the count of valid pairs (a, b).

This method efficiently reduces the problem to O(√n) iterations by leveraging mathematical insights into integer division, making it optimal for large values of n.