To solve the problem of finding the length of the longest non-decreasing subsequence in a given sequence of integers, we can utilize a dynamic programming approach combined with binary search for efficiency. The main idea is to maintain an array that helps us track the smallest possible tail values for subsequences of various lengths.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We will use a list called `tails` where `tails[i]` will store the smallest possible tail value of all increasing subsequences of length `i + 1`.

2. **Iterate through the sequence**: For each element in the input sequence, we will determine its position in the `tails` list using binary search. This will help us efficiently find where the current element can extend or replace an existing value in `tails`.

3. **Binary Search**: We can use the `bisect_right` function from the `bisect` module to find the position where the current element can be placed in the `tails` list. If the element is larger than all current tails, it extends the longest subsequence. If it can replace an existing tail, it helps maintain the smallest possible tail for that length.

4. **Result**: The length of the `tails` list at the end of the iteration will give us the length of the longest non-decreasing subsequence.

Here is the complete Python program implementing this approach:

```python
import sys
import bisect

def longest_non_decreasing_subsequence(n, sequence):
    if n == 0:
        return 0
    
    tails = []
    
    for num in sequence:
        # Find the index where num can be placed
        pos = bisect.bisect_right(tails, num)
        
        # If pos is equal to the length of tails, it means num is greater than
        # any element in tails and we can extend the size of tails
        if pos == len(tails):
            tails.append(num)
        else:
            # Otherwise, we replace the existing value with num
            tails[pos] = num
    
    # The length of tails is the length of the longest non-decreasing subsequence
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
- We read the input and parse the number of elements and the sequence itself.
- The `longest_non_decreasing_subsequence` function implements the logic described above.
- We use `bisect.bisect_right` to find the appropriate position for each number in the `tails` list.
- Finally, we print the length of the `tails` list, which represents the length of the longest non-decreasing subsequence.

### Complexity:
- The time complexity of this approach is \(O(n \log n)\), where \(n\) is the length of the input sequence. This is efficient enough given the constraints \(1 \leq n \leq 200,000\).