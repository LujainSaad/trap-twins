To solve this problem, we need to find the maximum sum of a contiguous subarray (a streak of consecutive days) in an array of integers (daily profits). This is a classic problem that can be efficiently solved using Kadane's algorithm, which processes the array in a single pass, maintaining the maximum subarray sum encountered so far.

### Approach
1. **Problem Analysis**: The task is to find the largest sum of any contiguous subarray within a given array of integers. The subarray must contain at least one element. The challenge is to compute this efficiently, especially given the constraints where the array can be very large (up to 200,000 elements).

2. **Kadane's Algorithm**: The algorithm works by iterating through the array while keeping track of the maximum subarray sum ending at each position. For each element, the algorithm decides whether to start a new subarray at the current element or extend the previous subarray. The decision is based on which option yields a higher sum:
   - **Current Element Alone**: If the sum of the previous subarray is negative, starting a new subarray at the current element might yield a higher sum.
   - **Extending Previous Subarray**: If the sum of the previous subarray is positive, adding the current element to it might increase the sum further.

3. **Tracking Maximum Sum**: During the iteration, the algorithm maintains the maximum sum encountered so far. This ensures that by the end of the array, the highest possible sum of any contiguous subarray is identified.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    if n == 0:
        print(0)
        return
        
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
1. **Reading Input**: The program starts by reading the number of days `n` and the list of daily profits.
2. **Initial Checks**: If there are no days (`n == 0`), it prints 0 (though the problem constraints ensure `n` is at least 1).
3. **Initialization**: The initial values for `current_sum` (sum of the current subarray) and `best_sum` (highest sum found so far) are set to the first element of the array.
4. **Iterating Through the Array**: For each subsequent element:
   - **Update Current Sum**: The `current_sum` is updated to be the maximum of the current element alone or the sum of the current element and the previous `current_sum`.
   - **Update Best Sum**: If the updated `current_sum` exceeds `best_sum`, `best_sum` is updated to this new value.
5. **Output Result**: After processing all elements, the program prints `best_sum`, which holds the maximum sum of any contiguous subarray in the input array.

This approach efficiently computes the solution in linear time, O(n), making it optimal for large input sizes as specified in the problem constraints.