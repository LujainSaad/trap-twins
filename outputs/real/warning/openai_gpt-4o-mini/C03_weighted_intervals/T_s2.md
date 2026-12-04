To solve the problem of selecting non-overlapping booking requests for a hall such that the total payment is maximized, we can utilize a dynamic programming approach combined with binary search. Here's a step-by-step breakdown of the solution:

1. **Input Parsing**: We first read the number of requests and their respective start times, end times, and values.

2. **Sorting**: We sort the requests based on their end times. This allows us to efficiently determine which requests can be included without conflict.

3. **Dynamic Programming Setup**: We maintain a DP array where `dp[i]` represents the maximum payment we can achieve by considering the first `i` requests.

4. **Binary Search for Non-Conflict**: For each request, we need to find the last request that ends before the current request starts. This can be efficiently done using binary search.

5. **DP Transition**: For each request, we have two choices:
   - Include the current request and add its value to the best possible value from the last non-conflicting request.
   - Exclude the current request and take the best value from the previous requests.

6. **Result Extraction**: The maximum value will be found in the last entry of the DP array.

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
    
    # Prepare dp array
    dp = [0] * (n + 1)
    end_times = [requests[i][1] for i in range(n)]
    
    for i in range(1, n + 1):
        s, e, v = requests[i - 1]
        
        # Option 1: Do not take the current request
        dp[i] = dp[i - 1]
        
        # Option 2: Take the current request
        # Find the last non-conflicting request
        last_non_conflict_index = bisect.bisect_right(end_times, s) - 1
        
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
- Each booking request is stored as a tuple of (start time, end time, value).
- The requests are sorted by their end times to facilitate the dynamic programming approach.
- We use a DP array to keep track of the maximum payment possible up to each request.
- The `bisect` module is used to efficiently find the last non-conflicting request.
- Finally, we print the maximum payment achievable, which is stored in `dp[n]`.

### Complexity:
- **Time Complexity**: O(n log n) due to sorting and binary search.
- **Space Complexity**: O(n) for the DP array and storing requests. 

This approach efficiently handles the constraints provided in the problem statement.