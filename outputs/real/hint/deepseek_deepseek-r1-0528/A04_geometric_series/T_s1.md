To solve this problem, we need to compute the sum of a geometric series modulo \( m \) efficiently. The series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \mod m \). Given the constraints where \( n \) can be as large as \( 10^{18} \), a brute-force approach is infeasible. Instead, we use an optimized iterative method inspired by exponentiation by squaring to compute the sum in logarithmic time relative to \( n \).

### Approach
1. **Special Cases Handling**:
   - **Case \( n = 0 \)**: The sum is 0 since there are no terms.
   - **Case \( a = 0 \)**: The sum is 1 (only the first term \( a^0 = 1 \)) for any \( n \geq 1 \).
   - **Case \( a = 1 \)**: The sum simplifies to \( n \mod m \) since each term is 1.

2. **Iterative Method for General Case**:
   - **Initialization**: Start with `s = 0` (accumulated sum), `p = 1` (current segment sum), and `base = a % m` (current base value).
   - **Loop While \( n > 0 \)**:
     - **If the least significant bit of \( n \) is set (i.e., \( n \) is odd)**: Update the accumulated sum `s` to include the current segment `p` shifted by the current base value.
     - **Update Segment Sum**: Multiply the current segment sum `p` by \( (1 + \text{base}) \) to double the segment length.
     - **Square the Base**: Update `base` to its square modulo \( m \), effectively doubling the exponent segment.
     - **Halve \( n \)**: Right-shift \( n \) to process the next bit.

This method efficiently breaks down the problem into segments that can be processed in logarithmic time, leveraging bit manipulation and modular arithmetic to handle large numbers.

### Solution Code
```python
def main():
    a, n, m = map(int, input().split())
    
    if n == 0:
        print(0)
    elif a == 0:
        print(1 % m)
    elif a == 1:
        print(n % m)
    else:
        s = 0
        p = 1
        base = a % m
        while n:
            if n & 1:
                s = (s * base + p) % m
            p = p * (1 + base) % m
            base = (base * base) % m
            n //= 2
        print(s % m)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of three integers \( a \), \( n \), and \( m \).
2. **Special Cases Handling**:
   - **\( n = 0 \)**: Directly output 0 as there are no terms to sum.
   - **\( a = 0 \)**: Output \( 1 \mod m \) since \( a^0 = 1 \) is the only non-zero term.
   - **\( a = 1 \)**: Output \( n \mod m \) because the sum of \( n \) ones is \( n \).
3. **General Case Handling**:
   - **Initialization**: Start with `s = 0` (accumulated sum), `p = 1` (current segment sum for length 1), and `base = a % m` (current base value modulo \( m \)).
   - **Loop**:
     - **Bit Check**: For each bit in \( n \), if set (indicating an odd segment), update `s` to include the current segment `p` shifted by `base`.
     - **Segment Update**: Double the segment length by updating `p` to \( p \times (1 + \text{base}) \mod m \).
     - **Base Update**: Square `base` modulo \( m \) to advance to the next segment.
     - **Halve \( n \)**: Right-shift \( n \) to process the next bit.
4. **Output**: Print the final accumulated sum `s` modulo \( m \).

This approach efficiently computes the geometric series sum in \( O(\log n) \) time, making it suitable for very large \( n \) (up to \( 10^{18} \)). The use of modular arithmetic ensures all operations remain within feasible computational limits.