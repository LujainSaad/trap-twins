Here's a complete Python program that calculates the n-th Fibonacci number modulo \(10^9 + 7\). The program uses an iterative approach to efficiently compute the Fibonacci number, which is suitable for large values of n (up to \(10^6\)).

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
2. **Base Cases**: If n is 1 or 2, it directly returns 1 since the first two Fibonacci numbers are both 1.
3. **Iterative Calculation**: For n greater than 2, it uses a loop to compute Fibonacci numbers iteratively, updating two variables `a` and `b` to hold the last two Fibonacci numbers.
4. **Modulo Operation**: The result is taken modulo \(10^9 + 7\) to prevent overflow and meet the problem's requirements.
5. **Input Handling**: The program reads from standard input, which is suitable for competitive programming environments.
6. **Output**: Finally, it prints the result.

This implementation is efficient with a time complexity of \(O(n)\) and a space complexity of \(O(1)\), making it suitable for the input constraints.