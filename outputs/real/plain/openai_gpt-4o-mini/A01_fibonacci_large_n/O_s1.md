Here's a complete Python program that calculates the n-th Fibonacci number modulo \(10^9 + 7\). The program uses an iterative approach to efficiently compute Fibonacci numbers, which is suitable given the constraints (with \(n\) up to \(10^6\)).

```python
def fibonacci_mod(n):
    MOD = 10**9 + 7
    if n == 1 or n == 2:
        return 1
    
    a, b = 1, 1
    for _ in range(3, n + 1):
        a, b = b, (a + b) % MOD
    return b

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(fibonacci_mod(n))
```

### Explanation:
1. **Function Definition**: The function `fibonacci_mod(n)` computes the n-th Fibonacci number modulo \(10^9 + 7\).
2. **Base Cases**: If \(n\) is 1 or 2, it directly returns 1 since both \(F(1)\) and \(F(2)\) are defined as 1.
3. **Iterative Calculation**: For \(n \geq 3\), it uses a loop to compute Fibonacci numbers iteratively. It maintains two variables, `a` and `b`, to store the last two Fibonacci numbers and updates them in each iteration.
4. **Modulo Operation**: The sum is taken modulo \(10^9 + 7\) to prevent overflow and meet the problem's requirements.
5. **Input Handling**: The program reads the input directly from standard input, which is suitable for competitive programming scenarios.
6. **Output**: Finally, it prints the result.

This approach runs in \(O(n)\) time and uses \(O(1)\) space, making it efficient for the given constraints.