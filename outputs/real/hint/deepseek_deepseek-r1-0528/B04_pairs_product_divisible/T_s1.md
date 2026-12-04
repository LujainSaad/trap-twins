To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the product of the elements at these indices, \(a_i \times a_j\), is divisible by a given integer \(k\). Given the constraints, a brute-force approach checking all pairs is infeasible. Instead, we leverage mathematical insights and efficient preprocessing to reduce the complexity.

### Approach
1. **Problem Analysis**: The key observation is that for \(a_i \times a_j\) to be divisible by \(k\), the product must include all prime factors of \(k\) in their multiplicities. This can be rephrased using the greatest common divisor (gcd) of each element with \(k\).

2. **Mathematical Insight**: For each element \(a_i\), compute \(g_i = \gcd(a_i, k)\). The condition \(a_i \times a_j \equiv 0 \mod k\) simplifies to \(a_j \equiv 0 \mod (k / g_i)\). This means \(a_j\) must be divisible by \(r_i = k / g_i\).

3. **Divisor Handling**: Since \(g_i\) divides \(k\), \(r_i\) is an integer. We preprocess all divisors of \(k\) to efficiently count valid pairs.

4. **Frequency and Multiplicity Tracking**:
   - **Frequency Dictionary (F)**: Tracks how many times each divisor \(d\) of \(k\) appears as \(g_i = \gcd(a_i, k)\).
   - **Multiplicity Dictionary (C)**: For each divisor \(d\) of \(k\), \(C[d]\) is the count of elements \(g_j\) that are multiples of \(d\) (i.e., \(d\) divides \(g_j\)).

5. **Efficient Counting**:
   - **Preprocessing**: Compute all divisors of \(k\), then populate \(F\) and \(C\).
   - **Traversal**: For each element \(a_i\), compute \(r_i = k / g_i\). The number of valid \(a_j\) (where \(j > i\)) is \(C[r_i]\), which we add to the total count. We then update \(F\) and \(C\) by removing the current \(g_i\) to ensure only elements with \(j > i\) are considered.

### Solution Code
```python
import math
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    k = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    if k == 1:
        print(n * (n - 1) // 2)
        return
        
    divisors = set()
    i = 1
    while i * i <= k:
        if k % i == 0:
            divisors.add(i)
            divisors.add(k // i)
        i += 1
    divisors = sorted(divisors)
    
    g = [math.gcd(x, k) for x in a]
    
    F = {d: 0 for d in divisors}
    for d0 in g:
        F[d0] += 1
        
    divisors_that_divide_list = {}
    for d0 in divisors:
        divisors_that_divide_list[d0] = []
        for d in divisors:
            if d0 % d == 0:
                divisors_that_divide_list[d0].append(d)
                
    C = {d: 0 for d in divisors}
    for d in divisors:
        for d_prime in divisors:
            if d_prime % d == 0:
                C[d] += F[d_prime]
                
    total_ans = 0
    for i in range(n):
        d0 = g[i]
        r = k // d0
        for d in divisors_that_divide_list[d0]:
            C[d] -= 1
        total_ans += C.get(r, 0)
        
    print(total_ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Special Case Handling**: If \(k = 1\), every pair is valid, so the answer is \(n \times (n - 1) / 2\).
3. **Divisor Calculation**: All divisors of \(k\) are computed by checking up to \(\sqrt{k}\).
4. **GCD Calculation**: For each element in the array, compute \(g_i = \gcd(a_i, k)\).
5. **Frequency Initialization**: Initialize a frequency dictionary \(F\) to count occurrences of each divisor \(d\) (from \(g_i\) values).
6. **Multiplicity Initialization**: Initialize a multiplicity dictionary \(C\) where each entry \(C[d]\) is the sum of frequencies of all divisors that are multiples of \(d\).
7. **Traversal and Counting**: For each element \(a_i\):
   - Compute \(r_i = k / g_i\).
   - Update \(C\) by removing the current \(g_i\) from all relevant divisors.
   - Add \(C[r_i]\) to the total count of valid pairs.
8. **Output Result**: Print the total count of valid pairs after processing all elements.

This approach efficiently reduces the problem to leveraging divisor properties and frequency counting, ensuring optimal performance even for large inputs.