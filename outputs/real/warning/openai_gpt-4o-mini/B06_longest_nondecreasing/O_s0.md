To solve the problem of finding the length of the longest strictly increasing subsequence from a given sequence of integers, we can utilize a well-known algorithm that operates efficiently in O(n log n) time complexity. This approach involves using a dynamic list to keep track of the smallest possible tail values for increasing subsequences of various lengths.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We will maintain a list called `tails` where `tails[i]` will represent the smallest tail value of all increasing subsequences of length `i+1`.

2. **Iterate through the sequence**: For each number in the sequence, we will determine its position in the `tails` list using binary search. This helps us find the location where the current number can either extend an existing subsequence or replace an existing tail value to maintain the smallest possible tail.

3. **Update the `tails` list**: If the current number is larger than the largest value in `tails`, we append it. If it can replace an existing value, we update that position.

4. **Result**: The length of the `tails` list at the end of the iteration will give us the length of the longest increasing subsequence.

Here is the complete Python code implementing this approach:

```python
import sys
import bisect

def longest_increasing_subsequence_length(sequence):
    tails = []
    
    for num in sequence:
        pos = bisect.bisect_right(tails, num)
        if pos < len(tails):
            tails[pos] = num
        else:
            tails.append(num)
    
    return len(tails)

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    sequence = list(map(int, data[1:n+1]))
    
    result = longest_increasing_subsequence_length(sequence)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input using `sys.stdin.read` for efficiency, especially given the constraints.
- The `longest_increasing_subsequence_length` function implements the logic to find the length of the longest increasing subsequence using a `tails` list and binary search.
- The `bisect_right` function from the `bisect` module is used to find the appropriate position to either replace an existing tail or append a new number.
- Finally, the result is printed, which is the length of the longest increasing subsequence.

### Complexity:
- **Time Complexity**: O(n log n), where n is the length of the input sequence. This is due to the binary search operation for each element.
- **Space Complexity**: O(n) in the worst case for the `tails` list.

This solution efficiently handles the constraints provided in the problem statement.