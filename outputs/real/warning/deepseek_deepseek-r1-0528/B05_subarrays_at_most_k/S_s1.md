To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array where the sum of the elements in the subarray equals exactly K. The solution leverages the properties of prefix sums and a frequency dictionary to efficiently compute the result.

### Approach
1. **Problem Analysis**: The problem requires counting all contiguous subarrays (runs of consecutive stops) where the sum of tickets sold is exactly K. Given the constraints (n up to 200,000 and K up to 10^9), a brute-force approach checking all possible subarrays would be infeasible due to O(n^2) complexity.
2. **Intuition**: The key insight is recognizing that the sum of any subarray from index i to j can be expressed as the difference between two prefix sums: P[j] - P[i-1] = K, where P is the prefix sum array. This transforms the problem into finding pairs of indices (i, j) such that P[j] - P[i] = K.
3. **Algorithm Selection**: We use a frequency dictionary to keep track of how many times each prefix sum has been encountered. As we iterate through the array, for each current prefix sum P[j], we check how many times the value P[j] - K has been seen before. This count gives the number of valid subarrays ending at the current index.
4. **Complexity Analysis**: The algorithm runs in O(n) time, where n is the number of stops. Each insertion and lookup in the dictionary is O(1) on average, making the overall complexity linear. The space complexity is O(n) due to the storage required for the frequency dictionary.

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
    a = list(map(int, data[2:2+n]))
    
    freq = defaultdict(int)
    freq[0] = 1
    current_sum = 0
    count = 0
    
    for num in a:
        current_sum += num
        target = current_sum - K
        count += freq[target]
        freq[current_sum] += 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are n (number of stops) and K (target sum). The subsequent values represent the tickets sold at each stop.
2. **Initialization**: A frequency dictionary `freq` is initialized to keep track of prefix sums encountered. The initial prefix sum 0 is set to 1 to account for subarrays starting at the first element.
3. **Iterating Through the Array**: For each element in the array:
   - **Update Current Sum**: The current prefix sum is updated by adding the current element's value.
   - **Check for Valid Subarrays**: The target value (current_sum - K) is checked in the frequency dictionary. The count of valid subarrays ending at the current index is incremented by the frequency of this target.
   - **Update Frequency Dictionary**: The current prefix sum is added to the frequency dictionary to be available for future checks.
4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This approach efficiently counts all valid subarrays by leveraging prefix sums and a frequency dictionary, ensuring optimal performance even for large input sizes.