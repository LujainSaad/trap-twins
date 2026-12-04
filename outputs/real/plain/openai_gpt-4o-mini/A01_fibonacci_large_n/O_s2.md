Here's a complete Python program that calculates the n-th Fibonacci number modulo \(10^9 + 7\). The program uses an iterative approach to efficiently compute Fibonacci numbers up to \(n = 10^6\).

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
3. **Iterative Calculation**: For \(n \geq 3\), it uses an iterative approach to calculate Fibonacci numbers. It maintains two variables, `a` and `b`, which represent \(F(k-2)\) and \(F(k-1)\) respectively. In each iteration, it updates these values to compute \(F(k)\).
4. **Modulo Operation**: The result is taken modulo \(10^9 + 7\) to prevent overflow and meet the problem's requirements.
5. **Input Handling**: The program reads an integer \(n\) from standard input and prints the result.

### Usage:
To run the program, you would typically provide input through standard input. For example, you can run it in a terminal and provide an integer value when prompted.