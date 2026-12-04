To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\). The Fibonacci sequence is defined as \(F(1) = F(2) = 1\) and \(F(k) = F(k-1) + F(k-2)\) for \(k \geq 3\). Given the constraint \(1 \leq n \leq 10^6\), we need an efficient method to compute the result without causing excessive computation time or memory usage.

### Approach
1. **Problem Analysis**: The Fibonacci sequence grows exponentially, so directly computing large Fibonacci numbers can be impractical due to their size. However, since we only need the result modulo \(10^9 + 7\), we can use modular arithmetic to keep the numbers manageable during computation.
2. **Key Insight**: Each Fibonacci number depends only on the two preceding numbers. Thus, we can compute \(F(n)\) iteratively using two variables to store the last two values, updating them in each iteration.
3. **Algorithm Selection**: We use an iterative approach with constant space complexity. Starting with \(F(0) = 0\) and \(F(1) = 1\) (to align with the iterative update), we iterate from 1 to \(n\), updating the current Fibonacci number as the sum of the previous two, modulo \(10^9 + 7\).
4. **Complexity Analysis**: The algorithm runs in \(O(n)\) time, processing each number from 1 to \(n\) exactly once. The space complexity is \(O(1)\) since we only use two variables to store intermediate results.

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    a, b = 0, 1
    for _ in range(n):
        a, b = b, (a + b) % mod
    print(a)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: We initialize `a` and `b` to 0 and 1, representing \(F(0)\) and \(F(1)\) respectively.
2. **Iteration**: For each number from 1 to \(n\), we update `a` to the value of `b` and `b` to the sum of the previous `a` and `b`, modulo \(10^9 + 7\). This effectively shifts the window of the last two Fibonacci numbers forward with each iteration.
3. **Output**: After completing the loop, `a` holds the value of \(F(n) \mod 10^9 + 7\), which we print as the result.

This approach efficiently computes the desired Fibonacci number while adhering to the constraints, leveraging modular arithmetic to prevent overflow and ensure correctness.