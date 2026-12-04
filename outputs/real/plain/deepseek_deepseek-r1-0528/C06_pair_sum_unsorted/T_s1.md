To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices equals a given target K. The solution involves efficiently counting these pairs without resorting to a brute-force approach, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of elements in an array that sum to a target value K. The constraints specify that the array can be very large (up to 200,000 elements), so an O(n^2) solution is infeasible. Instead, we use a frequency dictionary to count occurrences of each number in the array, allowing us to efficiently compute the number of valid pairs.
2. **Intuition**: For each distinct number `x` in the array, we compute the complement `y = K - x`. If `y` exists in the array:
   - If `x` is less than `y`, the number of valid pairs is the product of their frequencies.
   - If `x` equals `y`, the number of valid pairs is the combination of choosing 2 elements from `freq[x]` elements, i.e., `freq[x] * (freq[x] - 1) // 2`.
3. **Algorithm Selection**: We use a dictionary to store the frequency of each number in the array. We then iterate over each distinct number in the dictionary, compute its complement, and use the conditions above to count valid pairs. This approach ensures we count each pair exactly once without duplication.
4. **Complexity Analysis**: 
   - **Time Complexity**: O(n) for building the frequency dictionary and O(n) for iterating over distinct elements. Each dictionary lookup is O(1) on average, leading to an overall O(n) time complexity.
   - **Space Complexity**: O(n) for storing the frequency dictionary, where n is the number of distinct elements in the array.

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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (target sum). The subsequent values form the array.
2. **Frequency Dictionary**: A dictionary `freq` is used to count occurrences of each number in the array. This allows O(1) average time complexity for lookups.
3. **Counting Pairs**: For each distinct number `x` in the dictionary:
   - The complement `y = K - x` is computed.
   - If `y` exists in the dictionary:
     - If `x < y`, the number of valid pairs is the product of their frequencies.
     - If `x == y`, the number of valid pairs is the combination of choosing 2 elements from `freq[x]` elements.
4. **Output Result**: The total count of valid pairs is printed.

This approach efficiently counts the pairs by leveraging dictionary lookups and mathematical combinations, ensuring optimal performance even for large input sizes.