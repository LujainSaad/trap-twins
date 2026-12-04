
To solve this problem, we need to find the length of the longest non-decreasing subsequence in a given sequence of integers. A non-decreasing subsequence means each element in the subsequence is greater than or equal to the previous element. The solution must efficiently handle large input sizes (up to 200,000 elements) by using an optimal algorithm.

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence where each element is not smaller than the preceding element. This is a classic problem known as the Longest Non-decreasing Subsequence (LNDS). The challenge is to compute this efficiently for large inputs.
2. **Intuition**: The solution leverages a method similar to the patience sorting algorithm, which efficiently computes the longest increasing subsequence (LIS) in O(n log n) time. For non-decreasing sequences (allowing duplicates), we adjust the algorithm to use `bisect_right` to find the insertion point in the tail array.
3. **Algorithm Selection**: 
   - **Tail Array**: Maintain an array `tail` where `tail[i]` is the smallest possible tail value of all non-decreasing subsequences of length `i+1`.
   - **Binary Search**: For each element in the input array, use binary search (`bisect_right`) to find the position in the tail array where the current element can replace the first element larger than it. If the element is larger than all elements in the tail array, it extends the subsequence.
4. **Complexity Analysis**: The algorithm processes each element once, performing a binary search (O(log n)) for each element. Thus, the overall time complexity is O(n log n), which is efficient for the given constraints.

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
1. **Reading Input**: The first line reads the number of elements `n`, and the second line reads the sequence of integers.
2. **Initialization**: An empty list `tail` is initialized to keep track of the smallest tail values of subsequences of varying lengths.
3. **Processing Elements**: For each element in the sequence:
   - **Binary Search**: The position where the current element should be inserted in the `tail` array is found using `bisect_right`, which ensures elements are inserted after any duplicates.
   - **Update Tail Array**: If the position is at the end of `tail`, the element is appended. Otherwise, it replaces the first element in `tail` that is larger than the current element. This maintains the invariant that `tail` contains the smallest possible tail values for each subsequence length.
4. **Output Result**: The length of the `tail` array at the end represents the length of the longest non-decreasing subsequence, which is printed as the result.

This approach efficiently computes the solution by leveraging binary search to maintain the tail array, ensuring optimal performance for large inputs.