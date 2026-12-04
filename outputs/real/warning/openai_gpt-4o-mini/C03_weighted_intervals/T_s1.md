To solve the problem of selecting non-overlapping booking requests for a hall in a way that maximizes the total payment, we can use a dynamic programming approach combined with binary search. This problem is similar to the "Weighted Interval Scheduling" problem.

### Steps to Solve the Problem:

1. **Input Parsing**: Read the number of requests and their respective start time, end time, and payment values.
2. **Sorting**: Sort the requests based on their end times. This helps in efficiently finding the last non-conflicting request for any given request.
3. **Dynamic Programming Setup**: Use a DP array where `dp[i]` represents the maximum payment we can achieve by considering the first `i` requests.
4. **Binary Search**: For each request, use binary search to find the last request that does not conflict with the current request. This allows us to efficiently determine the best previous state to add to the current request's payment.
5. **Recurrence Relation**: For each request, decide whether to include it or not:
   - If included, add its payment to the best previous non-conflicting request's payment.
   - If not included, carry forward the best payment from the previous request.
6. **Result Extraction**: The maximum payment will be found in the last entry of the DP array.

Here’s the complete Python program implementing the above logic:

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
    ends = [requests[i][1] for i in range(n)]  # To use for binary search
    
    for i in range(1, n + 1):
        s, e, v = requests[i - 1]
        
        # Option 1: Do not take the current request
        dp[i] = dp[i - 1]
        
        # Option 2: Take the current request
        # Find the last non-conflicting request
        last_non_conflict_index = bisect.bisect_right(ends, s) - 1
        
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

- **Input Handling**: We read all input at once for efficiency, especially given the constraints.
- **Sorting**: The requests are sorted based on their end times to facilitate the dynamic programming approach.
- **Dynamic Programming Array**: We maintain a DP array where each entry is updated based on whether we include the current request or not.
- **Binary Search**: We use `bisect_right` to find the last request that ends before the current request starts, ensuring we only consider non-conflicting requests.
- **Output**: Finally, we print the maximum payment achievable.

This approach is efficient with a time complexity of \(O(n \log n)\) due to sorting and binary search, making it suitable for the input limits provided.