
To solve this problem, we need to count the number of teams of two different players such that the sum of their skills is divisible by a given integer \( k \). The solution involves leveraging modular arithmetic to efficiently compute the required pairs without checking all possible pairs explicitly, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of players (i, j) where \( i < j \) and \( (a_i + a_j) \% k == 0 \). This translates to \( (a_i \% k + a_j \% k) \% k == 0 \), meaning the sum of their residues modulo \( k \) must be either 0 or \( k \).

2. **Key Insight**: 
   - **Residue 0**: Players with skill \( a_i \% k == 0 \) can form valid pairs among themselves. The number of such pairs is \( \binom{n_0}{2} \), where \( n_0 \) is the count of such players.
   - **Residue \( k/2 \) (if \( k \) is even)**: Similarly, players with residue \( k/2 \) can form valid pairs among themselves. The count is \( \binom{n_{mid}}{2} \), where \( n_{mid} \) is the count of such players.
   - **Complementary Residues**: For residues \( r \) and \( s \) where \( s = k - r \) (and \( r < s \)), each player with residue \( r \) can pair with each player with residue \( s \). The total pairs are \( n_r \times n_s \).

3. **Algorithm Selection**:
   - **Frequency Dictionary**: Use a dictionary to count occurrences of each residue modulo \( k \).
   - **Handle Special Cases**: Count pairs for residue 0 and, if \( k \) is even, for residue \( k/2 \).
   - **Iterate Over Residues**: For each residue \( r \) (where \( 0 < r < k/2 \)), count pairs with its complementary residue \( k - r \).

4. **Complexity Analysis**: 
   - **Time Complexity**: \( O(n) \) for reading the input and processing residues, and \( O(m) \) for iterating over residues (where \( m \) is the number of distinct residues, \( m \leq n \)). Thus, overall \( O(n) \).
   - **Space Complexity**: \( O(n) \) for storing the frequency dictionary.

### Solution Code
```python
import sys
from collections import defaultdict

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    
    n = int(data[0])
    k = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    freq = defaultdict(int)
    for a in arr:
        r = a % k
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
        if r < k - r:
            s = k - r
            if s in freq:
                total += freq[r] * freq[s]
                
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Frequency Dictionary**: A dictionary `freq` is used to count how many times each residue (modulo \( k \)) appears in the list of player skills.
3. **Residue 0 Handling**: Players with a residue of 0 can only pair among themselves. The number of such pairs is calculated using the combination formula \( \binom{n_0}{2} \).
4. **Mid Residue Handling (if \( k \) is even)**: Similarly, players with residue \( k/2 \) (if \( k \) is even) can pair among themselves, counted using \( \binom{n_{mid}}{2} \).
5. **Complementary Residues**: For each residue \( r \) (where \( 0 < r < k/2 \)), the complementary residue is \( k - r \). The total valid pairs are the product of the counts of residues \( r \) and \( k - r \).
6. **Output**: The total count of valid teams is printed.

This approach efficiently counts the required pairs by leveraging modular arithmetic and combinatorial mathematics, ensuring optimal performance even for large inputs.