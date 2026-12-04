
To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices is divisible by a given integer k. The solution involves leveraging modular arithmetic to efficiently compute the required pairs without checking all possible pairs explicitly, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs (i, j) where i < j and (a_i + a_j) is divisible by k. Using modular arithmetic, we recognize that (a_i + a_j) mod k = 0 if and only if (a_i mod k + a_j mod k) mod k = 0. This means the sum of their remainders when divided by k must be either 0 or k.

2. **Key Insight**: The remainders of the numbers when divided by k can be categorized into three cases:
   - **Case 1**: Both remainders are 0. The sum of two numbers with remainder 0 will always be divisible by k.
   - **Case 2**: The remainders are exactly half of k (only applicable if k is even). The sum of two such numbers will also be divisible by k.
   - **Case 3**: For other remainders, the sum of a remainder r and another remainder (k - r) will be divisible by k. We need to count such pairs where one number has remainder r and the other has remainder (k - r).

3. **Algorithm Selection**:
   - **Frequency Dictionary**: We first compute the frequency of each remainder when the numbers in the array are divided by k.
   - **Case Handling**:
     - **Case 1**: Count pairs among numbers with remainder 0 using combinations (n choose 2).
     - **Case 2**: If k is even, count pairs among numbers with remainder k/2 similarly.
     - **Case 3**: For each remainder r (where 0 < r < k/2 and r ≠ k/2 if k is even), count pairs by multiplying the frequency of r with the frequency of (k - r).

4. **Complexity Analysis**: The algorithm processes each element once to compute remainders (O(n)) and then processes the distinct remainders (O(n) in the worst case). Thus, the overall complexity is O(n), which is efficient for the given constraints (n ≤ 2·10^5).

### Solution Code
```python
import sys
from collections import defaultdict

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    k = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    freq = defaultdict(int)
    for num in arr:
        r = num % k
        freq[r] += 1
        
    total = 0
    
    if 0 in freq:
        n0 = freq[0]
        total += n0 * (n0 - 1) // 2
        
    if k % 2 == 0:
        mid = k // 2
        if mid in freq:
            n_mid = freq[mid]
            total += n_mid * (n_mid - 1) // 2
            
    for r in freq:
        if r == 0:
            continue
        if k % 2 == 0 and r == k // 2:
            continue
        if 2 * r < k:
            s = k - r
            if s in freq:
                total += freq[r] * freq[s]
                
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are n (number of elements) and k (divisor). The subsequent values form the array of numbers.
2. **Frequency Calculation**: A dictionary `freq` is used to count occurrences of each remainder when array elements are divided by k.
3. **Case 1 Handling**: Count pairs among elements with remainder 0. The number of such pairs is computed as combinations of `n0` elements taken 2 at a time (n0 choose 2).
4. **Case 2 Handling**: If k is even, elements with remainder k/2 are similarly paired (combinations of `n_mid` elements taken 2 at a time).
5. **Case 3 Handling**: For each remainder `r` (excluding 0 and k/2 if k is even), if `2*r < k`, the algorithm checks for the complementary remainder `k - r` in the dictionary. The count of valid pairs is the product of the frequencies of `r` and `k - r`.
6. **Output**: The total count of valid pairs is printed.

This approach efficiently counts the required pairs by leveraging modular arithmetic and combinatorial mathematics, ensuring optimal performance for large inputs.