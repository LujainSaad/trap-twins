
To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\). The Fibonacci sequence is defined as \(F(1) = 1\), \(F(2) = 1\), and \(F(k) = F(k-1) + F(k-2)\) for \(k \geq 3\). Given the constraints where \(n\) can be as large as \(10^6\), an efficient approach is required to handle large values without causing performance issues.

### Approach
1. **Problem Analysis**: The problem requires calculating the nth Fibonacci number efficiently. A naive recursive approach would be too slow for large \(n\) (up to \(10^6\)) due to exponential time complexity. Instead, we use an iterative method that runs in linear time \(O(n)\) and constant space \(O(1)\).
2. **Key Insight**: Each Fibonacci number depends only on the two preceding numbers. Thus, we can iteratively compute \(F(n)\) by maintaining the last two values in the sequence.
3. **Modulo Operation**: Since the result can be very large, we take modulo \(10^9 + 7\) at each step to keep the numbers manageable and prevent integer overflow.
4. **Algorithm Selection**: We initialize two variables, `a` and `b`, to represent \(F(0) = 0\) and \(F(1) = 1\) respectively. For each iteration from 1 to \(n\), we update these variables: `a` becomes `b`, and `b` becomes \((a + b) \mod (10^9 + 7)\). After \(n\) iterations, `a` will hold \(F(n)\).

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    a, b = 0, 1
    for _ in range(n):
        a, b = b, (a + b) % mod
    print(a)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start with `a = 0` (representing \(F(0)\)) and `b = 1\) (representing \(F(1)\)).
2. **Iteration**: For each number from 1 to \(n\), we update `a` and `b`:
   - `a` is set to the previous value of `b`.
   - `b` is set to the sum of the previous values of `a` and `b`, modulo \(10^9 + 7\).
3. **Result**: After completing \(n\) iterations, `a` will contain \(F(n)\), which we print.
This approach efficiently computes the nth Fibonacci number in linear time with constant space, making it suitable for large values of \(n\) up to \(10^6\). The modulo operation ensures that the numbers remain within manageable limits throughout the computation.