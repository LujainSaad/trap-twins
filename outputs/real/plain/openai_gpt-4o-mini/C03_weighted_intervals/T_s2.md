To solve the problem of selecting non-overlapping booking requests for a hall to maximize the total payment, we can use a dynamic programming approach combined with binary search. Here's how we can break down the solution:

1. **Input Parsing**: Read the number of requests and their respective start time, end time, and payment.
2. **Sorting**: Sort the requests based on their end times. This helps in efficiently finding the last non-conflicting request for each current request.
3. **Dynamic Programming Array**: Use a DP array where `dp[i]` represents the maximum payment we can achieve by considering the first `i` requests.
4. **Binary Search**: For each request, use binary search to find the last request that does not conflict with the current one. This allows us to efficiently determine the best previous state to transition from.
5. **Transition**: For each request, decide whether to include it in the total payment or not, updating the DP array accordingly.
6. **Output the Result**: The last element of the DP array will contain the maximum payment possible.

Here's the complete Python program implementing the above logic:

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
    
    # Prepare the DP array
    dp = [0] * (n + 1)
    ends = [requests[i][1] for i in range(n)]  # List of end times for binary search
    
    for i in range(1, n + 1):
        s, e, v = requests[i - 1]
        
        # Option 1: Do not take the current request
        dp[i] = dp[i - 1]
        
        # Option 2: Take the current request
        # Find the last non-conflicting request
        j = bisect.bisect_right(ends, s)  # Find the first request that ends after s
        
        # Update dp[i] if we take the current request
        dp[i] = max(dp[i], dp[j] + v)
    
    # The answer is the maximum payment we can achieve
    print(dp[n])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once and split it into lines for processing.
- Each request is stored as a tuple of (start time, end time, payment).
- We sort the requests based on their end times to facilitate the dynamic programming approach.
- The `dp` array is initialized to store the maximum payment achievable up to each request.
- For each request, we check both options (including or excluding the request) and update the `dp` array accordingly.
- Finally, we print the maximum payment found in `dp[n]`, which represents the best outcome considering all requests. 

This solution is efficient with a time complexity of O(n log n) due to sorting and binary search, making it suitable for the input limits provided.