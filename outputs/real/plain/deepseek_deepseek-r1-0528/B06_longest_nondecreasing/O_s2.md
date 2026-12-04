To solve this problem, we need to find the length of the longest strictly increasing subsequence in a given sequence of integers. A subsequence is derived by deleting some or no elements without changing the order of the remaining elements. The solution must efficiently handle large input sizes (up to 200,000 elements) within feasible time complexity.

### Approach
The approach involves using a dynamic programming technique combined with binary search to optimize the solution. The key idea is to maintain a list where each element represents the smallest possible tail value for all increasing subsequences of a given length encountered so far. This allows us to efficiently determine the longest possible increasing subsequence by processing each element in the sequence and updating our list accordingly.

1. **Initialization**: Start with an empty list `tails` to store the tail values of increasing subsequences.
2. **Iterate through each element** in the input sequence:
   - For each element, use binary search (via `bisect_left`) to find the position in `tails` where the element can be placed. This position is the first index where the element is greater than or equal to the current value in `tails`.
   - If the position is at the end of `tails`, append the element to `tails` (indicating a longer subsequence is found).
   - Otherwise, replace the element at the found position in `tails` with the current element (to maintain the smallest possible tail value for that subsequence length).
3. **Result**: The length of `tails` at the end of processing all elements gives the length of the longest strictly increasing subsequence.

This approach efficiently computes the result in O(n log n) time, where n is the number of elements in the input sequence, making it suitable for large inputs.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tails = []
    for x in arr:
        idx = bisect.bisect_left(tails, x)
        if idx == len(tails):
            tails.append(x)
        else:
            tails[idx] = x
            
    print(len(tails))

if __name__ == "__main__":
    main()
```

### Explanation
- **Initialization**: The `tails` list starts empty, representing that no subsequences have been processed yet.
- **Processing Elements**: For each element in the input array:
  - **Binary Search**: The `bisect_left` function locates the insertion point in `tails` for the current element to maintain sorted order. This helps in determining whether the current element can extend an existing subsequence or start a new one.
  - **Update `tails`**: If the insertion point is at the end of `tails`, the current element extends the longest subsequence found so far. Otherwise, it replaces an existing element in `tails` to potentially allow for longer subsequences in the future by keeping tail values as small as possible.
- **Result**: After processing all elements, the length of `tails` reflects the length of the longest strictly increasing subsequence, which is printed as the result.

This method efficiently tracks the longest increasing subsequence by leveraging binary search to maintain optimal tail values, ensuring optimal performance even for large input sizes.