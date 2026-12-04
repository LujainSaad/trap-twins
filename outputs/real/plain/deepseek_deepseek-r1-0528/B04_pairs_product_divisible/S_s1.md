To solve this problem, we need to count the number of distinct pairs of players such that the sum of their skills is divisible by a given integer \( k \). The solution involves leveraging modular arithmetic to efficiently compute the valid pairs without checking all possible pairs explicitly, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of players (i, j) where \( i < j \) and \( (a_i + a_j) \% k == 0 \). This translates to \( (a_i \% k + a_j \% k) \% k == 0 \). The valid pairs fall into two categories:
   - **Both residues are zero**: The sum of two zeros modulo \( k \) is zero.
   - **Complementary residues**: The sum of residues \( r \) and \( k - r \) modulo \( k \) is zero. Special care is needed when \( r = k - r \) (i.e., \( 2r = k \)), which occurs when \( k \) is even.

2. **Intuition**: By computing the residues of each player's skill modulo \( k \), we can group players by their residues. The number of valid pairs can be derived by:
   - Counting pairs within the group of residue 0 (using combinations).
   - Counting pairs between groups of residues \( r \) and \( k - r \) for \( r < k - r \).
   - Counting pairs within the group of residue \( k/2 \) when \( k \) is even (using combinations).

3. **Algorithm Selection**:
   - **Frequency Dictionary**: Use a dictionary to count occurrences of each residue.
   - **Residue Pairs**: For each residue \( r \):
     - If \( r = 0 \), count pairs within the group of residue 0.
     - If \( r = k - r \) (i.e., \( 2r = k \)), count pairs within the group of residue \( r \).
     - If \( r < k - r \), count pairs between groups \( r \) and \( k - r \).

4. **Complexity Analysis**:
   - **Time Complexity**: \( O(n) \) for processing the input array and \( O(m) \) for processing the residue groups, where \( m \) is the number of distinct residues (at most \( n \)). Thus, the overall complexity is \( O(n) \).
   - **Space Complexity**: \( O(n) \) for storing the frequency dictionary.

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
    for a in arr:
        r = a % k
        freq[r] += 1
        
    total_pairs = 0
    if 0 in freq:
        count0 = freq[0]
        total_pairs += count0 * (count0 - 1) // 2
        
    for r in freq:
        if r == 0:
            continue
        s = k - r
        if r == s:
            total_pairs += freq[r] * (freq[r] - 1) // 2
        elif r < s:
            if s in freq:
                total_pairs += freq[r] * freq[s]
                
    print(total_pairs)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Frequency Dictionary**: A dictionary `freq` is used to count occurrences of each residue when the player skills are taken modulo \( k \).
3. **Zero Residue Pairs**: Players with a residue of 0 can form valid pairs among themselves. The number of such pairs is calculated using the combination formula \( \binom{n}{2} \).
4. **Complementary Residues**: For each residue \( r \):
   - If \( r = k - r \) (i.e., \( 2r = k \)), pairs are formed within the same residue group.
   - If \( r < k - r \), pairs are formed between players with residues \( r \) and \( k - r \).
5. **Output**: The total count of valid pairs is printed.

This approach efficiently counts the valid pairs by leveraging modular arithmetic and grouping, ensuring optimal performance even for large inputs.