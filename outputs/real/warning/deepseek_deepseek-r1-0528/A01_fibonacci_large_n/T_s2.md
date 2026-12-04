To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\) efficiently, especially given the constraint that \(n\) can be as large as \(10^{18}\). The naive approach of iteratively computing Fibonacci numbers up to \(n\) is infeasible for such large \(n\) due to time constraints. Instead, we use matrix exponentiation, which allows us to compute the result in logarithmic time relative to \(n\).

### Approach
1. **Matrix Representation of Fibonacci Numbers**: The Fibonacci sequence can be represented using matrix exponentiation. Specifically, the transformation matrix \(M\) is defined as:
   \[
   M = \begin{pmatrix}
   1 & 1 \\
   1 & 0
   \end{pmatrix}
   \]
   Raising \(M\) to the power \(n\) yields a matrix where the element at position \([0][1]\) (top-right) is the nth Fibonacci number \(F(n)\).

2. **Matrix Exponentiation**: To compute \(M^n\) efficiently, we use exponentiation by squaring. This method reduces the time complexity from \(O(n)\) to \(O(\log n)\) by repeatedly squaring the matrix and multiplying it with the result matrix when necessary.

3. **Modulo Operation**: Since the result can be very large, all operations are performed modulo \(10^9 + 7\) to keep numbers manageable and within standard integer limits.

### Solution Code
```python
MOD = 10**9 + 7

def mat_mult(A, B, mod):
    a11, a12 = A[0]
    a21, a22 = A[1]
    b11, b12 = B[0]
    b21, b22 = B[1]
    c11 = (a11 * b11 + a12 * b21) % mod
    c12 = (a11 * b12 + a12 * b22) % mod
    c21 = (a21 * b11 + a22 * b21) % mod
    c22 = (a21 * b12 + a22 * b22) % mod
    return [[c11, c12], [c21, c22]]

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
    M = [[1, 1], [1, 0]]
    M_exp = mat_pow(M, n, MOD)
    print(M_exp[0][1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Matrix Multiplication (`mat_mult`)**:
   - This function multiplies two 2x2 matrices \(A\) and \(B\) under modulo \(mod\). Each element of the resulting matrix is computed as the sum of products of corresponding elements from the rows of \(A\) and columns of \(B\), all taken modulo \(mod\).

2. **Matrix Exponentiation (`mat_pow`)**:
   - This function computes the power of a matrix using exponentiation by squaring. It initializes the result as the identity matrix. For each bit in the binary representation of the exponent, it squares the base matrix. If the current bit is set, it multiplies the result by the base matrix. This approach efficiently computes \(matrix^{power}\) in \(O(\log power)\) time.

3. **Main Function**:
   - Reads the integer \(n\) from input.
   - Defines the transformation matrix \(M\).
   - Computes \(M^n\) using `mat_pow`.
   - Prints the element at position \([0][1]\) of the resulting matrix, which corresponds to \(F(n)\) modulo \(10^9 + 7\).

This approach efficiently handles the large constraints by leveraging matrix exponentiation, ensuring optimal performance even for \(n\) as large as \(10^{18}\).