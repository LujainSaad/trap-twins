Here's a complete Python program that solves the problem of finding the length of the longest strictly increasing subsequence in a given sequence of integers. The program uses a dynamic programming approach with binary search to achieve an efficient solution.

```python
import sys
import bisect

def longest_increasing_subsequence(arr):
    if not arr:
        return 0
    
    # This will store the smallest tail for all increasing subsequences
    # of different lengths found so far
    tails = []
    
    for num in arr:
        # Use binary search to find the insertion point
        pos = bisect.bisect_left(tails, num)
        
        # If pos is equal to the length of tails, it means num is greater
        # than any element in tails, so we can extend the largest subsequence
        if pos == len(tails):
            tails.append(num)
        else:
            # Otherwise, we replace the existing value with num
            tails[pos] = num
            
    return len(tails)

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])  # Read the length of the sequence
    arr = list(map(int, data[1:n+1]))  # Read the sequence itself
    
    result = longest_increasing_subsequence(arr)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the number of elements `n`, and the rest are the elements of the sequence.

2. **Longest Increasing Subsequence Function**:
   - We maintain a list `tails` where `tails[i]` holds the smallest tail value of all increasing subsequences of length `i + 1`.
   - For each number in the input array, we determine its position in the `tails` list using `bisect.bisect_left`, which gives us the index where the number can replace an existing value or extend the list.
   - If the number is larger than all current tails, it extends the longest subsequence. Otherwise, it replaces an existing tail value to maintain the smallest possible tail for that length.

3. **Output**: Finally, the length of the `tails` list, which represents the length of the longest increasing subsequence, is printed.

### Complexity:
- The time complexity of this solution is \(O(n \log n)\), which is efficient enough given the constraints \(1 \leq n \leq 200,000\).