To solve this problem, we need to find the maximum sum of any non-empty contiguous subarray (a run of consecutive days) in a given array of integers. The solution efficiently computes this using Kadane's algorithm, which processes the array in a single pass, making it optimal for large input sizes.

### Approach
1. **Problem Analysis**: The problem requires finding the largest sum of any contiguous subarray within a given array of integers. The array can contain both positive and negative integers, and the solution must efficiently handle large input sizes (up to 200,000 elements).
2. **Intuition**: Kadane's algorithm is well-suited for this problem because it efficiently computes the maximum subarray sum in linear time (O(n)) by dynamically tracking the maximum sum ending at each position in the array.
3. **Algorithm Selection**: The algorithm initializes two variables, `current` and `best`, to the first element of the array. For each subsequent element, `current` is updated to be the maximum of the current element itself or the sum of the current element and the previous `current` value. The `best` variable keeps track of the highest sum encountered during the traversal.
4. **Complexity Analysis**: The algorithm processes each element exactly once, resulting in a time complexity of O(n). The space complexity is O(1) as only a few additional variables are used, regardless of the input size.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    current = arr[0]
    best = arr[0]
    for i in range(1, n):
        current = max(arr[i], current + arr[i])
        best = max(best, current)
    print(best)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The variables `current` and `best` are initialized to the first element of the array. This handles the base case where the maximum subarray consists of only the first element.
2. **Iteration**: For each subsequent element in the array (from index 1 to n-1), the algorithm updates `current` to be the maximum of the current element or the sum of the current element and the previous `current` value. This step effectively decides whether to start a new subarray at the current element or extend the existing subarray.
3. **Tracking Maximum**: The `best` variable is updated whenever a new maximum subarray sum is found during the iteration.
4. **Output**: After processing all elements, the value of `best` is printed, representing the largest sum of any contiguous subarray in the input array.

This approach efficiently computes the solution in linear time with constant space, making it ideal for large input sizes as specified in the problem constraints.