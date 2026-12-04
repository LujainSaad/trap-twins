To solve this problem, we need to find the longest strictly increasing subsequence (LIS) in a given sequence of integers. The solution must efficiently handle large input sizes, up to 200,000 elements, which necessitates an algorithm with a time complexity of O(n log n).

### Approach
1. **Problem Analysis**: The problem requires finding the longest subsequence of strictly increasing integers from a given sequence. The subsequence must maintain the original order of elements but does not need to be contiguous.
2. **Key Insight**: The classic dynamic programming approach for LIS has a time complexity of O(n²), which is infeasible for large inputs. Instead, we use an optimized approach using binary search.
3. **Algorithm Selection**: We use the "patience sorting" method, which involves maintaining a list where each element represents the smallest possible tail value for all increasing subsequences of a given length. For each element in the input sequence:
   - If the element is larger than the last element in the list, it extends the longest subsequence.
   - Otherwise, we use binary search to find the position where the element can replace an existing element in the list to potentially form a longer subsequence in the future.
4. **Complexity Analysis**: The algorithm processes each element once, and for each element, it performs a binary search (O(log n) per element. Thus, the overall time complexity is O(n log n), which is efficient for the given constraints.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tail = []
    for x in arr:
        idx = bisect.bisect_left(tail, x)
        if idx == len(tail):
            tail.append(x)
        else:
            tail[idx] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The program reads the number of checkpoints `n` and the sequence of heights.
2. **Initialization**: An empty list `tail` is initialized to keep track of the smallest tail values of increasing subsequences.
3. **Processing Elements**: For each element in the sequence:
   - **Binary Search**: The `bisect_left` function locates the position in `tail` where the current element can be inserted to maintain a sorted list.
   - **Append or Replace**: If the element is larger than all elements in `tail`, it is appended. Otherwise, it replaces the first element in `tail` that is greater than or equal to it. This ensures that `tail` always contains the smallest possible tail values for increasing subsequences of various lengths.
4. **Output Result**: The length of `tail` at the end of processing gives the length of the longest strictly increasing subsequence, which is printed as the result.

This approach efficiently computes the solution by leveraging binary search to maintain potential subsequences, ensuring optimal performance for large inputs.