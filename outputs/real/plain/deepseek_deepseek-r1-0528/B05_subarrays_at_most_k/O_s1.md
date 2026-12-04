To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array of non-negative integers where the sum of the subarray elements equals a specified value K. The solution efficiently computes this using a prefix sum approach combined with a hash map to keep track of the frequency of prefix sums encountered during traversal.

### Approach
1. **Prefix Sum Calculation**: We compute the prefix sum of the array as we iterate through each element. The prefix sum at any index `i` is the sum of all elements from the start of the array up to and including the element at index `i`.
2. **Hash Map for Frequency Tracking**: We use a hash map (dictionary) to store the frequency of each prefix sum encountered during the traversal. This helps in efficiently determining how many times a particular prefix sum has been seen before.
3. **Target Calculation**: For each current prefix sum, we calculate the target value which is `current_prefix_sum - K`. The number of times this target value has been seen in previous prefix sums gives the number of subarrays ending at the current index that sum to K.
4. **Update and Count**: We update the count of valid subarrays by adding the frequency of the target value from the hash map. Then, we update the hash map with the current prefix sum to include it in future checks.

This approach efficiently counts all valid subarrays in O(n) time complexity, where n is the number of elements in the array, by leveraging the properties of prefix sums and hash map lookups.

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
    
    prefix_sum = 0
    freq = defaultdict(int)
    freq[0] = 1
    count = 0
    
    for num in arr:
        prefix_sum += num
        target = prefix_sum - K
        count += freq[target]
        freq[prefix_sum] += 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (target sum). The subsequent values form the array.
2. **Initialization**: We initialize `prefix_sum` to accumulate the sum of elements as we traverse the array. The `freq` dictionary starts with a single entry `{0: 1}` to account for the prefix sum of zero before any elements are processed.
3. **Traversal and Calculation**: For each element in the array:
   - **Update Prefix Sum**: The current element is added to `prefix_sum`.
   - **Target Calculation**: The target value `prefix_sum - K` is computed. This target represents a prefix sum that, if found in previous indices, indicates the existence of subarrays ending at the current index that sum to K.
   - **Count Valid Subarrays**: The count of such subarrays is incremented by the frequency of the target value in the `freq` dictionary.
   - **Update Frequency**: The current prefix sum is added to the `freq` dictionary to be used in future checks.
4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This method efficiently leverages prefix sums and hash map lookups to solve the problem in linear time, making it optimal for large input sizes.