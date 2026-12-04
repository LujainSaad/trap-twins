To solve the problem of finding the length of the longest non-decreasing subsequence in a given sequence of integers, we can utilize a dynamic programming approach combined with binary search for efficiency. The goal is to maintain a list that represents the smallest possible tail values for subsequences of various lengths.

Here's a complete Python program that implements this solution:

```python
import sys
import bisect

def longest_non_decreasing_subsequence(arr):
    if not arr:
        return 0
    
    # This will store the smallest tail for all increasing subsequences of different lengths
    tails = []
    
    for num in arr:
        # Use binary search to find the first index in tails that is greater than num
        index = bisect.bisect_right(tails, num)
        
        # If index is equal to the length of tails, it means num is greater than all elements in tails
        if index == len(tails):
            tails.append(num)
        else:
            tails[index] = num  # Replace the existing value with num
    
    return len(tails)

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])  # Read the size of the sequence
    arr = list(map(int, data[1:n+1]))  # Read the sequence itself
    
    result = longest_non_decreasing_subsequence(arr)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the size of the sequence, and the rest are the elements of the sequence.

2. **Longest Non-Decreasing Subsequence Function**:
   - We maintain a list called `tails` where `tails[i]` will hold the smallest possible tail value for all increasing subsequences of length `i + 1`.
   - For each number in the input array, we use `bisect.bisect_right` to find the position in the `tails` list where the current number can either extend the list or replace an existing value to maintain the smallest possible tail.
   - If the number is larger than all elements in `tails`, it extends the list. Otherwise, it replaces the existing value at the found index.

3. **Output**: Finally, the length of the `tails` list, which represents the length of the longest non-decreasing subsequence, is printed.

### Complexity:
- The time complexity of this approach is \(O(n \log n)\), where \(n\) is the number of elements in the input sequence. This is efficient enough given the constraints \(1 \leq n \leq 200,000\).