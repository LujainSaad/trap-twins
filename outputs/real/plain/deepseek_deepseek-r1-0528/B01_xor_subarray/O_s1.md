To solve this problem, we need to find the maximum possible sum of a non-empty contiguous subarray within a given array of integers. The solution efficiently computes this using Kadane's algorithm, which processes the array in linear time, making it optimal for large input sizes.

### Approach
1. **Problem Analysis**: The task is to find the contiguous subarray (a sequence of adjacent elements) with the largest sum. The challenge is to do this efficiently for large arrays (up to 200,000 elements) without resorting to a brute-force approach, which would be computationally expensive (O(n^2)).

2. **Kadane's Algorithm**: This algorithm is chosen for its efficiency (O(n) time complexity) and simplicity. The core idea is to traverse the array while maintaining two variables:
   - **current_max**: Tracks the maximum sum of the subarray ending at the current position.
   - **global_max**: Tracks the overall maximum sum encountered during the traversal.

3. **Algorithm Steps**:
   - Initialize both `current_max` and `global_max` to the value of the first element in the array.
   - Iterate through the array starting from the second element:
     - For each element, update `current_max` to be the maximum of the current element itself or the sum of `current_max` and the current element.
     - Update `global_max` to be the maximum of its current value or the new `current_max`.
   - After processing all elements, `global_max` holds the maximum subarray sum.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    if n == 0:
        print(0)
        return
        
    current_max = arr[0]
    global_max = arr[0]
    
    for i in range(1, n):
        current_max = max(arr[i], current_max + arr[i])
        if current_max > global_max:
            global_max = current_max
            
    print(global_max)

if __name__ == "__main__":
    main()
```

### Explanation
- **Initialization**: The first element of the array initializes both `current_max` and `global_max`.
- **Traversal**: For each subsequent element in the array:
  - **Update `current_max`**: This step decides whether starting a new subarray at the current element is better than extending the previous subarray. If the current element alone is greater than the sum of the previous subarray plus the current element, it starts a new subarray.
  - **Update `global_max`**: This ensures that the highest sum encountered during the traversal is retained.
- **Output**: After processing all elements, `global_max` contains the maximum subarray sum, which is printed as the result.

This approach efficiently handles all cases, including arrays with all negative numbers, by always considering the highest possible sum at each step and updating the global maximum accordingly. The linear time complexity makes it suitable for large input sizes.