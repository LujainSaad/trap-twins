
To solve this problem, we need to count the number of ordered pairs (a, b) of positive integers such that the product a * b is less than or equal to a given integer n. The solution involves efficiently calculating the sum of the floor division of n by each integer from 1 to n, which represents the number of valid pairs for each possible value of a.

### Approach
1. **Problem Analysis**: The problem requires counting all ordered pairs (a, b) where both a and b are positive integers and their product a * b ≤ n. For each value of a, the maximum value of b that satisfies the condition is floor(n / a). The total number of valid pairs is the sum of floor(n / a) for all a from 1 to n.
2. **Optimization Insight**: Directly iterating from 1 to n and summing floor(n / a) for each a would be O(n) time complexity, which is acceptable for n up to 10^6. However, we can optimize this further by recognizing that the values of floor(n / a) repeat for ranges of a. This allows us to process blocks of a values where floor(n / a) is constant, reducing the number of iterations to approximately O(√n).
3. **Algorithm Selection**: We use a while loop to traverse the range from 1 to n. For each starting value a, we compute the quotient q = floor(n / a). The largest value a_end such that floor(n / a_end) equals q is given by n // q. The number of integers from a to a_end is (a_end - a + 1), and each contributes q to the total count. We then set a to a_end + 1 and repeat until a exceeds n.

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
1. **Reading Input**: The integer n is read from standard input.
2. **Initialization**: `total` is initialized to 0 to accumulate the count of valid pairs, and `a` starts at 1.
3. **Loop Through Ranges**: For each starting value of `a`:
   - **Compute Quotient**: The quotient `q` is calculated as `n // a`, representing the maximum value of `b` for the current `a`.
   - **Determine Range End**: The largest value `a_end` such that `n // a_end` equals `q` is found using `n // q`.
   - **Update Total**: The number of integers from `a` to `a_end` is `(a_end - a + 1)`, each contributing `q` to `total`.
   - **Move to Next Range**: `a` is updated to `a_end + 1` to skip the processed range.
4. **Output Result**: After processing all ranges, `total` is printed, representing the number of ordered pairs (a, b) satisfying a * b ≤ n.

This approach efficiently reduces the number of iterations by leveraging the observation that the quotient `q` remains constant over ranges of `a`, significantly optimizing the computation for large n.