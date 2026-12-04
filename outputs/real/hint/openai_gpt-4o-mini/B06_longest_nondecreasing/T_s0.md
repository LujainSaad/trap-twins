Here's a complete Python program that solves the problem of finding the length of the longest non-decreasing subsequence from a given sequence of integers. The program reads input from standard input and outputs the result to standard output.

```python
def longest_non_decreasing_subsequence(arr):
    from bisect import bisect_right

    # This will store the smallest tail for all increasing subsequences
    # of different lengths found so far.
    tails = []

    for x in arr:
        # Find the index of the first element in tails which is greater than x
        idx = bisect_right(tails, x)
        # If idx is equal to the length of tails, it means x is larger than
        # any element in tails, so we can extend the largest subsequence
        if idx == len(tails):
            tails.append(x)
        else:
            # Otherwise, we replace the found index with x
            tails[idx] = x

    # The length of tails is the length of the longest non-decreasing subsequence
    return len(tails)

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    arr = list(map(int, data[1].split()))
    
    result = longest_non_decreasing_subsequence(arr)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
1. **Function `longest_non_decreasing_subsequence(arr)`**:
   - This function uses a dynamic programming approach with binary search to efficiently find the length of the longest non-decreasing subsequence.
   - It maintains a list `tails` where each element at index `i` represents the smallest possible tail value for all increasing subsequences of length `i + 1`.
   - For each element in the input array, it finds the position where this element can replace an existing tail or extend the list using `bisect_right` from the `bisect` module.

2. **Function `main()`**:
   - This function handles input and output. It reads the entire input at once, splits it into lines, and processes the first line to get the number of elements and the second line to get the sequence of integers.
   - It then calls the `longest_non_decreasing_subsequence` function and prints the result.

### Complexity:
- The time complexity of this solution is \(O(n \log n)\), where \(n\) is the length of the input sequence. This is efficient enough given the constraints \(1 \leq n \leq 200,000\).