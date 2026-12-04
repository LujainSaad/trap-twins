To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array of non-negative integers where the sum of the subarray elements equals a specified value K. The solution leverages the prefix sum technique combined with a dictionary for efficient computation.

### Approach
1. **Prefix Sum Calculation**: We compute the prefix sum as we iterate through the array. The prefix sum at any index `i` is the sum of all elements from the start of the array up to and including the element at index `i`.
2. **Dictionary for Frequency Tracking**: We maintain a dictionary to keep track of how many times each prefix sum has been encountered during the iteration. This helps in efficiently determining the number of valid subarrays ending at the current position.
3. **Subarray Sum Check**: For each element in the array, after updating the current prefix sum, we check if the value `prefix_sum - K` exists in the dictionary. If it does, it means there are subarrays ending at the current index that sum to K. The count of such subarrays is incremented by the frequency of `prefix_sum - K` found in the dictionary.
4. **Update Dictionary**: After processing each element, we update the dictionary with the current prefix sum to include it in future checks.

This approach efficiently counts all valid subarrays in O(n) time complexity, where n is the number of elements in the array, by leveraging the properties of prefix sums and dictionary lookups.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    prefix_sum = 0
    count = 0
    prefix_freq = {0: 1}
    
    for num in arr:
        prefix_sum += num
        target = prefix_sum - K
        if target in prefix_freq:
            count += prefix_freq[target]
        prefix_freq[prefix_sum] = prefix_freq.get(prefix_sum, 0) + 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the number of elements `n`, the target sum `K`, and the array elements.
2. **Initialization**: We initialize `prefix_sum` to accumulate the sum of elements as we traverse the array, `count` to keep track of valid subarrays, and `prefix_freq` as a dictionary starting with `{0: 1}` to account for the initial prefix sum before any elements are processed.
3. **Processing Elements**: For each element in the array:
   - **Update Prefix Sum**: The current element is added to `prefix_sum`.
   - **Check for Valid Subarrays**: We check if `prefix_sum - K` exists in `prefix_freq`. If it does, it indicates that there are subarrays ending at the current index whose elements sum to K. The count is incremented by the frequency of `prefix_sum - K`.
   - **Update Dictionary**: The current `prefix_sum` is added to `prefix_freq` with its frequency incremented by 1.
4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This method efficiently counts all contiguous subarrays with sum exactly K by leveraging prefix sums and dictionary lookups, ensuring optimal performance even for large input sizes.