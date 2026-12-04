
To solve this problem, we need to compute the sum of a geometric series modulo \( m \). The series is given by \( a^0 + a^1 + a^2 + \ldots + a^{n-1} \), where \( a \), \( n \), and \( m \) are given integers. The constraints are \( 0 \leq a \leq 10^9 \), \( 1 \leq n \leq 10^6 \), and \( 1 \leq m \leq 10^9 \).

### Approach
1. **Special Cases Handling**:
   - **Case 1 (a mod m == 0)**: For any \( n \geq 1 \), the sum simplifies to \( 1 \mod m \) because all terms after \( a^0 \) will be zero when \( a \) is a multiple of \( m \).
   - **Case 2 (a mod m == 1)**: The sum becomes \( n \mod m \) because each term \( a^k = 1 \) for all \( k \).

2. **General Case (a mod m != 0 and != 1)**:
   - **Iterative Calculation**: For other values of \( a \mod m \), we compute the sum iteratively. We initialize `total` to 0 and `term` to 1. For each iteration from 0 to \( n-1 \), we add the current term to `total` and update `term` by multiplying it with \( a \mod m \). Both operations are performed modulo \( m \) to keep the numbers manageable and avoid overflow.

### Solution Code
```python
def main():
    a, n, m = map(int, input().split())
    a_mod = a % m
    if a_mod == 0:
        print(1 % m)
    elif a_mod == 1:
        print(n % m)
    else:
        total = 0
        term = 1
        for _ in range(n):
            total = (total + term) % m
            term = (term * a_mod) % m
        print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads three integers \( a \), \( n \), and \( m \) from standard input.
2. **Modulo Reduction**: The value \( a \) is reduced modulo \( m \) to handle large values and simplify calculations.
3. **Special Cases**:
   - If \( a \mod m \) is 0, the result is \( 1 \mod m \) because all terms except the first (which is 1) are zero.
   - If \( a \mod m \) is 1, the result is \( n \mod m \) because each term in the series is 1, leading to a sum of \( n \).
4. **General Case Handling**: For other values of \( a \mod m \), the program iterates \( n \) times. In each iteration:
   - The current term (initially 1) is added to the total sum.
   - The term is updated by multiplying it with \( a \mod m \) and taking modulo \( m \) to prevent overflow.
5. **Output**: The final result, which is the sum modulo \( m \), is printed.

This approach efficiently handles the constraints by leveraging modulo arithmetic and special case optimizations to avoid unnecessary computations. The iterative method ensures correctness while maintaining performance within feasible limits.