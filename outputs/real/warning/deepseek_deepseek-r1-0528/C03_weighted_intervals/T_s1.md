To solve this problem, we need to select a set of non-overlapping booking requests such that the total payment is maximized. The key challenge is efficiently processing a large number of requests (up to 200,000) within feasible time complexity, which requires an optimized approach.

### Approach
1. **Problem Analysis**: The problem is a classic weighted interval scheduling problem. Each request has a start time, end time, and a payment value. The goal is to select a subset of non-overlapping requests that maximizes the total payment. Two requests conflict if their intervals overlap, except that a request ending at time `t` does not conflict with a request starting at time `t`.

2. **Intuition**: The optimal solution involves dynamic programming combined with binary search. By sorting the requests based on their end times, we can efficiently determine the latest request that does not conflict with the current request using binary search.

3. **Algorithm Selection**:
   - **Sorting**: Sort all requests by their end times. This allows us to process each request in chronological order of their endings.
   - **Dynamic Programming (DP)**: Use a DP array where `dp[i]` represents the maximum payment achievable by considering the first `i` requests (after sorting).
   - **Binary Search**: For each request, use binary search to find the last request that ends before or at the start time of the current request. This helps in efficiently computing the DP value for the current request by considering both including and excluding it.

4. **Complexity Analysis**:
   - **Sorting**: Sorting `n` requests takes O(n log n) time.
   - **Binary Search**: For each request, a binary search over previous requests takes O(log n) time. With `n` requests, this results in O(n log n) time overall.
   - **Space Complexity**: O(n) for storing the requests, end times, and DP array.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    intervals = []
    for _ in range(n):
        s, e, v = map(int, input().split())
        intervals.append((s, e, v))
    
    intervals.sort(key=lambda x: x[1])
    ends = [e for s, e, v in intervals]
    
    dp = [0] * (n + 1)
    
    for i in range(1, n + 1):
        s_i, e_i, v_i = intervals[i - 1]
        j = bisect.bisect_right(ends, s_i, 0, i - 1) - 1
        
        if j < 0:
            candidate = v_i
        else:
            candidate = dp[j + 1] + v_i
            
        dp[i] = max(dp[i - 1], candidate)
        
    print(dp[n])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The number of requests `n` is read first. Each subsequent line contains the start time, end time, and payment value for a request.
2. **Sorting Requests**: The requests are sorted by their end times to facilitate efficient conflict checking.
3. **Dynamic Programming Setup**: A DP array `dp` is initialized where `dp[i]` will store the maximum payment achievable with the first `i` requests.
4. **Processing Requests**:
   - For each request, binary search is used to find the last request that ends before or at the start time of the current request. This index `j` helps in determining the maximum payment achievable if the current request is included (`dp[j + 1] + current payment`) or excluded (`dp[i - 1]`).
   - The DP value for the current request is updated to the maximum of including or excluding it.
5. **Output Result**: The value `dp[n]` gives the maximum payment achievable by considering all requests, which is printed as the result.

This approach efficiently handles the constraints by leveraging sorting and binary search to reduce the problem's complexity to O(n log n), making it suitable for large input sizes.