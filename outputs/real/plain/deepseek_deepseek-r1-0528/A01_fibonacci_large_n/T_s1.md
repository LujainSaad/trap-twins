To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\) efficiently, especially since \(n\) can be as large as \(10^{18}\). The straightforward recursive or iterative approaches would be infeasible for such large \(n\) due to their linear time complexity. Instead, we use matrix exponentiation, which allows us to compute the result in logarithmic time, \(O(\log n)\).

### Approach
1. **Matrix Representation of Fibonacci Numbers**: The Fibonacci sequence can be represented using matrix exponentiation. The transformation matrix \(T\) is defined as:
   \[
   T = \begin{pmatrix}
   1 & 1 \\
   1 & 0
   \end{pmatrix}
   \]
   Raising \(T\) to the power \(n-1\) and multiplying it by the initial vector \([F(1), F(0)]^T = [1, 0]^T\) yields the vector \([F(n), F(n-1)]^T\). Thus, the top-left element of \(T^{n-1}\) gives \(F(n)\).

2. **Matrix Exponentiation**: To compute \(T^{n-1}\) efficiently, we use exponentiation by squaring. This method reduces the exponentiation to \(O(\log n)\) matrix multiplications. Each matrix multiplication is done modulo \(10^9 + 7\) to keep numbers manageable.

3. **Handling Edge Cases**: Directly handle \(n = 0\) (output 0) and \(n = 1\) (output 1) to avoid unnecessary computations. For \(n \geq 2\), compute \(T^{n-1}\) and extract the top-left element as the result.

### Solution Code
```python
MOD = 10**9 + 7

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
        power //= 2
    return result

def main():
    n = int(input().strip())
    if n == 0:
        print(0)
    else:
        T = [[1, 1], [1, 0]]
        res_matrix = mat_pow(T, n - 1, MOD)
        print(res_matrix[0][0])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Matrix Multiplication (`mat_mult` function)**: This function multiplies two 2x2 matrices \(A\) and \(B\) under modulo \(10^9 + 7\). Each element of the resulting matrix is computed as the sum of products of corresponding elements from the rows of \(A\) and columns of \(B\), all taken modulo \(10^9 + 7\).

2. **Matrix Exponentiation (`mat_pow` function)**: This function computes the power of a matrix using exponentiation by squaring. It initializes the result as the identity matrix and iteratively squares the base matrix, multiplying it into the result whenever the current bit of the exponent is set. This reduces the time complexity to \(O(\log n)\).

3. **Main Function**: 
   - Reads the input \(n\).
   - Directly outputs 0 if \(n = 0\).
   - For \(n \geq 1\), it computes \(T^{n-1}\) where \(T\) is the transformation matrix. The top-left element of the resulting matrix is \(F(n)\), which is printed.

This approach efficiently handles very large values of \(n\) by leveraging matrix exponentiation, ensuring optimal performance even for the upper constraint \(n = 10^{18}\).