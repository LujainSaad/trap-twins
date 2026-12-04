To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\) efficiently, especially since \(n\) can be as large as \(10^{18}\). The straightforward iterative approach would be too slow for such large \(n\), so we use matrix exponentiation, which leverages the properties of matrix multiplication to compute the result in logarithmic time.

### Approach
1. **Matrix Representation of Fibonacci Numbers**: The Fibonacci sequence can be represented using matrix exponentiation. The transformation matrix \(M\) is defined as:
   \[
   M = \begin{bmatrix}
   1 & 1 \\
   1 & 0
   \end{bmatrix}
   \]
   Raising this matrix to the power \(n\) yields a matrix where the top-right element (or top-left element of \(M^{n-1}\)) is the nth Fibonacci number. Specifically, \(M^n\) is:
   \[
   M^n = \begin{bmatrix}
   F(n+1) & F(n) \\
   F(n) & F(n-1)
   \end{bmatrix}
   \]
   Thus, the nth Fibonacci number \(F(n)\) is the element at position \([0][1]\) in \(M^n\).

2. **Matrix Exponentiation**: To compute \(M^n\) efficiently, we use exponentiation by squaring. This method reduces the number of multiplications from \(O(n)\) to \(O(\log n)\) by repeatedly squaring the matrix and multiplying it into the result when the current bit of the exponent is set.

3. **Modulo Operation**: Since the result can be very large, all operations are performed modulo \(10^9 + 7\) to keep numbers manageable and within standard integer limits.

### Solution Code
```python
mod = 10**9 + 7

def mat_mult(A, B, mod):
    a00 = (A[0][0] * B[0][0] + A[0][1] * B[1][0]) % mod
    a01 = (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % mod
    a10 = (A[1][0] * B[0][0] + A[1][1] * B[1][0]) % mod
    a11 = (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % mod
    return [[a00, a01], [a10, a11]]

def mat_pow(matrix, power, mod):
    result = [[1, 0], [0, 1]]
    base = matrix
    while power:
        if power & 1:
            result = mat_mult(result, base, mod)
        base = mat_mult(base, base, mod)
        power >>= 1
    return result

def main():
    n = int(input().strip())
    M = [[1, 1], [1, 0]]
    T = mat_pow(M, n, mod)
    print(T[0][1])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Matrix Multiplication (`mat_mult`)**:
   - This function multiplies two 2x2 matrices \(A\) and \(B\) under modulo \(10^9 + 7\). Each element of the resulting matrix is computed as the sum of products of corresponding elements from the rows of \(A\) and columns of \(B\), all taken modulo \(10^9 + 7\).

2. **Matrix Exponentiation (`mat_pow`)**:
   - This function computes the power of a matrix using exponentiation by squaring. It initializes the result as the identity matrix. For each bit in the exponent, it squares the base matrix. If the current bit is set, it multiplies the result by the base matrix. This reduces the time complexity to \(O(\log n)\).

3. **Main Function**:
   - Reads the input \(n\).
   - Defines the transformation matrix \(M\).
   - Computes \(M^n\) using `mat_pow`.
   - Prints the element at \([0][1]\) of the resulting matrix, which is \(F(n) \mod 10^9 + 7\).

This approach efficiently computes large Fibonacci numbers by leveraging matrix exponentiation, making it feasible for very large \(n\) (up to \(10^{18}\)). The solution ensures optimal performance with logarithmic time complexity and handles large numbers using modulo arithmetic.