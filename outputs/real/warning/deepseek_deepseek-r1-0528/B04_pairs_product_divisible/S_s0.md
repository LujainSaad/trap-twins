To solve this problem, we need to count the number of teams of two different players such that the sum of their skills is divisible by a given integer \( k \). The solution involves leveraging modular arithmetic to efficiently compute the valid pairs without checking all possible combinations, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of distinct players where the sum of their skills is divisible by \( k \). This translates to finding pairs \((i, j)\) such that \((a_i + a_j) \mod k = 0\). Using modular arithmetic, this condition can be rewritten as \((a_i \mod k + a_j \mod k) \mod k = 0\), which simplifies to \(a_i \mod k + a_j \mod k\) being either \(0\) or \(k\).

2. **Key Insight**: 
   - **Case 1**: If the remainder of a player's skill when divided by \(k\) is \(0\), then the other player in the pair must also have a remainder of \(0\). The number of valid pairs in this case is the combination \(C(freq_0, 2)\), where \(freq_0\) is the frequency of players with remainder \(0\).
   - **Case 2**: If \(k\) is even, players with a remainder of \(k/2\) can form pairs among themselves. The number of valid pairs here is \(C(freq_{mid}, 2)\), where \(freq_{mid}\) is the frequency of players with remainder \(k/2\).
   - **Case 3**: For other remainders \(r\) (where \(r \neq 0\) and \(r \neq k/2\) if \(k\) is even), a player with remainder \(r\) must pair with a player having remainder \(k - r\). The number of valid pairs is \(freq_r \times freq_{k-r}\).

3. **Efficiency**: The approach efficiently counts pairs by:
   - Using a frequency dictionary to count occurrences of each remainder modulo \(k\).
   - Handling the three cases separately to avoid redundant checks and ensure each pair is counted exactly once.
   - Iterating only over distinct remainders, making the solution feasible for large \(n\) (up to \(2 \times 10^5\)).

### Solution Code
```python
n, k = map(int, input().split())
arr = list(map(int, input().split()))

freq = {}
for num in arr:
    r = num % k
    freq[r] = freq.get(r, 0) + 1

total = 0
if 0 in freq:
    total += freq[0] * (freq[0] - 1) // 2

if k % 2 == 0:
    mid = k // 2
    if mid in freq:
        total += freq[mid] * (freq[mid] - 1) // 2

for r in freq:
    if r == 0:
        continue
    if k % 2 == 0 and r == k // 2:
        continue
    if r < k - r:
        s = k - r
        total += freq[r] * freq.get(s, 0)

print(total)
```

### Explanation
1. **Reading Input**: The first line reads the number of players \(n\) and the integer \(k\). The second line reads the list of player skills.
2. **Frequency Dictionary**: We compute the remainder of each player's skill when divided by \(k\) and store the frequency of each remainder in a dictionary.
3. **Case 1 (Remainder 0)**: Players with remainder \(0\) can only pair with each other. The number of such pairs is \(C(freq_0, 2)\).
4. **Case 2 (Mid Remainder for Even \(k\))**: If \(k\) is even, players with remainder \(k/2\) can pair among themselves. The number of pairs is \(C(freq_{mid}, 2)\).
5. **Case 3 (Other Remainders)**: For each remainder \(r\) (excluding \(0\) and \(k/2\) if applicable), we check if \(r < k - r\). If true, players with remainder \(r\) must pair with players having remainder \(k - r\). The number of valid pairs is \(freq_r \times freq_{k-r}\).
6. **Output**: The total count of valid teams is printed.

This approach efficiently counts the valid pairs by leveraging modular arithmetic and handling each case separately, ensuring optimal performance even for large inputs.