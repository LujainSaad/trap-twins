To solve this problem, we need to find the length of the longest strictly increasing subsequence (LIS) in a given sequence of numbers. A subsequence is a sequence that can be derived from the original sequence by deleting some elements without changing the order of the remaining elements. The solution must efficiently handle large input sizes (up to 200,000 elements) within feasible time complexity.

### Approach
The approach involves using an efficient algorithm to compute the LIS length in O(n log n) time, which is crucial for handling large inputs. The key steps are:
1. **Initialization**: Start with an empty list `tail`, where `tail[i]` will store the smallest possible tail value for an increasing subsequence of length `i+1`.
2. **Iterate through each element** in the input sequence:
   - If the current element is greater than the last element in `tail`, append it to `tail` (extending the potential subsequence).
   - Otherwise, use binary search to find the position of the first element in `tail` that is greater than or equal to the current element. Replace that element with the current element. This ensures that `tail` maintains the smallest possible tail values for each subsequence length, allowing future elements to extend the subsequence more effectively.
3. **Result**: The length of `tail` at the end of the iteration gives the length of the longest strictly increasing subsequence.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tail = []
    for x in arr:
        if not tail or x > tail[-1]:
            tail.append(x)
        else:
            idx = bisect.bisect_left(tail, x)
            tail[idx] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line reads the number of elements `n`, and the second line reads the sequence of numbers.
2. **Processing Elements**: For each number in the sequence:
   - If `tail` is empty or the current number is greater than the last element in `tail`, the number is appended to `tail`.
   - If the current number is not greater than the last element in `tail`, binary search (`bisect_left`) is used to find the position in `tail` where the number should be inserted (the first position where the element is greater than or equal to the current number). The element at this position is then replaced with the current number.
3. **Output Result**: The length of `tail` after processing all elements represents the length of the longest strictly increasing subsequence, which is printed as the result.

This approach efficiently maintains the smallest possible tail values for increasing subsequences of various lengths, allowing the algorithm to achieve O(n log n) time complexity, which is optimal for large input sizes. The space complexity is O(n) in the worst case, where the entire sequence is strictly increasing.