To solve this problem, we need to find the length of the longest strictly increasing subsequence (LIS) in a given sequence of integers. A subsequence is a sequence that can be derived from the original sequence by deleting some elements without changing the order of the remaining elements. The solution must efficiently handle large input sizes (up to 200,000 elements) within feasible time complexity.

### Approach
The approach involves using an efficient algorithm that leverages binary search to achieve an O(n log n) time complexity. The key idea is to maintain a dynamic array `tail` where `tail[i]` represents the smallest possible tail value of all increasing subsequences of length `i+1`. As we iterate through each element in the input sequence:
1. If the current element is greater than the last element in `tail`, it can extend the longest subsequence, so we append it to `tail`.
2. Otherwise, we use binary search to find the position in `tail` where the current element can replace an existing element to potentially allow for longer subsequences in the future. This replacement ensures that `tail` remains sorted, which is crucial for the binary search step.

This method efficiently builds the solution by keeping track of the smallest possible tail values for all possible subsequence lengths, thus optimizing the process of extending or updating the subsequences.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    tail = []
    for num in arr:
        idx = bisect.bisect_left(tail, num)
        if idx == len(tail):
            tail.append(num)
        else:
            tail[idx] = num
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input:** The first line reads the number of elements `n`, and the second line reads the sequence of integers.
2. **Initialization:** An empty list `tail` is initialized to keep track of the smallest tail values for increasing subsequences of various lengths.
3. **Processing Each Element:** For each number in the sequence:
   - **Binary Search:** The `bisect_left` function locates the position in `tail` where the current number should be inserted to maintain a sorted order.
   - **Append or Replace:** If the position is at the end of `tail`, the current number extends the longest subsequence. Otherwise, it replaces the element at the found position to potentially allow longer subsequences later.
4. **Output Result:** The length of `tail` after processing all elements gives the length of the longest strictly increasing subsequence.

This approach efficiently computes the solution by dynamically maintaining optimal tail values and leveraging binary search for fast updates, ensuring optimal performance even for large input sizes.