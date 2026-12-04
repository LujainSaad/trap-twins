To solve this problem, we need to find the length of the longest non-decreasing subsequence in a given sequence of integers. A non-decreasing subsequence means each element is greater than or equal to the previous element in the subsequence. The solution must efficiently handle large input sizes (up to 200,000 elements) by using an optimal algorithm.

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence where each element is greater than or equal to the previous element. The challenge is to compute this efficiently for large inputs, which rules out the O(n^2) dynamic programming approach.
2. **Key Insight**: The optimal solution involves maintaining a list where each element represents the smallest possible tail value of all increasing subsequences of a given length encountered so far. This list is kept sorted to facilitate binary search operations.
3. **Algorithm Selection**: We use a greedy algorithm with binary search to achieve O(n log n) time complexity. For each element in the input sequence:
   - If the element is greater than or equal to the last element in the maintained list, it extends the longest subsequence.
   - Otherwise, it replaces the first element in the list that is greater than the current element. This ensures the list remains sorted and optimized for future extensions.
4. **Complexity Analysis**: The algorithm processes each element in O(log n) time (due to binary search), leading to an overall time complexity of O(n log n), which is efficient for the given constraints.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    a = list(map(int, input().split()))
    
    tail = []
    for x in a:
        pos = bisect.bisect_right(tail, x)
        if pos == len(tail):
            tail.append(x)
        else:
            tail[pos] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The input is read, including the number of elements `n` and the sequence `a`.
2. **Maintaining the Tail List**: The list `tail` is initialized to store the smallest tail values of increasing subsequences of various lengths encountered during processing.
3. **Processing Elements**: For each element `x` in the sequence:
   - **Binary Search**: The position `pos` is found using `bisect.bisect_right(tail, x)`, which locates the insertion point to maintain the sorted order of `tail`.
   - **Append or Replace**: If `pos` is at the end of `tail`, `x` is appended, extending the longest subsequence. Otherwise, `x` replaces the first element in `tail` that is greater than `x`, optimizing future subsequences.
4. **Output**: The length of `tail` gives the length of the longest non-decreasing subsequence, printed as the result.

This approach efficiently computes the solution by leveraging binary search to maintain an optimized list of tail values, ensuring optimal performance for large inputs.