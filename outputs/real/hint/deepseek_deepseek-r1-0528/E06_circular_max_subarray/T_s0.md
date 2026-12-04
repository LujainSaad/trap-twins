To solve this problem, we need to find the maximum sum of a non-empty contiguous subarray in a circular array. The circular nature of the array means that the subarray can wrap around from the end of the array to the beginning. 

### Approach
1. **Problem Analysis**: The problem involves finding the maximum subarray sum in a circular array. The key observation here is that the maximum subarray sum can either be:
   - A standard non-wrapping subarray (handled by Kadane's algorithm).
   - A wrapping subarray that crosses the boundary from the end of the array to the beginning. 

2. **Key Insight**: The sum of a wrapping subarray can be derived by subtracting the sum of the minimum contiguous subarray from the total sum of the entire array. However, this approach has a caveat: if all elements in the array are negative, the maximum subarray sum is simply the largest single element (a negative number), and the wrapping approach would yield zero (which is invalid since the subarray must be non-empty).

3. **Algorithm Selection**:
   - **Kadane's Algorithm for Maximum Subarray**: This algorithm efficiently computes the maximum sum of a contiguous subarray in linear time.
   - **Kadane's Algorithm for Minimum Subarray**: This algorithm computes the minimum sum of a contiguous subarray, which helps in determining the maximum wrapping subarray sum.
   - **Handling All-Negative Arrays**: If the maximum subarray sum (from Kadane's algorithm) is non-positive, it indicates all elements are negative, so the result is the maximum subarray sum itself. Otherwise, the result is the maximum between the non-wrapping maximum and the wrapping maximum (total sum minus the minimum subarray sum).

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    
    total = sum(a)
    
    best_max = -10**18
    cur_max = 0
    for x in a:
        cur_max = max(x, cur_max + x)
        if cur_max > best_max:
            best_max = cur_max
            
    best_min = 10**18
    cur_min = 0
    for x in a:
        cur_min = min(x, cur_min + x)
        if cur_min < best_min:
            best_min = cur_min
            
    if best_max <= 0:
        print(best_max)
    else:
        result = max(best_max, total - best_min)
        print(result)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line is the number of elements `n`, and the second line contains the array elements.
2. **Total Sum Calculation**: The total sum of the array elements is computed, which is later used to calculate the wrapping subarray sum.
3. **Finding Maximum Subarray Sum (Non-Wrapping)**: Using Kadane's algorithm, we traverse the array to find the maximum sum of any contiguous subarray without considering the circular nature.
4. **Finding Minimum Subarray Sum**: Similarly, Kadane's algorithm is used to find the minimum sum of any contiguous subarray, which helps in determining the maximum wrapping subarray sum.
5. **Result Calculation**: 
   - If the maximum subarray sum (`best_max`) is non-positive,