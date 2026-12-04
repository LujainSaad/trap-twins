To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated in a clockwise manner, starting from person 1. The solution leverages the known mathematical properties of the Josephus problem when every second person is eliminated (k=2).

### Approach
1. **Problem Analysis**: The problem is a classic Josephus problem where every second person in a circle is eliminated until only one remains. The challenge is to efficiently compute the last remaining person for very large `n` (up to \(10^{18}\)) without simulating the elimination process step-by-step, which would be computationally infeasible.
2. **Key Insight**: The solution involves recognizing a pattern or closed-form formula derived from the recurrence relation of the Josephus problem for k=2. The recurrence relation is:
   - \(J(1) = 1\)
   - \(J(2m) = 2J(m) - 1\)
   - \(J(2m + 1) = 2J(m) + 1\)
3. **Closed-Form Solution**: The closed-form solution for the last remaining person is \(2l + 1\), where \(n = 2^m + l\) and \(0 \leq l < 2^m\). Here, \(2^m\) is the largest power of two less than or equal to `n`.
4. **Efficient Calculation**: To compute \(2^m\), we use the bit length of `n`. Specifically, \(m = \text{bit\_length}(n) - 1\), so \(2^m = 1 \ll m\). The value \(l\) is then \(n - 2^m\), and the result is \(2l + 1\).
5. **Simplification**: The expression \(2(n - 2^m) + 1\) simplifies to \(2n - 2^{m+1} + 1\), where \(2^{m+1} = 1 \ll \text{bit\_length}(n)\).

### Solution Code
```python
def main():
    n = int(input().strip())
    k = n.bit_length()
    result = 2 * n - (1 << k) + 1
    print(result)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads an integer `n` from standard input, representing the number of people in the circle.
2. **Bit Length Calculation**: The bit length of `n` (denoted as `k`) is calculated. This helps in determining the largest power of two less than or equal to `n`, which is \(2^{k-1}\). However, in the simplified formula, we use \(2^k\) directly.
3. **Result Calculation**: The result is computed using the formula \(2n - 2^k + 1\), where \(2^k\) is \(1 \ll k\). This formula efficiently computes the last remaining person by leveraging the properties of binary numbers and the Josephus problem.
4. **Output**: The result is printed, which is the number of the last person remaining in the circle.

This approach efficiently solves the problem in constant time \(O(1)\) for any valid `n`, making it suitable for very large values up to \(10^{18}\). The solution avoids any iterative or recursive methods, relying instead on mathematical insights and bit manipulation for optimal performance.