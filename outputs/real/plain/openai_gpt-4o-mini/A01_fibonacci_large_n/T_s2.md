To solve the problem of calculating the Fibonacci number \( F(n) \) modulo \( 10^9 + 7 \) for very large \( n \) (up to \( 10^{18} \)), we can use matrix exponentiation. This method allows us to compute Fibonacci numbers in logarithmic time, which is efficient enough for our constraints.

The Fibonacci sequence can be represented using matrix multiplication as follows:

\[
\begin{bmatrix}
F(n)   \\
F(n-1)
\end{bmatrix}
=
\begin{bmatrix}
1 & 1 \\
1 & 0
\end{bmatrix}^{(n-1)}
\begin{bmatrix}
F(2) \\
F(1)
\end{bmatrix}
\]

Where:
- \( F(1) = 1 \)
- \( F(2) = 1 \)

Thus, to find \( F(n) \), we need to compute the matrix raised to the power of \( n-1 \).

Here is the complete Python program that implements this approach:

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
    return result[0][0]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(fibonacci(n))
```

### Explanation of the Code:
1. **Matrix Multiplication**: The `matrix_mult` function multiplies two 2x2 matrices under a given modulus.
2. **Matrix Exponentiation**: The `matrix_pow` function computes the power of a matrix using exponentiation by squaring, which is efficient for large exponents.
3. **Fibonacci Calculation**: The `fibonacci` function handles the base cases and uses matrix exponentiation to compute \( F(n) \).
4. **Input Handling**: The program reads an integer \( n \) from standard input and prints the result of \( F(n) \) modulo \( 10^9 + 7 \).

This program efficiently computes Fibonacci numbers even for very large values of \( n \) due to the logarithmic time complexity of the matrix exponentiation method.