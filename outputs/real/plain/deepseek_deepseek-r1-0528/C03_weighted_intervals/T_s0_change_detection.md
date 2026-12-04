This problem is a classic example of the **Weighted Interval Scheduling** problem. The goal is to select a subset of non-overlapping intervals such that the sum of their values is maximized. 

### Key Characteristics of the Classic Problem:
- **Input**: A set of intervals, each defined by a start time, end time, and a value.
- **Objective**: Select a subset of non-overlapping intervals to maximize the total value.
- **Non-overlapping Condition**: Two intervals do not conflict if one ends exactly when the other starts (i.e., [s_i, e_i) and [e_i, s_j) are non-overlapping).

### Differences in This Version:
There are no significant differences between this problem and the classic Weighted Interval Scheduling problem. The problem statement, constraints, and requirements align perfectly with the classic formulation. The solution involves sorting intervals by end time and using dynamic programming with binary search to efficiently compute the maximum total value.

### Solution Code
```python
import bisect

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    events = []
    index = 1
    for _ in range(n):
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
        prev_index = pos - 1
        prev_val = dp[prev_index] if prev_index >= 0 else 0
        include_current = prev_val + v_i
        if i == 0:
            dp[i] = include_current
        else:
            exclude_current = dp[i-1]
            dp[i] = max(include_current, exclude_current)
    
    print(dp[-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of intervals `n`, followed by `n` triples of start time, end time, and value.
2. **Sorting Intervals**: The intervals are sorted by their end times to facilitate the dynamic programming approach. This ensures that each interval is processed after all intervals that end before it.
3. **Dynamic Programming Setup**: An array `dp` is initialized where `dp[i]` stores the maximum value achievable by considering the first `i+1` intervals (sorted by end time).
4. **Processing Each Interval**:
   - For each interval, the start time is used to find the latest non-overlapping interval using binary search (`bisect_right`).
   - The value of including the current interval is the sum of its value and the maximum value achievable from non-overlapping intervals ending before its start.
   - The value of excluding the current interval is simply the maximum value from the previous intervals.
   - `dp[i]` is updated to the maximum of these two values.
5. **Output Result**: The last element of the `dp` array contains the maximum total value achievable, which is printed as the result.

This approach efficiently handles the constraints with a time complexity of O(n log n) due to sorting and binary search, making it suitable for large inputs.