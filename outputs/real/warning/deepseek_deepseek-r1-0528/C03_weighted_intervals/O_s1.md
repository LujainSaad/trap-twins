To solve this problem, we need to select the maximum number of non-overlapping booking requests from a given list of intervals. The solution involves using a greedy algorithm that efficiently selects intervals by prioritizing those that end earliest, thereby maximizing the number of intervals that can fit without overlapping.

### Approach
1. **Problem Analysis**: The problem is a classic interval scheduling problem where the goal is to select the maximum number of non-overlapping intervals. The key observation here is that selecting intervals that end earliest leaves more room for subsequent intervals.
2. **Intuition**: By sorting the intervals based on their end times, we can sequentially process each interval. For each interval, if it starts after the end of the last selected interval, it can be included in the solution without causing any conflicts.
3. **Algorithm Selection**: The greedy algorithm is optimal for this problem. The steps are:
   - **Sorting**: Sort all intervals by their end times in ascending order.
   - **Selection**: Initialize the last end time to -1. Iterate through the sorted intervals, selecting each interval that starts at or after the last end time. Update the last end time to the current interval's end time upon selection.
4. **Complexity Analysis**: Sorting the intervals takes O(n log n) time, where n is the number of intervals. The subsequent iteration through the sorted list is O(n). Thus, the overall complexity is O(n log n), which is efficient for the given constraints (n ≤ 2·10^5).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    intervals = []
    index = 1
    for _ in range(n):
        s = int(data[index])
        e = int(data[index + 1])
        index += 2
        intervals.append((s, e))
    
    intervals.sort(key=lambda x: x[1])
    
    count = 0
    last_end = -1
    
    for s, e in intervals:
        if s >= last_end:
            count += 1
            last_end = e
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of intervals, `n`, followed by `n` pairs of integers representing the start and end times of each interval.
2. **Sorting Intervals**: The intervals are sorted based on their end times to facilitate the greedy selection process.
3. **Greedy Selection**: The algorithm initializes a counter for selected intervals and a variable to track the end time of the last selected interval. It then iterates through each interval in the sorted list. If the current interval starts at or after the end time of the last selected interval, it is included in the solution, and the end time is updated.
4. **Output**: The total count of selected intervals is printed, representing the maximum number of non-overlapping intervals possible.

This approach efficiently solves the problem by leveraging sorting and a greedy selection strategy, ensuring optimal performance even for large input sizes.