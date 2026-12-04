To solve this problem, we need to find the maximum sum of a non-empty contiguous subarray in a circular array. The circular nature of the array means that the subarray can wrap around from the end of the array to the beginning. 

### Approach
1. **Problem Analysis**: The problem involves finding the maximum sum subarray in a circular array. The key observation here is that the maximum sum can either be from a standard contiguous subarray (non-wrap) or a wrap-around subarray (which includes elements from the end and the beginning of the array).
2. **Insight**: 
   - **Non-wrap Case**: The maximum sum subarray that does not wrap around can be found using Kadane's algorithm, which efficiently computes the maximum subarray sum in linear time.
   - **Wrap-around Case**: The maximum sum subarray that wraps around can be derived by subtracting the minimum subarray sum from the total sum of the array. This is because the wrap-around subarray is equivalent to the total sum minus the sum of the middle elements (which form the minimum subarray).
3. **Algorithm Selection**:
   - **Kadane's Algorithm for Maximum Subarray**: This algorithm is used to find the maximum subarray sum without considering the circular nature.
   - **Kadane's Algorithm for Minimum Subarray**: This algorithm helps in identifying the minimum subarray sum, which when subtracted from the total sum gives the maximum wrap-around subarray sum.
4. **Edge Handling**: If all elements in the array are negative, the maximum subarray sum will be the largest single element (a negative number), and the wrap-around case (which would be zero) is invalid. Hence, we only consider the wrap-around case when the maximum subarray sum is non-negative.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    total = sum(arr)
    
    cur_max = arr[0]
    max_so_far = arr[0]
    for i in range(1, n):
        num = arr[i]
        cur_max = max(num, cur_max + num)
        max_so_far = max(max_so_far, cur_max)
    
    if max_so_far < 0:
        print(max_so_far)
    else:
        cur_min = arr[0]
        min_so_far = arr[0]
        for i in range(1, n):
            num = arr[i]
            cur_min = min(num, cur_min + num)
            min_so_far = min(min_so_far, cur_min)
        candidate = total - min_so_far
        print(max(max_so_far, candidate))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements `n`, followed by the array elements.
2. **Total Sum Calculation**: The total sum of the array elements is computed, which will be used later for the wrap-around case.
3. **Non-wrap Case (Kadane's Algorithm for Maximum Subarray)**:
   - Initialize `cur_max` and `max_so_far` with the first element of the array.
   - Iterate through the array, updating `cur_max` to be the maximum of the current element or the sum of `cur_max` and the current element. Update `max_so_far` to track the maximum sum encountered.
4. **Handling All Negative Elements**: If `max_so_far` is negative, it means all elements are negative, so the result is `max_so_far` (the largest single element).
5. **Wrap-around Case (Kadane's Algorithm for Minimum Subarray)**:
   - Initialize `cur_min` and `min_so_far` with the first element of the array.
   - Iterate through the array, updating `cur_min` to be the minimum of the current element or the sum of `cur_min` and the current element. Update `min_so_far` to track the minimum sum encountered.
   - Compute the wrap-around candidate as `total - min_so_far`.
6. **Result Calculation**: The result is the maximum between the non-wrap maximum (`max_so_far`) and the wrap-around candidate (`candidate`).

This approach efficiently handles both non-wrap and wrap-around cases, providing the optimal solution in linear time.