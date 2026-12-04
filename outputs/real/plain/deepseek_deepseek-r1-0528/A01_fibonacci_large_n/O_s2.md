To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\) efficiently. The Fibonacci sequence is defined as \(F(1) = F(2) = 1\) and \(F(k) = F(k-1) + F(k-2)\) for \(k \geq 3\). Given the constraints where \(n\) can be as large as \(10^6\), we need an approach that runs in \(O(n)\) time with constant space complexity.

### Approach
1. **Problem Analysis**: The problem requires calculating the nth Fibonacci number efficiently. The naive recursive approach is infeasible for large \(n\) due to exponential time complexity. Instead, we use an iterative method that computes each Fibonacci number in sequence, leveraging the fact that each number depends only on the two preceding numbers.
2. **Algorithm Selection**: We use an iterative method with two variables, `a` and `b`, initialized to 0 and 1, respectively. For each iteration from 1 to \(n\), we update these variables:
   - The new value of `a` is set to the current value of `b`.
   - The new value of `b` is set to the sum of the previous `a` and `b`, modulo \(10^9 + 7\).
3. **Complexity Analysis**: The algorithm runs in \(O(n)\) time, as it performs \(n\) iterations, each involving constant-time operations. The space complexity is \(O(1)\) since only two variables are used regardless of \(n\).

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
1. **Initialization**: We start with `a = 0` and `b = 1`, which correspond to \(F(0)\) and \(F(1)\) in the Fibonacci sequence. However, since the problem defines \(F(1) = 1\), our initial setup ensures that after the first iteration, `a` becomes 1 (which is \(F(1)\)).
2. **Iteration**: For each iteration from 1 to \(n\):
   - `a` is updated to the current value of `b` (the next Fibonacci number).
   - `b` is updated to the sum of the previous `a` and `b`, taken modulo \(10^9 + 7\) to prevent integer overflow and adhere to the problem constraints.
3. **Output**: After completing \(n\) iterations, `a` holds the value of \(F(n)\), which is printed as the result.

This approach efficiently computes the nth Fibonacci number in linear time with minimal space usage, making it suitable for large values of \(n\) up to \(10^6\).