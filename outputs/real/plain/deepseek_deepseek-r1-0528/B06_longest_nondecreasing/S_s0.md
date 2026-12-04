To solve this problem, we need to find the length of the longest strictly increasing subsequence (LIS) in a given sequence of integers. The sequence is provided as input, and the solution must efficiently compute the result given the constraints (up to 200,000 elements).

### Approach
The approach involves using an optimized algorithm to compute the LIS length in O(n log n) time complexity. The classic dynamic programming solution for LIS runs in O(n²), which is infeasible for large inputs. Instead, we use a method that maintains a list of tail values for increasing subsequences of various lengths. Here's the step-by-step breakdown:

1. **Initialization**: Start with an empty list `tail` to store the smallest tail values of increasing subsequences of different lengths.
2. **Iterate through each element** in the input sequence:
   - For each element `x`, use binary search (via `bisect_left`) to find the position in `tail` where `x` can be placed such that all elements before it are smaller than `x`.
   - If `x` is larger than all elements in `tail`, append it to `tail`, extending the length of the longest subsequence by 1.
   - Otherwise, replace the first element in `tail` that is greater than or equal to `x` with `x`. This ensures that future elements can form longer subsequences by maintaining smaller tail values where possible.
3. **Result**: The length of `tail` at the end of the iteration gives the length of the longest strictly increasing subsequence.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tail = []
    for x in arr:
        idx = bisect.bisect_left(tail, x)
        if idx == len(tail):
            tail.append(x)
        else:
            tail[idx] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
- **Binary Search for Efficiency**: The `bisect_left` function efficiently finds the insertion point for `x` in the `tail` list in logarithmic time. This allows each element to be processed in O(log n) time, leading to an overall O(n log n) time complexity.
- **Maintaining Tail Values**: The `tail` list is maintained such that each element represents the smallest tail value of an increasing subsequence of a specific length. By updating this list dynamically, we ensure that it always holds the optimal values for extending subsequences.
- **Handling Strictly Increasing Sequences**: The algorithm ensures that each subsequent element in the subsequence is strictly greater than the previous one by replacing elements in `tail` only when a smaller or equal value is encountered, which helps in potentially forming longer subsequences later.

This approach efficiently computes the length of the longest strictly increasing subsequence by leveraging dynamic updates and binary search, making it suitable for large input sizes.