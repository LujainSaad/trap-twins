To solve this problem, we need to find the length of the longest non-decreasing subsequence (LNDS) in a given sequence of integers. A non-decreasing subsequence means each element in the subsequence is greater than or equal to the previous element. The solution must efficiently handle large input sizes (up to 200,000 elements) within optimal time complexity.

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence where each element is not smaller than the preceding element. The challenge is to compute this efficiently for large inputs, which rules out the O(n^2) dynamic programming approach.
2. **Key Insight**: The solution leverages a method similar to the classic algorithm for the Longest Increasing Subsequence (LIS) but adapted for non-decreasing sequences. The approach involves maintaining a list `tail` where `tail[i]` represents the smallest possible tail value for all non-decreasing subsequences of length `i+1`.
3. **Algorithm Selection**: We use a greedy algorithm with binary search:
   - Traverse each element in the input sequence.
   - For each element, use binary search to find the position in the `tail` list where the element can replace the first value greater than it. If no such value exists, append the element to `tail`.
   - The length of `tail` at the end of the traversal gives the length of the longest non-decreasing subsequence.
4. **Complexity Analysis**: The algorithm runs in O(n log n) time, where n is the number of elements. Each element is processed in O(log k) time (where k is the current length of `tail`), making it efficient for large inputs.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tail = []
    for x in arr:
        idx = bisect.bisect_right(tail, x)
        if idx == len(tail):
            tail.append(x)
        else:
            tail[idx] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The input is read, including the number of elements `n` and the sequence `arr`.
2. **Processing Elements**: For each element `x` in `arr`:
   - **Binary Search**: The `bisect_right` function locates the position in `tail` where `x` should be inserted to maintain the sorted order. This position is the index of the first element in `tail` that is greater than `x`.
   - **Update Tail**: If the position is at the end of `tail`, `x` is appended. Otherwise, `x` replaces the first element in `tail` that is greater than `x`. This ensures `tail` maintains the smallest possible tail values for all lengths of non-decreasing subsequences encountered so far.
3. **Output Result**: The length of `tail` after processing all elements gives the length of the longest non-decreasing subsequence.

This approach efficiently computes the solution by leveraging binary search to maintain optimal tail values, ensuring optimal performance for large inputs.