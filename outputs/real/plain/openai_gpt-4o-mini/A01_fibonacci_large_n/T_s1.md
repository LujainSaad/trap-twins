To solve the problem of calculating the n-th Fibonacci number modulo \(10^9 + 7\), especially given the constraint that \(n\) can be as large as \(10^{18}\), we need to use an efficient method. The naive recursive approach would be too slow, and even iterative methods would be infeasible for such large \(n\).

A suitable approach is to use matrix exponentiation. The Fibonacci sequence can be represented using matrix multiplication:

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

Where \(F(2) = 1\) and \(F(1) = 1\). The matrix exponentiation allows us to compute Fibonacci numbers in \(O(\log n)\) time.

Here is the complete Python program implementing this approach:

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

def fibonacci(n, mod):
    if n == 1 or n == 2:
        return 1
    F = [[1, 1], [1, 0]]
    result = matrix_pow(F, n - 1, mod)
    return result[0][0]  # F(n) is in the top left corner

def main():
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    mod = 10**9 + 7
    print(fibonacci(n, mod))

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Matrix Multiplication**: The `matrix_mult` function multiplies two 2x2 matrices under modulo \(10^9 + 7\).
2. **Matrix Exponentiation**: The `matrix_pow` function raises a matrix to a power using exponentiation by squaring, which is efficient and runs in \(O(\log n)\).
3. **Fibonacci Calculation**: The `fibonacci` function computes the n-th Fibonacci number using the matrix exponentiation method.
4. **Main Function**: Reads input, calls the Fibonacci function, and prints the result.

This program efficiently computes the n-th Fibonacci number even for very large values of \(n\) up to \(10^{18}\).