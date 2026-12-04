To solve this problem, we need to count the number of non-empty contiguous subarrays in an array where the sum of the subarray elements equals exactly a given integer \( K \). The solution efficiently leverages the prefix sum technique combined with a frequency dictionary to achieve optimal performance.

### Approach
1. **Prefix Sum Calculation**: The prefix sum array is used to compute cumulative sums up to each element in the array. This allows us to compute the sum of any subarray in constant time.
2. **Frequency Dictionary**: A dictionary is used to keep track of the frequency of each prefix sum encountered during the traversal of the array. This helps in efficiently determining how many times a specific prefix sum has been seen before.
3. **Target Calculation**: For each element in the array, we compute the current prefix sum. The target value, which is the difference between the current prefix sum and \( K \), indicates how much we need to subtract from the current prefix sum to achieve the desired sum \( K \).
4. **Count Subarrays**: If the target value exists in the frequency dictionary, it means there are subarrays ending at the current element that sum to \( K \). The count of such subarrays is incremented by the frequency of the target value in the dictionary.
5. **Update Frequency**: After processing each element, the current prefix sum is added to the frequency dictionary to be used in subsequent calculations.

This approach efficiently counts all valid subarrays in \( O(n) \) time complexity, where \( n \) is the number of elements in the array, by leveraging the constant-time operations of the dictionary for lookups and updates.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    prefix_sum = 0
    freq = {0: 1}
    count = 0
    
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (target sum). The subsequent values form the array.
2. **Initialization**: The `prefix_sum` variable starts at 0, representing the sum of an empty subarray. The dictionary `freq` is initialized with `{0: 1}` to account for the initial prefix sum.
3. **Traversal and Calculation**: For each element in the array:
   - **Update Prefix Sum**: The current element is added to `prefix_sum`.
   - **Check Target**: The target value `prefix_sum - K` is checked in the dictionary. If present, the count of valid subarrays is incremented by the frequency of this target value.
   - **Update Frequency**: The current `prefix_sum` is added to the dictionary, or its frequency is incremented if it already exists.
4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This method efficiently counts all contiguous subarrays summing to \( K \) by leveraging prefix sums and a frequency dictionary, ensuring optimal performance even for large input sizes.