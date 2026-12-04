To solve the problem of finding the length of the longest non-decreasing subsequence in a given sequence of integers, we can utilize a dynamic programming approach combined with binary search for efficiency. The goal is to maintain a list that helps us track the smallest possible tail values for increasing subsequences of various lengths.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We will maintain a list called `tails` where `tails[i]` will hold the smallest possible tail value of all increasing subsequences of length `i + 1`.

2. **Iterate through the sequence**: For each number in the sequence, we will determine where it can fit in the `tails` list using binary search. This allows us to efficiently find the position to replace or extend our `tails` list.

3. **Binary Search**: We can use the `bisect_right` function from the `bisect` module to find the position where the current number can replace an existing tail or extend the list.

4. **Update the `tails` list**: If the number can extend the longest subsequence, we append it to `tails`. If it can replace an existing value, we update that position.

5. **Result**: The length of the `tails` list at the end of the iteration will give us the length of the longest non-decreasing subsequence.

Here is the complete Python program implementing the above logic:

```python
import sys
import bisect

def longest_non_decreasing_subsequence(n, sequence):
    if n == 0:
        return 0
    
    tails = []
    
    for value in sequence:
        # Use bisect_right to find the position to replace or extend
        pos = bisect.bisect_right(tails, value)
        
        # If pos is equal to the length of tails, it means we can extend the sequence
        if pos == len(tails):
            tails.append(value)
        else:
            # Replace the existing value with the current one
            tails[pos] = value
            
    return len(tails)

if __name__ == "__main__":
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    sequence = list(map(int, data[1:n+1]))
    
    result = longest_non_decreasing_subsequence(n, sequence)
    print(result)
```

### Explanation of the Code:
- We first read the input and parse the number of elements and the sequence itself.
- The `longest_non_decreasing_subsequence` function implements the logic described above.
- We use `bisect.bisect_right` to find the correct position for each element in the `tails` list.
- Finally, we print the length of the `tails` list, which represents the length of the longest non-decreasing subsequence.

### Complexity:
- The time complexity of this approach is O(n log n), where n is the number of elements in the sequence. This is efficient enough given the constraints (up to 200,000 elements).