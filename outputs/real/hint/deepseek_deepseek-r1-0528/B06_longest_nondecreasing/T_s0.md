
To solve this problem, we need to find the length of the longest non-decreasing subsequence in a given sequence of integers. A non-decreasing subsequence means each element is greater than or equal to the previous element in the subsequence. The solution must efficiently handle large input sizes (up to 200,000 elements) within a reasonable time complexity.

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence where each element is not smaller than the preceding element. This is a classic problem known as the Longest Non-decreasing Subsequence (LNDS). The challenge is to compute this efficiently for large inputs.
2. **Intuition**: The solution leverages a method similar to the patience sorting algorithm. We maintain a list `tails` where each element `tails[i]` represents the smallest possible tail value of all non-decreasing subsequences of length `i+1`.
3. **Algorithm Selection**: The algorithm processes each element in the sequence:
   - For each element `x`, we determine the position in `tails` where `x` can be placed such that `tails` remains sorted. Specifically, we find the first element in `tails` that is strictly greater than `x` using binary search (via `bisect_right`).
   - If no such element is found (i.e., `x` is greater than or equal to all elements in `tails`), we append `x` to `tails`.
   - Otherwise, we replace the first element in `tails` that is greater than `x` with `x`. This ensures that `tails` remains sorted and contains the smallest possible tail values for their respective subsequence lengths.
4. **Complexity Analysis**: The algorithm processes each element once, and for each element, it performs a binary search operation in `O(log k)` time, where `k` is the current length of `tails`. Since `k` can be at most `n`, the total time complexity is `O(n log n)`, which is efficient for the given constraints.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tails = []
    for x in arr:
        pos = bisect.bisect_right(tails, x)
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x
            
    print(len(tails))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line reads the number of elements `n`, and the second line reads the sequence of integers.
2. **Initialization**: An empty list `tails` is initialized to keep track of the smallest tail values of subsequences of various lengths.
3. **Processing Elements**: For each element `x` in the sequence:
   - **Binary Search**: The position where `x` should be inserted in `tails` is found using `bisect.bisect_right(tails, x)`. This position is the index of the first element in `tails` that is strictly greater than `x`.
   - **Update `tails`**: If the position is at the end of `tails`, `x` is appended. Otherwise, the element at the found position is replaced with `x`. This ensures `tails` remains sorted and contains optimal tail values.
4. **Output Result**: The length of `tails` at the end of processing all elements gives the length of the longest non-decreasing subsequence, which is printed as the result.

This approach efficiently computes the solution by maintaining a dynamically updated list that optimizes the tail values of potential subsequences, leveraging binary search for optimal performance.