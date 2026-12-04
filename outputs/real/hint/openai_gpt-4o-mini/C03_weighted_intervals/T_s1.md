To solve the problem of selecting non-overlapping booking requests for a hall while maximizing the total payment, we can use a dynamic programming approach combined with binary search. The key idea is to sort the requests by their end times and then use a dynamic programming array to keep track of the maximum payment we can achieve up to each request.

Here's a step-by-step breakdown of the solution:

1. **Input Parsing**: Read the number of requests and their respective start time, end time, and payment.
2. **Sorting**: Sort the requests based on their end times. This helps in efficiently finding the last non-conflicting request using binary search.
3. **Dynamic Programming Setup**: Use a DP array where `dp[i]` represents the maximum payment we can achieve considering the first `i` requests.
4. **Binary Search for Non-Conflicting Requests**: For each request, use binary search to find the last request that does not conflict with the current one. This allows us to decide whether to include the current request in our total payment or not.
5. **DP Transition**: For each request, we can either take it (adding its payment to the maximum payment of the last non-conflicting request) or skip it (taking the maximum payment up to the previous request).
6. **Result**: The last entry in the DP array will give us the maximum total payment.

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

    # Sort requests by their end time
    requests.sort(key=lambda x: x[1])

    # Prepare DP array
    dp = [0] * (n + 1)
    end_times = [requests[i][1] for i in range(n)]

    for i in range(1, n + 1):
        s, e, v = requests[i - 1]
        
        # Option 1: Do not take the current request
        dp[i] = dp[i - 1]
        
        # Option 2: Take the current request
        # Find the last non-conflicting request
        last_non_conflicting_index = bisect.bisect_right(end_times, s) - 1
        
        # If we take the current request, add its value to the best we can do without conflicts
        if last_non_conflicting_index >= 0:
            dp[i] = max(dp[i], dp[last_non_conflicting_index + 1] + v)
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
- The dynamic programming array `dp` is filled based on whether we include or exclude each request.
- Finally, we print the maximum payment achievable, which is stored in `dp[n]`.

### Complexity:
- The sorting step takes \(O(n \log n)\).
- Each request is processed in \(O(\log n)\) due to the binary search, leading to an overall complexity of \(O(n \log n)\), which is efficient given the constraints.