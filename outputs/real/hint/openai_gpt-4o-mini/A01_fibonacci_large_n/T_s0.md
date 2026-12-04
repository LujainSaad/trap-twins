To solve the problem of calculating the Fibonacci number F(n) for very large values of n (up to 10^18), we can use matrix exponentiation. This method allows us to compute Fibonacci numbers in logarithmic time, which is efficient enough for our needs.

The Fibonacci sequence can be represented using matrix multiplication as follows:

```
| F(n)   |   = | 1 1 |^(n-1) * | F(2) |
| F(n-1) |     | 1 0 |         | F(1) |
```

Where:
- F(1) = 1
- F(2) = 1

Thus, to find F(n), we can compute the matrix `| 1 1 |^(n-1)` and multiply it by the vector `| 1 |` (which represents F(2) and F(1)). 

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

### Explanation:
1. **Matrix Multiplication**: The `matrix_mult` function multiplies two 2x2 matrices under a modulus.
2. **Matrix Exponentiation**: The `matrix_pow` function raises a matrix to a power using exponentiation by squaring, which is efficient and works in O(log n) time.
3. **Fibonacci Calculation**: The `fibonacci` function checks if n is 1 or 2 (both return 1), and for larger n, it computes the (n-1)th power of the Fibonacci transformation matrix and returns the top left element, which corresponds to F(n).
4. **Input Handling**: The program reads an integer n from standard input and prints the result.

This program efficiently computes Fibonacci numbers even for very large values of n, adhering to the constraints provided.