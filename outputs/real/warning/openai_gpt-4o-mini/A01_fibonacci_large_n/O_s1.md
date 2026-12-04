To solve the problem of calculating the nth Fibonacci number modulo \(10^9 + 7\), we can utilize an iterative approach to efficiently compute Fibonacci numbers up to \(n\) where \(1 \leq n \leq 10^6\). The iterative method is preferred here due to its linear time complexity and constant space complexity, making it suitable for large values of \(n\).

Here's the complete Python program that implements this approach:

```python
def fibonacci(n):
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
    print(fibonacci(n))
```

### Explanation of the Code:

1. **Function Definition**: The `fibonacci` function takes an integer `n` as input and returns the nth Fibonacci number modulo \(10^9 + 7\).

2. **Base Cases**: We handle the base cases where \(F(1)\) and \(F(2)\) are both 1.

3. **Iterative Calculation**:
   - We initialize two variables `a` and `b` to represent \(F(1)\) and \(F(2)\).
   - We then use a loop starting from 3 up to \(n\) to compute the Fibonacci numbers iteratively. In each iteration, we update `a` and `b` such that `b` becomes the next Fibonacci number.

4. **Modulo Operation**: To prevent overflow and adhere to the problem's requirements, we take the modulo \(10^9 + 7\) during the addition.

5. **Input Handling**: The program reads the input directly from standard input, which is suitable for competitive programming scenarios.

6. **Output**: Finally, we print the result.

### Complexity:
- **Time Complexity**: \(O(n)\) since we compute Fibonacci numbers iteratively up to \(n\).
- **Space Complexity**: \(O(1)\) as we only use a fixed amount of space regardless of \(n\).

This program efficiently computes the Fibonacci number for large values of \(n\) while adhering to the constraints provided.