To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\) efficiently, especially since \(n\) can be as large as \(10^{18}\). The straightforward recursive or iterative approaches would be infeasible for such large \(n\) due to their linear time complexity. Instead, we use matrix exponentiation, which allows us to compute the result in logarithmic time, \(O(\log n)\).

### Approach
1. **Matrix Representation of Fibonacci Numbers**: The Fibonacci sequence can be represented using matrix exponentiation. The transformation matrix \(M\) is defined as:
   \[
   M = \begin{bmatrix}
   1 & 1 \\
   1 & 0
   \end{bmatrix}
   \]
   Raising \(M\) to the power \(n\) yields a matrix where the element at the second row and first column (using 0-based indexing) is \(F(n)\), the nth Fibonacci number.

2. **Matrix Exponentiation**: To compute \(M^n\) efficiently, we use exponentiation by squaring. This method reduces the time complexity from \(O(n)\) to \(O(\log n)\) by repeatedly squaring the matrix and multiplying it into the result when the current bit of the exponent is set.

3. **Modulo Operation**: Since the result can be very large, all operations are performed modulo \(10^9 + 7\) to keep numbers manageable and avoid overflow.

### Solution Code
```python
MOD = 10**9 + 7

def mat_mult(A, B):
    a00, a01 = A[0]
    a10, a11 = A[1]
    b00, b01 = B[0]
    b10, b11 = B[1]
    c00 = (a00 * b00 + a01 * b10) % MOD
    c01 = (a00 * b01 + a01 * b11) % MOD
    c10 = (a10 * b00 + a11 * b10) % MOD
    c11 = (a10 * b01 + a11 * b11) % MOD
    return [[c00, c01], [c10, c11]]

def mat_pow(matrix, power):
    result = [[1, 0], [0, 1]]
    base = matrix
    while power:
        if power & 1:
            result = mat_mult(result, base)
        base = mat_mult(base, base)
        power >>= 1
    return result

def main():
    n = int(input().strip())
    if n == 0:
        print(0)
    else:
        M = [[1, 1], [1, 0]]
        T = mat_pow(M, n)
        print(T[1][0])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Matrix Multiplication (`mat_mult` function)**: This function multiplies two 2x2 matrices under modulo \(10^9 + 7\). Each element of the resulting matrix is computed as the sum of products of corresponding elements from the rows of the first matrix and columns of the second matrix, all taken modulo \(10^9 + 7\).

2. **Matrix Exponentiation (`mat_pow` function)**: This function computes the power of a matrix using exponentiation by squaring. It initializes the result as the identity matrix. For each bit in the binary representation of the exponent, it squares the base matrix. If the current bit is set, it multiplies the result by the current base matrix.

3. **Main Function**: The main function reads the input \(n\), handles the special case where \(n = 0\) (though the problem constraints ensure \(n \geq 1\)), and computes \(F(n)\) by raising the transformation matrix \(M\) to the power \(n\). The result is the element at the second row and first column of the resulting matrix, printed modulo \(10^9 + 7\).

This approach efficiently computes large Fibonacci numbers using matrix exponentiation, leveraging logarithmic time complexity to handle the upper constraint of \(n = 10^{18}\) effectively.