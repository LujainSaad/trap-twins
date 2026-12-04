
To solve this problem, we need to select a set of non-overlapping booking requests such that the total payment is maximized. The key challenge is efficiently processing the requests to avoid conflicts while maximizing the total payment, especially given the constraints where the number of requests can be as large as 200,000.

### Approach
1. **Problem Analysis**: The problem involves selecting non-overlapping intervals (booking requests) such that their total payment is maximized. Each request has a start time, end time, and a payment value. Two requests conflict if their intervals overlap. The solution requires efficiently processing these intervals to find the optimal set without conflicts.

2. **Intuition**: The optimal solution can be derived using dynamic programming combined with coordinate compression and a greedy approach. By sorting the intervals based on their end times, we can process them in a way that allows us to use previously computed results efficiently.

3. **Algorithm Selection**:
   - **Sorting by End Time**: Sorting the intervals by their end times allows us to process each interval in increasing order of end times. This ensures that when processing an interval, all potential non-conflicting intervals (those ending before the current interval starts) have already been processed.
   - **Coordinate Compression**: Since the end times can be very large (up to 10^9), we compress these values into a smaller range to facilitate efficient querying.
   - **Dynamic Programming with Prefix Maximum**: For each interval, we compute the maximum payment achievable by either including or excluding the current interval. If included, we add its payment to the maximum payment achievable from non-conflicting intervals (those ending before the current interval starts). The prefix maximum array helps in efficiently retrieving this value.

4. **Complexity Analysis**:
   - **Time Complexity**: The algorithm involves sorting the intervals (O(n log n)), compressing end times (O(n log n)), and processing each interval once (O(n)), with each processing step involving a binary search (O(log n)). Thus, the overall complexity is O(n log n), which is efficient for the given constraints.
   - **Space Complexity**: The space required is O(n) for storing the intervals, compressed end times, and the prefix maximum array.

### Solution Code
```python
import bisect

def main():
    n = int(input().strip())
    if n == 0:
        print(0)
        return
        
    intervals = []
    ends_set = set()
    for _ in range(n):
        s, e, v = map(int, input().split())
        intervals.append((s, e, v))
        ends_set.add(e)
    
    ends = sorted(ends_set)
    m = len(ends)
    
    groups = {}
    for s, e, v in intervals:
        groups.setdefault(e, []).append((s, v))
    
    prefix_max = [0] * m
    
    for i0 in range(m):
        e0 = ends[i0]
        candidate0 = prefix_max[i0-1] if i0 > 0 else 0
        
        best_in_group = 0
        for s_val, v_val in groups[e0]:
            pos = bisect.bisect_right(ends, s_val) - 1
            prev_best = prefix_max[pos] if pos >= 0 else 0
            total_val = prev_best + v_val
            if total_val > best_in_group:
                best_in_group = total_val
                
        current_best = max(candidate0, best_in_group)
        prefix_max[i0] = current_best
        
    print(prefix_max[-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of the number of booking requests followed by each request's start time, end time, and payment value.
2. **Initial Checks**: If there are no requests, the output is 0.
3. **Processing Intervals**: The intervals are stored, and their end times are collected into a set to eliminate duplicates.
4. **Coordinate Compression**: The unique end times are sorted to form a compressed list, which allows efficient indexing and querying.
5. **Grouping by End Time**: Requests are grouped by their end times to facilitate processing all intervals ending at the same time together.
6. **Dynamic Programming with Prefix Maximum**:
   - For each distinct end time, compute the maximum payment achievable by considering intervals ending at or before this time.
   - For each interval in the current group, find the latest end time that does not conflict with the current interval's start time using binary search.
   - The payment for including the current interval is the sum of its payment and the maximum payment achievable from non-conflicting intervals (using the prefix maximum array).
   - Update the prefix maximum array to reflect the best solution up to the current end time.
7. **Output Result**: The last element of the prefix maximum array contains the maximum total payment achievable.

This approach efficiently handles the constraints by leveraging sorting, coordinate compression, and dynamic programming with a prefix maximum array to maximize the total payment from non-overlapping booking requests.