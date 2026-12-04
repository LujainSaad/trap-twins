Here's a complete Python program that solves the problem of finding the length of the longest non-decreasing subsequence from a given sequence of integers. The program uses a dynamic programming approach combined with binary search for efficiency, allowing it to handle the upper limits of the input constraints effectively.

```python
import sys
import bisect

def longest_non_decreasing_subsequence(arr):
    # This will hold the smallest tail for all increasing subsequences of different lengths
    tails = []
    
    for value in arr:
        # Use binary search to find the index of the smallest number >= value
        idx = bisect.bisect_right(tails, value)
        
        # If idx is equal to the length of tails, it means value is greater than
        # any element in tails, so we can extend the size of tails
        if idx == len(tails):
            tails.append(value)
        else:
            # Otherwise, we replace the existing value with the current value
            tails[idx] = value
            
    # The length of tails is the length of the longest non-decreasing subsequence
    return len(tails)

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])  # Read the length of the sequence
    arr = list(map(int, data[1:n+1]))  # Read the sequence itself
    
    result = longest_non_decreasing_subsequence(arr)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the number of integers, and the rest are the integers themselves.

2. **Longest Non-Decreasing Subsequence Function**:
   - We maintain a list `tails` where each element at index `i` represents the smallest possible tail value of all increasing subsequences of length `i + 1`.
   - For each number in the input array, we use `bisect.bisect_right` to find the position where this number can fit in the `tails` list. This function returns the index of the first element in `tails` that is greater than the current number.
   - If the index is equal to the length of `tails`, it means the current number is larger than any element in `tails`, and we can append it to `tails`.
   - If not, we replace the existing value at that index with the current number, ensuring that we maintain the smallest possible tail values.

3. **Output**: Finally, the length of the `tails` list gives us the length of the longest non-decreasing subsequence, which we print as the result.

This solution is efficient with a time complexity of O(n log n), making it suitable for the input limits specified in the problem.