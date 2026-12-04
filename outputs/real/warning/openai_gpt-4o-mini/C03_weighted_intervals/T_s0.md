To solve the problem of selecting non-overlapping booking requests for a hall to maximize the total payment, we can use a dynamic programming approach combined with binary search. The key steps are as follows:

1. **Sort the Requests**: First, we sort the booking requests based on their end times. This allows us to efficiently find the last non-conflicting request for any given request using binary search.

2. **Dynamic Programming Array**: We maintain a dynamic programming array `dp` where `dp[i]` represents the maximum payment we can achieve by considering the first `i` requests.

3. **Binary Search for Non-Conflict**: For each request, we need to find the last request that does not conflict with the current one. This can be efficiently done using the `bisect` module in Python.

4. **Recurrence Relation**: For each request, we have two choices:
   - Include the current request and add its value to the maximum payment from the last non-conflicting request.
   - Exclude the current request and take the maximum payment from the previous requests.
   The relation can be expressed as:
   \[
   dp[i] = \max(dp[i-1], v_i + dp[j])
   \]
   where `j` is the index of the last non-conflicting request.

5. **Final Result**: The answer will be stored in `dp[n]`, which gives the maximum payment for all requests.

Here is the complete Python program implementing the above logic:

```python
def main():
    import sys
    from bisect import bisect_right

    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    requests = []
    
    for i in range(1, n + 1):
        s, e, v = map(int, data[i].split())
        requests.append((s, e, v))
    
    # Sort requests by end time
    requests.sort(key=lambda x: x[1])
    
    # Prepare dp array
    dp = [0] * (n + 1)
    
    # Extract start, end, and value lists
    starts = [requests[i][0] for i in range(n)]
    ends = [requests[i][1] for i in range(n)]
    values = [requests[i][2] for i in range(n)]
    
    for i in range(1, n + 1):
        # Current request index in 0-based
        current_index = i - 1
        
        # Option 1: Do not take the current request
        dp[i] = dp[i - 1]
        
        # Option 2: Take the current request
        # Find the last non-conflicting request
        last_non_conflict_index = bisect_right(ends, starts[current_index]) - 1
        
        if last_non_conflict_index >= 0:
            dp[i] = max(dp[i], values[current_index] + dp[last_non_conflict_index + 1])
        else:
            dp[i] = max(dp[i], values[current_index])
    
    # The answer is the maximum payment we can achieve
    print(dp[n])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and parse the number of requests and their respective details.
- We sort the requests based on their end times.
- We initialize a dynamic programming array `dp` to keep track of the maximum payments.
- For each request, we decide whether to include it or not based on the maximum payments calculated so far.
- Finally, we print the maximum payment achievable with the given requests.

This approach efficiently handles the constraints provided, ensuring that we can process up to 200,000 requests in a reasonable time frame.