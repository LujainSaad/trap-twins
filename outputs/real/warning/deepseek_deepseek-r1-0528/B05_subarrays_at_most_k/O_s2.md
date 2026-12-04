To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array of non-negative integers where the sum of the subarray elements equals exactly a specified value \( K \). The solution efficiently processes the array using a prefix sum approach combined with a dictionary to keep track of encountered prefix sums and their frequencies.

### Approach
1. **Prefix Sum Calculation**: The prefix sum at any index \( i \) is the sum of all elements from the start of the array up to and including the element at index \( i \). This helps in efficiently calculating the sum of any subarray.
2. **Dictionary for Frequency Tracking**: As we traverse the array, we maintain a dictionary that records each encountered prefix sum and how many times it has occurred. This allows us to quickly check how many times a specific prefix sum has been seen before.
3. **Subarray Sum Check**: For each element in the array, after updating the current prefix sum, we check if the difference between the current prefix sum and \( K \) (i.e., `current_sum - K`) exists in the dictionary. If it does, the number of valid subarrays ending at the current index is incremented by the frequency of that difference.
4. **Update Dictionary**: After processing each element, the current prefix sum is added to the dictionary (or its frequency is incremented if it already exists).

This approach efficiently counts all valid subarrays in \( O(n) \) time complexity, where \( n \) is the number of elements in the array, by leveraging the properties of prefix sums and dictionary lookups.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.readline().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, sys.stdin.readline().split()))
    
    prefix_freq = {0: 1}
    current_sum = 0
    count = 0
    
    for num in arr:
        current_sum += num
        need = current_sum - K
        if need in prefix_freq:
            count += prefix_freq[need]
        if current_sum in prefix_freq:
            prefix_freq[current_sum] += 1
        else:
            prefix_freq[current_sum] = 1
            
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line of input contains two integers \( n \) (the number of elements in the array) and \( K \) (the target sum). The second line contains the array elements.
2. **Initialization**: A dictionary `prefix_freq` is initialized with `{0: 1}` to account for the prefix sum of zero before processing any elements. This helps in identifying subarrays starting from the beginning of the array.
3. **Processing Elements**: For each element in the array:
   - **Update Current Sum**: The current prefix sum is updated by adding the current element.
   - **Check for Valid Subarrays**: The value `need = current_sum - K` is checked in the dictionary. If present, the count of valid subarrays is incremented by the frequency of `need`.
   - **Update Dictionary**: The current prefix sum is added to the dictionary, or its frequency is incremented if it already exists.
4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This approach efficiently leverages prefix sums and dictionary operations to solve the problem in linear time, making it suitable for large input sizes as specified in the problem constraints.