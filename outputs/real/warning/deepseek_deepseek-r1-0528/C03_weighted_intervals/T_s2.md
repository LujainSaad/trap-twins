To solve this problem, we need to select a set of non-overlapping booking requests such that the total payment is maximized. The key challenge is efficiently determining which requests to include without overlapping time intervals, especially given the constraints where the number of requests can be as large as 200,000.

### Approach
1. **Problem Analysis**: The problem is a classic weighted interval scheduling problem. Each booking request has a start time, end time, and a value. The goal is to select a subset of non-overlapping intervals that maximizes the total value.
2. **Intuition**: The optimal solution involves sorting the intervals by their end times. This allows us to use dynamic programming (DP) where `dp[i]` represents the maximum value achievable by considering the first `i+1` intervals (sorted by end time).
3. **Algorithm Selection**: 
   - **Sorting**: Sort all intervals based on their end times in ascending order.
   - **Dynamic Programming**: For each interval `i`, compute `dp[i]` as the maximum of:
     - Skipping the current interval: `dp[i-1]`
     - Taking the current interval: `value[i] + dp[j]`, where `j` is the largest index such that the end time of interval `j` is less than or equal to the start time of interval `i`. This ensures no overlap.
   - **Binary Search**: Efficiently find `j` using binary search on the sorted list of end times.
4. **Complexity Analysis**: 
   - Sorting the intervals takes O(n log n) time.
   - Each binary search operation takes O(log n) time, and we perform it for each interval, leading to O(n log n) time overall.
   - The space complexity is O(n) for storing the intervals, end times, and DP array.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    intervals = []
    for _ in range(n):
        data = input().split()
        s, e, v = map(int, data)
        intervals.append((s, e, v))
    
    if n == 0:
        print(0)
        return
        
    intervals.sort(key=lambda x: x[1])
    end_times = [interv[1] for interv in intervals]
    
    dp = [0] * n
    dp[0] = intervals[0][2]
    
    for i in range(1, n):
        s_i = intervals[i][0]
        pos = bisect.bisect_right(end_times, s_i)
        j = pos - 1
        
        candidate = intervals[i][2]
        if j >= 0:
            candidate += dp[j]
            
        dp[i] = max(dp[i-1], candidate)
        
    print(dp[-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read and stored as a list of tuples, each representing a booking request (start time, end time, value).
2. **Edge Case Handling**: If there are no requests, the output is 0.
3. **Sorting**: The intervals are sorted by their end times to facilitate the DP approach.
4. **Dynamic Programming Setup**: A DP array is initialized where `dp[i]` will store the maximum value achievable with the first `i+1` intervals.
5. **Processing Intervals**: For each interval from the second onwards:
   - **Binary Search**: The largest index `j` is found such that the end time of interval `j` is less than or equal to the start time of the current interval. This ensures no overlap.
   - **Value Calculation**: The value of including the current interval is the sum of its value and `dp[j]` (the maximum value achievable up to interval `j`).
   - **DP Update**: `dp[i]` is updated to the maximum value between including the current interval (plus the value from non-overlapping prior intervals) and excluding it (retaining the value from the previous interval).
6. **Output**: The last element of the DP array, which contains the maximum value achievable for all intervals, is printed.

This approach efficiently handles the constraints by leveraging sorting and binary search to minimize the time complexity, making it suitable for large input sizes.