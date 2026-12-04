To solve the problem of finding the largest number of checkpoints that a climber can choose such that each chosen checkpoint is strictly higher than the previous one, we can utilize a greedy algorithm approach. This problem is essentially about finding the length of the longest increasing subsequence (LIS) in the given list of heights.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Problem**: We need to select checkpoints in such a way that each selected checkpoint is strictly higher than the last selected one. This means we are looking for a subsequence of the heights that is strictly increasing.

2. **Input and Output**: We will read the number of checkpoints and their respective heights. The output will be the length of the longest strictly increasing subsequence.

3. **Efficient Algorithm**: A naive O(n^2) approach would involve checking all pairs of checkpoints, which is inefficient for large inputs (up to 200,000). Instead, we can use a more efficient O(n log n) approach using binary search:
   - We maintain an array `lis` where `lis[i]` will store the smallest possible tail value for all increasing subsequences of length `i + 1`.
   - For each height in the input, we use binary search to determine where it can fit in the `lis` array. If it can extend the largest subsequence, we append it; otherwise, we replace an existing value to maintain the smallest possible tail.

4. **Implementation**: We will implement this logic in Python.

Here is the complete Python program:

```python
import sys
import bisect

def longest_increasing_subsequence(heights):
    lis = []
    for height in heights:
        pos = bisect.bisect_left(lis, height)
        if pos == len(lis):
            lis.append(height)
        else:
            lis[pos] = height
    return len(lis)

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    heights = list(map(int, data[1:n+1]))
    
    result = longest_increasing_subsequence(heights)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially with large data sizes.
- The `longest_increasing_subsequence` function uses the `bisect` module to maintain the `lis` array efficiently.
- The `bisect_left` function finds the position where the current height can be inserted to maintain the sorted order of `lis`.
- If the position is equal to the length of `lis`, it means the current height is greater than all elements in `lis`, and we can extend our increasing subsequence.
- Finally, we print the length of the `lis`, which represents the maximum number of checkpoints that can be chosen.

This solution is efficient and works well within the problem's constraints.