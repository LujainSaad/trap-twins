The problem is a classic "Count Pairs with Given Sum" problem, which is a variation of the well-known "Two Sum" problem. The key difference is that instead of finding one pair of indices that sum to a target (as in Two Sum), we need to count all such pairs efficiently.

### Approach
1. **Problem Analysis**: Given an array of integers and a target sum K, count all pairs of indices (i, j) where i < j and the sum of elements at these indices equals K. The constraints require an efficient solution due to the large input size (up to 200,000 elements).

2. **Intuition**: For each element `x` in the array, the complement `y = K - x` must exist to form a valid pair. Using a frequency dictionary allows O(1) average-time lookups for complements.

3. **Algorithm Selection**:
   - **Frequency Dictionary**: Count occurrences of each number in the array.
   - **Pair Counting**: Iterate through distinct numbers. For each number `x`:
     - If `x < y` (where `y = K - x`), add `freq[x] * freq[y]` to the total (each `x` pairs with each `y`).
     - If `x == y`, add combinations of two elements from `freq[x]` (i.e., `freq[x] * (freq[x] - 1) // 2`).
   - **Avoiding Duplicates**: By only considering pairs where `x <= y`, each pair is counted exactly once.

4. **Complexity Analysis**:
   - **Time Complexity**: O(n) for building the frequency dictionary and O(n) for iterating distinct elements, leading to overall O(n) time.
   - **Space Complexity**: O(n) for storing the frequency dictionary.

### Solution Code
```python
import sys
from collections import defaultdict

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    freq = defaultdict(int)
    for num in arr:
        freq[num] += 1
        
    total = 0
    for x in freq:
        y = K - x
        if y in freq:
            if x < y:
                total += freq[x] * freq[y]
            elif x == y:
                total += freq[x] * (freq[x] - 1) // 2
                
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency. The first two values are `n` (number of elements) and `K` (target sum). The subsequent values form the array.
2. **Frequency Dictionary**: A dictionary `freq` counts occurrences of each number in the array, enabling O(1) average-time lookups.
3. **Counting Pairs**: For each distinct number `x`:
   - Compute the complement `y = K - x`.
   - If `y` exists:
     - **Case 1 (x < y)**: Add the product of their frequencies (each `x` pairs with each `y`).
     - **Case 2 (x == y)**: Add combinations of two elements from `freq[x]` (i.e., pairs formed within duplicates of `x`).
4. **Output**: The total count of valid pairs is printed.

This approach efficiently counts all valid pairs by leveraging mathematical combinations and dictionary lookups, ensuring optimal performance for large inputs.