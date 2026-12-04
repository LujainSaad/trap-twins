To solve this problem, we need to count the number of ordered pairs (a, b) of positive integers such that the product a * b is less than or equal to a given integer n. The solution involves efficiently calculating the sum of the floor division of n by each integer from 1 to n, which represents the number of valid pairs for each possible value of a.

### Approach
1. **Problem Analysis**: The problem requires counting all ordered pairs (a, b) where a and b are positive integers and their product a * b ≤ n. For each value of a, the maximum value of b that satisfies this condition is floor(n / a). The total number of valid pairs is the sum of floor(n / a) for all a from 1 to n.
2. **Efficiency Consideration**: Directly iterating from 1 to n and summing floor(n / a) would be O(n), which is feasible for n up to 10^6. However, we can optimize this using a mathematical insight that groups values of a that yield the same quotient when n is divided by a. This reduces the number of iterations to O(√n), making the solution more efficient.
3. **Algorithm Selection**: The optimized approach involves:
   - Iterating with a starting from 1.
   - For each a, compute the quotient q = n // a.
   - Determine the largest a' (denoted as a_end) such that n // a' equals q. This is given by a_end = n // q.
   - Add q * (a_end - a + 1) to the total count, representing all values from a to a_end that contribute q pairs each.
   - Set a to a_end + 1 to skip the already processed values.
4. **Complexity Analysis**: The algorithm efficiently processes ranges of a values in each iteration, reducing the number of iterations to approximately O(√n). This is significantly faster than the O(n) approach for large n.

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
2. **Initialization**: The variable `total` is initialized to 0 to accumulate the count of valid pairs. The variable `a` starts at 1.
3. **Loop Through Values of a**: The loop continues as long as `a` is less than or equal to n.
4. **Compute Quotient**: For each current value of `a`, the quotient `q` is computed as `n // a`, representing the maximum value of b such that a * b ≤ n.
5. **Determine Range End**: The largest value `a_end` such that `n // a_end` equals `q` is found by `a_end = n // q`.
6. **Update Total**: The number of consecutive values from `a` to `a_end` is `(a_end - a + 1)`, each contributing `q` pairs. This product is added to `total`.
7. **Skip Processed Values**: `a` is set to `a_end + 1` to skip the processed range.
8. **Output Result**: After processing all values, `total` is printed, which holds the count of all valid ordered pairs (a, b).

This approach efficiently counts the pairs by leveraging mathematical grouping, significantly reducing the number of iterations needed and optimizing performance for large values of n.