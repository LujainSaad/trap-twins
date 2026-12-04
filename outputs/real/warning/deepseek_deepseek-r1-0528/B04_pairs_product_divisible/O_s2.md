
To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices is divisible by a given integer k. The solution involves leveraging modular arithmetic to efficiently compute the required pairs without checking all possible pairs explicitly, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs (i, j) where i < j and (a_i + a_j) is divisible by k. Using modular arithmetic, we recognize that (a_i + a_j) % k = 0 if and only if (a_i % k + a_j % k) % k = 0. This translates to two cases:
   - Both remainders are 0.
   - The sum of the remainders equals k (i.e., one remainder is r and the other is k - r).

2. **Key Insight**: 
   - **Case 1**: Elements with remainder 0 can form valid pairs among themselves. The number of such pairs is given by the combination formula C(count_0, 2) = count_0 * (count_0 - 1) // 2.
   - **Case 2**: If k is even, elements with remainder k/2 can form valid pairs among themselves. The number of such pairs is C(count_{k/2}, 2) = count_{k/2} * (count_{k/2} - 1) // 2.
   - **Case 3**: For remainders r where 0 < r < k/2, elements with remainder r can form valid pairs with elements having remainder k - r. The number of such pairs is count_r * count_{k - r}.

3. **Algorithm Selection**:
   - **Frequency Dictionary**: We first compute the frequency of each remainder when the elements are divided by k.
   - **Case Handling**: We handle the three cases mentioned above in sequence, accumulating the total count of valid pairs.

4. **Complexity Analysis**:
   - **Time Complexity**: O(n), where n is the number of elements. We process each element once to compute remainders and then iterate over the distinct remainders, which is O(n) in the worst case.
   - **Space Complexity**: O(n) for storing the frequency dictionary.

### Solution Code
```python
import sys
from collections import defaultdict

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    k = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    freq = defaultdict(int)
    for num in arr:
        r = num % k
        freq[r] += 1
        
    total = 0
    if 0 in freq:
        total += freq[0] * (freq[0] - 1) // 2
        
    if k % 2 == 0:
        half = k // 2
        if half in freq:
            total += freq[half] * (freq[half] - 1) // 2
            
    for r in freq:
        if r > 0 and 2 * r < k:
            complement = k - r
            total += freq[r] * freq.get(complement, 0)
            
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Frequency Calculation**: We compute the remainder of each element when divided by k and store the frequency of each remainder in a dictionary.
3. **Case Handling**:
   - **Remainder 0**: Elements with remainder 0 can pair with each other. The number of such pairs is calculated using the combination formula.
   - **Even k**: If k is even, elements with remainder k/2 can pair with each other. The number of such pairs is similarly calculated.
   - **Complementary Remainders**: For each remainder r (0 < r < k/2), we count pairs where one element has remainder r and the other has remainder k - r. The product of their frequencies gives the count of valid pairs.
4. **Output**: The total count of valid pairs is printed.

This approach efficiently counts the valid pairs by leveraging modular arithmetic and frequency counts, ensuring optimal performance even for large inputs.