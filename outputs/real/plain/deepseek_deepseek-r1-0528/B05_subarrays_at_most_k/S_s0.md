To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array where the sum of elements in the subarray equals exactly K. The solution leverages the concept of prefix sums and a dictionary to efficiently track and count valid subarrays.

### Approach
1. **Prefix Sum Calculation**: The prefix sum array helps in determining the sum of any subarray in constant time. For any subarray from index `i` to `j`, the sum can be computed as `prefix[j] - prefix[i]`, where `prefix[j]` is the sum of elements from the start to index `j`, and `prefix[i]` is the sum from the start to index `i-1`.

2. **Dictionary for Frequency Tracking**: We use a dictionary to keep track of the frequency of each prefix sum encountered as we iterate through the array. This allows us to efficiently check how many times a particular prefix sum (which, when subtracted from the current prefix sum, gives K) has been seen before.

3. **Sliding Window with Dictionary**: As we iterate through each element in the array:
   - We maintain a running sum (current prefix sum).
   - For each element, we check if `current_sum - K` exists in the dictionary. If it does, it means there are subarrays ending at the current index that sum to K. The count of such subarrays is incremented by the frequency of `current_sum - K`.
   - We then update the dictionary with the current prefix sum.

### Solution Code
```python
import sys
from collections import defaultdict

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    prefix_count = defaultdict(int)
    prefix_count[0] = 1
    current_sum = 0
    total = 0
    
    for num in arr:
        current_sum += num
        total += prefix_count.get(current_sum - K, 0)
        prefix_count[current_sum] += 1
        
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of stops) and `K` (desired ticket count). The subsequent values form the array `arr` representing tickets sold at each stop.

2. **Initialization**: A dictionary `prefix_count` is initialized to keep track of how many times each prefix sum has been encountered. The initial entry `prefix_count[0] = 1` accounts for the prefix sum before the first element (essential for subarrays starting at the first element).

3. **Iterating Through the Array**: For each element in the array:
   - **Current Prefix Sum**: The running sum (`current_sum`) is updated by adding the current element.
   - **Checking Valid Subarrays**: The code checks if `current_sum - K` exists in the dictionary. If it does, it means there are subarrays ending at the current index whose elements sum to K. The count of such subarrays is added to `total`.
   - **Updating Dictionary**: The current prefix sum is then added to the dictionary to be available for future checks.

4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This approach efficiently counts all valid subarrays in O(n) time complexity, leveraging the properties of prefix sums and dictionary lookups, making it suitable for large input sizes as specified in the problem constraints.