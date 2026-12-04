To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the product of the elements at these indices, \(a_i \cdot a_j\), is divisible by a given integer \(k\). The solution involves efficiently processing the input elements and leveraging mathematical insights to avoid a brute-force approach.

### Approach
1. **Compute Divisors of \(k\)**: First, we find all divisors of \(k\) by iterating from 1 to \(\sqrt{k}\). For each divisor \(i\) found, we also include \(k/i\) as a divisor.
2. **Precompute Multiples**: For each divisor \(t\) of \(k\), we precompute a list of other divisors of \(k\) that are divisible by \(t\). This helps in efficiently checking conditions later.
3. **Count GCD Frequencies**: For each element in the input array, compute its greatest common divisor (gcd) with \(k\). We maintain a frequency dictionary to count how many times each gcd value (which must be a divisor of \(k\)) appears in the array.
4. **Count Valid Pairs**: Iterate over each divisor \(d1\) of \(k\). For each \(d1\), compute \(t = k / d1\). Then, for each divisor \(d2\) in the precomputed list of multiples of \(t\), check if \(d2 \geq d1\) to avoid duplicate counting. If \(d1 = d2\), count pairs within the same group using combinations. Otherwise, count pairs between different groups by multiplying their frequencies.

### Solution Code
```python
import math

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    k = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    divisors = set()
    i = 1
    while i * i <= k:
        if k % i == 0:
            divisors.add(i)
            divisors.add(k // i)
        i += 1
        
    divisors = sorted(divisors)
    
    multiples = {}
    for t in divisors:
        multiples[t] = []
    
    for d in divisors:
        for t in divisors:
            if d % t == 0:
                multiples[t].append(d)
                
    count_dict = {d: 0 for d in divisors}
    for a in arr:
        g = math.gcd(a, k)
        if g in count_dict:
            count_dict[g] += 1
            
    total = 0
    for d1 in divisors:
        t = k // d1
        for d2 in multiples[t]:
            if d2 < d1:
                continue
            if d1 == d2:
                c = count_dict[d1]
                total += c * (c - 1) // 2
            else:
                total += count_dict[d1] * count_dict[d2]
                
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read and parsed into the number of elements \(n\), the integer \(k\), and the array of integers.
2. **Finding Divisors**: The divisors of \(k\) are computed by checking each integer from 1 to \(\sqrt{k}\). For each divisor \(i\) found, both \(i\) and \(k/i\) are added to the set of divisors.
3. **Precomputing Multiples**: For each divisor \(t\), we store all divisors of \(k\) that are multiples of \(t\). This helps in quickly accessing relevant divisors during the pair counting phase.
4. **Counting GCD Frequencies**: For each element in the array, the gcd with \(k\) is computed. The frequency of each gcd value (which is a divisor of \(k\)) is recorded in a dictionary.
5. **Counting Valid Pairs**: For each divisor \(d1