Here's a complete Python 3 program that solves the problem of finding the length of the longest non-decreasing subsequence from a given sequence of integers. The program uses a dynamic programming approach with binary search for efficiency.

```python
import sys
import bisect

def longest_non_decreasing_subsequence(arr):
    if not arr:
        return 0
    
    # This will store the smallest tail for all increasing subsequences
    # of different lengths found so far.
    tails = []
    
    for num in arr:
        # Use binary search to find the first index in tails which is greater than num
        index = bisect.bisect_right(tails, num)
        
        # If index is equal to the length of tails, it means num is greater than
        # any element in tails, so we can extend the size of tails.
        if index == len(tails):
            tails.append(num)
        else:
            # Otherwise, we replace the found index with num
            tails[index] = num
    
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

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the length of the sequence, and the rest are the sequence elements.
  
2. **Longest Non-Decreasing Subsequence Function**:
   - We maintain a list `tails` where `tails[i]` holds the smallest possible tail value for all increasing subsequences of length `i + 1`.
   - For each number in the input sequence, we determine its position in `tails` using `bisect.bisect_right`, which gives us the index of the first element in `tails` that is greater than the current number.
   - If the index is equal to the length of `tails`, it means the current number is greater than all elements in `tails`, and we can append it.
   - If not, we replace the element at the found index with the current number, ensuring that `tails` remains sorted and contains the smallest possible values.

3. **Output**: Finally, the length of `tails` gives the length of the longest non-decreasing subsequence, which is printed as the output.

### Complexity:
- The time complexity of this approach is \(O(n \log n)\) due to the binary search for each element, making it efficient for the input size constraints.