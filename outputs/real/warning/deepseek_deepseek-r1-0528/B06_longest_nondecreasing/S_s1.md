To solve this problem, we need to find the longest strictly increasing subsequence (LIS) in a given list of integers. The sequence must be strictly increasing, meaning each subsequent element must be greater than the previous one. The challenge is to compute this efficiently given the constraints where the input size can be as large as 200,000 elements.

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence of strictly increasing numbers from the given list. The key insight is that a naive approach checking all possible subsequences would be too slow (O(n^2)), which is infeasible for large inputs.
2. **Efficient Algorithm**: We use an optimized approach that leverages binary search to achieve O(n log n) time complexity. The algorithm maintains a dynamic array `tail` where `tail[i]` represents the smallest possible tail value for all increasing subsequences of length `i+1`.
3. **Algorithm Steps**:
   - Initialize an empty list `tail`.
   - Iterate over each number in the input list.
   - For each number, use binary search (via `bisect_left`) to find the position in `tail` where the number can be placed such that it maintains the strictly increasing property.
   - If the number is greater than all elements in `tail`, append it to `tail`, extending the length of the longest subsequence.
   - Otherwise, replace the first element in `tail` that is greater than or equal to the current number. This replacement ensures that future numbers can potentially form longer subsequences.
4. **Result Extraction**: The length of the `tail` list at the end of the iteration gives the length of the longest strictly increasing subsequence.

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
- **Initialization**: The input is read, including the number of checkpoints `n` and the list of heights `arr`.
- **Dynamic Array `tail`**: This array keeps track of the smallest tail values for increasing subsequences of various lengths. Initially, it is empty.
- **Iteration and Binary Search**: For each height in `arr`:
  - The position `i` where the current height `x` should be inserted in `tail` is found using binary search (`bisect_left`). This position is the smallest index where `tail[i] >= x`.
  - If `i` is at the end of `tail`, `x` is appended to `tail`, indicating a longer subsequence is found.
  - Otherwise, `tail[i]` is updated to `x`, which helps in maintaining the smallest possible tail values for future extensions.
- **Output**: The length of `tail` after processing all elements gives the length of the longest strictly increasing subsequence, which is printed as the result.

This approach efficiently computes the solution in O(n log n) time, making it suitable for large input sizes. The space complexity is O(n) in the worst case, which is optimal for the given constraints.