To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices is divisible by a given integer k. The solution involves leveraging modular arithmetic to efficiently compute the required pairs without checking all possible pairs explicitly, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs (i, j) where i < j and (a_i + a_j) is divisible by k. Using modular arithmetic, we recognize that (a_i + a_j) mod k = 0 if and only if (a_i mod k + a_j mod k) mod k = 0. This translates to two scenarios:
   - **Case 1**: Both residues are 0 (i.e., a_i mod k = 0 and a_j mod k = 0).
   - **Case 2**: The sum of residues equals k (i.e., a_i mod k + a_j mod k = k).

2. **Intuition**: For residues, we can:
   - Count pairs where both residues are 0 using combinations (i.e., C(n, 2) for n elements with residue 0).
   - For residues r and s such that r + s = k, count the product of their frequencies. Special care is taken when r equals s (i.e., when k is even and r = k/2), where we count combinations within the same residue.

3. **Algorithm Selection**:
   - **Frequency Dictionary**: Compute the frequency of each residue when elements are divided by k.
   - **Residue Handling**:
     - Handle residue 0 separately by counting pairs among elements with residue 0.
     - For other residues, iterate through distinct residues. For each residue r, if r < k - r, multiply the frequency of r with the frequency of (k - r). If r equals k - r, compute combinations within the same residue.

4. **Complexity Analysis**:
   - **Time Complexity**: O(n) for reading input and computing residues, and O(n) for iterating through distinct residues (since there are at most n distinct residues). Overall, O(n).
   - **Space Complexity**: O(n) for storing the frequency dictionary.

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
        total += freq[0] * (freq[0] - 1) // 2
        
    for r in freq:
        if r == 0:
            continue
        s = k - r
        if r < s:
            if s in freq:
                total += freq[r] * freq[s]
        elif r == s:
            total += freq[r] * (freq[r] - 1) // 2
            
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Frequency Calculation**: For each number in the input array, its residue modulo k is computed and stored in a frequency dictionary.
3. **Handling Residue 0**: The number of valid pairs among elements with residue 0 is calculated using combinations (n choose 2).
4. **Handling Other Residues**: For each residue r:
   - If r < k - r, the product of frequencies of r and (k - r) is added to the total.
   - If r equals k - r (which happens when k is even and r = k/2), combinations within the same residue are added to the total.
5. **Output**: The total count of valid pairs is printed.

This approach efficiently counts the required pairs by leveraging modular arithmetic and frequency counts, ensuring optimal performance even for large inputs.