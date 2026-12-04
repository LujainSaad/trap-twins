
To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array where the sum of elements in the subarray equals exactly K. The solution leverages the concept of prefix sums and a hash map to efficiently compute the result in linear time.

### Approach
1. **Prefix Sum Array**: Compute a prefix sum array where each element at index `i` represents the sum of elements from the start of the array up to, but not including, the current element. This helps in quickly calculating the sum of any subarray.
2. **Hash Map for Frequency Tracking**: Use a hash map to keep track of the frequency of each prefix sum encountered during the traversal. This allows us to efficiently check how many times a specific prefix sum (which helps in forming the desired subarray sum K) has been seen before.
3. **Sliding Window with Hash Map**: For each element in the prefix sum array, compute the required value (prefix[j] - K) that, if present in the hash map, indicates the existence of subarrays ending at the current index with sum K. The count of such subarrays is incremented by the frequency of this required value in the hash map.
4. **Update Hash Map**: After processing each element, update the hash map with the current prefix sum to include it in future checks.

This approach efficiently counts all valid subarrays in O(n) time complexity, where n is the number of elements in the array, by leveraging the properties of prefix sums and hash map lookups.

### Solution Code
```python
import sys
from collections import defaultdict

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + a[i]
    
    freq = defaultdict(int)
    freq[0] = 1
    count = 0
    for j in range(1, n + 1):
        need = prefix[j] - K
        count += freq.get(need, 0)
        freq[prefix[j]] += 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of stops (n) and the target sum (K). The subsequent values form the array representing tickets sold at each stop.
2. **Prefix Sum Calculation**: The prefix sum array is constructed such that `prefix[i]` holds the sum of the first `i-1` elements of the original array. This allows the sum of any subarray from index `i` to `j` to be computed as `prefix[j+1] - prefix[i]`.
3. **Frequency Tracking**: A hash map (`freq`) is initialized to keep track of how many times each prefix sum has been encountered. The initial entry `freq[0] = 1` accounts for the empty subarray at the start.
4. **Counting Valid Subarrays**: For each position `j` in the prefix array, the value `need = prefix[j] - K` is computed. If `need` exists in the hash map, it means there are subarrays ending at `j` that sum to K. The count is incremented by the frequency of `need` in the hash map.
5. **Updating Frequency**: After processing each position, the current prefix sum is added to the hash map to be used in future checks.
6. **Output Result**: The total count of valid subarrays is printed after processing all elements.

This approach efficiently counts all contiguous subarrays that sum to K by leveraging prefix sums and hash map lookups, ensuring optimal performance even for large input sizes.