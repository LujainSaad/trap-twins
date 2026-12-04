To solve this problem, we need to compute the nth Fibonacci number modulo \(10^9 + 7\) efficiently, especially since \(n\) can be as large as \(10^{18}\). The Fibonacci sequence is defined as \(F(1) = 1\), \(F(2) = 1\), and \(F(k) = F(k-1) + F(k-2)\) for \(k \geq 3\). 

### Approach
The key insight here is recognizing that the Fibonacci sequence can be represented using matrix exponentiation, which allows us to compute \(F(n)\) in logarithmic time, \(O(\log n)\), rather than linear time. The transformation matrix for the Fibonacci sequence is:
\[
M = \begin{bmatrix}
1 & 1 \\
1 & 0
\end{bmatrix}
\]
Raising this matrix to the power \(n\) yields:
\[
M^n = \begin{bmatrix}
F(n+1) & F(n) \\
F(n) & F(n-1)
\end{bmatrix}
\]
Thus, the nth Fibonacci number \(F(n)\) is the element at position \([0][1]\) in the matrix \(M^n\). 

The steps are as follows:
1. **Matrix Multiplication**: Define a function to multiply two 2x2 matrices under modulo \(10^9 + 7\).
2. **Matrix Exponentiation**: Use exponentiation by squaring to compute \(M^n\) efficiently. This involves:
   - Initializing the result matrix as the identity matrix.
   - For each bit in the binary representation of \(n\):
     - If the current bit is set, multiply the result matrix by the transformation matrix \(M\).
     - Square the transformation matrix \(M\) for the next iteration.
     - Halve \(n\) (using integer division by 2).
3. **Output**: After processing all bits, the element at \([0][1]\) of the result matrix is \(F(n) \mod 10^9 + 7\).

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    if n == 0:
        print(0)
        return
    T = [[1, 1], [1, 0]]
    res = [[1, 0], [0, 1]]
    
    while n:
        if n & 1:
            a, b, c, d = res[0][0], res[0][1], res[1][0], res[1][1]
            e, f, g, h = T[0][0], T[0][1], T[1][0], T[1][1]
            res0 = (a * e + b * g) % mod
            res1 = (a * f + b * h) % mod
            res2 = (c * e + d * g) % mod
            res3 = (c * f + d * h) % mod
            res = [[res0, res1], [res2, res3]]
            
        a, b, c, d = T[0][0], T[0][1], T[1][0], T[1][1]
        T0 = (a * a + b * c) % mod
        T1 = (a * b + b * d) % mod
        T2 = (c * a + d * c) % mod
        T3 = (c * b + d * d) % mod
        T = [[T0, T1], [T2, T3]]
        
        n //= 2
        
    print(res[0][1])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Matrix Multiplication**: The matrices are multiplied in a straightforward manner, with each element computed as the sum of products of corresponding elements from the rows of the first matrix and columns of the second matrix, all taken modulo \(10^9 + 7\).
2. **Exponentiation by Squaring**: The algorithm efficiently computes \(M^n\) by breaking down \(n\) into its binary representation. For each bit in \(n\):
   - If the bit is set, the current result matrix is multiplied by the transformation matrix \(M\).
   - The transformation matrix \(M\) is squared to progress to the next higher power of 2.
   - \(n\) is halved to process the next bit.
3. **Result Extraction**: After processing all bits, the result matrix \(M^n\) contains \(F(n)\) at position \([0][1]\), which is printed as the output.

This approach efficiently handles very large values of \(n\) (up to \(10^{18}\)) by leveraging logarithmic time complexity through matrix exponentiation.