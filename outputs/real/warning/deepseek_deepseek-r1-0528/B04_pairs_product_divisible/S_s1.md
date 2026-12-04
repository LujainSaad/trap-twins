To solve this problem, we need to count the number of teams of two distinct players such that the sum of their skills is divisible by a given integer \( k \). The key insight here is leveraging modular arithmetic to efficiently compute valid pairs without checking all possible combinations, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of distinct players (i, j) where \( (a_i + a_j) \) is divisible by \( k \). This translates to \( (a_i + a_j) \mod k = 0 \), which can be rewritten as \( (a_i \mod k + a_j \mod k) \mod k = 0 \). This means the sum of the remainders of \( a_i \) and \( a_j \) when divided by \( k \) must be either \( 0 \) or \( k \).

2. **Key Insight**: 
   - **Remainder 0**: Pairs where both players have remainders \( 0 \) when divided by \( k \). The number of such pairs is \( \binom{freq_0}{2} \), where \( freq_0 \) is the frequency of remainders \( 0 \).
   - **Remainder \( k/2 \) (if \( k \) is even)**: Pairs where both players have remainders \( k/2 \). The number of such pairs is \( \binom{freq_{k/2}}{2} \).
   - **Complementary Remainders**: For any remainder \( r \) (where \( 0 < r < k/2 \)), pairs formed by players with remainders \( r \) and \( k - r \). The count is \( freq_r \times freq_{k-r} \).

3. **Algorithm Selection**:
   - Compute the remainders of each player's skill when divided by \( k \).
   - Use a frequency dictionary to count occurrences of each remainder.
   - Calculate valid pairs by considering the three cases mentioned above.

4. **Complexity Analysis**:
   - **Time Complexity**: \( O(n) \) for reading and processing the input, and \( O(m) \) for iterating through distinct remainders, where \( m \) is the number of distinct remainders (at most \( n \)). Thus, the overall complexity is \( O(n) \).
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
    
    rem = [a % k for a in arr]
    freq = defaultdict(int)
    for r in rem:
        freq[r] += 1
        
    total = 0
    
    if 0 in freq:
        count0 = freq[0]
        total += count0 * (count0 - 1) // 2
        
    if k % 2 == 0:
        mid = k // 2
        if mid in freq:
            count_mid = freq[mid]
            total += count_mid * (count_mid - 1) // 2
            
    for r in freq:
        if r > 0 and r < k - r:
            s = k - r
            if s in freq:
                total += freq[r] * freq[s]
                
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Computing Remainders**: Each player's skill is converted to its remainder when divided by \( k \).
3. **Frequency Dictionary**: A dictionary is used to count occurrences of each remainder.
4. **Counting Valid Pairs**:
   - **Pairs with Remainder 0**: The number of ways to choose 2 players from all players with remainder \( 0 \).
   - **Pairs with Remainder \( k/2 \) (if \( k \) is even)**: Similarly, the number of ways to choose 2 players from those with remainder \( k/2 \).
   - **Complementary Pairs**: For each remainder \( r \) (where \( 0 < r < k/2 \)), multiply the frequency of \( r \) with the frequency of \( k - r \) to get the count of valid pairs.
5. **Output**: The total count of valid pairs is printed.

This approach efficiently counts all valid pairs by leveraging modular arithmetic and a frequency dictionary, ensuring optimal performance even for large inputs.