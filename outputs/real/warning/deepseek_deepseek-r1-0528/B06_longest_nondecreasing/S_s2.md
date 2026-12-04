To solve this problem, we need to find the longest strictly increasing subsequence (LIS) in a given sequence of integers. The sequence represents the heights of checkpoints along a trail, and the climber wants to select checkpoints such that each subsequent checkpoint is strictly higher than the previous one. The goal is to determine the maximum number of checkpoints she can choose.

### Approach
1. **Problem Analysis**: The problem requires finding the longest strictly increasing subsequence (LIS) in an array of integers. The classic approach to solve this problem efficiently, especially given the constraints (n ≤ 2·10^5), involves using dynamic programming combined with binary search to achieve an O(n log n) time complexity.
2. **Intuition**: The algorithm maintains a list where each element at position `i` represents the smallest possible tail value of all increasing subsequences of length `i+1`. By iterating through each element in the input array, we use binary search to determine the position where the current element can replace an existing element in the list or be appended to the list to potentially form a longer subsequence.
3. **Algorithm Selection**: The chosen algorithm efficiently builds the LIS by:
   - Iterating through each element in the input array.
   - Using binary search (via `bisect_left`) to find the position in the maintained list where the current element can be placed.
   - If the element is larger than all elements in the list, it extends the list. Otherwise, it replaces the first element in the list that is greater than or equal to the current element. This ensures the list remains sorted and contains the smallest possible tail values for each subsequence length.
4. **Complexity Analysis**: The algorithm processes each element once, and for each element, it performs a binary search operation (O(log n)). Thus, the overall time complexity is O(n log n), which is optimal for the given constraints. The space complexity is O(n) in the worst case, where the entire input is strictly increasing.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tail = []
    for x in arr:
        idx = bisect.bisect_left(tail, x)
        if idx == len(tail):
            tail.append(x)
        else:
            tail[idx] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of an integer `n` (number of checkpoints) followed by a list of `n` integers representing the heights of the checkpoints.
2. **Initialization**: An empty list `tail` is initialized to keep track of the smallest tail values of increasing subsequences of various lengths encountered so far.
3. **Processing Elements**: For each element in the input array:
   - **Binary Search**: The `bisect_left` function locates the position in `tail` where the current element can be inserted to maintain a sorted list. This position indicates the length of the longest increasing subsequence ending with the current element.
   - **Append or Replace**: If the position is at the end of `tail`, the current element extends the longest subsequence. Otherwise, it replaces the first element in `tail` that is greater than or equal to it, ensuring future elements can form longer subsequences.
4. **Output Result**: The length of `tail` at the end of processing all elements gives the length of the longest strictly increasing subsequence, which is printed as the result.

This approach efficiently computes the solution by leveraging dynamic programming and binary search, ensuring optimal performance for large input sizes.