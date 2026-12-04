To solve this problem, we need to find the length of the longest strictly increasing subsequence (LIS) in a given sequence of integers. A subsequence is derived by deleting zero or more elements from the original sequence without changing the order of the remaining elements. The solution must efficiently handle large input sizes (up to 200,000 elements) within optimal time complexity.

### Approach
The approach involves using an efficient algorithm known as the "patience sorting" method, which runs in O(n log n) time. Here's the step-by-step breakdown:

1. **Initialization**: Start with an empty list `tails`, where `tails[i]` will store the smallest possible tail value of all increasing subsequences of length `i+1`.
2. **Iterate through each element** in the input sequence:
   - If `tails` is empty or the current element is greater than the last element in `tails`, append the current element to `tails`.
   - Otherwise, use binary search to find the position in `tails` where the current element can replace the first element that is greater than or equal to it. This replacement helps in maintaining the smallest possible tail values for each subsequence length, allowing longer subsequences to be formed in the future.
3. **Output the result**: The length of `tails` at the end of the iteration gives the length of the longest strictly increasing subsequence.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tails = []
    
    for x in arr:
        if not tails or x > tails[-1]:
            tails.append(x)
        else:
            idx = bisect.bisect_left(tails, x)
            tails[idx] = x
            
    print(len(tails))

if __name__ == '__main__':
    main()
```

### Explanation
- **Initialization**: The `tails` list starts empty. This list will dynamically store the smallest tail values for increasing subsequences of various lengths.
- **Processing Elements**: For each element in the input array:
  - If `tails` is empty or the current element is larger than the last element in `tails`, it can extend the longest subsequence, so it's appended to `tails`.
  - If the current element is not larger, we find the position in `tails` where this element can replace an existing element. This position is found using binary search (`bisect_left`), ensuring that `tails` remains sorted and contains the smallest possible tail values for each subsequence length.
- **Result**: The length of `tails` after processing all elements represents the length of the longest strictly increasing subsequence. This approach efficiently maintains potential subsequences and ensures optimal performance with O(n log n) time complexity. 

This method efficiently handles large inputs by leveraging binary search to maintain the smallest tail values, thus optimizing the subsequence formation process. The solution is both time-efficient and straightforward, adhering to the problem constraints.