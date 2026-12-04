
To solve this problem, we need to find the length of the longest non-decreasing subsequence in a given sequence of integers. A non-decreasing subsequence means each element is greater than or equal to the previous element in the subsequence. The solution must efficiently handle large input sizes (up to 200,000 elements) within a reasonable time complexity.

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence where each element is not smaller than the preceding element. The challenge is to compute this efficiently for large inputs, which rules out the O(n²) dynamic programming approach.
2. **Key Insight**: We can use a greedy algorithm combined with binary search to maintain the smallest possible tail values for all possible subsequence lengths. This approach ensures that we can extend subsequences optimally.
3. **Algorithm Selection**: The algorithm involves:
   - Maintaining a list `tails` where `tails[i]` is the smallest tail value of any non-decreasing subsequence of length `i+1`.
   - For each element in the input array, use binary search to find the position in `tails` where the element can replace the first element that is strictly greater than it. If no such element is found, append the element to `tails`.
4. **Complexity Analysis**: The algorithm processes each element once, and for each element, it performs a binary search in O(log k) time, where k is the current length of `tails`. Since k can be at most n (the number of elements), the total time complexity is O(n log n), which is efficient for the given constraints.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tails = []
    
    for x in arr:
        i = bisect.bisect_right(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
            
    print(len(tails))

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The program reads the input values, including the number of elements and the sequence of integers.
2. **Processing Elements**: For each element in the sequence:
   - The `bisect_right` function locates the insertion point in the `tails` list to maintain sorted order. This insertion point is the index of the first element in `tails` that is strictly greater than the current element.
   - If the insertion point is at the end of `tails`, the current element is appended, extending the longest subsequence.
   - Otherwise, the element at the insertion point is replaced with the current element to maintain the smallest possible tail value for that subsequence length.
3. **Output**: The length of the `tails` list, which represents the length of the longest non-decreasing subsequence, is printed.

This approach efficiently computes the solution by leveraging binary search to maintain optimal tail values, ensuring optimal performance for large inputs.