To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\). The Fibonacci sequence is defined as \(F(1) = F(2) = 1\) and \(F(k) = F(k-1) + F(k-2)\) for \(k \geq 3\). Given the constraints where \(n\) can be as large as \(10^6\), an efficient approach is required to handle large values without causing performance issues.

### Approach
1. **Problem Analysis**: The problem requires computing the nth Fibonacci number efficiently, especially since \(n\) can be up to \(10^6\). A naive recursive approach would be infeasible due to exponential time complexity. Instead, an iterative method with constant space complexity is optimal.
2. **Key Insight**: The Fibonacci sequence can be computed iteratively by maintaining only the last two values. This approach reduces the space complexity to \(O(1)\) and time complexity to \(O(n)\), which is efficient for the given constraints.
3. **Modulo Operation**: Since the result needs to be modulo \(10^9 + 7\), we apply the modulo operation at each step during the computation to prevent integer overflow and keep numbers manageable.
4. **Algorithm Selection**: We use two variables, `a` and `b`, initialized to 0 and 1, respectively. For each iteration from 1 to \(n\), we update these variables: `a` takes the value of `b`, and `b` becomes \((a + b) \mod (10^9 + 7)\). After \(n\) iterations, `a` holds the nth Fibonacci number modulo \(10^9 + 7\).

### Solution Code
```python
MOD = 10**9 + 7

def main():
    n = int(input().strip())
    a, b = 0, 1
    for _ in range(n):
        a, b = b, (a + b) % MOD
    print(a)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start with `a = 0` and `b = 1`, which correspond to the base values of the Fibonacci sequence.
2. **Iteration**: For each iteration from 1 to \(n\):
   - `a` is updated to the previous value of `b`.
   - `b` is updated to the sum of the previous values of `a` and `b`, modulo \(10^9 + 7\).
3. **Result Extraction**: After completing \(n\) iterations, `a` contains the nth Fibonacci number modulo \(10^9 + 7\), which is printed as the result.
This approach efficiently computes the result in linear time with constant space, making it suitable for large values of \(n\). The modulo operation ensures that the numbers remain within manageable limits throughout the computation.