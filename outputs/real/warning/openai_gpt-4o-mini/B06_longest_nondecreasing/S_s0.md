To solve the problem of finding the largest number of checkpoints that a climber can choose such that each chosen checkpoint is strictly higher than the previous one, we can utilize a greedy algorithm with binary search. This approach is efficient and suitable given the constraints.

### Problem Breakdown
1. **Input Constraints**:
   - We have up to 200,000 checkpoints.
   - Each checkpoint height can be as large as 1 billion.

2. **Output Requirement**:
   - We need to find the length of the longest strictly increasing subsequence (LIS) of the heights.

### Approach
- We can maintain a list that will help us track the smallest possible tail values for increasing subsequences of various lengths.
- For each height in the input:
  - Use binary search to determine where this height can fit in the current list of tails.
  - If it can extend the list, we append it.
  - If it can replace an existing value (to maintain the smallest possible tail), we update that position.

This method ensures that we efficiently build our list of tails in O(n log n) time complexity, which is suitable for the input size.

### Implementation
Here's the complete Python program that implements the above logic:

```python
import sys
import bisect

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    heights = list(map(int, data[1:n+1]))
    
    if n == 0:
        print(0)
        return
    
    # This will store the smallest tail for all increasing subsequences
    tails = []
    
    for height in heights:
        # Use binary search to find the insertion point
        pos = bisect.bisect_right(tails, height)
        
        # If pos is equal to the length of tails, it means we can extend the sequence
        if pos == len(tails):
            tails.append(height)
        else:
            # Otherwise, we replace the existing value with the current height
            tails[pos] = height
    
    # The length of tails is the length of the longest increasing subsequence
    print(len(tails))

if __name__ == "__main__":
    main()
```

### Explanation of the Code
1. **Input Handling**: We read all input at once and split it into manageable parts.
2. **Binary Search**: We use `bisect.bisect_right` to find the position where the current height can be placed in the `tails` list.
3. **Updating Tails**: Depending on the position found:
   - If it extends the list, we append the height.
   - If it replaces an existing value, we update that position to maintain the smallest possible tail.
4. **Output**: Finally, we print the length of the `tails` list, which represents the length of the longest strictly increasing subsequence.

This solution is efficient and handles the maximum constraints comfortably.