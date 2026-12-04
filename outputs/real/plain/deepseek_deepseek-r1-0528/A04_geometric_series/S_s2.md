To solve this problem, we need to compute the sum of a geometric series modulo \( m \). The series starts with 1 coin on day 1, \( a \) coins on day 2, \( a^2 \) coins on day 3, and so on, up to \( a^{n-1} \) coins on day \( n \). The goal is to find the total number of coins after \( n \) days modulo \( m \).

### Approach
1. **Problem Analysis**: The problem involves calculating the sum \( S = 1 + a + a^2 + \ldots + a^{n-1} \) modulo \( m \). Direct computation of each term is infeasible for large \( n \) (up to \( 10^6 \)) due to time constraints.
2. **Geometric Series Sum**: The sum \( S \) can be efficiently computed using an iterative doubling method, which leverages binary exponentiation principles. This method reduces the problem to logarithmic time complexity relative to \( n \).
3. **Iterative Doubling**: The approach involves maintaining two variables:
   - `base_s`: Represents the sum of the geometric series for the current segment length.
   - `base_p`: Represents the multiplier (i.e., \( a^{\text{segment length}} \)) for the next segment.
   - For each bit in the binary representation of \( n \), we update the total sum `s` by combining segments, and then double the segment length by updating `base_s` and `base_p`.

### Solution Code
```python
def main():
    import sys
    a, n, m = map(int, sys.stdin.readline().split())
    s = 0
    base_s = 1
    base_p = a % m
    cur = n
    while cur:
        if cur & 1:
            s = (s * base_p + base_s) % m
        base_s = base_s * (1 + base_p) % m
        base_p = (base_p * base_p) % m
        cur //= 2
    print(s)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of three integers \( a \), \( n \), and \( m \).
2. **Initialization**: 
   - `s` is initialized to 0 to accumulate the total sum.
   - `base_s` starts at 1, representing the sum of the series for a segment of length 1.
   - `base_p` is \( a \mod m \), representing the multiplier for the next segment.
3. **Processing Segments**: 
   - For each bit in the binary representation of \( n \):
     - If the current bit is set, update `s` by combining the current segment: \( s = s \times \text{base\_p} + \text{base\_s} \mod m \).
     - Double the segment length by updating `base_s` to \( \text{base\_s} \times (1 + \text{base\_p}) \mod m \) and `base_p` to \( \text{base\_p}^2 \mod m \).
   - Right-shift `cur` to process the next bit.
4. **Output**: The final value of `s` is printed, representing the sum \( 1 + a + a^2 + \ldots + a^{n-1} \mod m \).

This approach efficiently computes the geometric series sum in \( O(\log n) \) time, making it suitable for large values of \( n \) up to \( 10^6 \). The use of modulo operations ensures that all intermediate results remain within manageable bounds.