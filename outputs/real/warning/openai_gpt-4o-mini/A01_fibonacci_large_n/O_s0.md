To solve the problem of calculating the n-th Fibonacci number modulo \(10^9 + 7\), we can use an iterative approach to efficiently compute the Fibonacci sequence up to \(n\). Given the constraints where \(n\) can be as large as \(10^6\), an iterative method is preferred over a recursive one to avoid excessive function calls and stack overflow.

Here's a complete Python program that implements this approach:

```python
def fibonacci_mod(n):
    MOD = 10**9 + 7
    
    if n == 1 or n == 2:
        return 1
    
    # Initialize the first two Fibonacci numbers
    a, b = 1, 1
    
    # Compute Fibonacci numbers iteratively
    for _ in range(3, n + 1):
        a, b = b, (a + b) % MOD
    
    return b

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(fibonacci_mod(n))
```

### Explanation of the Code:

1. **Function Definition**: We define a function `fibonacci_mod(n)` that computes the n-th Fibonacci number modulo \(10^9 + 7\).

2. **Base Cases**: The Fibonacci sequence starts with \(F(1) = 1\) and \(F(2) = 1\). If \(n\) is either 1 or 2, we return 1 immediately.

3. **Iterative Calculation**: For \(n \geq 3\), we use two variables `a` and `b` to keep track of the last two Fibonacci numbers. We iterate from 3 to \(n\), updating `a` and `b` to represent the last two Fibonacci numbers at each step.

4. **Modulo Operation**: To ensure we do not exceed the integer limits and to meet the problem's requirements, we take the modulo \(10^9 + 7\) during the addition.

5. **Input Handling**: The program reads from standard input, which is suitable for competitive programming environments. It reads the integer \(n\), computes the Fibonacci number, and prints the result.

This program efficiently computes the Fibonacci number in \(O(n)\) time and uses \(O(1)\) space, making it suitable for the upper limit of \(n = 10^6\).