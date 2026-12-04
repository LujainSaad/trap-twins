To solve the problem of calculating the n-th Fibonacci number modulo \(10^9 + 7\), especially given that \(n\) can be as large as \(10^{18}\), we need an efficient approach. The naive recursive method or even iterative methods would be too slow for such large values of \(n\).

A highly efficient method to compute Fibonacci numbers is using matrix exponentiation. The Fibonacci sequence can be represented using matrix multiplication as follows:

\[
\begin{bmatrix}
F(n) \\
F(n-1)
\end{bmatrix}
=
\begin{bmatrix}
1 & 1 \\
1 & 0
\end{bmatrix}^{(n-1)}
\cdot
\begin{bmatrix}
F(2) \\
F(1)
\end{bmatrix}
\]

Where:
- \(F(1) = 1\)
- \(F(2) = 1\)

Thus, to find \(F(n)\), we can raise the matrix to the power of \(n-1\) and extract the top left element of the resulting matrix.

Here's the complete Python program that implements this approach:

```python
def matrix_mult(A, B, mod):
    return [
        [
            (A[0][0] * B[0][0] + A[0][1] * B[1][0]) % mod,
            (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % mod
        ],
        [
            (A[1][0] * B[0][0] + A[1][1] * B[1][0]) % mod,
            (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % mod
        ]
    ]

def matrix_pow(mat, exp, mod):
    res = [[1, 0], [0, 1]]  # Identity matrix
    while exp:
        if exp % 2 == 1:
            res = matrix_mult(res, mat, mod)
        mat = matrix_mult(mat, mat, mod)
        exp //= 2
    return res

def fibonacci(n):
    if n == 1 or n == 2:
        return 1
    mod = 10**9 + 7
    F = [[1, 1], [1, 0]]
    result = matrix_pow(F, n - 1, mod)
    return result[0][0]  # F(n) is in the top left corner

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(fibonacci(n))
```

### Explanation of the Code:
1. **Matrix Multiplication**: The `matrix_mult` function multiplies two 2x2 matrices under a given modulo.
2. **Matrix Exponentiation**: The `matrix_pow` function raises a matrix to a power using exponentiation by squaring, which is efficient and runs in \(O(\log n)\).
3. **Fibonacci Calculation**: The `fibonacci` function checks for the base cases and then computes the Fibonacci number using the matrix exponentiation method.
4. **Input Handling**: The program reads an integer \(n\) from standard input and prints the \(n\)-th Fibonacci number modulo \(10^9 + 7\).

This approach ensures that we can compute Fibonacci numbers even for very large \(n\) efficiently.