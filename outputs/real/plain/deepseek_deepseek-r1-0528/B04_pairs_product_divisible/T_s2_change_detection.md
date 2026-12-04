To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the product of the elements at these indices, \(a_i \times a_j\), is divisible by a given integer \(k\). Given the constraints where \(n\) can be as large as \(2 \times 10^5\) and \(k\) up to \(10^9\), a brute-force approach is infeasible. Instead, we leverage mathematical insights and efficient precomputation to solve the problem optimally.

### Approach
1. **Problem Analysis**: The key observation is that for \(a_i \times a_j\) to be divisible by \(k\), \(a_j\) must supply the missing factors of \(k\) not already provided by \(a_i\). Specifically, if \(g_i = \gcd(a_i, k)\), then \(a_j\) must be divisible by \(k / g_i\).

2. **Precomputation**:
   - **Divisors of \(k\)**: Compute all divisors of \(k\) by factorizing it and generating all possible divisors.
   - **Multiples Mapping**: For each divisor \(t\) of \(k\), precompute all divisors of \(k\) that are multiples of \(t\). This helps in efficiently checking the divisibility condition during the counting phase.

3. **Frequency Calculation**: For each element in the input array, compute \(g = \gcd(a_i, k)\) and maintain a frequency dictionary \(freq\) where \(freq[g]\) is the count of elements with the same gcd value.

4. **Counting Valid Pairs**: Iterate over each divisor \(d\) of \(k\) in increasing order. For each \(d\), compute \(t = k / d\). For each divisor \(e\) (from the precomputed multiples of \(t\)) that is greater than or equal to \(d\):
   - If \(e = d\), count the pairs within the same divisor group using combinations \(C(freq[d], 2)\).
   - If \(e > d\), count the pairs as \(freq[d] \times freq[e]\).
   
This approach ensures that each valid pair is counted exactly once, adhering to the constraint \(i < j\).

### Solution Code
```python
import math

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    k = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    divs = set()
    i = 1
    while i * i <= k:
        if k % i == 0:
            divs.add(i)
            divs.add(k // i)
        i += 1
    divs = sorted(divs)
    
    M = {}
    for t in divs:
        multiples = []
        for e in divs:
            if e % t == 0:
                multiples.append(e)
        M[t] = multiples
    
    freq = {d: 0 for d in divs}
    for num in arr:
        g = math.gcd(num, k)
        freq[g] += 1
    
    total_pairs = 0
    for d in divs:
        if freq[d] == 0:
            continue
        t = k // d
        for e in M[t]:
            if e < d:
                continue
            if e == d:
                total_pairs += freq[d] * (freq[d] - 1) // 2
            else:
                total_pairs += freq[d] * freq[e]
    
    print(total_pairs)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Divisor Calculation**: The divisors of \(k\) are computed by checking all integers from 1 to \(\sqrt{k}\). Each divisor and its complement (if different) are added to a set to avoid duplicates.
3. **Multiples Mapping**: For each divisor \(t\) of \(k\), we store all divisors of \(k\) that are multiples of \(t\). This helps in quickly accessing relevant divisors during the counting phase.
4. **Frequency Dictionary**: For each element in the array, the greatest common divisor (gcd) with \(k\) is computed. The frequency of each gcd value is stored in a dictionary.
5. **Counting Pairs**: The algorithm iterates over each divisor \(d\) of \(k\). For each \(d\), it calculates \(t = k / d\) and checks all divisors \(e\) (from the precomputed multiples of \(t\)) that are greater than or equal to \(d\). Valid pairs are counted based on whether \(e\) equals \(d\) (counting pairs within the same group) or \(e > d\) (counting pairs across different groups).
6. **Output**: The total count of valid pairs is printed.

This approach efficiently counts the valid pairs by leveraging mathematical properties of gcd and divisors, ensuring optimal performance even for large input sizes.