This problem is a classic example of the **Weighted Interval Scheduling** problem. The goal is to select a subset of non-overlapping intervals such that the sum of their values is maximized. 

### Approach
1. **Problem Analysis**: The problem involves processing booking requests with start times, end times, and values. The challenge is to select requests without overlapping intervals to maximize the total payment.
2. **Intuition**: By sorting the requests based on their end times, we can efficiently determine the latest non-conflicting request for each current request using binary search. This allows us to leverage dynamic programming to build the solution incrementally.
3. **Algorithm Selection**:
   - **Sorting**: Requests are sorted by their end times to facilitate efficient binary search operations.
   - **Dynamic Programming (DP)**: A DP array is used where `dp[i]` stores the maximum value achievable by considering the first `i+1` requests (after sorting).
   - **Binary Search**: For each request, binary search is used to find the largest index `j` such that the end time of request `j` is less than or equal to the start time of the current request. This helps in accessing the best value from non-conflicting previous requests.
4. **Complexity Analysis**: Sorting the requests takes O(n log n) time. Each binary search operation is O(log n), and there are O(n) such operations. Thus, the overall time complexity is O(n log n), which is efficient for the given constraints.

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
2. **Sorting Requests**: Requests are sorted by their end times to enable efficient processing and binary search operations.
3. **Dynamic Programming Setup**: A DP array `dp` is initialized where `dp[i]` will store the maximum value achievable up to the i-th request (after sorting).
4. **Processing Requests**:
   - For each request, the start time is used to find the latest non-conflicting request via binary search (`bisect_right`).
   - The value of including the current request is the sum of its value and the value of the latest non-conflicting request (if any).
   - The value of excluding the current request is the value from the previous request in the DP array.
   - The maximum of these two values is stored in `dp[i]`.
5. **Output Result**: The last element of the DP array, `dp[n-1]`, contains the maximum total payment achievable and is printed as the result.

This approach efficiently computes the optimal solution by leveraging sorting, dynamic programming, and binary search, ensuring optimal performance even for large input sizes.