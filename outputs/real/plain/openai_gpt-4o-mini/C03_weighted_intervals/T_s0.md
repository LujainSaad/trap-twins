To solve the problem of selecting non-overlapping booking requests for a hall such that the total payment is maximized, we can utilize a dynamic programming approach combined with binary search. The idea is to sort the requests based on their end times and then use a dynamic programming array to keep track of the maximum payment we can achieve up to each request.

Here's a step-by-step breakdown of the solution:

1. **Input Parsing**: Read the number of requests and their details (start time, end time, and payment).
2. **Sorting**: Sort the requests based on their end times. This helps in efficiently finding the last non-conflicting request for any given request.
3. **Dynamic Programming Setup**: Use a DP array where `dp[i]` represents the maximum payment we can achieve considering the first `i` requests.
4. **Binary Search**: For each request, use binary search to find the last request that does not conflict with the current one. This allows us to efficiently determine the best previous state to combine with the current request.
5. **DP Transition**: For each request, decide whether to include it in the total payment or not, and update the DP array accordingly.
6. **Result Extraction**: The result will be in the last entry of the DP array, which represents the maximum payment achievable with all requests considered.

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
    
    # Prepare DP array
    dp = [0] * (n + 1)
    end_times = [requests[i][1] for i in range(n)]
    
    for i in range(1, n + 1):
        s, e, v = requests[i - 1]
        
        # Option 1: Don't take the current request
        dp[i] = dp[i - 1]
        
        # Option 2: Take the current request
        # Find the last non-conflicting request
        j = bisect.bisect_right(end_times, s)
        dp[i] = max(dp[i], dp[j] + v)
    
    # The answer is the maximum payment we can achieve
    print(dp[n])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially given the constraints.
- We store each request as a tuple of (start time, end time, payment) and sort them by end time.
- We maintain a DP array where each entry is updated based on whether we include the current request or not.
- We use `bisect_right` to quickly find the last non-conflicting request, which allows us to efficiently compute the maximum payment.
- Finally, we print the maximum payment achievable, which is stored in `dp[n]`.

This solution is efficient with a time complexity of \(O(n \log n)\) due to sorting and binary search, making it suitable for the input limits provided.