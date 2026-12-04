To solve the problem of finding the length of the longest non-decreasing subsequence in a given sequence of integers, we can utilize a dynamic programming approach combined with binary search for efficiency. The key idea is to maintain a list that represents the smallest possible tail values for subsequences of various lengths.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We will maintain a list called `tails` where `tails[i]` will store the smallest possible tail value of all increasing subsequences of length `i + 1`.

2. **Iterate through the sequence**: For each number in the sequence, we will determine its position in the `tails` list using binary search. This will help us efficiently find where to place the current number.

3. **Binary Search**: If the current number can extend the longest subsequence found so far, we append it to `tails`. If it can replace an existing value (to maintain the smallest possible tail), we update the appropriate position in `tails`.

4. **Result**: The length of the `tails` list at the end of the iteration will give us the length of the longest non-decreasing subsequence.

Here's the complete Python program implementing this approach:

```python
import sys
import bisect

def longest_non_decreasing_subsequence(sequence):
    tails = []
    
    for number in sequence:
        # Use bisect_right to find the position to replace or extend
        pos = bisect.bisect_right(tails, number)
        
        # If pos is equal to the length of tails, it means we can extend the sequence
        if pos == len(tails):
            tails.append(number)
        else:
            # Otherwise, we replace the existing value to maintain the smallest tail
            tails[pos] = number
            
    return len(tails)

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    sequence = list(map(int, data[1:n+1]))
    
    result = longest_non_decreasing_subsequence(sequence)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially given the constraints.
- The `longest_non_decreasing_subsequence` function implements the logic to find the length of the longest non-decreasing subsequence using the `tails` list and binary search.
- The `bisect_right` function from the `bisect` module is used to find the correct position for the current number in the `tails` list.
- Finally, we print the length of the `tails` list, which represents the length of the longest non-decreasing subsequence.

### Complexity:
- The time complexity of this approach is \(O(n \log n)\), where \(n\) is the length of the input sequence. This is efficient enough given the constraints \(1 \leq n \leq 200,000\).