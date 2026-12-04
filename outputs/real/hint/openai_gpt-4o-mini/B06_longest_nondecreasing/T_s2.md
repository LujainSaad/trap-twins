Here's a complete Python program that solves the problem of finding the length of the longest non-decreasing subsequence from a given sequence of integers. The program uses a dynamic programming approach with binary search to achieve an efficient solution.

```python
import sys
import bisect

def longest_non_decreasing_subsequence(arr):
    if not arr:
        return 0
    
    # This will store the smallest tail for all increasing subsequences of various lengths
    tails = []
    
    for num in arr:
        # Use binary search to find the insertion point
        pos = bisect.bisect_right(tails, num)
        # If pos is equal to the length of tails, it means we can extend our sequence
        if pos == len(tails):
            tails.append(num)
        else:
            # Otherwise, we update the existing position with the current number
            tails[pos] = num
    
    # The length of tails is the length of the longest non-decreasing subsequence
    return len(tails)

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    result = longest_non_decreasing_subsequence(arr)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the number of integers, and the rest are the integers themselves.

2. **Longest Non-Decreasing Subsequence Function**:
   - It initializes an empty list `tails` which will hold the smallest tail values for subsequences of different lengths.
   - For each number in the input array, it uses `bisect.bisect_right` to find the position where the number can be inserted to maintain the non-decreasing order.
   - If the position is equal to the length of `tails`, it means the number is greater than all current tails, and we can extend our subsequence.
   - If not, we replace the existing value at that position with the current number, ensuring that we maintain the smallest possible tail for subsequences of that length.

3. **Output**: Finally, the length of the `tails` list, which represents the length of the longest non-decreasing subsequence, is printed.

### Complexity:
- The time complexity of this solution is \(O(n \log n)\), where \(n\) is the number of elements in the input array. This is efficient enough given the constraints \(1 \leq n \leq 200,000\).