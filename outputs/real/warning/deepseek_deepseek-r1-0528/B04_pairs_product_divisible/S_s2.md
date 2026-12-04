To solve this problem, we need to count the number of teams of two different players such that the sum of their skills is divisible by a given integer \( k \). The solution involves efficiently checking pairs of players whose combined skill modulo \( k \) equals zero.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of players (i, j) where \( i < j \) and \( (a_i + a_j) \% k == 0 \). This can be rephrased as \( (a_i \% k + a_j \% k) \% k == 0 \), which simplifies to either:
   - Both residues are zero: \( (0 + 0) \% k = 0 \).
   - The sum of residues equals \( k \): \( (r + (k - r)) \% k = 0 \).

2. **Key Insight**: 
   - **Residue 0**: Players with skill \( a_i \% k == 0 \) can form valid pairs among themselves. The number of such pairs is \( \binom{\text{count}_0}{2} \).
   - **Residues \( r \) and \( k - r \)**: For residues \( r \) (where \( r \neq 0 \)), players with residue \( r \) can pair with players having residue \( k - r \). The number of valid pairs is \( \text{count}_r \times \text{count}_{k-r} \).
   - **Special Case \( r = k/2 \)**: If \( k \) is even, players with residue \( k/2 \) can form pairs among themselves. The number of such pairs is \( \binom{\text{count}_{k/2}}{2} \).

3. **Algorithm Selection**:
   - **Frequency Dictionary**: Use a dictionary to count occurrences of each residue modulo \( k \).
   - **Handle Residue 0**: Compute pairs among players with residue 0.
   - **Iterate Over Residues**: For each residue \( r \):
     - If \( 2r = k \), compute pairs among players with residue \( r \).
     - If \( r < k - r \), compute pairs between players with residues \( r \) and \( k - r \).

4. **Complexity Analysis**:
   - **Time Complexity**: \( O(n) \) for reading input and building the frequency dictionary, and \( O(m) \) for iterating over distinct residues, where \( m \) is the number of distinct residues (up to \( n \)). Overall, \( O(n) \).
   - **Space Complexity**: \( O(n) \) for storing the frequency dictionary.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    k = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    freq = {}
    for num in arr:
        r = num % k
        freq[r] = freq.get(r, 0) + 1
        
    total = 0
    if 0 in freq:
        count0 = freq[0]
        total += count0 * (count0 - 1) // 2
        
    for r, cnt in freq.items():
        if r == 0:
            continue
        if 2 * r == k:
            total += cnt * (cnt - 1) // 2
        elif r < k - r:
            if k - r in freq:
                total += cnt * freq[k - r]
                
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read and parsed into the number of players \( n \), the divisor \( k \), and the list of player skills.
2. **Frequency Dictionary**: A dictionary `freq` is built where keys are residues \( a_i \% k \) and values are counts of players with each residue.
3. **Residue 0 Handling**: Players with residue 0 can only pair with each other. The number of such pairs is calculated using combinations \( \binom{\text{count}_0}{2} \).
4. **Iterating Over Residues**: For each residue \( r \):
   - **Special Case \( 2r = k \)**: Players with residue \( r \) pair among themselves, counted using \( \binom{\text{count}_r}{2} \).
   - **General Case \( r < k - r \)**: Players with residue \( r \) pair with players having residue \( k - r \). The product of their counts gives the number of valid pairs.
5. **Output**: The total count of valid pairs is printed.

This approach efficiently counts valid pairs by leveraging residue properties and combinatorial mathematics, ensuring optimal performance even for large inputs.