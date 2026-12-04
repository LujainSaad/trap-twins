To solve this problem, we need to find the maximum sum of a contiguous subarray (a streak of consecutive days) within a given array of integers (profits and losses). The solution efficiently computes this using Kadane's algorithm, which is well-suited for this task due to its linear time complexity.

### Approach
1. **Problem Analysis**: The problem requires finding the maximum sum of any contiguous subarray in a given list of integers. The subarray must consist of at least one element. The challenge is to compute this efficiently, especially given the constraints where the array can be very large (up to 200,000 elements).

2. **Kadane's Algorithm**: This algorithm efficiently solves the problem in O(n) time with a single pass through the array. The idea is to maintain two variables:
   - `current_sum`: Tracks the maximum sum of the subarray ending at the current position.
   - `best_sum`: Tracks the overall maximum sum encountered so far.

3. **Algorithm Steps**:
   - Initialize `current_sum` and `best_sum` to the first element of the array.
   - Iterate through the array starting from the second element:
     - For each element, update `current_sum` to be the maximum of the current element itself or the sum of `current_sum` and the current element. This step decides whether to start a new subarray at the current element or extend the previous subarray.
     - Update `best_sum` to be the maximum of `best_sum` and `current_sum`.
   - After processing all elements, `best_sum` holds the maximum subarray sum.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    current_sum = arr[0]
    best_sum = arr[0]
    
    for i in range(1, n):
        current_sum = max(arr[i], current_sum + arr[i])
        best_sum = max(best_sum, current_sum)
        
    print(best_sum)

if __name__ == "__main__":
    main()
```

### Explanation
- **Initialization**: The algorithm starts by reading the number of days `n` and the list of profits/losses for each day.
- **Initial Setup**: `current_sum` and `best_sum` are initialized to the value of the first element in the array.
- **Iteration**: For each subsequent element in the array:
  - `current_sum` is updated to either the current element (starting a new subarray) or the sum of `current_sum` and the current element (extending the previous subarray).
  - `best_sum` is updated to the maximum value between itself and `current_sum`, ensuring it always holds the highest sum encountered.
- **Output**: After processing all elements, `best_sum` is printed, representing the maximum profit achievable from any contiguous streak of days.

This approach efficiently computes the solution in linear time, making it optimal for large input sizes as specified in the problem constraints.