To solve this problem, we need to select a set of non-conflicting booking requests such that the total payment is maximized. The key challenge is efficiently determining the optimal set without checking all possible combinations, which would be computationally infeasible for large inputs.

### Approach
1. **Problem Analysis**: The problem is a classic weighted interval scheduling problem. Each request has a start time, end time, and a value. The goal is to select a subset of non-overlapping requests that maximizes the total value.
2. **Intuition**: The optimal solution involves dynamic programming combined with binary search. By sorting the requests by their end times, we can efficiently find the latest request that does not conflict with the current request using binary search.
3. **Algorithm Selection**:
   - **Sorting**: Sort all requests by their end times. This allows us to process requests in chronological order of their end times.
   - **Dynamic Programming (DP)**: Use a DP array where `dp[i]` represents the maximum value achievable by considering the first `i+1` requests (after sorting).
   - **Binary Search**: For each request, use binary search to find the largest index `j` such that the end time of request `j` is less than or equal to the start time of the current request. This helps in efficiently accessing the best value from non-conflicting previous requests.
4. **Complexity Analysis**: Sorting the requests takes O(n log n) time. Each binary search operation takes O(log n) time, and there are O(n) such operations. Thus, the overall time complexity is O(n log n), which is efficient for the given constraints (n ≤ 2·10^5).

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
    dp[0] = requests[0][2]
    
    for i in range(1, n):
        s_i = requests[i][0]
        pos = bisect.bisect_right(ends, s_i, 0, i)
        if pos > 0:
            take_current = dp[pos-1] + requests[i][2]
        else:
            take_current = requests[i][2]
        skip_current = dp[i-1]
        dp[i] = max(skip_current, take_current)
    
    print(dp[n-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The number of requests `n` is read first. Each subsequent line contains the start time, end time, and value of a request.
2. **Sorting Requests**: Requests are sorted by their end times to facilitate efficient processing and binary search operations.
3. **Dynamic Programming Setup**: A DP array `dp` is initialized where `dp[i]` will store the maximum value achievable up to the i-th request (after sorting).
4. **Processing Requests**:
   - For each request, the start time is used to find the latest non-conflicting request via binary search (`bisect_right`).
   - The value of including the current request is the sum of its value and the value of the latest non-conflicting request (if any).
   - The value of excluding the current request is simply the value from the previous request in the DP array.
   - The maximum of these two values is stored in `dp[i]`.
5. **Output Result**: The last element of the DP array, `dp[n-1]`, contains the maximum total payment achievable and is printed as the result.

This approach efficiently computes the optimal solution by leveraging sorting, dynamic programming, and binary search, ensuring optimal performance even for large input sizes.