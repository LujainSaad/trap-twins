Here's a complete Python program that solves the problem of finding the length of the longest strictly increasing subsequence from a given sequence of integers. The program uses a dynamic programming approach with binary search for efficiency, allowing it to handle the upper limits of the input constraints.

```python
import sys
import bisect

def longest_increasing_subsequence(arr):
    if not arr:
        return 0
    
    # This will store the smallest tail for all increasing subsequences
    # of different lengths found so far.
    tails = []
    
    for num in arr:
        # Use binary search to find the insertion point
        pos = bisect.bisect_left(tails, num)
        
        # If pos is equal to the length of tails, it means num is greater
        # than any element in tails, so we can extend the largest subsequence.
        if pos == len(tails):
            tails.append(num)
        else:
            # Otherwise, we replace the existing value with num
            tails[pos] = num
            
    return len(tails)

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    arr = list(map(int, data[1].split()))
    
    result = longest_increasing_subsequence(arr)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of elements, and the second line contains the sequence of integers.

2. **Longest Increasing Subsequence Function**:
   - The function `longest_increasing_subsequence` initializes an empty list `tails` which will store the smallest tail values of increasing subsequences found so far.
   - For each number in the input array, it uses `bisect.bisect_left` to find the position where the number can be inserted to maintain the sorted order of `tails`.
   - If the position is equal to the length of `tails`, it means the number is larger than any current tail, and we can extend the subsequence.
   - If not, we replace the existing tail value at that position with the current number, which helps in maintaining the smallest possible tail values.

3. **Output**: Finally, the length of the `tails` list, which represents the length of the longest increasing subsequence, is printed.

### Complexity:
- The time complexity of this approach is O(n log n), where n is the number of elements in the input sequence, making it efficient for the input limits provided.