
To solve this problem, we need to find the length of the longest strictly increasing subsequence (LIS) in a given sequence of integers. A subsequence is derived by deleting zero or more elements without changing the order of the remaining elements. The solution must efficiently handle large input sizes, up to 200,000 elements, which necessitates an optimal approach.

### Approach
The optimal approach involves using a dynamic programming technique combined with binary search to achieve an O(n log n) time complexity. Here's the step-by-step breakdown:

1. **Initialization**: Start with an empty list `tail`, where `tail[i]` will store the smallest possible tail value for all increasing subsequences of length `i+1`.
2. **Iterate through each element** in the input sequence:
   - For each element `x`, use binary search (via `bisect_left`) to find the position `i` in `tail` where `x` can replace the first element that is greater than or equal to `x`.
   - If `x` is greater than all elements in `tail`, append it to `tail`, extending the length of the longest subsequence.
   - Otherwise, replace the element at position `i` in `tail` with `x`. This ensures that future elements can form longer subsequences by maintaining smaller tail values.
3. **Output the length** of `tail` as the result, which represents the length of the longest strictly increasing subsequence.

This approach efficiently maintains the `tail` list in a way that allows binary search operations, ensuring optimal performance for large inputs.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tail = []
    for x in arr:
        i = bisect.bisect_left(tail, x)
        if i == len(tail):
            tail.append(x)
        else:
            tail[i] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
- **Initialization**: The `tail` list starts empty, representing that initially, there are no subsequences.
- **Processing Elements**: For each element `x` in the input array:
  - **Binary Search**: The `bisect_left` function locates the position `i` in `tail` where `x` should be inserted to maintain a sorted order. This position `i` is the smallest index such that `tail[i] >= x`.
  - **Append or Replace**: If `i` is at the end of `tail`, `x` is appended, extending the longest subsequence. Otherwise, `tail[i]` is replaced with `x` to potentially allow longer subsequences in the future by keeping tail values as small as possible.
- **Result**: After processing all elements, the length of `tail` gives the length of the longest strictly increasing subsequence, which is printed as the result.

This method efficiently computes the solution in O(n log n) time, making it suitable for large input sizes. The space complexity is O(n) in the worst case, which is optimal for this problem.