To solve this problem, we need to find the length of the longest non-decreasing subsequence (LNDS) in a given sequence of integers. A non-decreasing subsequence means each element in the subsequence is greater than or equal to the previous element. The solution must efficiently handle large input sizes (up to 200,000 elements) within optimal time complexity.

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence where each element is non-decreasing. The challenge is to compute this efficiently for large inputs, which rules out the O(n^2) dynamic programming approach.
2. **Key Insight**: We can use a greedy algorithm with binary search to maintain the smallest possible tail values for all possible subsequence lengths. This approach ensures that we can extend subsequences optimally as we process each element.
3. **Algorithm Selection**: 
   - **Maintain a List `d`**: This list will store the smallest possible tail values for increasing subsequence lengths. 
   - **Process Each Element**: For each element in the input sequence:
     - Use binary search (via `bisect_right`) to find the position in `d` where the current element can replace the first element greater than it. This maintains the list in sorted order.
     - If the element is greater than or equal to all elements in `d`, append it to `d`.
   - **Result**: The length of `d` at the end of processing all elements gives the length of the longest non-decreasing subsequence.
4. **Complexity Analysis**: The algorithm processes each element once, and for each element, it performs a binary search in O(log k) time, where k is the current length of `d`. Since k can be at most n, the total time complexity is O(n log n), which is efficient for the given constraints.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    d = []
    for x in arr:
        pos = bisect.bisect_right(d, x)
        if pos == len(d):
            d.append(x)
        else:
            d[pos] = x
            
    print(len(d))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of an integer `n` (the number of elements) and a list `arr` of `n` integers.
2. **Initialization**: An empty list `d` is initialized to store the smallest tail values of increasing subsequences.
3. **Processing Elements**: For each element `x` in `arr`:
   - **Binary Search**: The `bisect_right` function locates the position in `d` where `x` can be inserted to maintain sorted order, placing it after any existing duplicates of `x`.
   - **Update List `d`**: If the position is at the end of `d`, `x` is appended. Otherwise, `x` replaces the first element in `d` that is greater than `x`.
4. **Output Result**: The length of `d` after processing all elements is printed, representing the length of the longest non-decreasing subsequence.

This approach efficiently computes the solution by leveraging binary search to maintain optimal tail values, ensuring optimal performance for large inputs.