
To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\) efficiently, especially since \(n\) can be as large as \(10^{18}\). The straightforward iterative approach would be too slow for such large values of \(n\). Instead, we use matrix exponentiation, which allows us to compute the result in \(O(\log n)\) time.

### Approach
1. **Matrix Representation of Fibonacci Numbers**: The Fibonacci sequence can be represented using matrix exponentiation. The transformation matrix for Fibonacci numbers is:
   \[
   M = \begin{bmatrix}
   1 & 1 \\
   1 & 0
   \end{bmatrix}
   \]
   Raising this matrix to the power \(n\) yields a matrix where the top-right element (or bottom-left) is \(F(n)\), the nth Fibonacci number. Specifically:
   \[
   M^n = \begin{bmatrix}
   F(n+1) & F(n) \\
   F(n) & F(n-1)
   \end{bmatrix}
   \]
   Thus, \(F(n)\) can be found as the element at position [0, 1] in \(M^n\).

2. **Matrix Exponentiation**: To compute \(M^n\) efficiently, we use exponentiation by squaring. This method reduces the time complexity from \(O(n)\) to \(O(\log n)\) by repeatedly squaring the matrix and multiplying it when necessary based on the binary representation of the exponent.

3. **Modulo Operation**: Since the result can be very large, all operations are performed modulo \(10^9 + 7\) to keep numbers manageable and avoid overflow.

### Solution Code
```python
MOD = 10**9 + 7

def mat_mult(A, B):
    a00 = (A[0][0] * B[0][0] + A[0][1] * B[1][0]) % MOD
    a01 = (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % MOD
    a10 = (A[1][0] * B[0][0] + A[1][1] * B[1][0]) % MOD
    a11 = (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % MOD
    return [[a00, a01], [a10, a11]]

def mat_pow(matrix, power):
    result = [[1, 0], [0, 1]]
    base = matrix
    while power:
        if power & 1:
            result = mat_mult(result, base)
        base = mat_mult(base, base)
        power >>= 1
    return result

n = int(input().strip())
if n == 0:
    print(0)
else:
    M = [[1, 1], [1, 0]]
    T = mat_pow(M, n)
    print(T[0][1] % MOD)
```

### Explanation
1. **Matrix Multiplication (`mat_mult` function)**: This function multiplies two 2x2 matrices under modulo \(10^9 + 7\). Each element of the resulting matrix is computed as the sum of products of corresponding elements from the rows of the first matrix and columns of the second matrix, all taken modulo \(10^9 + 7\).

2. **Matrix Exponentiation (`mat_pow` function)**: This function computes the power of a matrix using exponentiation by squaring. It starts with the identity matrix and iteratively squares the base matrix while multiplying it into the result whenever the current bit of the exponent is set. This approach efficiently reduces the number of multiplications needed.

3. **Main Logic**: The program reads the integer \(n\) (the index of the Fibonacci number to compute). If \(n\) is 0, it outputs 0 (though the problem constraints ensure \(n \geq 1\), so this case is handled for completeness). For \(n \geq 1\), it initializes the transformation matrix \(M\) and computes \(M^n\) using `mat_pow`. The nth Fibonacci number modulo \(10^9 + 7\) is then the element at position [0, 1] of the resulting matrix.

This approach efficiently handles the large possible values of \(n\) by leveraging matrix exponentiation, ensuring optimal performance even for \(n\) up to \(10^{18}\).