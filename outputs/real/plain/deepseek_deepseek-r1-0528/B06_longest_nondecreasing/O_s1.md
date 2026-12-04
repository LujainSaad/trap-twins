To solve this problem, we need to find the length of the longest strictly increasing subsequence (LIS) in a given sequence of numbers. A subsequence is derived by deleting some or no elements without changing the order of the remaining elements. The solution must efficiently handle large input sizes, up to 200,000 elements, which necessitates an optimal approach.

### Approach
The optimal approach involves using a dynamic programming technique combined with binary search to achieve an O(n log n) time complexity. Here's the step-by-step breakdown:

1. **Initialization**: Start with an empty list `tail`, which will store the smallest possible tail values for all increasing subsequences of various lengths encountered so far.
2. **Iterate through each element** in the input sequence:
   - If the current element is greater than the last element in `tail`, append it to `tail`. This extends the longest subsequence.
   - Otherwise, use binary search (via `bisect_left`) to find the position in `tail` where the current element can replace the first element that is greater than or equal to it. This ensures that `tail` maintains the smallest possible tail values, allowing for potential longer subsequences in the future.
3. **Output the length** of `tail` as it represents the length of the longest strictly increasing subsequence.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tail = []
    for x in arr:
        if not tail or x > tail[-1]:
            tail.append(x)
        else:
            idx = bisect.bisect_left(tail, x)
            tail[idx] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
- **Initialization**: The `tail` list starts empty. It will be built dynamically as we process each element in the input array.
- **Processing Elements**:
  - For each element `x` in the array:
    - If `tail` is empty or `x` is greater than the last element in `tail`, `x` is appended to `tail`. This means `x` can extend the current longest increasing subsequence.
    - If `x` is not greater than the last element, we find the smallest element in `tail` that is greater than or equal to `x` using binary search (`bisect_left`). This element is then replaced with `x`. This step ensures that `tail` remains sorted and contains the smallest possible tail values for all lengths of increasing subsequences encountered so far.
- **Result**: The length of `tail` at the end of processing all elements gives the length of the longest strictly increasing subsequence. This approach efficiently maintains potential candidates for the longest subsequence with optimal time complexity.