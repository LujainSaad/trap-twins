Here is a complete Python 3 program that solves the problem of finding the length of the longest non-decreasing subsequence in a given sequence of integers. The program reads input from standard input and outputs the result to standard output.

```python
def longest_non_decreasing_subsequence(arr):
    from bisect import bisect_right
    
    # This will hold the smallest tail for all increasing subsequences of different lengths
    tails = []
    
    for x in arr:
        # Use binary search to find the insertion point
        pos = bisect_right(tails, x)
        # If pos is equal to the length of tails, it means x is greater than all elements in tails
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x  # Replace the found position with x
    
    # The length of tails will be the length of the longest non-decreasing subsequence
    return len(tails)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])  # Read the length of the sequence
    arr = list(map(int, data[1:n+1]))  # Read the sequence itself
    
    result = longest_non_decreasing_subsequence(arr)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the size of the sequence, and the rest are the elements of the sequence.
  
2. **Longest Non-Decreasing Subsequence Logic**:
   - We use a list `tails` to keep track of the smallest tail values for all increasing subsequences of different lengths.
   - For each element in the input array, we determine where it can fit in the `tails` list using `bisect_right`, which gives us the position to insert the element while maintaining the order.
   - If the position is equal to the length of `tails`, it means the current element is greater than all elements in `tails`, so we append it.
   - If not, we replace the element at that position with the current element, which ensures that we maintain the smallest possible tail for subsequences of that length.

3. **Output**: Finally, the length of the `tails` list is printed, which represents the length of the longest non-decreasing subsequence.

### Complexity:
- The time complexity of this solution is O(n log n) due to the binary search operations, making it efficient for the input size constraints.