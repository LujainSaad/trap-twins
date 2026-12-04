To solve this problem, we need to find the maximum sum of any contiguous subarray within a given array of integers. This is a classic problem known as the maximum subarray problem, and the optimal solution involves Kadane's algorithm, which efficiently computes the solution in linear time.

### Approach
1. **Problem Analysis**: The task is to find a contiguous subarray (a sequence of consecutive elements) with the largest sum. The array can contain both positive and negative integers, and the subarray must be non-empty.
2. **Intuition**: Kadane's algorithm works by iterating through the array while maintaining two variables:
   - `current_sum`: Tracks the maximum sum of the subarray ending at the current position.
   - `best_sum`: Tracks the overall maximum sum encountered so far.
3. **Algorithm Selection**: Kadane's algorithm is chosen for its efficiency, with a time complexity of O(n), which is optimal for the given constraints (n ≤ 2·10^5).
4. **Optimization**: The algorithm initializes `current_sum` and `best_sum` to the first element of the array. For each subsequent element, it updates `current_sum` to be the maximum of the current element itself or the sum of the current element and the previous `current_sum`. The `best_sum` is updated whenever a larger sum is found.
5. **Complexity Analysis**: The algorithm processes each element exactly once, resulting in O(n) time complexity and O(1) space complexity, making it highly efficient for large input sizes.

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
2. **Initial Setup**: The variables `current_sum` and `best_sum` are initialized to the first element of the array. This handles the base case where the maximum subarray consists of only the first element.
3. **Iteration**: For each subsequent element in the array:
   - `current_sum` is updated to the maximum value between the current element itself and the sum of the current element and the previous `current_sum`. This step determines whether starting a new subarray at the current element or extending the previous subarray yields a larger sum.
   - `best_sum` is updated if the new `current_sum` exceeds the previous `best_sum`.
4. **Output**: After processing all elements, the value of `best_sum` is printed, representing the maximum sum of any contiguous subarray in the input array.

This approach efficiently computes the solution by leveraging dynamic programming principles to maintain optimal substructures, ensuring optimal performance even for large input sizes.