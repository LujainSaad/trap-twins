
To solve this problem, we need to count the number of contiguous subarrays in a given array where the sum of elements in the subarray equals exactly K. The solution involves efficiently processing the array in linear time using a prefix sum approach combined with a hash map to store the frequency of encountered prefix sums.

### Approach
1. **Prefix Sum Calculation**: We compute the prefix sum of the array as we iterate through each element. The prefix sum at any index `i` is the sum of all elements from the start of the array up to and including the element at index `i`.
2. **Hash Map for Frequency Tracking**: We use a hash map to keep track of how many times each prefix sum has been encountered during the iteration. This helps in efficiently determining how many subarrays ending at the current position have a sum equal to K.
3. **Target Calculation**: For each current prefix sum `S`, we calculate the target value `S - K`. If this target value exists in the hash map, it means there are subarrays starting from some previous index to the current index that sum to K. The count of such subarrays is incremented by the frequency of the target value in the hash map.
4. **Update Frequency**: After processing each element, we update the hash map with the current prefix sum to include it in future checks.

This approach efficiently counts all valid subarrays in O(n) time complexity, where n is the number of elements in the array, by leveraging the properties of prefix sums and hash map lookups.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    k = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    prefix = 0
    freq = {0: 1}
    total = 0
    for num in arr:
        prefix += num
        target = prefix - k
        if target in freq:
            total += freq[target]
        freq[prefix] = freq.get(prefix, 0) + 1
        
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (the target sum). The subsequent values form the array.
2. **Initialization**: We initialize `prefix` to 0 (representing the prefix sum at the start) and a hash map `freq` with `{0: 1}` to account for the prefix sum before any elements are processed.
3. **Iterating Through the Array**: For each element in the array:
   - **Update Prefix Sum**: The current element is added to `prefix`.
   - **Check for Target**: The target value `prefix - K` is checked in the hash map. If present, the count of valid subarrays is increased by the frequency of this target.
   - **Update Frequency**: The current prefix sum is added to the hash map (or its frequency is incremented if already present).
4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This method efficiently counts all contiguous subarrays with sum K by leveraging prefix sums and hash map lookups, ensuring optimal performance even for large input sizes.