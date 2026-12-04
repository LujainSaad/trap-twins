To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the product of the elements at these indices, \(a_i \times a_j\), is divisible by a given integer \(k\). Given the constraints, a brute-force approach is infeasible, so we need an optimized solution.

### Approach
1. **Problem Analysis**: The key observation is that for \(a_i \times a_j\) to be divisible by \(k\), the product must include all prime factors of \(k\) with at least the same exponents as in \(k\). Instead of checking all pairs, we can leverage the properties of greatest common divisors (GCD) and prime factorization.

2. **Key Insight**: For each element \(a_i\), compute \(d_i = \text{gcd}(a_i, k)\). This reduces \(a_i\) to its relevant part concerning the factors of \(k\). The problem then reduces to counting pairs \((d_i, d_j)\) such that \(d_i \times d_j\) is divisible by \(k\).

3. **Prime Factorization**: Factorize \(k\) into its prime factors. Using these factors, generate all divisors of \(k\).

4. **Frequency Dictionary**: For each element in the input array, compute \(d_i = \text{gcd}(a_i, k)\) and maintain a frequency dictionary that counts how many times each divisor appears.

5. **Counting Valid Pairs**: Iterate over all pairs of divisors \((d_i, d_j)\) where \(d_i \leq d_j\). For each pair, if \(d_i \times d_j\) is divisible by \(k\), add the number of valid pairs to the result. If \(d_i = d_j\), the count is the combination of choosing 2 elements from the frequency count. Otherwise, it's the product of the frequencies of \(d_i\) and \(d_j\).

### Solution Code
```python
import math
import sys

def factorize(x):
    if x == 1:
        return {}
    factors = {}
    d = 2
    while d * d <= x:
        if x % d == 0:
            factors[d] = 0
            while x % d == 0:
                factors[d] += 1
                x //= d
        d += 1
    if x > 1:
        factors[x] = factors.get(x, 0) + 1
    return factors

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    n = int(data[0])
    k = int(data[1])
    a_list = list(map(int, data[2:2+n]))
    
    factors_k = factorize(k)
    
    divisors = [1]
    for prime, exp in factors_k.items():
        new_divisors = []
        power_val = 1
        powers = []
        for _ in range(exp):
            power_val *= prime
            powers.append(power_val)
        for d in divisors:
            for p in powers:
                new_divisors.append(d * p)
        divisors += new_divisors
        
    freq_dict = {d: 0 for d in divisors}
    
    for a in a_list:
        d_val = math.gcd(a, k)
        if d_val in freq_dict:
            freq_dict[d_val] += 1
    
    divisors_sorted = sorted(divisors)
    total_pairs = 0
    num_divisors = len(divisors_sorted)
    
    for i in range(num_divisors):
        d1 = divisors_sorted[i]
        for j in range(i, num_divisors):
            d2 = divisors_sorted[j]
            if (d1 * d2) % k == 0:
                if d1 == d2:
                    cnt = freq_dict[d1]
                    total_pairs += cnt * (cnt - 1) // 2
                else:
                    total_pairs += freq_dict[d1] * freq_dict[d2]
                    
    print(total_pairs)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Factorization**: The function `factorize` decomposes \(k\) into its prime factors and their respective exponents.
2. **Divisor Generation**: Using the prime factors, all divisors of \(k\) are generated. This helps in identifying the relevant parts of each element in the array concerning \(k\).
3. **Frequency Counting**: For each element in the array, compute \(d_i = \text{gcd}(a_i, k)\) and update the frequency dictionary to count occurrences of each divisor.
4. **Pair Counting**: Iterate over all pairs of divisors \((d_i, d_j)\). If their product is divisible by \(k\), increment the total count by the number of valid pairs. For identical divisors, combinations of two elements are considered. For distinct divisors, the product of their frequencies is added.
5. **Efficiency**: The approach efficiently reduces the problem size by focusing on divisors of \(k\), leveraging prime factorization, and avoiding brute-force checks, making it feasible for large inputs. The complexity is dominated by the divisor generation and pair counting, which is manageable given the constraints.