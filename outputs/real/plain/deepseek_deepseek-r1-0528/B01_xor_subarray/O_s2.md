To solve this problem, we need to find the maximum sum of a non-empty contiguous subarray within a given array of integers. The solution efficiently computes this using Kadane's algorithm, which is well-suited for this task due to its linear time complexity.

### Approach
1. **Problem Analysis**: The problem requires finding the maximum sum of any contiguous subarray in an array of integers. The array can contain both positive and negative integers, and the solution must handle large input sizes efficiently (up to 200,000 elements).
2. **Intuition**: Kadane's algorithm is optimal for this problem because it processes each element exactly once, maintaining the maximum subarray sum ending at each position and the overall maximum subarray sum encountered so far.
3. **Algorithm Selection**: The algorithm initializes two variables, `current` and `best`, to the first element of the array. It then iterates through the array starting from the second element. For each element, it updates `current` to be the maximum of the current element itself or the sum of the current element and the previous `current` value. The `best` variable is updated whenever `current` exceeds the previous `best` value.
4. **Complexity Analysis**: The algorithm runs in O(n) time, where n is the number of elements in the array, as it processes each element exactly once. The space complexity is O(1) since only a few additional variables are used.

### Solution Code
```python
n = int(input())
arr = list(map(int, input().split()))
current = best = arr[0]
for i in range(1, n):
    current = max(arr[i], current + arr[i])
    best = max(best, current)
print(best)
```

### Explanation
1. **Initialization**: The variables `current` and `best` are initialized to the first element of the array. These variables will track the maximum subarray sum ending at the current position and the overall maximum subarray sum, respectively.
2. **Iteration**: The algorithm iterates through the array starting from the second element. For each element, it calculates the maximum subarray sum ending at that position by comparing the element itself with the sum of the element and the previous `current` value.
3. **Update Best**: The `best` variable is updated whenever the current subarray sum (`current`) is greater than the previously recorded maximum (`best`).
4. **Output**: After processing all elements, the value of `best` is printed, representing the maximum sum of any non-empty contiguous subarray in the input array.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.