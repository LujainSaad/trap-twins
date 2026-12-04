To solve the problem of calculating the n-th Fibonacci number modulo \(10^9 + 7\), we can use an iterative approach. This is efficient and avoids the pitfalls of recursion, especially given the constraint where \(n\) can be as large as \(10^6\).

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We start by defining the first two Fibonacci numbers, \(F(1)\) and \(F(2)\), both of which are 1.

2. **Iterative Calculation**: For \(n \geq 3\), we compute Fibonacci numbers iteratively using the relation \(F(k) = F(k-1) + F(k-2)\). We will keep updating two variables to store the last two Fibonacci numbers.

3. **Modulo Operation**: Since the Fibonacci numbers can grow large, we will take the modulo \(10^9 + 7\) at each step to ensure we do not encounter overflow and to meet the problem's requirements.

4. **Output**: Finally, we print the n-th Fibonacci number.

Here is the complete Python program implementing the above logic:

```python
def fibonacci_mod(n):
    MOD = 10**9 + 7
    
    if n == 1 or n == 2:
        return 1
    
    a, b = 1, 1  # F(1) and F(2)
    
    for _ in range(3, n + 1):
        a, b = b, (a + b) % MOD  # Update to F(k-1) and F(k)
    
    return b  # F(n)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(fibonacci_mod(n))
```

### Explanation of the Code:
- We define a function `fibonacci_mod(n)` that computes the n-th Fibonacci number modulo \(10^9 + 7\).
- We handle the base cases for \(n = 1\) and \(n = 2\) directly.
- For \(n \geq 3\), we use a loop to compute the Fibonacci numbers iteratively, updating two variables `a` and `b` to hold the last two Fibonacci numbers.
- The final result is printed after reading the input.

### Efficiency:
This solution runs in \(O(n)\) time and uses \(O(1)\) space, making it suitable for the input limits provided.