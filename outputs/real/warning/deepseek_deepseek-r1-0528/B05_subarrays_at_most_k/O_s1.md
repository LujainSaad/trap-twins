To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array of non-negative integers where the sum of the subarray elements is exactly equal to a given number K. The solution should efficiently handle large input sizes (up to 200,000 elements) within a reasonable time complexity.

### Approach
1. **Prefix Sum and Frequency Dictionary**: The key insight is to use prefix sums to efficiently compute subarray sums. The prefix sum at any index `i` is the sum of all elements from the start of the array up to index `i-1`. 
2. **Subarray Sum Calculation**: For any subarray from index `i` to `j`, the sum can be expressed as `prefix[j+1] - prefix[i]`. We need this difference to be exactly K, i.e., `prefix[j+1] - prefix[i] = K` which rearranges to `prefix[i] = prefix[j+1] - K`.
3. **Tracking Prefix Sums**: As we iterate through the array, we maintain a frequency dictionary to keep track of how many times each prefix sum has been encountered. For each current prefix sum, we check how many times the value `prefix_sum - K` has been seen before. This count gives the number of valid subarrays ending at the current position.
4. **Initialization**: We start with an initial prefix sum of 0 (representing the empty prefix) with a frequency of 1 to handle subarrays starting from the beginning of the array.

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
    freq = {0: 1}
    
    for num in arr:
        prefix_sum += num
        target = prefix_sum - K
        if target in freq:
            count += freq[target]
        freq[prefix_sum] = freq.get(prefix_sum, 0) + 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (the target sum). The subsequent values form the array.
2. **Initialization**: `prefix_sum` is initialized to 0 to start computing prefix sums. `count` is initialized to 0 to accumulate the number of valid subarrays. The `freq` dictionary starts with `{0: 1}` to account for the initial empty prefix sum.
3. **Iterating Through the Array**: For each element in the array:
   - **Update Prefix Sum**: The current element is added to `prefix_sum`.
   - **Check for Target**: The target value `prefix_sum - K` is checked in the `freq` dictionary. If present, its frequency is added to `count`.
   - **Update Frequency**: The current `prefix_sum` is added to the `freq` dictionary, incrementing its count if it already exists.
4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This approach efficiently counts all valid subarrays in O(n) time by leveraging prefix sums and a frequency dictionary, making it suitable for large input sizes. The space complexity is O(n) due to the storage requirements of the frequency dictionary.