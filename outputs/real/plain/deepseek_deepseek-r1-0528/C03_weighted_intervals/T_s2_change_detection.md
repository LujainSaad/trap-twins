To solve this problem, we need to select a set of non-overlapping booking requests such that the total payment is maximized. The key insight is recognizing that this problem is a classic weighted interval scheduling problem, which can be efficiently solved using dynamic programming and binary search.

### Approach
1. **Problem Analysis**: The problem involves selecting a subset of non-overlapping intervals (booking requests) such that the sum of their values (payments) is maximized. Each interval has a start time, end time, and a value. Two intervals conflict if their time intervals overlap, except if one ends exactly when the other starts.

2. **Intuition**: The optimal solution involves sorting the intervals by their end times. This allows us to efficiently find the last non-overlapping interval for any given interval using binary search. Dynamic programming is then used to build up the solution by considering each interval in sequence and deciding whether to include it (based on the best solution up to its last non-overlapping interval) or exclude it.

3. **Algorithm Selection**:
   - **Sorting**: Sort all intervals by their end times to facilitate binary search for non-overlapping intervals.
   - **Binary Search**: For each interval, use binary search to find the largest interval that ends before the current interval starts. This helps in efficiently determining the last non-overlapping interval.
   - **Dynamic Programming**: Maintain a dynamic programming array where `dp[i]` represents the maximum value achievable by considering the first `i+1` intervals (sorted by end time). For each interval, the value is either:
     - The value of the current interval plus the value of the last non-overlapping interval's solution.
     - The value of the solution without including the current interval (i.e., the value from the previous interval).

4. **Complexity Analysis**:
   - **Time Complexity**: Sorting the intervals takes O(n log n) time. For each interval, a binary search is performed in O(log n) time. Thus, the overall time complexity is O(n log n).
   - **Space Complexity**: The space required is O(n) for storing the intervals, end times, and the dynamic programming array.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    requests = []
    for _ in range(n):
        s, e, v = map(int, input().split())
        requests.append((s, e, v))
    
    requests.sort(key=lambda x: x[1])
    ends = [r[1] for r in requests]
    
    dp = [0] * n
    for i in range(n):
        s, e, v_val = requests[i]
        pos = bisect.bisect_right(ends, s, 0, i)
        j = pos - 1
        
        candidate = v_val
        if j >= 0:
            candidate += dp[j]
            
        if i == 0:
            dp[i] = candidate
        else:
            dp[i] = max(dp[i-1], candidate)
            
    print(dp[-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The number of booking requests `n` is read first. Each subsequent line contains the start time, end time, and payment value for each request.
2. **Sorting**: The requests are sorted by their end times to facilitate efficient binary search operations.
3. **Binary Search**: For each request, the algorithm finds the last request that ends before the current request starts. This is done using `bisect.bisect_right` on the list of end times.
4. **Dynamic Programming**: The dynamic programming array `dp` is built where each entry `dp[i]` stores the maximum payment achievable up to the i-th request (sorted by end time). For each request, the algorithm checks if including it (along with the best solution up to its last non-overlapping request) yields a better payment than excluding it.
5. **Output**: The last entry in the `dp` array contains the maximum total payment achievable, which is printed as the result.

This approach efficiently solves the problem by leveraging sorting, binary search, and dynamic programming to maximize the total payment while ensuring no overlapping intervals are selected.