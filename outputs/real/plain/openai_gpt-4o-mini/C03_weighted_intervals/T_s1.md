To solve the problem of selecting non-overlapping booking requests for a hall while maximizing the total payment, we can utilize a dynamic programming approach combined with binary search. The idea is to sort the requests based on their end times and then use a dynamic programming array to keep track of the maximum payment we can achieve up to each request.

Here's a step-by-step breakdown of the solution:

1. **Input Parsing**: Read the number of requests and their details (start time, end time, and payment).
2. **Sorting**: Sort the requests by their end times. This helps in efficiently finding the last non-conflicting request for each current request.
3. **Dynamic Programming Setup**: Use a DP array where `dp[i]` represents the maximum payment we can achieve considering the first `i` requests.
4. **Binary Search for Non-Conflicting Requests**: For each request, use binary search to find the last request that does not conflict with the current one.
5. **DP Transition**: For each request, decide whether to include it in the total payment or not, based on whether it leads to a higher total than excluding it.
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
    
    # Prepare DP array
    dp = [0] * (n + 1)
    end_times = [requests[i][1] for i in range(n)]
    
    for i in range(1, n + 1):
        s, e, v = requests[i - 1]
        
        # Option 1: Don't take the current request
        dp[i] = dp[i - 1]
        
        # Option 2: Take the current request
        # Find the last non-conflicting request
        last_non_conflict_index = bisect.bisect_right(end_times, s) - 1
        
        # Calculate the new payment if we take this request
        if last_non_conflict_index >= 0:
            dp[i] = max(dp[i], dp[last_non_conflict_index + 1] + v)
        else:
            dp[i] = max(dp[i], v)
    
    # The answer is the maximum payment we can achieve
    print(dp[n])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once and split it into lines for processing.
- Each request is stored as a tuple of (start time, end time, payment).
- We sort the requests based on their end times to facilitate the binary search.
- The `dp` array is filled based on whether including the current request yields a higher total payment than excluding it.
- The `bisect_right` function is used to efficiently find the last non-conflicting request.
- Finally, we print the maximum payment possible, which is stored in `dp[n]`.

This approach is efficient with a time complexity of O(n log n) due to sorting and binary search, making it suitable for the input limits provided.