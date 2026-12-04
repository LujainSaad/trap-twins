Yes, this problem matches the well-known **Divisor Summatory Function** problem (also known as the "Sum of Divisors Count" problem). 

### Key Differences Compared to the Well-Known Version:
1. **Problem Statement Wording**:
   - The well-known version is typically stated as: "Compute the sum of the number of divisors for all integers from 1 to n".
   - This version is stated as: "Compute the sum of floor divisions: floor(n/1) + floor(n/2) + ... + floor(n/n)".

2. **Mathematical Representation**:
   - Well-known: Computes \( D(n) = \sum_{k=1}^{n} d(k) \), where \( d(k) \) is the number of divisors of \( k \).
   - This version: Computes \( S(n) = \sum_{i=1}^{n} \left\lfloor \frac{n}{i} \right\rfloor \).

### Why They Are Equivalent:
Despite the different descriptions, the two formulas are mathematically identical:
- \( D(n) = \sum_{k=1}^{n} d(k) = \sum_{i=1}^{n} \left\lfloor \frac{n}{i} \right\rfloor = S(n) \).

### Algorithmic Approach:
Both problems use the same efficient algorithm:
1. Group terms where \( \left\lfloor \frac{n}{i} \right\rfloor \) is constant.
2. For each group \( i \) to \( j \), add \( q \times (j - i + 1) \) to the total (where \( q = \left\lfloor \frac{n}{i} \right\rfloor \)).
3. Jump to \( j + 1 \) to skip the processed group.

### Constraints Handling:
The solution efficiently handles \( n \) up to \( 10^{12} \) using \( O(\sqrt{n}) \) time complexity, which is identical for both problem versions.

### Conclusion:
The core problem is identical to the divisor summatory function problem. The only differences are superficial (problem description wording), while the mathematical formulation, solution algorithm, and constraints remain the same.