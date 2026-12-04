To solve this problem, we need to count the number of distinct pairs of players such that the sum of their skills is divisible by a given integer \( k \). The solution involves leveraging modular arithmetic to efficiently compute the valid pairs without checking all possible combinations, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of players (i, j) where \( i < j \) and \( (a_i + a_j) \% k == 0 \). This translates to \( (a_i \% k + a_j \% k) \% k == 0 \). The residues of the skills modulo \( k \) can be used to simplify the problem.
2. **Key Insight**: The sum of two residues \( r_i \) and \( r_j \) is divisible by \( k \) if:
   - Both residues are 0 (i.e., \( r_i = r_j = 0 \)).
   - The residues are complementary, i.e., \( r_i + r_j = k \) (or \( r_j = k - r_i \)).
   - If \( k \) is even, residues equal to \( k/2 \) can form valid pairs among themselves.
3. **Algorithm Selection**:
   - **Frequency Dictionary**: We first compute the frequency of each residue when the skills are taken modulo \( k \).
   - **Residue Pairs Handling**:
     - **Case 1**: Count pairs where both residues are 0 using combinations \( C(freq[0], 2) \).
     - **Case 2**: If \( k \) is even, count pairs where residues are \( k/2 \) using \( C(freq[k/2], 2) \).
     - **Case 3**: For residues \( r \) where \( 0 < r < k/2 \), count pairs with complementary residues \( k - r \). This avoids double-counting by only considering \( r < k - r \).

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
        
    total_pairs = 0
    
    if 0 in freq:
        cnt0 = freq[0]
        total_pairs += cnt0 * (cnt0 - 1) // 2
        
    if k % 2 == 0:
        mid = k // 2
        if mid in freq:
            cnt_mid = freq[mid]
            total_pairs += cnt_mid * (cnt_mid - 1) // 2
            
    for r in freq:
        if r == 0 or (k % 2 == 0 and r == k//2):
            continue
        if 2 * r < k:
            s = k - r
            if s in freq:
                total_pairs += freq[r] * freq[s]
                
    print(total_pairs)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Frequency Calculation**: A dictionary `freq` is used to count occurrences of each residue when the skills are modulo \( k \).
3. **Zero Residue Pairs**: Players with skills divisible by \( k \) (residue 0) can form valid pairs among themselves. The count is \( \binom{freq[0]}{2} \).
4. **Mid Residue Pairs (if \( k \) is even)**: Players with skills leaving a residue of \( k/2 \) can form valid pairs among themselves. The count is \( \binom{freq[k/2]}{2} \).
5. **Complementary Residue Pairs**: For residues \( r \) where \( 0 < r < k/2 \), the complementary residue is \( k - r \). The number of valid pairs is the product of the frequencies of \( r \) and \( k - r \).
6. **Output**: The total count of valid pairs is printed.

This approach efficiently counts the valid pairs by leveraging modular arithmetic and frequency counts, ensuring optimal performance even for large inputs.