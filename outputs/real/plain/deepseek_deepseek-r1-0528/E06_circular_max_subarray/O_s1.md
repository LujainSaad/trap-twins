To solve this problem, we need to find the maximum sum of any non-empty contiguous subarray (a stretch of consecutive tiles) in a given array of integers. This is a classic problem known as the maximum subarray problem, which can be efficiently solved using Kadane's algorithm.

### Approach
1. **Problem Analysis**: The task is to find the contiguous subarray with the largest sum. The input consists of an array of integers, which can include both positive and negative numbers. The solution must efficiently handle large input sizes (up to 200,000 elements).
2. **Kadane's Algorithm**: This algorithm traverses the array while maintaining two variables:
   - `current_sum`: Tracks the maximum sum of the subarray ending at the current position.
   - `best_sum`: Tracks the overall maximum sum encountered so far.
3. **Key Insight**: For each element in the array, the algorithm decides whether to start a new subarray at the current element or extend the previous subarray. This decision is based on which option yields a higher sum.
4. **Complexity**: The algorithm runs in O(n) time with O(1) additional space, making it optimal for large input sizes.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of elements `n`, followed by the array elements.
2. **Initialization**: `current_sum` is initialized to the first element of the array, as the initial subarray consists of just that element. `best_sum` is also initialized to this value.
3. **Iterating Through the Array**: For each subsequent element:
   - `current_sum` is updated to be the maximum of the current element itself or the sum of the current element and the previous `current_sum`. This step decides whether to start a new subarray or extend the existing one.
   - `best_sum` is updated if `current_sum` exceeds it.
4. **Output**: After processing all elements, `best_sum` holds the maximum subarray sum, which is printed as the result.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.