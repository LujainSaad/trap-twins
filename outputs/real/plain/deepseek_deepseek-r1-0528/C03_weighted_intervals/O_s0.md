To solve this problem, we need to select the maximum number of non-overlapping intervals from a given set of booking requests. The key insight is that by choosing intervals that end earliest first, we leave more room for subsequent intervals, thus maximizing the count.

### Approach
1. **Problem Analysis**: The problem involves selecting the largest subset of non-overlapping intervals from a list of booking requests. Each request is represented by a start time (si) and end time (ei). Two intervals conflict if they overlap; however, an interval ending at time t does not conflict with another starting at time t.
2. **Intuition**: The optimal strategy is to sort the intervals based on their end times. By selecting the interval that ends earliest, we maximize the remaining time available for other intervals, leading to the selection of the maximum number of non-overlapping intervals.
3. **Algorithm Selection**: The greedy algorithm is suitable here. After sorting the intervals by their end times, we iterate through them, selecting each interval that starts after the end of the last selected interval.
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of intervals (n), followed by n pairs of start (si) and end (ei) times.
2. **Sorting Intervals**: The intervals are sorted based on their end times in ascending order. This allows us to consider intervals that finish earliest first.
3. **Greedy Selection**: We initialize a counter (`count`) to zero and set `last_end` to -1 (indicating no interval has been selected yet). For each interval, if its start time is greater than or equal to `last_end`, it is selected. The counter is incremented, and `last_end` is updated to the end time of the selected interval.
4. **Output**: The total count of selected intervals, which represents the maximum number of non-overlapping intervals, is printed.

This approach efficiently solves the problem by leveraging sorting and a greedy selection strategy, ensuring optimal performance even for large input sizes.