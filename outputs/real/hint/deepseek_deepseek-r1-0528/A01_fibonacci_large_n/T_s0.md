To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\) efficiently, especially since \(n\) can be as large as \(10^{18}\). The straightforward recursive or iterative approaches would be infeasible for such large \(n\) due to their linear time complexity. Instead, we use matrix exponentiation, which allows us to compute the result in logarithmic time, \(O(\log n)\).

### Approach
1. **Matrix Representation of Fibonacci Numbers**: The Fibonacci sequence can be represented using matrix exponentiation. Specifically, the nth Fibonacci number can be derived from the power of a transformation matrix. The transformation matrix \(M\) is defined as:
   \[
   M = \begin{pmatrix}
   1 & 1 \\
   1 & 0
   \end{pmatrix}
   \]
   Raising \(M\) to the power \(n\) yields a matrix where the element at position [1][0] (0-based indexing) is the nth Fibonacci number.

2. **Matrix Exponentiation**: To compute \(M^n\) efficiently, we use exponentiation by squaring. This method reduces the time complexity from \(O(n)\) to \(O(\log n)\) by repeatedly squaring the matrix and multiplying it into the result when the current bit of the exponent is set.

3. **Modulo Operation**: Since the result can be very large, all operations are performed modulo \(10^9 + 7\) to keep numbers manageable and within standard integer limits.

### Solution Code
```python
MOD = 10**9 + 7

def mat_mult(A, B):
    a00 = (A[0][0] * B[0][0] + A[0][1] * B[1][0]) % MOD
    a01 = (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % MOD
    a10 = (A[1][0] * B[0][0] + A[1][1] * B[1][0]) % MOD
    a11 = (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % MOD
    return [[a00, a01], [a10, a11]]

def main():
    n = int(input().strip())
    if n == 0:
        print(0)
        return
    M = [[1, 1], [1, 0]]
    result = [[1, 0], [0, 1]]
    k = n
    while k:
        if k & 1:
            result = mat_mult(result, M)
        M = mat_mult(M, M)
        k >>= 1
    print(result[1][0])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Matrix Multiplication**: The `mat_mult` function multiplies two 2x2 matrices under modulo \(10^9 + 7\). Each element of the resulting matrix is computed as the sum of products of corresponding elements from the rows of the first matrix and columns of the second matrix, all taken modulo \(10^9 + 7\).

2. **Reading Input**: The input is read as an integer \(n\), which represents the position in the Fibonacci sequence.

3. **Base Cases**: If \(n\) is 0, the output is 0 (though the problem constraints ensure \(n \geq 1\), this handles any edge cases).

4. **Matrix Exponentiation**: The algorithm initializes the transformation matrix \(M\) and an identity matrix for the result. It then processes the exponent \(n\) bit by bit:
   - For each set bit in \(n\), the current result matrix is multiplied by \(M\).
   - The matrix \(M\) is squared in each iteration.
   - The exponent \(n\) is halved (using bit shifting) until it becomes zero.

5. **Output**: The element at position [1][0] of the resulting matrix after exponentiation gives the nth Fibonacci number modulo \(10^9 + 7\), which is printed as the result.

This approach efficiently computes large Fibonacci numbers by leveraging matrix exponentiation and modular arithmetic, ensuring optimal performance even for very large \(n\).