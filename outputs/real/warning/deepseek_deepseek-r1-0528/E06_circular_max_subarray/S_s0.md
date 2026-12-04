To solve this problem, we need to find the maximum sum of a contiguous subarray within a given array of integers. This is a classic problem that can be efficiently solved using Kadane's algorithm, which processes the array in a single pass, maintaining the maximum subarray sum encountered so far.

### Approach
1. **Problem Analysis**: The problem requires finding a contiguous subarray (a sequence of consecutive elements) with the largest possible sum. The array can contain both positive and negative integers, and the subarray must be non-empty.
2. **Intuition**: Kadane's algorithm works by iterating through the array while keeping track of the maximum subarray sum ending at each position. For each element, the algorithm decides whether to start a new subarray at the current element or extend the previous subarray.
3. **Algorithm Selection**: We use Kadane's algorithm because it efficiently solves the problem in O(n) time with O(1) space complexity, which is optimal for the given constraints (n ≤ 2·10^5).
4. **Optimization**: The algorithm initializes two variables, `current_sum` and `best_sum`, to the first element of the array. For each subsequent element, `current_sum` is updated to the maximum of the current element itself or the sum of `current_sum` and the current element. `best_sum` is updated whenever a new maximum is found.
5. **Complexity Analysis**: The algorithm processes each element exactly once, resulting in a time complexity of O(n). The space complexity is O(1) as only a few variables are used.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    current_sum = arr[0]
    best_sum = arr[0]
    
    for i in range(1, n):
        current_sum = max(arr[i], current_sum + arr[i])
        if current_sum > best_sum:
            best_sum = current_sum
            
    print(best_sum)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The algorithm starts by reading the input values: the number of days `n` and the array `arr` representing temperature changes.
2. **Tracking Variables**: Two variables, `current_sum` and `best_sum`, are initialized to the first element of the array. `current_sum` keeps track of the maximum subarray sum ending at the current position, while `best_sum` stores the overall maximum subarray sum encountered.
3. **Iteration**: For each subsequent element in the array, `current_sum` is updated to the maximum of the current element alone or the sum of `current_sum` and the current element. This step effectively decides whether to start a new subarray at the current element or extend the previous subarray.
4. **Update Best Sum**: If `current_sum` exceeds `best_sum`, `best_sum` is updated to this new value.
5. **Output**: After processing all elements, `best_sum` contains the maximum subarray sum, which is printed as the result.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.