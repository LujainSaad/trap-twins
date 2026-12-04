To solve this problem, we need to find the longest strictly increasing subsequence (LIS) in a given sequence of integers. The sequence is processed in the order it is given, and each element in the subsequence must be strictly greater than the previous one. The challenge is to compute this efficiently given the constraints (n ≤ 2·10^5), which rules out the O(n^2) dynamic programming approach.

### Approach
The optimal approach involves using a greedy algorithm combined with binary search to achieve an O(n log n) time complexity. Here's the step-by-step breakdown:

1. **Initialization**: Start with an empty list `tail` which will store the smallest possible tail values for all increasing subsequences of various lengths encountered so far.
2. **Iterate through each element** in the input array:
   - If the current element is greater than the last element in `tail`, append it to `tail`. This extends the longest subsequence.
   - Otherwise, use binary search to find the smallest element in `tail` that is greater than or equal to the current element. Replace this element with the current element. This step ensures that future elements can extend the subsequence more effectively by keeping the tail values as small as possible.
3. **Result**: The length of `tail` at the end of the iteration gives the length of the longest strictly increasing subsequence.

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
- **Initialization**: The `tail` list starts empty. This list will dynamically store the smallest tail values for increasing subsequences of different lengths.
- **Processing Elements**: For each element `x` in the input array:
  - If `tail` is empty or `x` is greater than the last element in `tail`, `x` is appended to `tail`. This means `x` can extend the current longest subsequence.
  - If `x` is not greater than the last element, we find the position in `tail` where `x` can replace the first element that is greater than or equal to `x` using binary search (`bisect_left`). This maintains the smallest possible tail values, allowing future elements to potentially form longer subsequences.
- **Result**: The length of `tail` after processing all elements is the length of the longest strictly increasing subsequence. This approach efficiently computes the result in O(n log n) time, which is optimal for large input sizes.