Here's a complete Python program that solves the problem of finding the length of the longest strictly increasing subsequence from a given sequence of integers. The program uses a binary search approach to efficiently determine the length of the longest increasing subsequence.

```python
import sys
import bisect

def longest_increasing_subsequence_length(sequence):
    if not sequence:
        return 0
    
    # This will store the smallest tail for all increasing subsequences
    # of different lengths found so far.
    tails = []
    
    for num in sequence:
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
    data = input().splitlines()
    
    n = int(data[0])  # Read the length of the sequence
    sequence = list(map(int, data[1].split()))  # Read the sequence itself
    
    result = longest_increasing_subsequence_length(sequence)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of elements, and the second line contains the sequence of integers.
  
2. **Longest Increasing Subsequence Calculation**:
   - We maintain a list `tails` where `tails[i]` holds the smallest possible tail value for all increasing subsequences of length `i + 1`.
   - For each number in the sequence, we use `bisect.bisect_left` to find the position where this number can replace an existing value in `tails` or extend the list.
   - If the number is larger than all current tails, it extends the longest subsequence. If it can replace an existing tail, it does so to maintain the smallest possible tail values.

3. **Output**: Finally, the length of the `tails` list, which represents the length of the longest increasing subsequence, is printed.

### Complexity:
- The time complexity of this approach is \(O(n \log n)\), which is efficient enough given the constraints \(1 \leq n \leq 200,000\).