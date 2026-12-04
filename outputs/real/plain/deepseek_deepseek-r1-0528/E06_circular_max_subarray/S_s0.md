To solve this problem, we need to find the maximum sum of any non-empty contiguous subarray (also known as a run) in a given array of integers. The solution efficiently computes this using Kadane's algorithm, which processes the array in a single pass, making it optimal for large input sizes.

### Approach
1. **Problem Analysis**: The problem requires finding the largest sum of any contiguous subarray within a given array. The array can contain both positive and negative integers, and the solution must handle large input sizes efficiently (up to 200,000 elements).
2. **Intuition**: Kadane's algorithm is well-suited for this problem because it efficiently tracks the maximum subarray sum ending at each position in the array. By maintaining a running sum that resets whenever including the current element alone would yield a higher sum than continuing the previous subarray, the algorithm ensures optimal performance.
3. **Algorithm Selection**: The algorithm initializes two variables: `current_sum` to keep track of the maximum subarray sum ending at the current position, and `max_sum` to store the overall maximum subarray sum encountered so far. For each element in the array, `current_sum` is updated to be the maximum of the current element itself or the sum of `current_sum` and the current element. `max_sum` is then updated if `current_sum` exceeds it.
4. **Complexity Analysis**: The algorithm processes each element exactly once, resulting in a time complexity of O(n), where n is the number of elements in the array. This is optimal for the given constraints. The space complexity is O(1) as only a few additional variables are used.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    current_sum = arr[0]
    max_sum = arr[0]
    
    for i in range(1, n):
        current_sum = max(arr[i], current_sum + arr[i])
        if current_sum > max_sum:
            max_sum = current_sum
            
    print(max_sum)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The algorithm starts by reading the number of days `n` and the array of temperature changes. The initial values of `current_sum` and `max_sum` are set to the first element of the array.
2. **Iteration**: For each subsequent element in the array, `current_sum` is updated to be the larger of the current element itself or the sum of `current_sum` and the current element. This step ensures that `current_sum` always represents the maximum subarray sum ending at the current position.
3. **Update Maximum Sum**: After updating `current_sum`, the algorithm checks if this new value exceeds `max_sum`. If so, `max_sum` is updated to `current_sum`.
4. **Output**: After processing all elements, the algorithm prints `max_sum`, which holds the largest sum of any contiguous subarray in the input array.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.