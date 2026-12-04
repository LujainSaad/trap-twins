To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\) efficiently, especially since \(n\) can be as large as \(10^{18}\). The straightforward recursive or iterative approaches would be too slow for such large values of \(n\). Instead, we use matrix exponentiation, which allows us to compute the result in \(O(\log n)\) time.

### Approach
1. **Matrix Representation of Fibonacci Numbers**: The Fibonacci sequence can be represented using matrix exponentiation. Specifically, the transformation matrix \(M\) is defined as:
   \[
   M = \begin{bmatrix}
   1 & 1 \\
   1 & 0
   \end{bmatrix}
   \]
   Raising this matrix to the power \(n-1\) and multiplying it by the initial vector \([F(1), F(0)]^T = [1, 0]^T\) yields the vector \([F(n), F(n-1)]^T\). Thus, the top-left element of \(M^{n-1}\) gives \(F(n)\).

2. **Matrix Exponentiation**: To compute \(M^{n-1}\) efficiently, we use the method of exponentiation by squaring. This method reduces the exponentiation process to \(O(\log n)\) matrix multiplications by repeatedly squaring the base matrix and multiplying it into the result when the current bit of the exponent is set.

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
    exponent = n - 1
    M = [[1, 1], [1, 0]]
    M_exp = mat_pow(M, exponent, mod)
    print(M_exp[0][0] % mod)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Matrix Multiplication (`mat_mult` function)**: This function multiplies two 2x2 matrices \(A\) and \(B\) under modulo \(10^9 + 7\). Each element of the resulting matrix is computed as the sum of products of corresponding elements from the rows of \(A\) and columns of \(B\), all taken modulo \(10^9 + 7\).

2. **Matrix Exponentiation (`mat_pow` function)**: This function computes the power of a matrix using exponentiation by squaring. It initializes the result as the identity matrix. For each bit in the binary representation of the exponent, it squares the base matrix. If the current bit is set, it multiplies the result by the base matrix. This reduces the time complexity to logarithmic in the exponent.

3. **Main Function**: The main function reads the input \(n\), computes the exponent \(n-1\), and initializes the transformation matrix \(M\). It then computes \(M^{n-1}\) using `mat_pow` and prints the top-left element of the resulting matrix, which corresponds to \(F(n) \mod 10^9 + 7\).

This approach efficiently handles the large possible values of \(n\) by leveraging matrix exponentiation and modular arithmetic, ensuring optimal performance even for \(n\) up to \(10^{18}\).