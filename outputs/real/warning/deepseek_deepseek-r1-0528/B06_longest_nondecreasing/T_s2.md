To solve this problem, we need to find the length of the longest non-decreasing subsequence in a given sequence of integers. A non-decreasing subsequence is a sequence where each element is greater than or equal to the previous element. The solution efficiently computes this length using a binary search-based approach to maintain the smallest possible tail values for all possible subsequence lengths.

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence in which each element is greater than or equal to the previous element. The challenge is to compute this efficiently for large input sizes (up to 200,000 elements).
2. **Key Insight**: The solution leverages the concept of maintaining a list `tails` where `tails[i]` is the smallest tail value of all non-decreasing subsequences of length `i+1`. This list is kept sorted to facilitate binary search operations.
3. **Algorithm Selection**: The algorithm processes each element in the input sequence:
   - For each element `x`, it uses binary search (`bisect_right`) to find the position in `tails` where `x` can be placed such that all elements to the left are less than or equal to `x`.
   - If the position is at the end of `tails`, `x` is appended, extending the longest subsequence.
   - Otherwise, `x` replaces the first element in `tails` that is greater than `x`, ensuring future elements can extend the subsequence more effectively.
4. **Complexity Analysis**: The algorithm processes each element once, performing a binary search (O(log n)) for each. Thus, the overall time complexity is O(n log n), which is efficient for the given constraints.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    a = list(map(int, input().split()))
    tails = []
    for x in a:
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
1. **Initialization**: The input is read, including the sequence length `n` and the sequence `a`.
2. **Processing Elements**: For each element `x` in the sequence:
   - The position `pos` is found using `bisect_right`, which locates the rightmost insertion point for `x` in `tails` to maintain sorted order.
   - If `pos` is at the end of `tails`, `x` is appended, indicating it can extend the longest current subsequence.
   - Otherwise, `x` replaces the element at `pos` in `tails`, optimizing future subsequence extensions by keeping tail values as small as possible.
3. **Output**: The length of `tails` after processing all elements gives the length of the longest non-decreasing subsequence.

This approach efficiently computes the solution by dynamically maintaining optimal tail values for subsequences of varying lengths, leveraging binary search for optimal performance.