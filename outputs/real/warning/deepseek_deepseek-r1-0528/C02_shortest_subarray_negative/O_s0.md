To solve this problem, we need to find the length of the shortest non-empty contiguous subarray in a given array of positive integers such that the sum of its elements is at least a given integer \( K \). If no such subarray exists, we should return -1.

### Approach
1. **Prefix Sum Array**: We first compute the prefix sum array where each element at index \( i \) represents the sum of the array elements from the start up to, but not including, the current index. This allows us to efficiently compute the sum of any subarray in constant time.
2. **Sliding Window Technique**: We use a sliding window approach to find the smallest subarray that meets the sum condition. The idea is to maintain two pointers, `left` and `right`, representing the start and end of the current subarray. The `right` pointer expands the window by moving forward, while the `left` pointer contracts the window from the left whenever the sum of the current subarray (from `left` to `right`) is at least \( K \). 
3. **Minimizing Subarray Length**: For each valid subarray found (where the sum is at least \( K \)), we calculate its length and keep track of the minimum length encountered. The `left` pointer is incremented to explore potentially smaller valid subarrays ending at the current `right` position.
4. **Complexity Analysis**: The algorithm efficiently processes each element in the array once with both pointers moving from left to right, resulting in an overall time complexity of \( O(n) \), where \( n \) is the number of elements in the array. The space complexity is \( O(n) \) due to the storage of the prefix sum array.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    prefix = [0] * (n + 1)
    for i in range(1, n + 1):
        prefix[i] = prefix[i - 1] + a[i - 1]
    
    min_length = n + 1
    left = 0
    for right in range(1, n + 1):
        while left < right and prefix[right] - prefix[left] >= K:
            if right - left < min_length:
                min_length = right - left
            left += 1
            
    print(-1 if min_length == n + 1 else min_length)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (the target sum). The subsequent values form the array \( a \).
2. **Prefix Sum Calculation**: The prefix sum array is constructed such that `prefix[i]` holds the sum of the first \( i \) elements of the array. This allows the sum of any subarray from index \( i \) to \( j \) to be computed as `prefix[j] - prefix[i]`.
3. **Sliding Window**: The algorithm initializes `left` to 0 and iterates `right` from 1 to \( n \). For each `right`, it checks if the sum of the subarray from `left` to `right` (using the prefix array) is at least \( K \). If so, it updates the minimum subarray length and increments `left` to find smaller valid subarrays ending at `right`.
4. **Output Result**: After processing all elements, if a valid subarray was found, the minimum length is printed; otherwise, -1 is printed indicating no such subarray exists.

This approach efficiently narrows down the shortest subarray meeting the sum condition by leveraging the properties of prefix sums and sliding window optimization.