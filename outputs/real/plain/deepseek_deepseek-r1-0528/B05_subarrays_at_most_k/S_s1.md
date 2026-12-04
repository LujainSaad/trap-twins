To solve this problem, we need to count the number of non-empty contiguous subarrays in an array where the sum of elements equals a given integer \( K \). The solution leverages the concept of prefix sums and a hash map to efficiently track and count valid subarrays.

### Approach
1. **Prefix Sum Calculation**: The prefix sum array helps in efficiently calculating the sum of any subarray. For any subarray from index \( i \) to \( j \), the sum can be computed as \( prefix[j] - prefix[i-1] \).
2. **Hash Map for Frequency Tracking**: We use a hash map to store the frequency of each prefix sum encountered during the traversal. This allows us to quickly check how many times a specific prefix sum (which would enable the current subarray sum to be \( K \)) has been seen before.
3. **Sliding Window with Hash Map**: As we iterate through the array, we maintain a running sum (current prefix sum). For each element, we check if \( current\_sum - K \) exists in the hash map. If it does, it means there are subarrays ending at the current index that sum to \( K \). We then update the count accordingly.
4. **Initialization**: We initialize the hash map with \( 0:1 \) to account for the prefix sum before the first element, which is zero. This handles cases where a subarray starts from the beginning of the array.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    prefix_freq = {0: 1}
    current_sum = 0
    count = 0
    
    for num in a:
        current_sum += num
        count += prefix_freq.get(current_sum - K, 0)
        prefix_freq[current_sum] = prefix_freq.get(current_sum, 0) + 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the number of stops \( n \), the target number of tickets \( K \), and the list of tickets sold at each stop.
2. **Initialization**: A dictionary `prefix_freq` is initialized to keep track of the frequency of each prefix sum encountered. The initial entry `{0: 1}` accounts for the prefix sum before any elements are processed.
3. **Traversal and Counting**: For each element in the array:
   - **Update Current Sum**: The running sum (current prefix sum) is updated by adding the current element.
   - **Check Valid Subarrays**: The count of valid subarrays ending at the current index is incremented by the frequency of \( current\_sum - K \) in the dictionary. This step checks how many times a prefix sum that allows the subarray sum to be \( K \) has been seen.
   - **Update Frequency**: The frequency of the current prefix sum is updated in the dictionary.
4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This approach efficiently counts the valid subarrays in \( O(n) \) time complexity with \( O(n) \) space complexity, leveraging prefix sums and hash map lookups for optimal performance.