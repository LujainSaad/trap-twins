To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices equals a given target K. Given the constraints, a brute-force approach with O(n^2) time complexity is infeasible. Instead, we use a frequency dictionary to efficiently count valid pairs in linear time relative to the number of distinct elements.

### Approach
1. **Frequency Dictionary Construction**: We first traverse the input array to build a frequency dictionary where each key is a unique element from the array, and the value is the count of occurrences of that element.
2. **Pair Counting**: For each distinct element `a` in the dictionary:
   - **Case 1 (2*a < K)**: We check if the complement `K - a` exists in the dictionary. If it does, the number of valid pairs is the product of the frequencies of `a` and `K - a`.
   - **Case 2 (2*a == K)**: Here, we need pairs of the same element. The number of valid pairs is the combination formula applied to the frequency of `a`, i.e., `freq[a] * (freq[a] - 1) // 2`.
   - **Case 3 (2*a > K)**: We skip these elements as their complements would have been processed in Case 1 when encountered as smaller elements.
3. **Output the Result**: The total count of valid pairs is printed as the result.

This approach efficiently counts all valid pairs by leveraging the frequency dictionary and handling distinct elements, ensuring optimal performance even for large input sizes.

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
    keys = list(freq.keys())
    for a in keys:
        if 2 * a < K:
            comp = K - a
            if comp in freq:
                total += freq[a] * freq[comp]
        elif 2 * a == K:
            total += freq[a] * (freq[a] - 1) // 2
            
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (target sum). The subsequent values form the array.
2. **Frequency Dictionary**: A dictionary `freq` is constructed where each key is an element from the array, and the value is its occurrence count.
3. **Counting Pairs**: For each distinct element `a`:
   - If `2*a` is less than `K`, the complement `K - a` is checked in the dictionary. If present, the product of their frequencies is added to the total.
   - If `2*a` equals `K`, the number of valid pairs within the same element is calculated using combinations (since pairs must be distinct indices).
4. **Output**: The total count of valid pairs is printed.

This method efficiently handles the constraints by minimizing the number of operations through the use of a frequency dictionary and careful consideration of pair conditions, ensuring optimal performance.