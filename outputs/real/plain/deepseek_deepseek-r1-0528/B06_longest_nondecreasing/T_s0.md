
To solve this problem, we need to find the length of the longest non-decreasing subsequence in a given sequence of integers. A non-decreasing subsequence means each element is greater than or equal to the previous element in the subsequence. The solution must efficiently handle large input sizes (up to 200,000 elements) within a reasonable time complexity.

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence where each element is not smaller than the preceding element. The challenge is to compute this efficiently for large inputs, which rules out the O(n^2) dynamic programming approach.
2. **Key Insight**: We can use a greedy algorithm combined with binary search to maintain a list of tail values of the longest non-decreasing subsequences encountered so far. This approach ensures O(n log n) time complexity.
3. **Algorithm Selection**: 
   - **Maintain a Sorted List**: We keep a list `tail` where `tail[i]` represents the smallest possible tail value of all increasing subsequences of length `i+1`.
   - **Process Each Element**: For each element in the input array, use binary search (via `bisect_right`) to find the position in `tail` where the element can be placed to maintain the non-decreasing order.
   - **Update the List**: If the element is larger than all elements in `tail`, append it. Otherwise, replace the first element in `tail` that is greater than the current element. This replacement helps in potentially forming longer subsequences in the future.
4. **Complexity Analysis**: The algorithm processes each element once, and for each element, it performs a binary search (O(log n) time. Thus, the overall time complexity is O(n log n), which is efficient for the given constraints.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tail = []
    for x in arr:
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
1. **Reading Input**: The input consists of an integer `n` (the number of elements) and a list `arr` of `n` integers.
2. **Initialization**: An empty list `tail` is initialized to store the tail values of the longest non-decreasing subsequences found during processing.
3. **Processing Elements**: For each element `x` in `arr`:
   - **Binary Search**: The `bisect_right` function locates the position in `tail` where `x` can be inserted to keep the list sorted. This position is the index of the first element in `tail` that is greater than `x`.
   - **Update List**: If the position is at the end of `tail`, `x` is appended. Otherwise, `x` replaces the element at the found position. This step ensures that `tail` always contains the smallest possible tail values for all lengths of subsequences encountered.
4. **Output Result**: The length of `tail` after processing all elements gives the length of the longest non-decreasing subsequence, which is printed as the result.

This approach efficiently computes the solution by leveraging binary search to maintain potential subsequence tails, ensuring optimal performance for large inputs.