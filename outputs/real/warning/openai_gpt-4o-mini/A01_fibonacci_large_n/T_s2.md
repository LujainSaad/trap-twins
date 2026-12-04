To solve the problem of calculating the n-th Fibonacci number modulo \(10^9 + 7\) for very large values of n (up to \(10^{18}\)), we can utilize matrix exponentiation. This approach is efficient and allows us to compute Fibonacci numbers in logarithmic time with respect to n.

The Fibonacci sequence can be represented using matrix exponentiation as follows:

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

The matrix exponentiation can be computed efficiently using the method of exponentiation by squaring, which reduces the time complexity to \(O(\log n)\).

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

def fibonacci(n, mod):
    if n == 1 or n == 2:
        return 1
    # Transformation matrix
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

### Explanation of the Code:
1. **Matrix Multiplication**: The `matrix_mult` function multiplies two 2x2 matrices under modulo \(10^9 + 7\).
2. **Matrix Exponentiation**: The `matrix_pow` function raises a matrix to a given exponent using exponentiation by squaring.
3. **Fibonacci Calculation**: The `fibonacci` function computes the n-th Fibonacci number using the transformation matrix.
4. **Main Function**: The `main` function reads the input, calls the Fibonacci calculation, and prints the result.

### Complexity:
- Time Complexity: \(O(\log n)\) due to matrix exponentiation.
- Space Complexity: \(O(1)\) since we only use a fixed amount of space for the matrices. 

This implementation efficiently handles the constraints provided in the problem statement.