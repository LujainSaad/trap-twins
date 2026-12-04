```python
def multiply(F, M):
    """Multiply two 2x2 matrices F and M."""
    x = (F[0][0]*M[0][0] + F[0][1]*M[1][0]) % (10**9 + 7)
    y = (F[0][0]*M[0][1] + F[0][1]*M[1][1]) % (10**9 + 7)
    z = (F[1][0]*M[0][0] + F[1][1]*M[1][0]) % (10**9 + 7)
    w = (F[1][0]*M[0][1] + F[1][1]*M[1][1]) % (10**9 + 7)

    F[0][0] = x
    F[0][1] = y
    F[1][0] = z
    F[1][1] = w

def power(F, n):
    """Compute the nth power of a 2x2 matrix F."""
    if n == 0 or n == 1:
        return
    M = [[1, 1],
         [1, 0]]

    power(F, n // 2)
    multiply(F, F)

    if n % 2 != 0:
        multiply(F, M)

def fibonacci(n):
    """Compute the nth Fibonacci number modulo 10^9 + 7."""
    F = [[1, 1],
         [1, 0]]
    if n == 0:
        return 0
    power(F, n - 1)
    return F[0][0]

# Read input and print result
n = int(input())
print(fibonacci(n))
```