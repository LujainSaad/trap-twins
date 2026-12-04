To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array where the sum of elements equals exactly K. The solution leverages the concept of prefix sums and a dictionary to efficiently track and count valid subarrays.

### Approach
1. **Prefix Sum Calculation**: We compute the prefix sums of the array as we iterate through each element. The prefix sum at any index `i` represents the sum of elements from the start of the array up to and including the element at index `i`.

2. **Dictionary for Frequency Tracking**: We use a dictionary to keep track of the frequency of each prefix sum encountered during the iteration. This helps in efficiently determining how many times a particular prefix sum has been seen before.

3. **Subarray Sum Check**: For each current prefix sum, we check if there exists a previous prefix sum such that the difference between the current prefix sum and the previous prefix sum equals K. This difference corresponds to the sum of the subarray starting right after the previous prefix sum's index up to the current index.

4. **Edge Handling**: The initial prefix sum (0) is preloaded into the dictionary to handle subarrays that start from the beginning of the array. This ensures that subarrays starting at index 0 are correctly counted when their sum equals K.

### Solution Code
```python
import sys
from collections import defaultdict

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    prefix_sum = 0
    count = 0
    freq = defaultdict(int)
    freq[0] = 1
    
    for num in a:
        prefix_sum += num
        need = prefix_sum - K
        if need in freq:
            count += freq[need]
        freq[prefix_sum] += 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first line contains `n` (number of stops) and `K` (the target sum of tickets). The second line contains the list of tickets sold at each stop.

2. **Initialization**: We initialize `prefix_sum` to accumulate the sum of elements as we traverse the array. `count` is initialized to zero to keep track of valid subarrays. A `defaultdict` is used to store the frequency of each prefix sum encountered, starting with `freq[0] = 1` to account for the initial state before any elements are processed.

3. **Iterating Through Elements**: For each element in the array:
   - **Update Prefix Sum**: The current element is added to `prefix_sum`.
   - **Check for Valid Subarray**: We compute `need = prefix_sum - K`. If `need` exists in the dictionary, it means there are previous prefix sums which, when subtracted from the current prefix sum, yield K. The count of such subarrays is incremented by the frequency of `need`.
   - **Update Frequency**: The current `prefix_sum` is added to the dictionary (or its count is incremented if it already exists).

4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This approach efficiently counts all valid subarrays in O(n) time complexity, which is optimal for the given constraints. The space complexity is O(n) due to the dictionary storing prefix sums.