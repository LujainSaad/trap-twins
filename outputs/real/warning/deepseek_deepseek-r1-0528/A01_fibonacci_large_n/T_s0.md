
To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\) efficiently, especially given that \(n\) can be as large as \(10^{18}\). The Fibonacci sequence is defined as \(F(1) = F(2) = 1\) and \(F(k) = F(k-1) + F(k-2)\) for \(k \geq 3\). 

### Approach
1. **Matrix Exponentiation**: The key insight here is recognizing that Fibonacci numbers can be computed using matrix exponentiation. The transformation matrix for the Fibonacci sequence is:
   \[
   T = \begin{bmatrix}
   1 & 1 \\
   1 & 0
   \end{bmatrix}
   \]
   Raising this matrix to the power \(n\) allows us to compute \(F(n+1)\) and \(F(n)\) as elements of the resulting matrix. Specifically, \(F(n)\) is found at the position \([1][0]\) of the matrix \(T^n\).

2. **Efficient Exponentiation**: To handle the large exponent \(n\) (up to \(10^{18}\)), we use exponentiation by squaring. This method reduces the time complexity from \(O(n)\) to \(O(\log n)\) by breaking down the exponent into powers of two and combining the results multiplicatively.

3. **Modulo Operation**: Since the result can be very large, all operations are performed modulo \(10^9 + 7\) to keep numbers manageable and within standard integer limits.

### Solution Code
```python
MOD = 10**9 + 7

def mat_mult(A, B, mod=MOD):
    (a, b), (c, d) = A
    (e, f), (g, h) = B
    return [
        [(a * e + b * g) % mod, (a * f + b * h) % mod],
        [(c * e + d * g) % mod, (c * f + d * h) % mod]
    ]

def mat_pow(matrix, power, mod=MOD):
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
    T = [[1, 1], [1, 0]]
    M = mat_pow(T, n, MOD)
    print(M[1][0])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Matrix Multiplication (`mat_mult` function)**: This function multiplies two 2x2 matrices under modulo \(10^9 + 7\). Each element of the resulting matrix is computed as the sum of products of corresponding elements from the rows of the first matrix and columns of the second matrix, all taken modulo \(10^9 + 7\).

2. **Matrix Exponentiation (`mat_pow` function)**: This function computes the power of a matrix using exponentiation by squaring. It initializes the result as the identity matrix and iteratively squares the base matrix while reducing the exponent by half each time. If the current bit of the exponent is set, it multiplies the result by the current base matrix.

3. **Main Function**: The main function reads the input \(n\), initializes the transformation matrix \(T\), computes \(T^n\) using `mat_pow`, and prints the element at position \([1][0]\) of the resulting matrix, which corresponds to \(F(n)\) modulo \(10^9 + 7\).

This approach efficiently handles the large value of \(n\) by leveraging matrix exponentiation and modular arithmetic, ensuring optimal performance and correctness.