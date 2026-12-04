To solve the problem of selecting non-overlapping booking requests for a hall to maximize the total payment, we can use a dynamic programming approach combined with binary search. The key idea is to sort the requests by their end times and then use a dynamic programming array to keep track of the maximum payment we can achieve up to each request.

Here's a complete Python program that implements this approach:

```python
def main():
    import sys
    import bisect

    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    requests = []
    
    for i in range(1, n + 1):
        s, e, v = map(int, data[i].split())
        requests.append((s, e, v))
    
    # Sort requests by end time
    requests.sort(key=lambda x: x[1])
    
    # Dynamic programming array
    dp = [0] * n
    dp[0] = requests[0][2]  # The value of the first request
    
    # To store the end times for binary search
    end_times = [requests[i][1] for i in range(n)]
    
    for i in range(1, n):
        # Option 1: Take the current request
        current_value = requests[i][2]
        
        # Find the last non-conflicting request using binary search
        last_non_conflicting_index = bisect.bisect_right(end_times, requests[i][0]) - 1
        
        if last_non_conflicting_index != -1:
            current_value += dp[last_non_conflicting_index]
        
        # Option 2: Do not take the current request
        dp[i] = max(dp[i - 1], current_value)
    
    # The answer is the maximum payment we can achieve
    print(dp[-1])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: We read all input at once and split it into lines. The first line contains the number of requests, and the subsequent lines contain the start time, end time, and payment for each request.

2. **Sorting**: We sort the requests based on their end times. This is crucial because it allows us to efficiently find the last non-conflicting request for each current request.

3. **Dynamic Programming Setup**: We initialize a `dp` array where `dp[i]` represents the maximum payment we can achieve considering the first `i` requests.

4. **Binary Search**: For each request, we use `bisect_right` to find the index of the last request that ends before the current request starts. This allows us to efficiently find non-overlapping requests.

5. **DP Transition**: For each request, we calculate two scenarios:
   - Including the current request (adding its value to the best value from the last non-conflicting request).
   - Excluding the current request (taking the best value from the previous request).
   We take the maximum of these two scenarios.

6. **Output**: Finally, we print the maximum payment achievable, which is stored in `dp[-1]`.

This approach efficiently handles the constraints and provides the correct solution in O(n log n) time due to sorting and binary search operations.