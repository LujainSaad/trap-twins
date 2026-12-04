To solve the problem of selecting non-overlapping booking requests for a hall while maximizing the total payment, we can use a dynamic programming approach combined with binary search. The key steps are as follows:

1. **Sort the Requests**: First, sort the booking requests based on their end times. This helps in efficiently finding the last non-conflicting request for each current request.

2. **Dynamic Programming Array**: Use a dynamic programming array `dp` where `dp[i]` represents the maximum payment that can be achieved by considering the first `i` requests.

3. **Binary Search for Non-Conflicting Requests**: For each request, use binary search to find the last request that ends before the current request starts. This allows us to efficiently determine the best previous state to add the current request's payment to.

4. **Recurrence Relation**: The recurrence relation will be:
   - If we include the current request, the total payment will be the payment of the current request plus the maximum payment from the last non-conflicting request.
   - If we do not include the current request, the total payment will simply be the maximum payment from the previous requests.

5. **Final Result**: The answer will be the maximum value in the `dp` array after processing all requests.

Here is the complete Python program implementing the above logic:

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
    
    # dp[i] will hold the maximum payment we can get considering the first i requests
    dp = [0] * (n + 1)
    
    # Extract the start, end, and value lists for easier access
    starts = [requests[i][0] for i in range(n)]
    ends = [requests[i][1] for i in range(n)]
    values = [requests[i][2] for i in range(n)]
    
    for i in range(1, n + 1):
        # Current request index in 0-based
        current_request_index = i - 1
        
        # Option 1: Do not take the current request
        dp[i] = dp[i - 1]
        
        # Option 2: Take the current request
        current_value = values[current_request_index]
        
        # Find the last non-conflicting request
        # We need to find the largest j such that ends[j] <= starts[current_request_index]
        last_non_conflicting_index = bisect.bisect_right(ends, starts[current_request_index]) - 1
        
        if last_non_conflicting_index >= 0:
            dp[i] = max(dp[i], dp[last_non_conflicting_index + 1] + current_value)
        else:
            dp[i] = max(dp[i], current_value)
    
    # The answer is the maximum payment we can achieve
    print(dp[n])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and parse the number of requests and their details.
- The requests are sorted based on their end times.
- We maintain a dynamic programming array `dp` to store the maximum payment achievable up to each request.
- For each request, we calculate the maximum payment by considering whether to include the current request or not, using binary search to find the last non-conflicting request.
- Finally, we print the maximum payment achievable, which is stored in `dp[n]`. 

This approach efficiently handles the constraints and ensures that we can process up to 200,000 requests in a reasonable time frame.