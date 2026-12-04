To solve this problem, we need to find the maximum sum of any non-empty contiguous subarray (also known as a stretch) within a given array of integers. The solution efficiently computes this using Kadane's algorithm, which processes the array in a single pass, making it optimal for large input sizes.

### Approach
1. **Problem Analysis**: The problem requires finding the maximum sum of any contiguous subarray in an array of integers. The array can contain both positive and negative integers, and the solution must efficiently handle large input sizes (up to 200,000 elements).
2. **Intuition**: Kadane's algorithm is well-suited for this problem because it efficiently computes the maximum subarray sum in linear time (O(n)) by dynamically tracking the maximum sum ending at each position in the array.
3. **Algorithm Selection**: Kadane's algorithm works by iterating through the array and, for each element, deciding whether to start a new subarray at the current element or extend the previous subarray. The algorithm maintains two variables:
   - `max_ending_here`: Tracks the maximum sum of the subarray ending at the current position.
   - `max_so_far`: Tracks the overall maximum subarray sum encountered during the traversal.
4. **Complexity Analysis**: The algorithm processes each element exactly once, resulting in a time complexity of O(n), which is optimal for the given constraints. The space complexity is O(1) since only a few variables are used.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    
    max_ending_here = a[0]
    max_so_far = a[0]
    
    for i in range(1, n):
        max_ending_here = max(a[i], max_ending_here + a[i])
        if max_ending_here > max_so_far:
            max_so_far = max_ending_here
            
    print(max_so_far)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the large possible input size. The first value is the number of elements `n`, followed by the array elements.
2. **Initialization**: The variables `max_ending_here` and `max_so_far` are initialized to the first element of the array. These variables will track the maximum subarray sum ending at the current position and the overall maximum sum encountered, respectively.
3. **Iteration**: The algorithm iterates through the array starting from the second element. For each element, it calculates the maximum subarray sum ending at the current position by comparing the element itself with the sum of the element and the maximum subarray sum ending at the previous position (`max_ending_here + a[i]`). The larger of these two values becomes the new `max_ending_here`.
4. **Updating Maximum**: If the current `max_ending_here` exceeds `max_so_far`, the latter is updated to reflect the new maximum subarray sum found.
5. **Output**: After processing all elements, the value of `max_so_far` is printed, representing the maximum sum of any contiguous subarray in the input array.

This approach efficiently computes the solution in linear time with constant space, making it ideal for large input sizes as specified in the problem constraints.