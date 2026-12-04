To solve this problem, we need to find the length of the longest non-decreasing subsequence (LNDS) in a given sequence of numbers. A non-decreasing subsequence means each element in the subsequence is greater than or equal to the previous element. The challenge is to compute this efficiently for large input sizes (up to 200,000 elements), which rules out the O(n^2) dynamic programming approach.

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence where each element is non-decreasing. The subsequence does not need to be contiguous but must maintain the original order of elements.
2. **Key Insight**: The solution leverages a classic algorithm for the Longest Increasing Subsequence (LIS) problem, adapted for non-decreasing sequences (where duplicates are allowed). The algorithm efficiently computes the solution in O(n log n) time using binary search.
3. **Algorithm Selection**: We maintain a dynamic array `tail` where each element `tail[i]` represents the smallest possible tail value of all increasing subsequences of length `i+1`. For each element in the input sequence:
   - If the element is greater than or equal to the last element in `tail`, it extends the longest subsequence and is appended to `tail`.
   - Otherwise, we find the first element in `tail` that is greater than or equal to the current element using binary search (via `bisect_left`) and replace it with the current element. This ensures that future elements can potentially form longer subsequences.
4. **Complexity Analysis**: The algorithm processes each element once, performing a binary search (O(log n)) for each element. Thus, the overall time complexity is O(n log n), which is optimal for the given constraints.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tail = []
    for x in arr:
        if not tail or x >= tail[-1]:
            tail.append(x)
        else:
            idx = bisect.bisect_left(tail, x)
            tail[idx] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of an integer `n` (the number of elements) followed by a list of `n` integers.
2. **Initialization**: An empty list `tail` is initialized to store the tail values of the longest non-decreasing subsequences found so far.
3. **Processing Elements**: For each element in the input list:
   - If `tail` is empty or the current element is greater than or equal to the last element in `tail`, the element is appended to `tail`.
   - Otherwise, the algorithm finds the position of the first element in `tail` that is greater than or equal to the current element using binary search (`bisect_left`). This element is then replaced with the current element to potentially allow longer subsequences in the future.
4. **Output Result**: The length of `tail` at the end of processing all elements gives the length of the longest non-decreasing subsequence, which is printed as the result.

This approach efficiently computes the solution by maintaining a dynamic array that tracks the smallest possible tail values for subsequences of varying lengths, ensuring optimal performance for large inputs.