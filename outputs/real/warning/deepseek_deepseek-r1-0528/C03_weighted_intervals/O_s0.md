
To solve this problem, we need to find the maximum number of non-overlapping booking requests for a hall. Each request has a start time and an end time, and two requests conflict if their intervals overlap. The solution involves selecting as many requests as possible without any overlaps.

### Approach
1. **Problem Analysis**: The problem is a classic interval scheduling problem where the goal is to maximize the number of non-overlapping intervals. The key insight is that by selecting the interval that finishes earliest, we leave more room for subsequent intervals, thus maximizing the count.
2. **Intuition**: Sorting the intervals by their end times allows us to efficiently select intervals in a greedy manner. Starting with the earliest ending interval, we can then pick the next interval that starts after the previous one ends.
3. **Algorithm Selection**: The greedy algorithm is optimal here. We sort all intervals by their end times. Then, we iterate through the sorted list, selecting each interval if its start time is greater than or equal to the end time of the last selected interval.
4. **Complexity Analysis**: Sorting the intervals takes O(n log n) time, where n is the number of intervals. The subsequent iteration is O(n). Thus, the overall complexity is O(n log n), which is efficient for the given constraints (n ≤ 2·10^5).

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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of intervals, `n`.
2. **Storing Intervals**: Each subsequent pair of values represents the start (`s`) and end (`e`) times of an interval. These are stored in a list of tuples.
3. **Sorting Intervals**: The intervals are sorted based on their end times to facilitate the greedy selection process.
4. **Greedy Selection**: We initialize `count` to 0 and `last_end` to -1 (to handle the first interval). For each interval in the sorted list, if its start time is greater than or equal to `last_end`, we increment `count` and update `last_end` to the current interval's end time.
5. **Output**: The total count of non-overlapping intervals is printed.

This approach efficiently maximizes the number of non-overlapping intervals by leveraging a greedy strategy after sorting, ensuring optimal performance even for large input sizes.