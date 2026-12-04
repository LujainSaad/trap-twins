To solve this problem, we need to count the number of ordered pairs (a, b) of positive integers such that the product a * b is less than or equal to a given integer n. The solution involves efficiently summing the count of valid pairs for each possible value of a.

### Approach
1. **Problem Analysis**: The problem requires counting all ordered pairs (a, b) where a and b are positive integers and their product is at most n. For each value of a, the maximum value of b that satisfies a * b ≤ n is floor(n / a). The total count is the sum of floor(n / a) for all a from 1 to n.
2. **Efficiency Consideration**: Directly summing floor(n / a) for each a from 1 to n would take O(n) time, which is feasible for n up to 10^6. However, we can optimize this by recognizing that floor(n / a) remains constant over ranges of a. By grouping these ranges, we reduce the number of computations to O(√n), which is more efficient.
3. **Algorithm Selection**: The optimized approach involves:
   - Starting with a = 1.
   - For each a, compute q = floor(n / a).
   - Determine the largest a' (denoted as a_end) such that floor(n / a') = q, which is given by a_end = floor(n / q).
   - Add q * (a_end - a + 1) to the total count (since all values from a to a_end contribute q to the sum).
   - Set a to a_end + 1 and repeat until a exceeds n.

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

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The integer n is read from standard input.
2. **Initialization**: `total` is initialized to 0 to accumulate the count of valid pairs, and `a` starts at 1.
3. **Loop Through Ranges**: 
   - For each current `a`, compute `q` as the integer division of `n` by `a`. This gives the maximum `b` such that `a * b ≤ n`.
   - Compute `a_end` as the largest integer where `n // a_end` equals `q`. This identifies the range of `a` values (`a` to `a_end`) that share the same `q`.
   - The count of valid pairs for this range is `q * (a_end - a + 1)`, which is added to `total`.
   - Update `a` to `a_end + 1` to skip to the next range where `q` changes.
4. **Output Result**: After processing all ranges, `total` holds the count of all valid pairs (a, b), which is printed.

This approach efficiently reduces the number of iterations by leveraging the observation that `floor(n / a)` remains constant over ranges of `a`, thus optimizing the solution from O(n) to O(√n) time complexity. This is particularly beneficial for large values of n (up to 10^6).