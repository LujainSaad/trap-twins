
To solve this problem, we need to find the maximum sum of a contiguous subarray (a streak of consecutive days) in an array of integers (profits for each day). The solution efficiently computes this using Kadane's algorithm, which processes the array in a single pass, making it optimal for large input sizes.

### Approach
1. **Problem Analysis**: The problem requires finding the maximum sum of any contiguous subarray within a given array of integers. The array can contain both positive and negative integers, and the subarray must consist of one or more consecutive elements.
2. **Intuition**: Kadane's algorithm is well-suited for this problem because it efficiently tracks the maximum subarray sum ending at each position in the array. By comparing the current element with the sum of the current element and the maximum subarray sum ending at the previous position, we can determine whether to start a new subarray or extend the previous one.
3. **Algorithm Selection**: We use Kadane's algorithm, which maintains two variables:
   - `current`: The maximum sum of the subarray ending at the current position.
   - `best`: The maximum sum encountered so far during the traversal.
4. **Complexity Analysis**: The algorithm processes each element exactly once, resulting in a time complexity of O(n), where n is the number of elements in the array. This is optimal for the given constraints (n ≤ 2·10^5).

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

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The algorithm starts by reading the number of days `n` and the list of daily profits.
2. **Initial Values**: The variables `current` and `best` are initialized to the value of the first element in the array. This handles the base case where the maximum subarray consists of the first element itself.
3. **Traversal**: For each subsequent element in the array:
   - **Update Current**: The `current` variable is updated to be the maximum of the current element itself or the sum of the current element and the previous `current` value. This step decides whether to start a new subarray at the current element or extend the previous subarray.
   - **Update Best**: The `best` variable is updated to store the maximum value encountered so far, either retaining its previous value or taking the new `current` value if it is larger.
4. **Output**: After processing all elements, the `best` variable holds the maximum subarray sum, which is printed as the result.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.