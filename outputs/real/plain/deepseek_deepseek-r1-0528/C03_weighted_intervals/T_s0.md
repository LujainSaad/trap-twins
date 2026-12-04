To solve this problem, we need to select a set of non-overlapping booking requests such that the total payment is maximized. The key insight is that this problem resembles the classic weighted interval scheduling problem, where we sort intervals by their end times and use dynamic programming to efficiently compute the optimal solution.

### Approach
1. **Sorting by End Time**: First, we sort all booking requests based on their end times. This allows us to process each request in chronological order of their endings, which is crucial for the dynamic programming step.
2. **Dynamic Programming Setup**: We initialize a dynamic programming array `dp` where `dp[i]` represents the maximum total payment achievable by considering the first `i+1` requests (sorted by end time).
3. **Binary Search for Non-Overlapping Requests**: For each request `i`, we use binary search to find the latest request `j` that ends before the start time of request `i`. This helps in determining the maximum payment achievable if we include request `i` by adding its value to `dp[j]`.
4. **Maximization Step**: For each request `i`, we decide whether to include it (adding its value to the payment from non-overlapping requests ending before its start) or exclude it (carrying forward the maximum payment from previous requests). The decision is based on which option yields a higher total payment.

### Solution Code
```python
import bisect

def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    events = []
    index = 1
    for i in range(n):
        s = int(data[index])
        e = int(data[index+1])
        v = int(data[index+2])
        index += 3
        events.append((s, e, v))
    
    events.sort(key=lambda x: x[1])
    end_times = [e for s, e, v in events]
    
    dp = [0] * n
    
    for i in range(n):
        s_i, e_i, v_i = events[i]
        pos = bisect.bisect_right(end_times, s_i, 0, i)
        j = pos - 1
        
        prev_dp = dp[j] if j >= 0 else 0
        
        if i == 0:
            dp[i] = v_i
        else:
            skip_val = dp[i-1]
            take_val = prev_dp + v_i
            dp[i] = max(skip_val, take_val)
    
    print(dp[n-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of booking requests `n`, followed by `n` triples of start time, end time, and payment value for each request.
2. **Sorting Requests**: The requests are sorted by their end times to facilitate the dynamic programming approach. This ensures that each request is processed after all requests that end before it.
3. **Dynamic Programming Array Initialization**: The `dp` array is initialized to store the maximum payment achievable up to each request index.
4. **Processing Each Request**: For each request, we determine the latest request that ends before the current request starts using binary search (`bisect_right`). This helps in efficiently accessing the best previous non-overlapping request.
5. **Decision Making**: For each request, we decide whether including it (adding its value to the best compatible previous payment) or excluding it (carrying forward the previous maximum payment) yields a higher total. This decision is stored in the `dp` array.
6. **Output Result**: The last element of the `dp` array contains the maximum total payment achievable from all requests, which is printed as the result.

This approach efficiently handles the constraints by leveraging sorting and binary search to reduce the problem to an O(n log n) solution, which is optimal for the given problem size.