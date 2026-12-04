To solve this problem, we need to find the longest strictly increasing subsequence (LIS) in a given sequence of integers. The sequence represents the heights of checkpoints along a trail, and the goal is to select as many checkpoints as possible such that each subsequent checkpoint is strictly higher than the previous one in the order they were encountered.

### Approach
The problem can be efficiently solved using a well-known algorithm for finding the longest increasing subsequence in O(n log n) time complexity. The approach involves maintaining a dynamic array `tails`, where each element `tails[i]` represents the smallest possible tail value of all increasing subsequences of length `i+1`. 

1. **Initialization**: Start with an empty list `tails`.
2. **Iterate through each element** in the input sequence:
   - For each element `x`, use binary search to find the position in `tails` where `x` can replace the first element that is greater than or equal to `x`. This ensures that we maintain the smallest possible tail values for each subsequence length.
   - If no such element is found (i.e., `x` is greater than all elements in `tails`), append `x` to `tails`, indicating the discovery of a longer increasing subsequence.
   - Otherwise, replace the found element with `x` to potentially allow for longer subsequences in the future.
3. **Result**: The length of `tails` at the end of the iteration gives the length of the longest strictly increasing subsequence.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    tails = []
    
    for x in arr:
        lo, hi = 0, len(tails)
        while lo < hi:
            mid = (lo + hi) // 2
            if tails[mid] < x:
                lo = mid + 1
            else:
                hi = mid
                
        if lo == len(tails):
            tails.append(x)
        else:
            tails[lo] = x
            
    print(len(tails))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of checkpoints `n`, followed by the sequence of checkpoint heights.
2. **Maintaining `tails` Array**: The `tails` array is initialized to store the smallest tail values of increasing subsequences of various lengths encountered so far.
3. **Binary Search for Efficient Updates**: For each checkpoint height `x`, binary search is used to find the position in `tails` where `x` can either replace an existing element (to maintain smaller tail values) or be appended (indicating a longer subsequence).
4. **Output Result**: After processing all checkpoints, the length of `tails` represents the length of the longest strictly increasing subsequence, which is printed as the result.

This approach efficiently computes the solution in O(n log n) time, making it suitable for large input sizes as specified in the problem constraints.