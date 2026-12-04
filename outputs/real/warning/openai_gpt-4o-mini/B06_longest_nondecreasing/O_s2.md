To solve the problem of finding the length of the longest strictly increasing subsequence from a given sequence of integers, we can utilize a well-known algorithm that employs binary search for efficiency. The approach we'll take is based on maintaining an array that represents the smallest possible tail values for increasing subsequences of various lengths.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We'll maintain a list called `tails` where `tails[i]` will hold the smallest tail value of all increasing subsequences of length `i + 1`.

2. **Iterate through the sequence**: For each number in the input sequence, we will determine its position in the `tails` list using binary search. This position tells us where this number can extend or replace an existing subsequence.

3. **Binary Search**: We can use the `bisect` module in Python, specifically `bisect_left`, to find the appropriate index in the `tails` list. If the number is larger than all current tails, it extends the longest subsequence. If it can replace an existing tail, it does so to maintain the smallest possible tail values.

4. **Result**: The length of the `tails` list at the end of the process will give us the length of the longest increasing subsequence.

Here's the complete Python program implementing this logic:

```python
import sys
import bisect

def longest_increasing_subsequence_length(sequence):
    if not sequence:
        return 0
    
    tails = []
    
    for num in sequence:
        # Find the index of the smallest number >= num
        pos = bisect.bisect_left(tails, num)
        
        # If pos is equal to the length of tails, it means num is greater than all elements in tails
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num  # Replace the found position with num
    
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
- We read all input at once for efficiency, especially given the constraints.
- The `longest_increasing_subsequence_length` function implements the logic for finding the length of the longest increasing subsequence using the `tails` list and binary search.
- The `main` function handles input parsing and output.

### Complexity:
- **Time Complexity**: O(n log n), where n is the length of the input sequence. This is due to the binary search operation for each element.
- **Space Complexity**: O(n) in the worst case for the `tails` list, but typically it will be much smaller than n depending on the input sequence.

This solution is efficient and works well within the provided constraints.