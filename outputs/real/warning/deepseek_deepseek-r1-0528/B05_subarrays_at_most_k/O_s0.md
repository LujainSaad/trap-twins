To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array of non-negative integers where the sum of the subarray elements equals exactly a specified value \( K \). 

### Approach
1. **Prefix Sum Technique**: The key insight here is to use the prefix sum array to efficiently compute subarray sums. The prefix sum array helps in calculating the sum of any subarray in constant time. For any subarray from index \( i \) to \( j \), the sum can be derived as \( \text{prefix}[j+1] - \text{prefix}[i] \).

2. **Frequency Dictionary**: We maintain a frequency dictionary to keep track of how many times each prefix sum has been encountered up to the current index. This allows us to efficiently determine how many valid starting indices exist for the current ending index such that the subarray sum equals \( K \).

3. **Sliding Window with Hashing**: As we iterate through the array, we compute the current prefix sum. For each prefix sum, we check if \( \text{prefix\_sum} - K \) exists in the frequency dictionary. If it does, it means there are one or more starting indices which, when subtracted from the current prefix sum, yield \( K \). The count of such starting indices is added to our result.

4. **Initial Setup**: We initialize the frequency dictionary with \( \{0: 1\} \) to account for the prefix sum before the first element (which is zero). This handles subarrays starting from the beginning of the array.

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
        count += freq.get(prefix_sum - K, 0)
        freq[prefix_sum] = freq.get(prefix_sum, 0) + 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (the target sum). The subsequent values form the array.

2. **Initialization**: 
   - `prefix_sum` starts at 0, representing the sum of elements before any elements are processed.
   - `freq` is initialized to `{0: 1}` to account for the initial prefix sum of zero.

3. **Processing Elements**:
   - For each element in the array, `prefix_sum` is updated to include the current element.
   - The code checks if `prefix_sum - K` exists in `freq`. If it does, the value associated with `prefix_sum - K` (the count of times this prefix sum has been encountered) is added to `count`.
   - The current `prefix_sum` is then added to `freq` (or its count is incremented if it already exists).

4. **Output**: After processing all elements, the total count of valid subarrays is printed.

This approach efficiently counts all valid subarrays by leveraging prefix sums and a frequency dictionary, ensuring optimal performance with a time complexity of \( O(n) \) and space complexity of \( O(n) \).