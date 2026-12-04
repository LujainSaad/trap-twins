To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices is divisible by a given integer k. The solution involves leveraging modular arithmetic to efficiently compute the required pairs without checking all possible pairs explicitly.

### Approach
1. **Problem Analysis**: The problem requires counting pairs (i, j) where i < j and (a_i + a_j) is divisible by k. Using modular arithmetic, we recognize that (a_i + a_j) mod k = 0 implies (a_i mod k + a_j mod k) mod k = 0. This transforms the problem into finding pairs of remainders that sum to k or 0 (mod k).

2. **Key Insight**: For each element in the array, compute its remainder when divided by k. The remainders will range from 0 to k-1. The solution involves:
   - **Remainder 0**: Elements with remainder 0 can form valid pairs among themselves.
   - **Remainder k/2 (if k is even)**: Similarly, elements with remainder k/2 can form valid pairs among themselves.
   - **Complementary Remainders**: For remainders r and s such that r + s = k, each element with remainder r can pair with each element with remainder s.

3. **Algorithm Selection**:
   - **Frequency Dictionary**: Use a dictionary to count occurrences of each remainder.
   - **Handle Special Cases**: 
     - Count pairs among elements with remainder 0.
     - If k is even, count pairs among elements with remainder k/2.
   - **Count Complementary Pairs**: For each remainder r (where 0 < r < k/2), count pairs between elements with remainder r and elements with remainder k - r.

4. **Complexity Analysis**: 
   - **Time Complexity**: O(n) for processing the array and O(m) for processing distinct remainders, where m is the number of distinct remainders (m ≤ n). Overall, O(n).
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
1. **Reading Input**: The input is read and parsed into the number of elements (n), the divisor (k), and the list of integers (arr).
2. **Frequency Dictionary**: A dictionary (`freq`) is built to count occurrences of each remainder when elements of `arr` are divided by `k`.
3. **Special Cases Handling**:
   - **Remainder 0**: The number of valid pairs among elements with remainder 0 is calculated using combinations (n choose 2).
   - **Remainder k/2 (if k is even)**: Similarly, pairs among elements with remainder k/2 are counted.
4. **Complementary Pairs**: For each remainder `r` (where `0 < r < k/2`), the number of valid pairs is the product of counts of remainders `r` and `k - r`.
5. **Output**: The total count of valid pairs is printed.

This approach efficiently counts the required pairs by leveraging modular arithmetic and combinatorial mathematics, avoiding the O(n^2) complexity of checking all possible pairs.