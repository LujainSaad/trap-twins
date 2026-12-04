To solve the problem of finding the largest number of checkpoints that a climber can choose such that each chosen checkpoint is strictly higher than the previous one, we can utilize a greedy approach combined with binary search. This is akin to finding the length of the longest increasing subsequence (LIS) in the sequence of heights.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Problem**: We need to select checkpoints such that each selected checkpoint has a height greater than the last selected one. The goal is to maximize the number of selected checkpoints.

2. **Using a List for the Longest Increasing Subsequence**: We can maintain a list that will help us track the smallest possible tail values for increasing subsequences of different lengths. This list will not necessarily represent the actual subsequence but will help us determine the length of the longest increasing subsequence efficiently.

3. **Binary Search for Efficiency**: For each height in the input, we will use binary search to find the position in our list where this height can either extend the list or replace an existing value. This ensures that our approach runs in O(n log n) time, which is efficient enough given the constraints.

4. **Implementation**: We will read the input, process the heights, and maintain our list of tails. The length of this list at the end will give us the length of the longest increasing subsequence.

Here is the complete Python program implementing the above logic:

```python
import sys
import bisect

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    heights = list(map(int, data[1:n+1]))
    
    # This will store the smallest tail for all increasing subsequences of different lengths
    lis_tails = []
    
    for height in heights:
        # Use binary search to find the insertion point
        pos = bisect.bisect_right(lis_tails, height)
        
        # If pos is equal to the length of lis_tails, it means we can extend our list
        if pos == len(lis_tails):
            lis_tails.append(height)
        else:
            # Otherwise, we replace the existing value with the current height
            lis_tails[pos] = height
    
    # The length of lis_tails is the length of the longest increasing subsequence
    print(len(lis_tails))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once and split it into manageable parts.
- We initialize an empty list `lis_tails` to keep track of the smallest tail values for increasing subsequences.
- For each height, we determine where it fits in the `lis_tails` using `bisect.bisect_right`, which gives us the position to either extend or replace.
- Finally, we print the length of `lis_tails`, which represents the maximum number of checkpoints that can be chosen.

### Complexity:
- **Time Complexity**: O(n log n) due to the binary search for each of the n heights.
- **Space Complexity**: O(n) in the worst case for storing the `lis_tails` list. 

This solution efficiently handles the problem within the given constraints.