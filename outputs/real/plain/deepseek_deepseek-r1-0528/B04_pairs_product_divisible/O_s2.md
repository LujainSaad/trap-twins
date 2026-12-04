To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices is divisible by a given integer k. The solution involves efficiently processing the elements to avoid a brute-force approach, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs (i, j) where i < j and (a_i + a_j) is divisible by k. The key insight is that (a_i + a_j) % k = 0 if and only if (a_i % k + a_j % k) % k = 0. This translates to two cases:
   - **Case 1**: Both remainders are 0. Here, any two elements with remainder 0 will form a valid pair.
   - **Case 2**: The sum of the remainders equals k. Specifically, for a remainder r, the complementary remainder is k - r. Pairs formed by elements with remainders r and k - r (where r ≠ k - r) are valid. If r equals k - r (i.e., 2r = k), then any two elements with remainder r form a valid pair.

2. **Algorithm Selection**:
   - **Frequency Dictionary**: We first compute the remainders of all elements when divided by k and store their frequencies in a dictionary.
   - **Handling Remainder 0**: Count the number of valid pairs among elements with remainder 0 using combinations (i.e., `count * (count - 1) // 2`).
   - **Handling Other Remainders**: For each remainder r (where r > 0 and r ≤ k//2):
     - If `2 * r == k`, count pairs within the same remainder group.
     - Otherwise, count pairs between elements with remainders r and k - r by multiplying their frequencies.

3. **Complexity Analysis**:
   - **Time Complexity**: O(n), where n is the number of elements. We process each element once to compute remainders and frequencies, and then iterate over the distinct remainders (up to n).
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
        if r <= k // 2:
            if 2 * r == k:
                total += freq[r] * (freq[r] - 1) // 2
            else:
                s = k - r
                if s in freq:
                    total += freq[r] * freq[s]
                    
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Frequency Dictionary**: We compute the remainder of each element when divided by k and maintain a frequency count of each remainder.
3. **Handling Zero Remainder**: Elements with a remainder of 0 can form valid pairs among themselves. The number of such pairs is calculated using the combination formula `n choose 2`.
4. **Processing Other Remainders**: For each non-zero remainder `r` (up to `k//2` to avoid double-counting):
   - **Midpoint Handling**: If `2 * r` equals `k`, elements with remainder `r` can form valid pairs among themselves.
   - **Complementary Remainder**: Otherwise, elements with remainder `r` can pair with elements having the complementary remainder `k - r`. The total pairs are the product of their frequencies.
5. **Output Result**: The total count of valid pairs is printed.

This approach efficiently counts the valid pairs by leveraging modular arithmetic and a frequency dictionary, ensuring optimal performance even for large inputs.