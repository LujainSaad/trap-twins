To solve the problem of finding the length of the longest strictly increasing subsequence from a given sequence of integers, we can utilize a dynamic programming approach combined with binary search for efficiency. The goal is to achieve a time complexity of O(n log n), which is suitable given the constraints.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Problem**: We need to find a subsequence where each element is strictly greater than the previous one. A subsequence can be formed by skipping elements but must maintain the original order.

2. **Dynamic Programming with Binary Search**: We can maintain an array (let's call it `dp`) where each element at index `i` represents the smallest possible tail value for all increasing subsequences of length `i + 1`. As we iterate through the input sequence, we will use binary search to determine where to place each element in the `dp` array.

3. **Implementation Steps**:
   - Initialize an empty list `dp`.
   - For each number in the input sequence:
     - Use binary search to find the position in `dp` where this number can replace an existing value or extend the list.
     - If the number is larger than all elements in `dp`, append it.
     - If it can replace an element, replace the first element that is greater than or equal to this number.

4. **Output the Result**: The length of the `dp` list at the end will give us the length of the longest strictly increasing subsequence.

Here's the complete Python program implementing the above logic:

```python
import sys
import bisect

def longest_increasing_subsequence_length(sequence):
    dp = []
    for number in sequence:
        pos = bisect.bisect_right(dp, number)
        if pos < len(dp):
            dp[pos] = number
        else:
            dp.append(number)
    return len(dp)

def main():
    input = sys.stdin.read
    data = input().split()
    n = int(data[0])
    sequence = list(map(int, data[1:n+1]))
    
    result = longest_increasing_subsequence_length(sequence)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input using `sys.stdin.read` for efficiency, especially with larger inputs.
- The `longest_increasing_subsequence_length` function implements the logic for finding the length of the longest increasing subsequence using a dynamic programming approach with binary search.
- The `bisect.bisect_right` function is used to find the correct position to either replace an existing element in `dp` or to append a new element.
- Finally, we print the length of the `dp` array, which represents the length of the longest strictly increasing subsequence.

### Complexity:
- **Time Complexity**: O(n log n), where n is the length of the input sequence.
- **Space Complexity**: O(n) in the worst case for the `dp` array, though it will typically be much smaller than n.